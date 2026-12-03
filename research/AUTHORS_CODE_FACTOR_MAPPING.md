# Authors' code inspection: EVAPSI factor models

**Inspection date:** 2026-12-03  
**Reference repository:** https://github.com/diegoriveraps/evapsi_upna  
**Files inspected:** manuscript_1_stress/README.md and manuscript_1_stress/evapsi_stress.R

## 1. What the authors' README says

The README describes a pipeline including descriptive statistics, split-half sampling, Mardia multivariate normality testing, CFA of the original seven-factor model, unique-variable analysis, EGA with bootstrapping, polychoric EFA with oblimin rotation, CFA of an EFA-derived model on the held-out half-sample, model comparison, omega reliability, measurement invariance, factor score extraction with EBM, and Spearman correlations with DASS-21 and PWB subscales.

It specifies WLSM/WLSMV estimators for ordered categorical items, delta parameterization, and Wu & Estabrook (2016) identification for categorical measurement invariance.

## 2. Exact models in the inspected R script

### Original model (`mod_og`): 29 items

| Factor | Items |
|---|---|
| F1 | EU1, EU2, EU3, EU4, EU5 |
| F2 | EU6, EU7, EU8, EU9 |
| F3 | EU10, EU11, EU12, EU13 |
| F4 | EU14, EU15, EU16, EU17 |
| F5 | EU18, EU19, EU20, EU21 |
| F6 | EU22, EU23, EU24, EU25 |
| F7 | EU26, EU27, EU28, EU29 |

### EFA-derived model (`mod_efa`): 27 items

| Factor | Items |
|---|---|
| F1 | EU1, EU2, EU3, EU4, EU5 |
| F2 | EU6, EU7, EU8 |
| F3 | EU9, EU10, EU11, EU12, EU13 |
| F4 | EU14, EU15, EU16, EU17 |
| F5 | EU18, EU19, EU20 |
| F6 | EU22, EU23, EU24 |
| F7 | EU26, EU27, EU28, EU29 |

Therefore EU21 and EU25 are absent from the EFA-derived model, and EU9 is assigned to F3 rather than F2. The R script labels this `mod_efa`, i.e. the EFA-derived model. The source script itself should be cited when describing this exact mapping; do not conflate it with a separately published final validation model without checking the article and supplements.

## 3. Authors' analysis workflow (from README and script)

1. Descriptive table.
2. Random split-half sampling with seed 123: EFA sample p1 and CFA sample p2.
3. Mardia multivariate normality test.
4. Original seven-factor CFA on the full sample.
5. Unique Variable Analysis on p1.
6. EGA and bootstrap EGA on p1.
7. Seven-factor EFA on polychoric correlations, oblimin rotation, principal-axis extraction.
8. CFA of the EFA-derived model on p2.
9. Model comparison and omega reliability.
10. Measurement invariance by biological sex, gender identity, and study level.
11. EBM factor score extraction from the EFA-derived model on the full sample.
12. Spearman correlations between factor scores, DASS subscales, and PWB subscales.

## 4. Important details and limitations in the code

- The script uses columns 7:35 as EU1–EU29, consistent with the CSV structure inspected locally.
- The script uses `ordered = TRUE` and WLSM/WLSMV for ordinal questionnaire items.
- The split-half seed is 123.
- The EFA uses a polychoric correlation matrix, seven factors, oblimin rotation, and principal-axis extraction.
- The script extracts EBM factor scores from the EFA-derived model on the full dataset.
- For sex and gender identity measurement-invariance analyses, the script excludes the `Otro` category because the group is too small for the authors' two-group CFA. This is a decision in their analysis, not a blanket instruction to discard these participants from our descriptive or other analyses.
- The R script's `mod_efa` is the authors' derived model; the factor assignments should be reported as source-code-derived until reconciled against the published article/supplementary materials.
- The code is an analysis pipeline, not a guarantee that every statistical decision is optimal for our distinct research question.

## 5. How our project should use this source

Treat the authors' work as a reproducibility reference, not as code to copy uncritically. Our planned study is pattern discovery, so we will:

1. Preserve an item-level exploratory analysis of the 29 ordinal items as a clearly labeled exploratory track.
2. Reproduce the 27-item EFA-derived structure as a separate measurement-informed track.
3. Keep DASS and PWB out of the clustering input when using them to profile or compare discovered stressor groups.
4. Compare our factor and cluster results against the authors' published analysis only with clear disclosure of differences in sampling, split, estimator, preprocessing, and objectives.
5. Report uncertainty and avoid treating factor scores or clusters as diagnoses.

## 6. Next step

Read the original paper and supplementary material alongside this code to reconcile the exact factor labels and item mapping. Then implement a documented Python data dictionary and validation checks before conducting clustering.
