# Experiment 005: item variability diagnostic

**Dataset:** 4,925 records; 29 ordinal items; 4 response categories per item.  
**Test suite:** 8 tests passed in 1.73 seconds (researcher-provided console output).

## Main observations

- Every EU item has four observed response categories; no item is constant.
- EU8 has the lowest standard deviation (0.639) and mean (1.297). Its response distribution is strongly concentrated: 78.4% category 1, 15.5% category 2, 4.2% category 3, 1.9% category 4.
- EU21 has the highest standard deviation (1.130), but it is excluded from the authors' EFA-derived 27-item model. This illustrates that observed variability alone does not determine an item's measurement suitability.
- Other low-SD items include EU20 (0.779), EU1 (0.790), EU3 (0.812), and EU17 (0.813).
- Higher-SD items include EU19 (1.003), EU12 (1.027), EU10 (1.045), and EU21 (1.130).

## Decision

Do not remove EU8 or any other item solely because its response distribution is skewed or its standard deviation is low. Keep the published 27-item model for the primary measurement-informed track and retain the 29-item model as a separate exploratory sensitivity track.

## Implication for clustering

The initial K-Means solution has weak separation; average-linkage clustering on normalized Manhattan distance generated tiny clusters. A next comparison should use a dissimilarity that treats the 1–4 response options as categorical labels (e.g. simple matching / Hamming distance), rather than assuming equal distances between adjacent response categories. Evaluate a medoid-based partition on a deterministic sample and assess stability before any substantive interpretation.

The diagnostics do not establish that latent clusters exist.
