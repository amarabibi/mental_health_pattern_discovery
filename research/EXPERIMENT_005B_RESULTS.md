# Experiment 005B: simple-matching medoid results

**Dataset:** 4,925 records  
**Analysis sample:** 1,500 records, deterministic seed 123  
**Features:** 27 items in the authors' EFA-derived model  
**Dissimilarity:** Simple matching / Hamming (proportion of item responses that differ)

## Results

| k | Silhouette | Cluster sizes | Smallest cluster |
|---:|---:|---|---:|
| 2 | 0.1235 | 1,156; 344 | 22.93% |
| 3 | 0.0848 | 1,027; 237; 236 | 15.73% |
| 4 | 0.0796 | 985; 156; 251; 108 | 7.20% |
| 5 | 0.0462 | 790; 151; 248; 99; 212 | 6.60% |
| 6 | 0.0449 | 771; 129; 239; 92; 212; 57 | 3.80% |

## Interpretation

Among the tested solutions, k=2 has the highest silhouette (0.1235) and the least complex partition. Its cluster sizes are not degenerate, unlike the previous average-linkage hierarchical solutions that isolated only a handful of records.

However, 0.1235 indicates weak separation. The result does not establish two naturally distinct student groups. The k=3–6 solutions have lower silhouettes and increasingly small minority clusters. No solution should yet receive psychological labels.

The method uses simple matching, which treats response options as nominal categories and ignores their ordinal order. The medoid update is a deterministic alternate-update heuristic, not exhaustive PAM optimization. Results are from a 1,500-person subsample.

## Comparability warning

Do not directly rank this silhouette against the previous K-Means or hierarchical silhouette values. Those used different feature geometry and, for hierarchical clustering, a different sample. Silhouette values depend on the distance definition and data being evaluated.

## Decision

Retain k=2 as a candidate for stability testing only. Do not declare it the final solution. Next, test reproducibility across repeated subsamples and seeds, quantify agreement on shared observations (e.g. adjusted Rand index), and report cluster-size variability. If the two-cluster solution is unstable, report that the data do not support robust segmentation under this representation.

DASS and PWB remain external profiling variables and must not be used to construct the clusters.
