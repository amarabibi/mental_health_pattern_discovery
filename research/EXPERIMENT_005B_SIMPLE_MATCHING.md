# Experiment 005B: categorical simple-matching medoid sensitivity analysis

This experiment compares a medoid-based partition using simple-matching (Hamming) dissimilarity on the 27-item EFA-derived questionnaire structure.

Unlike Euclidean and Manhattan distances on numeric response codes, simple matching treats each response category as a label and calculates the proportion of item positions that differ. It therefore does not assume that the gap from 1 to 2 equals the gap from 3 to 4. However, it also ignores the ordering of categories, so it is a sensitivity analysis rather than a definitive ordinal distance.

The implementation uses deterministic farthest-first medoid initialization and alternate medoid updates. It is not an exhaustive PAM swap optimizer. Pairwise distances are computed on a deterministic sample of up to 1,500 respondents.

Evaluate k=2..6 using precomputed-distance silhouette and cluster sizes. A high silhouette accompanied by tiny clusters is not acceptable. Results must be followed by stability analysis before any cluster interpretation.

DASS and PWB are excluded from cluster formation. No clinical interpretation or causal claim is supported.
