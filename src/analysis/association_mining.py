"""Apriori and FP-Growth association mining for high-stress USSQ responses.

Transactions contain items EUxx=high when the response is 3 or 4.
DASS/PWB and demographics are deliberately excluded from transactions.
"""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter
from pathlib import Path

import pandas as pd
from scipy.stats import fisher_exact

ITEMS = [
    *[f"EU{i}" for i in range(1, 21)],
    *[f"EU{i}" for i in range(22, 25)],
    *[f"EU{i}" for i in range(26, 30)],
]


def prepare_transactions(frame: pd.DataFrame, high_threshold: int = 3) -> list[frozenset[str]]:
    missing = [c for c in ITEMS if c not in frame.columns]
    if missing:
        raise ValueError(f"Missing questionnaire items: {missing}")
    data = frame[ITEMS]
    if data.isna().any().any():
        raise ValueError("Missing item responses detected.")
    for column in ITEMS:
        if not pd.api.types.is_numeric_dtype(data[column]):
            raise ValueError(f"Non-numeric item: {column}")
        if not set(data[column].unique()).issubset({1, 2, 3, 4}):
            raise ValueError(f"Invalid response codes in {column}")
    if high_threshold not in (2, 3, 4):
        raise ValueError("high_threshold must be 2, 3, or 4")
    return [
        frozenset(f"{column}=high" for column in ITEMS if int(row[column]) >= high_threshold)
        for _, row in data.iterrows()
    ]


def apriori(transactions: list[frozenset[str]], min_support: float, max_len: int = 3) -> dict[frozenset[str], int]:
    n = len(transactions)
    if n == 0 or not 0 < min_support <= 1:
        raise ValueError("Transactions must be non-empty and min_support in (0, 1].")
    min_count = max(1, int(min_support * n + 0.999999))
    counts: dict[frozenset[str], int] = {}
    candidates = {frozenset([item]) for t in transactions for item in t}
    k = 1
    while candidates and k <= max_len:
        current = Counter()
        for transaction in transactions:
            for candidate in candidates:
                if candidate.issubset(transaction):
                    current[candidate] += 1
        frequent = {itemset: count for itemset, count in current.items() if count >= min_count}
        counts.update(frequent)
        previous = set(frequent)
        k += 1
        if k > max_len or not previous:
            break
        joined = set()
        for left, right in itertools.combinations(previous, 2):
            union = left | right
            if len(union) == k and all(frozenset(sub) in previous for sub in itertools.combinations(union, k - 1)):
                joined.add(union)
        candidates = joined
    return counts


class _FPNode:
    __slots__ = ("item", "count", "parent", "children", "link")
    def __init__(self, item, parent):
        self.item, self.count, self.parent = item, 0, parent
        self.children, self.link = {}, None


def _fp_tree(weighted_transactions, min_count):
    """Build an FP-tree using weighted transactions."""

    frequency = Counter()

    for transaction, weight in weighted_transactions:
        if weight <= 0:
            continue

        for item in transaction:
            frequency[item] += weight

    frequency = {
        item: count
        for item, count in frequency.items()
        if count >= min_count
    }

    if not frequency:
        return None, {}

    # Header: [support_count, first_node, last_node]
    header = {
        item: [count, None, None]
        for item, count in frequency.items()
    }

    root = _FPNode(None, None)

    for transaction, weight in weighted_transactions:

        if weight <= 0:
            continue

        ordered = sorted(
            (item for item in transaction if item in frequency),
            key=lambda item: (-frequency[item], item)
        )

        node = root

        for item in ordered:

            child = node.children.get(item)

            if child is None:

                child = _FPNode(item, node)
                node.children[item] = child

                if header[item][1] is None:
                    header[item][1] = child
                else:
                    header[item][2].link = child

                header[item][2] = child

            child.count += weight
            node = child

    return root, header


def _conditional_patterns(node):
    path = []
    parent = node.parent

    while parent is not None and parent.item is not None:
        path.append(parent.item)
        parent = parent.parent

    return [(frozenset(path), node.count)] if path else []


def _mine_tree(header, min_count, suffix, output, max_len):
    """Mine frequent patterns without exceeding max_len."""

    if len(suffix) >= max_len:
        return

    for item, (support_count, first, _) in sorted(
        header.items(),
        key=lambda x: (x[1][0], x[0])
    ):

        if item in suffix:
            continue

        pattern = suffix | frozenset([item])

        if len(pattern) > max_len:
            continue

        output[pattern] = support_count

        conditional = []
        node = first

        while node is not None:
            conditional.extend(_conditional_patterns(node))
            node = node.link

        # Keep conditional paths weighted instead of expanding
        # them into repeated transaction lists.
        conditional_transactions = [
            (path, count)
            for path, count in conditional
            if path and count > 0
        ]

        if not conditional_transactions:
            continue

        _, conditional_header = _fp_tree(
            conditional_transactions,
            min_count
        )

        if conditional_header:
            _mine_tree(
                conditional_header,
                min_count,
                pattern,
                output,
                max_len
            )


def fp_growth(
    transactions: list[frozenset[str]],
    min_support: float,
    max_len: int = 3
) -> dict[frozenset[str], int]:

    if not transactions or not 0 < min_support <= 1:
        raise ValueError(
            "Transactions must be non-empty and min_support in (0, 1]."
        )

    if not isinstance(max_len, int) or max_len < 1:
        raise ValueError("max_len must be a positive integer.")

    min_count = max(
        1,
        int(min_support * len(transactions) + 0.999999)
    )

    # Original observations have weight one.
    weighted_transactions = [
        (transaction, 1)
        for transaction in transactions
    ]

    _, header = _fp_tree(
        weighted_transactions,
        min_count
    )

    output = {}

    if header:
        _mine_tree(
            header,
            min_count,
            frozenset(),
            output,
            max_len
        )

    return output


