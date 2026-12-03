# Experiment 004: Review of exploratory item-outcome associations

**Date:** 2026-12-03  
**Source:** Researcher-provided console output from `outputs/eda/eda_summary.json`.  
**Analysis:** Spearman rank correlations between 29 ordinal EU items and 10 DASS/PWB summary variables.

## 1. Strongest observed associations

| Item | Outcome | Spearman rho |
|---|---|---:|
| EU12 | DASS_total | 0.4756 |
| EU12 | DASS_S | 0.4650 |
| EU12 | DASS_A | 0.4452 |
| EU12 | DASS_D | 0.3902 |
| EU10 | DASS_total | 0.3546 |
| EU13 | DASS_total | 0.3441 |
| EU9 | DASS_total | 0.3338 |
| EU10 | DASS_S | 0.3332 |
| EU10 | DASS_A | 0.3324 |
| EU13 | DASS_S | 0.3315 |
| EU9 | DASS_D | 0.3256 |
| EU13 | DASS_A | 0.3237 |
| EU9 | PWB_sel | -0.3175 |
| EU10 | DASS_D | 0.3125 |
| EU9 | DASS_A | 0.3086 |
| EU5 | DASS_S | 0.3048 |
| EU9 | PWB_env | -0.3043 |
| EU5 | DASS_total | 0.3027 |
| EU3 | DASS_total | 0.3009 |
| EU9 | DASS_S | 0.2975 |

The largest absolute association in the supplied top-20 table is EU12 with DASS_total (rho = 0.4756). EU12 also has the largest displayed associations with each separate DASS subscale. EU9 has negative associations with PWB_sel (rho = -0.3175) and PWB_env (rho = -0.3043) among the displayed results.

These are descriptive, unadjusted rank correlations. The output does not include p-values, confidence intervals, or multiplicity correction. There are 29 × 10 = 290 item-outcome comparisons, so do not describe the strongest coefficients as statistically significant or confirmed until inferential procedures and multiple-comparison handling are specified.

DASS_total is arithmetically derived from the three DASS subscales in this file. Its correlations with EU items are therefore not independent replications of the subscale correlations.

## 2. Highest and lowest item ordinal means

Highest observed item means in the supplied output:

| Item | Mean |
|---|---:|
| EU11 | 3.1072 |
| EU13 | 2.8394 |
| EU10 | 2.6595 |
| EU12 | 2.5468 |
| EU4 | 2.4985 |

Lowest observed item means:

| Item | Mean |
|---|---:|
| EU20 | 1.5129 |
| EU8 | 1.2969 |
| EU18 | 1.7208 |
| EU9 | 1.7336 |
| EU6 | 1.7689 |

These are means of coded ordinal responses (1–4). They should not be called "stress severity" until the response anchors and item wording are checked. Comparisons of item means also require caution if items have different content or thresholds.

## 3. Interpretation safeguards

- The coefficients describe monotonic associations in this dataset, not causal effects.
- Item wording and response anchors are not present in the console output; do not assign substantive labels to EU12, EU9, or other items yet.
- The factor mapping places EU9 in F3 in the authors' EFA-derived 27-item model, but the mapping alone does not establish the wording or meaning of the item.
- DASS_total is derived from DASS_D, DASS_A, and DASS_S, so report it as a composite derived score only with the source scoring rationale.
- PWB dimensions should retain their source-specific definitions; abbreviations should not be expanded without the codebook.
- Statistical significance, confidence intervals, and correction for multiple comparisons remain outstanding.

## 4. Decision before clustering

Do not select or label clusters based on these correlations. First verify the questionnaire item wording, response anchors, factor membership, and scoring rules. Then pre-register or document the clustering input set, distance/representation for ordinal responses, candidate cluster counts, stability procedure, and external profiling plan.

The intended design remains: form stressor groups using questionnaire items only; use DASS and PWB as separate external profiling variables, not as clustering inputs.
