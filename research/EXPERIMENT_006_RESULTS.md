# Experiment 006: resampling stability results

**Dataset:** 4,925 records  
**Features:** 27 items in the authors' EFA-derived model  
**Distance:** simple matching / Hamming  
**Resampling:** ten deterministic subsamples of 1,000 records  
**Comparisons:** 45 pairwise model comparisons per k, using shared respondents and nearest-medoid reassignment

## Results

| k | Mean ARI | Median ARI | ARI SD |
|---:|---:|---:|---:|
| 2 | 0.3610 | 0.3453 | 0.1204 |
| 3 | 0.2728 | 0.2537 | 0.1293 |
| 4 | 0.3334 | 0.3020 | 0.1162 |

K=2 has the highest mean and median ARI among the tested choices, followed by K=4. K=3 has the lowest agreement. These ARIs indicate limited-to-moderate reproducibility rather than strong stability; they do not establish a robust segmentation or construct validity.

## Important reporting caveat

The current JSON reports cluster fraction means and standard deviations by numeric cluster label. Cluster labels are arbitrary and may switch between independently fitted models. Therefore, those label-wise averages are not reliably interpretable unless clusters are aligned across fits (for example, using a Hungarian assignment based on medoid similarity), or proportions are sorted within each fit before summarizing. Do not report the current label-wise means (74.05% / 25.95% for k=2) as stable cluster identities until this is corrected.

## Sampling limitation

The expected overlap between two independent 1,000-person samples from 4,925 records is only about 203 people. Actual pairwise overlaps in the output are approximately 179–227. ARI is consequently calculated on relatively small shared subsets. The 45 pairwise comparisons are also dependent because they reuse the same ten fitted models and overlapping participants. Treat the distribution descriptively, not as 45 independent replications.

## Decision

- K=2 is the leading candidate for further sensitivity analysis, not a final selected solution.
- K=3 is least promising under this setup.
- K=4 is a secondary candidate but remains weakly stable.
- Do not name clusters or make psychological interpretations.
- Before final stability reporting, align cluster identities across fitted models or summarize sorted cluster proportions; increase resampling sample size or use repeated split-half validation with adequate common evaluation sets.

DASS/PWB remain excluded from cluster construction. No diagnostic or causal inference is supported.