def _bh_adjust(p_values: list[float]) -> list[float]:
    m = len(p_values)
    order = sorted(range(m), key=lambda i: p_values[i])
    adjusted = [1.0] * m
    running = 1.0
    for rank_index in range(m - 1, -1, -1):
        original_index = order[rank_index]
        rank = rank_index + 1
        running = min(running, p_values[original_index] * m / rank)
        adjusted[original_index] = min(1.0, running)
    return adjusted


def generate_rules(transactions, frequent, min_confidence=0.5):
    n = len(transactions)
    supports = {itemset: count / n for itemset, count in frequent.items()}
    rules = []
    for itemset, joint_count in frequent.items():
        if len(itemset) < 2:
            continue
        for consequent in itemset:
            antecedent = itemset - {consequent}
            antecedent_count = sum(antecedent.issubset(t) for t in transactions)
            consequent_count = sum(frozenset([consequent]).issubset(t) for t in transactions)
            if antecedent_count == 0 or consequent_count == 0:
                continue
            support = joint_count / n
            confidence = joint_count / antecedent_count
            lift = confidence / (consequent_count / n)
            if confidence < min_confidence:
                continue
            both = joint_count
            a_only = antecedent_count - both
            c_only = consequent_count - both
            neither = n - both - a_only - c_only
            odds_ratio, p_value = fisher_exact([[both, a_only], [c_only, neither]], alternative="greater")
            rules.append({
                "antecedent": sorted(antecedent),
                "consequent": consequent,
                "support": support,
                "confidence": confidence,
                "lift": lift,
                "odds_ratio": float(odds_ratio),
                "p_value": float(p_value),
            })
    adjusted = _bh_adjust([r["p_value"] for r in rules]) if rules else []
    for rule, q_value in zip(rules, adjusted):
        rule["q_value_bh"] = q_value
    return sorted(rules, key=lambda r: (-r["lift"], -r["confidence"]))


def run(frame, min_support=0.05, min_confidence=0.5, max_len=3, high_threshold=3):
    transactions = prepare_transactions(frame, high_threshold)
    apriori_counts = apriori(transactions, min_support, max_len)
    fp_counts = fp_growth(
    transactions,
    min_support,
    max_len=max_len
)
    # Compare matching itemsets up to the requested Apriori maximum length.
    fp_limited = fp_counts
    keys = set(apriori_counts) | set(fp_limited)
    mismatches = [
        {"itemset": sorted(s), "apriori_count": apriori_counts.get(s, 0),
         "fp_growth_count": fp_limited.get(s, 0)}
        for s in keys if apriori_counts.get(s, 0) != fp_limited.get(s, 0)
    ]
    rules = generate_rules(transactions, apriori_counts, min_confidence)
    return {
        "n_transactions": len(transactions),
        "n_items": len(ITEMS),
        "transaction_definition": f"EU response >= {high_threshold} encoded as EUx=high",
        "min_support": min_support,
        "min_confidence": min_confidence,
        "max_itemset_length_apriori": max_len,
        "apriori_frequent_itemsets": [
            {"items": sorted(s), "count": c, "support": c / len(transactions)}
            for s, c in sorted(apriori_counts.items(), key=lambda x: (len(x[0]), -x[1], sorted(x[0])))
        ],
        "fp_growth_frequent_itemsets": [
            {"items": sorted(s), "count": c, "support": c / len(transactions)}
            for s, c in sorted(fp_limited.items(), key=lambda x: (len(x[0]), -x[1], sorted(x[0])))
        ],
        "algorithm_count_mismatches": mismatches,
        "association_rules": rules,
        "significance_note": "One-sided Fisher exact tests with Benjamini-Hochberg FDR adjustment across generated rules; exploratory associations, not causal effects.",
        "limitations": [
            "Responses 3 and 4 are combined into a high-stress indicator; this threshold is an analytic choice.",
            "The 27-item Spanish-derived questionnaire structure is not established as measurement-invariant in Pakistani students.",
            "Rules are associations, not causal relationships or diagnoses.",
            "Frequent itemsets are truncated to max_len for Apriori comparison and rule generation.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--output", type=Path, default=Path("outputs/association/experiment_007.json"))
    parser.add_argument("--min-support", type=float, default=0.05)
    parser.add_argument("--min-confidence", type=float, default=0.5)
    parser.add_argument("--max-len", type=int, default=3)
    parser.add_argument("--high-threshold", type=int, default=3)
    args = parser.parse_args()
    if not args.csv_path.is_file():
        parser.error(f"CSV not found: {args.csv_path}")
    frame = pd.read_csv(args.csv_path, low_memory=False)
    result = run(frame, args.min_support, args.min_confidence, args.max_len, args.high_threshold)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"Transactions: {result['n_transactions']:,}; items: {result['n_items']}")
    print(f"Apriori itemsets: {len(result['apriori_frequent_itemsets'])}")
    print(f"FP-Growth itemsets: {len(result['fp_growth_frequent_itemsets'])}")
    print(f"Algorithm count mismatches: {len(result['algorithm_count_mismatches'])}")
    print(f"Association rules: {len(result['association_rules'])}")
    print(f"Saved: {args.output}")


if __name__ == "__main__":
    main()
