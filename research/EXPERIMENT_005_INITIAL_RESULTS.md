# Experiment 005: initial clustering results and decision

**Date:** 2026-12-03  
**Dataset:** 4,925 records  
**Feature set:** 27 items in the authors' EFA-derived Spanish USSQ model (EU1–EU20, EU22–EU24, EU26–EU29).  
**External variables excluded from clustering:** DASS_D, DASS_A, DASS_S and six PWB dimensions.

## 1. K-Means results (all 4,925 records)

| k | Silhouette | Davies–Bouldin | Calinski–Harabasz | Cluster sizes |
|---:|---:|---:|---:|---|
| 2 | 0.1560 | 2.1584 | 1012.74 | 2,681; 2,244 |
| 3 | 0.0956 | 2.7651 | 673.93 | 1,218; 1,639; 2,068 |
| 4 | 0.0900 | 2.6523 | 555.86 | 1,172; 1,535; 903; 1,315 |
| 5 | 0.0759 | 2.7208 | 465.60 | 1,151; 672; 1,044; 744; 1,314 |
| 6 | 0.0742 | 2.6480 | 406.71 | 1,208; 605; 523; 698; 1,019; 872 |

Within the tested K-Means candidates, k=2 has the highest silhouette and Calinski–Harabasz values and the lowest Davies–Bouldin value. However, a silhouette of about 0.156 indicates weak separation. It is a provisional baseline, not evidence that two meaningful or stable student types exist. The metrics are internal and depend on standardized numeric treatment of ordinal responses.

## 2. Agglomerative results (deterministic sample of 1,500)

| k | Silhouette | Cluster sizes |
|---:|---:|---|
| 2 | 0.2377 | 1,498; 2 |
| 3 | 0.1616 | 1,485; 2; 13 |
| 4 | 0.1308 | 13; 3; 1,482; 2 |
| 5 | 0.1101 | 1,482; 8; 5; 2; 3 |
| 6 | 0.1409 | 1,040; 8; 442; 2; 3; 5 |

All tested hierarchical solutions are highly degenerate: one dominant cluster and several tiny clusters. The higher k=2 silhouette is misleading in this setting because it accompanies a 1,498-versus-2 split. These results are not acceptable as useful student profiles and should not be interpreted.

## 3. Decision

- Do not interpret or name clusters from this experiment.
- Retain K-Means k=2 only as a weak baseline for comparison, not as a selected final solution.
- Reject the current average-linkage hierarchical solutions for substantive interpretation due to severe cluster-size imbalance.
- Do not compare the raw silhouette values of K-Means and hierarchical clustering as if they were directly equivalent: they were calculated on different samples and different distance spaces.
- No DASS/PWB cluster profiling should be reported until a defensible, non-degenerate clustering solution is established.

## 4. Next methodological work

1. Run sensitivity analysis using categorical/ordinal-aware dissimilarity, such as simple matching or a justified Gower-style distance, rather than assuming equal spacing in the 1–4 codes.
2. Examine item response prevalence and near-constant items; report any filtering rule before applying it. Do not remove items solely to improve scores.
3. Evaluate partitioning around medoids (PAM) or another method compatible with precomputed dissimilarities.
4. Assess stability across repeated subsamples or bootstrap resamples using adjusted Rand index or another suitable agreement measure.
5. Inspect cluster size constraints and profile separation before any psychological interpretation.
6. Only after selecting a defensible solution, compare clusters on DASS/PWB as external outcomes with appropriate effect sizes and multiplicity control.

## 5. Limitations

- K-Means treats ordinal codes as numeric and standardizes them, imposing a numeric geometry.
- Current hierarchical Manhattan distance assumes equal spacing between adjacent ordinal categories.
- Hierarchical clustering was run on a deterministic 1,500-record subsample.
- Internal validation metrics do not establish natural groups, clinical relevance, causality, or generalizability.
- The published Spanish factor model has not been shown to be measurement-invariant in Pakistani students.
