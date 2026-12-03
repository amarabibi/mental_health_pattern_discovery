"""Repeated-subsample stability assessment for simple-matching medoid clusters.

For each random subsample, fit medoids on the 27 ordinal questionnaire items.
Compare two fitted partitions on respondents shared by each pair of subsamples:
assign each shared respondent to each model's nearest stored medoid, then compute
Adjusted Rand Index (ARI). This measures reproducibility under resampling, not
psychometric validity or the existence of natural categories.
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import adjusted_rand_score

from src.analysis.ordinal_clustering import ITEMS, fit_medoids


def fit_sample(frame: pd.DataFrame, k: int, seed: int) -> dict:
    sample = frame.sample(n=min(len(frame), 1000), random_state=seed)
    values = sample[ITEMS].to_numpy(dtype=np.int8)
    # Hamming distance = proportion of mismatching questionnaire responses.
    distance = (values[:, None, :] != values[None, :, :]).mean(axis=2)
    labels, medoid_positions = fit_medoids(distance, k)
    medoid_values = values[medoid_positions]
    sizes = np.bincount(labels, minlength=k)
    return {
        "ids": sample.index.to_numpy(),
        "medoids": medoid_values,
        "labels": labels,
        "cluster_sizes": sizes.tolist(),
        "cluster_fractions": (sizes / len(sample)).tolist(),
    }


def predict_nearest_medoids(values: np.ndarray, medoids: np.ndarray) -> np.ndarray:
    distances = (values[:, None, :] != medoids[None, :, :]).mean(axis=2)
    return distances.argmin(axis=1)


def stability_for_k(frame: pd.DataFrame, k: int, seeds: list[int]) -> dict:
    models = [fit_sample(frame, k, seed) for seed in seeds]
    pairwise = []
    for (i, left), (j, right) in itertools.combinations(enumerate(models), 2):
        common, left_idx, right_idx = np.intersect1d(
            left["ids"], right["ids"], return_indices=True
        )
        if len(common) < 30:
            continue
        # Reassign the same overlapping respondents under each fitted model.
        common_values = frame.loc[common, ITEMS].to_numpy(dtype=np.int8)
        left_labels = predict_nearest_medoids(common_values, left["medoids"])
        right_labels = predict_nearest_medoids(common_values, right["medoids"])
        pairwise.append({
            "seed_a": seeds[i],
            "seed_b": seeds[j],
            "overlap_n": int(len(common)),
            "ari": float(adjusted_rand_score(left_labels, right_labels)),
        })

    ari_values = [item["ari"] for item in pairwise]
    all_fractions = np.asarray([m["cluster_fractions"] for m in models])
    return {
        "k": k,
        "subsample_n": int(min(len(frame), 1000)),
        "seeds": seeds,
        "successful_model_pairs": len(pairwise),
        "pairwise_comparisons": pairwise,
        "ari_mean": float(np.mean(ari_values)) if ari_values else None,
        "ari_median": float(np.median(ari_values)) if ari_values else None,
        "ari_std": float(np.std(ari_values, ddof=1)) if len(ari_values) > 1 else None,
        "cluster_fraction_mean_by_label": all_fractions.mean(axis=0).tolist(),
        "cluster_fraction_sd_by_label": all_fractions.std(axis=0, ddof=1).tolist(),
        "note": "Cluster labels are arbitrary; ARI is permutation-invariant.",
    }


def run(frame: pd.DataFrame, k_values: list[int], seeds: list[int]) -> dict:
    missing = [c for c in ITEMS if c not in frame.columns]
    if missing:
        raise ValueError(f"Missing questionnaire items: {missing}")
    if frame[ITEMS].isna().any().any():
        raise ValueError("Missing item responses detected.")
    for c in ITEMS:
        if not set(frame[c].unique()).issubset({1, 2, 3, 4}):
            raise ValueError(f"Invalid response categories in {c}.")
    return {
        "rows": int(len(frame)),
        "features": ITEMS,
        "distance": "simple matching / Hamming",
        "method": "repeated subsamples; nearest-medoid assignment on shared respondents; pairwise ARI",
        "results": [stability_for_k(frame, k, seeds) for k in k_values],
        "interpretation": [
            "ARI measures agreement between resampled partitions on shared respondents.",
            "This is resampling stability, not proof of construct validity or natural groups.",
            "Cluster size and medoid composition should also be inspected.",
            "Subsamples and overlapping respondents are dependent; pairwise ARIs are descriptive.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--output", type=Path, default=Path("outputs/clustering/experiment_006_stability.json"))
    parser.add_argument("--k", type=int, nargs="+", default=[2, 3, 4])
    parser.add_argument("--seeds", type=int, nargs="+", default=[11, 23, 37, 51, 79, 101, 127, 149, 173, 197])
    args = parser.parse_args()
    frame = pd.read_csv(args.csv_path, low_memory=False).reset_index(drop=True)
    result = run(frame, args.k, args.seeds)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    for item in result["results"]:
        print(f"k={item['k']}: mean ARI={item['ari_mean']}; comparisons={item['successful_model_pairs']}")
    print(f"Saved: {args.output}")


if __name__ == "__main__":
    main()
