"""Compare baseline K-Means and ordinal-distance hierarchical clustering.

DASS/PWB are excluded from the feature matrix and reserved for external profiling.
This is exploratory, non-diagnostic analysis.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.spatial.distance import pdist, squareform
from sklearn.cluster import AgglomerativeClustering, KMeans
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score
from sklearn.preprocessing import StandardScaler

REVISED_ITEMS = [
    *[f"EU{i}" for i in range(1, 21)],
    *[f"EU{i}" for i in range(22, 25)],
    *[f"EU{i}" for i in range(26, 30)],
]
PROFILE_COLUMNS = [
    "DASS_D", "DASS_A", "DASS_S",
    "PWB_sel", "PWB_pos", "PWB_aut", "PWB_env", "PWB_pur", "PWB_per",
]


def prepare_features(frame: pd.DataFrame) -> pd.DataFrame:
    missing = [c for c in REVISED_ITEMS if c not in frame.columns]
    if missing:
        raise ValueError(f"Missing questionnaire columns: {missing}")
    features = frame[REVISED_ITEMS].copy()
    if features.isna().any().any():
        raise ValueError("Missing item responses detected; resolve missingness first.")
    for column in REVISED_ITEMS:
        if not pd.api.types.is_numeric_dtype(features[column]):
            raise ValueError(f"Item column is not numeric: {column}")
        if not set(features[column].unique()).issubset({1, 2, 3, 4}):
            raise ValueError(f"{column} contains values outside expected response codes 1-4.")
    return features


def evaluate_kmeans(features: pd.DataFrame, k_values: list[int]) -> list[dict]:
    scaled = StandardScaler().fit_transform(features)
    results = []
    for k in k_values:
        labels = KMeans(n_clusters=k, random_state=123, n_init=20).fit_predict(scaled)
        results.append({
            "algorithm": "kmeans_standardized_euclidean",
            "k": k,
            "n": int(len(features)),
            "silhouette": float(silhouette_score(scaled, labels)),
            "davies_bouldin": float(davies_bouldin_score(scaled, labels)),
            "calinski_harabasz": float(calinski_harabasz_score(scaled, labels)),
            "cluster_sizes": {str(int(key)): int(value) for key, value in
                              zip(*np.unique(labels, return_counts=True))},
        })
    return results


def evaluate_ordinal_hierarchical(
    features: pd.DataFrame, k_values: list[int], sample_size: int = 1500,
    random_state: int = 123,
) -> list[dict]:
    n = min(sample_size, len(features))
    sample = features.sample(n=n, random_state=random_state).reset_index(drop=True)
    # Range-normalized Manhattan distance; assumes equal spacing between 1-4 codes.
    normalized = (sample.to_numpy(dtype=float) - 1.0) / 3.0
    distance = squareform(pdist(normalized, metric="cityblock")) / normalized.shape[1]
    results = []
    for k in k_values:
        labels = AgglomerativeClustering(
            n_clusters=k, metric="precomputed", linkage="average"
        ).fit_predict(distance)
        results.append({
            "algorithm": "agglomerative_average_normalized_ordinal_manhattan",
            "k": k,
            "n": int(n),
            "silhouette": float(silhouette_score(distance, labels, metric="precomputed")),
            "cluster_sizes": {str(int(key)): int(value) for key, value in
                              zip(*np.unique(labels, return_counts=True))},
            "sampling_seed": random_state,
            "distance_assumption": "equal spacing between ordinal response categories 1-4",
        })
    return results


def run_experiment(frame: pd.DataFrame, k_values: list[int], hierarchical_n: int) -> dict:
    features = prepare_features(frame)
    if any(k < 2 or k >= len(features) for k in k_values):
        raise ValueError("Each candidate k must be >=2 and smaller than row count.")
    return {
        "rows": int(len(frame)),
        "features": list(features.columns),
        "excluded_from_clustering": [c for c in PROFILE_COLUMNS if c in frame.columns],
        "kmeans": evaluate_kmeans(features, k_values),
        "hierarchical_ordinal_distance": evaluate_ordinal_hierarchical(
            features, k_values, sample_size=hierarchical_n
        ),
        "caveats": [
            "Exploratory clusters are not diagnoses or natural categories by default.",
            "K-Means treats standardized ordinal codes as numeric with Euclidean geometry.",
            "Ordinal Manhattan distance assumes equal spacing between response categories.",
            "Hierarchical analysis uses a deterministic subsample because pairwise distances scale quadratically.",
            "DASS/PWB are external profiles and are not clustering features.",
            "No cluster count is selected automatically from one metric.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--output", type=Path, default=Path("outputs/clustering/experiment_005.json"))
    parser.add_argument("--k", type=int, nargs="+", default=[2, 3, 4, 5, 6])
    parser.add_argument("--hierarchical-n", type=int, default=1500)
    args = parser.parse_args()
    if not args.csv_path.is_file():
        parser.error(f"CSV file not found: {args.csv_path}")
    frame = pd.read_csv(args.csv_path, low_memory=False)
    result = run_experiment(frame, args.k, args.hierarchical_n)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"Rows: {result['rows']:,}")
    print(f"Clustering features: {len(result['features'])}")
    print(f"K-Means candidates evaluated: {len(result['kmeans'])}")
    print(f"Hierarchical candidates evaluated: {len(result['hierarchical_ordinal_distance'])}")
    print(f"Results saved to: {args.output}")


if __name__ == "__main__":
    main()
