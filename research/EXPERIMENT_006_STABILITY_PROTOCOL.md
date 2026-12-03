# Experiment 006: resampling stability protocol

## Objective
Assess whether medoid-based simple-matching partitions reproduce under repeated subsampling.

## Method
- Use the authors' EFA-derived 27-item feature set.
- Fit the deterministic alternate-update medoid algorithm on independent 1,000-record subsamples.
- Use ten prespecified seeds: 11, 23, 37, 51, 79, 101, 127, 149, 173, 197.
- For each pair of fitted models, identify respondents appearing in both subsamples.
- Assign those shared respondents to each model's nearest stored medoid using Hamming dissimilarity.
- Calculate Adjusted Rand Index (ARI) between the two assignments.
- Summarize mean/median/SD ARI and cluster-size fractions for k=2, 3, 4.

## Interpretation
ARI is permutation-invariant and compares partition agreement on shared respondents. It measures resampling stability under this specific representation and algorithm, not construct validity, clinical meaning, or proof of naturally discrete populations. Pairwise comparisons are dependent because subsamples overlap. Report the distribution, not only the mean.

## Caveats
The alternate-update medoid procedure is heuristic rather than exhaustive PAM. The Hamming distance treats the four ordered response options as nominal labels. Subsample-based results may vary with sample size and seeds. Stability should be considered alongside separation, cluster size, and substantive interpretability.
