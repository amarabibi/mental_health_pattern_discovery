"""Categorical-distance medoid clustering for ordinal questionnaire responses.

Uses simple-matching (Hamming) dissimilarity on the 27-item EFA-derived model.
A deterministic sample controls the quadratic memory cost. This is exploratory.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.spatial.distance import pdist, squareform
from sklearn.metrics import silhouette_score

ITEMS = [
    *[f"EU{i}" for i in range(1, 21)],
    *[f"EU{i}" for i in range(22, 25)],
    *[f"EU{i}" for i in range(26, 30)],
]


def simple_matching_distance(frame: pd.DataFrame) -> np.ndarray:
    """Proportion of item responses that differ for each pair of respondents."""
    values = frame.to_numpy()
    if not set(np.unique(values)).issubset({1, 2, 3, 4}):
        raise ValueError("Expected ordinal response codes 1, 2, 3, 4.")
    return squareform(pdist(values, metric="hamming"))


def fit_medoids(distance: np.ndarray, k: int, max_iter: int = 50) -> tuple[np.ndarray, np.ndarray]:
    """Deterministic alternate-update k-medoids using a precomputed distance matrix."""
    n = distance.shape[0]
    if distance.shape != (n, n) or k < 2 or k >= n:
        raise ValueError("Distance matrix must be square and 2 <= k < n.")

    # Deterministic farthest-first initialization.
    medoids = [int(np.argmin(distance.sum(axis=1)))]
    while len(medoids) < k:
        nearest = distance[:, medoids].min(axis=1)
        nearest[medoids] = -1
        medoids.append(int(np.argmax(nearest)))
    medoids = np.asarray(medoids, dtype=int)

    for _ in range(max_iter):
        labels = distance[:, medoids].argmin(axis=1)
        updated = medoids.copy()
        for cluster in range(k):
            members = np.flatnonzero(labels == cluster)
            if members.size:
                within = distance[np.ix_(members, members)]
                updated[cluster] = members[int(np.argmin(within.sum(axis=1)))]
        if np.array_equal(updated, medoids):
            break
        medoids = updated

    labels = distance[:, medoids].argmin(axis=1)
    return labels, medoids


def run(frame: pd.DataFrame, k_values: list[int], sample_size: int, seed: int) -> dict:
    missing = [column for column in ITEMS if column not in frame.columns]
    if missing:
        raise ValueError(f"Missing item columns: {missing}")
    features = frame[ITEMS]
    if features.isna().any().any():
        raise ValueError("Missing item values; resolve missingness before clustering.")
    for column in ITEMS:
        if not pd.api.types.is_numeric_dtype(features[column]):
            raise ValueError(f"Non-numeric item: {column}")
        if not set(features[column].unique()).issubset({1, 2, 3, 4}):
            raise ValueError(f"Invalid response codes in {column}")

    sample = features.sample(n=min(sample_size, len(features)), random_state=seed)
    sample = sample.reset_index(drop=True)
    distance = simple_matching_distance(sample)
    results = []
    for k in k_values:
        labels, medoids = fit_medoids(distance, k)
        sizes = {str(int(key)): int(value) for key, value in
                 zip(*np.unique(labels, return_counts=True))}
        results.append({
            "algorithm": "alternate_k_medoids_simple_matching",
            "k": k,
            "n": len(sample),
            "silhouette": float(silhouette_score(distance, labels, metric="precomputed")),
            "cluster_sizes": sizes,
            "medoid_sample_positions": medoids.tolist(),
            "smallest_cluster_fraction": float(min(sizes.values()) / len(sample)),
        })

    return {
        "source_rows": int(len(frame)),
        "sample_rows": int(len(sample)),
        "sample_seed": seed,
        "features": ITEMS,
        "distance": "simple matching / Hamming: proportion of mismatched item responses",
        "results": results,
        "limitations": [
            "The 1-4 response categories are treated as categorical labels, not equally spaced numbers.",
            "Simple matching ignores ordinal ordering; it is a sensitivity analysis, not a definitive distance.",
            "The medoid update is an alternate-update heuristic, not an exhaustive global PAM swap search.",
            "Results use a deterministic sample because pairwise distances require quadratic memory.",
            "Cluster labels are exploratory and non-diagnostic; stability analysis is still required.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--output", type=Path, default=Path("outputs/clustering/experiment_005_ordinal.json"))
    parser.add_argument("--k", type=int, nargs="+", default=[2, 3, 4, 5, 6])
    parser.add_argument("--sample-size", type=int, default=1500)
    parser.add_argument("--seed", type=int, default=123)
    args = parser.parse_args()
    if not args.csv_path.is_file():
        parser.error(f"CSV not found: {args.csv_path}")
    result = run(pd.read_csv(args.csv_path, low_memory=False), args.k, args.sample_size, args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"Source rows: {result['source_rows']:,}")
    print(f"Sample rows: {result['sample_rows']:,}")
    for item in result["results"]:
        print(f"k={item['k']}: silhouette={item['silhouette']:.4f}; sizes={item['cluster_sizes']}")
    print(f"Saved: {args.output}")


if __name__ == "__main__":
    main()
