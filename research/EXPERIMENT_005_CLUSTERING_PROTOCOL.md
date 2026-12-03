# Experiment 005: exploratory clustering protocol

## Purpose
Evaluate whether exploratory academic-stressor profiles can be identified from the published Spanish USSQ EFA-derived 27-item structure. This is exploratory analysis, not a diagnostic classifier.

## Feature set
Use EU1-EU20, EU22-EU24, and EU26-EU29 (27 items). Exclude EU21 and EU25 in this measurement-informed track, following the authors' EFA-derived model. Do not include the export index, demographics, DASS, or PWB in cluster formation.

## Algorithms and distance assumptions
1. K-Means on standardized numeric item codes (baseline only). This treats ordinal categories as numeric and assumes equal spacing after scaling.
2. Agglomerative average-linkage clustering on range-normalized Manhattan distances for ordinal item codes. This also assumes equal spacing between adjacent response categories. It is run on a deterministic subsample because pairwise distance matrices scale quadratically.

These are pragmatic exploratory comparisons, not a claim that either distance is uniquely correct for ordinal responses. A sensitivity analysis using ordinal categorical dissimilarity (e.g. simple matching) should be considered before final conclusions.

## Candidate cluster counts and metrics
Evaluate k = 2, 3, 4, 5, 6. For K-Means report silhouette, Davies-Bouldin, Calinski-Harabasz, and cluster sizes. For hierarchical clustering report precomputed-distance silhouette and cluster sizes. Do not select k from one metric alone; inspect cluster size balance, interpretability, and stability in a later experiment.

## External profiling
DASS_D, DASS_A, DASS_S and six PWB dimensions are deliberately excluded from clustering inputs. They may be compared after clusters are formed. Do not interpret self-report scores as diagnoses or correlations as causal effects.

## Reproducibility
Random seed: 123. Save aggregate metrics and assumptions to outputs/clustering/experiment_005.json. The script does not save participant-level labels by default.

## Limitations
- The seven-factor model is based on Spanish validation research and is not established as measurement-invariant in Pakistani student populations.
- The 27-item mapping is taken from the authors' EFA-derived model; it is not a new validation in this project.
- K-Means numeric treatment and ordinal Manhattan both assume equal category spacing.
- Hierarchical analysis is run on a deterministic subsample, so results are not directly identical in sample coverage to full-data K-Means.
- Clusters are model-dependent exploratory summaries, not necessarily naturally discrete student types.
