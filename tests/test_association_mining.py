import pandas as pd

from src.analysis.association_mining import ITEMS, apriori, fp_growth, prepare_transactions, run


def toy_transactions():
    return [
        frozenset(["A", "B"]),
        frozenset(["A", "B"]),
        frozenset(["A", "C"]),
        frozenset(["A", "B", "C"]),
    ]


def test_apriori_and_fp_growth_agree_on_toy_data():
    tx = toy_transactions()
    assert apriori(tx, 0.25, 3) == fp_growth(tx, 0.25)


def test_prepare_transactions_uses_high_response_only():
    frame = pd.DataFrame({item: [1, 3, 4] for item in ITEMS})
    tx = prepare_transactions(frame)
    assert tx[0] == frozenset()
    assert len(tx[1]) == len(ITEMS)
    assert len(tx[2]) == len(ITEMS)


def test_run_excludes_dass_and_pwb_from_transactions():
    frame = pd.DataFrame({item: [1, 3, 4, 2] * 5 for item in ITEMS})
    frame["DASS_D"] = [0, 2, 4, 6] * 5
    frame["PWB_sel"] = [30, 25, 20, 35] * 5
    result = run(frame, min_support=0.2, min_confidence=0.2, max_len=2)
    assert result["n_transactions"] == len(frame)
    assert result["algorithm_count_mismatches"] == []
    assert all("DASS" not in str(rule) and "PWB" not in str(rule)
               for rule in result["association_rules"])
def test_fp_growth_respects_max_len():
    tx = toy_transactions()

    expected = apriori(tx, 0.25, max_len=2)
    actual = fp_growth(tx, 0.25, max_len=2)

    assert actual == expected

    assert all(
        len(itemset) <= 2
        for itemset in actual
    )
