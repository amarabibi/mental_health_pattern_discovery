# Validation experiment 002 and instrument-documentation update

**Date:** 2026-12-03  
**Source of local results:** Console output supplied by the researcher.  
**External instrument source:** Beranuy et al. (2026), *Psychometric Properties of the Spanish Version of the University Student Stressors Questionnaire (USSQ): Structure, Reliability, Validity, and Measurement Invariance*. https://doi.org/10.3390/ejihpe16110179

## 1. Local arithmetic validation

The researcher checked:

`DASS_total == 2 * (DASS_D + DASS_A + DASS_S)`

| Check | Result |
|---|---:|
| Rows checked | 4,925 |
| Exact matches | 4,925 |
| Mismatches | 0 |
| Maximum absolute difference | 0 |

This confirms the stored arithmetic relationship in this CSV. It does not by itself establish that DASS_total is a validated global severity score. Keep DASS depression, anxiety, and stress subscales distinct in the primary analyses and follow the instrument paper's stated scoring conventions.

## 2. Age groups

| Group | Count |
|---|---:|
| Under 18 | 250 |
| 18–24 | 4,352 |
| 25–30 | 227 |
| Above 30 | 96 |
| Total | 4,925 |

These are descriptive bands for this inspection, not an approved eligibility rule. Retain the full source file and agree with the supervisor on any age-restricted or sensitivity analyses. Do not silently delete under-18 participants.

## 3. Export index

The first ten values of `Unnamed: 0` are 1–10; the column is monotonic increasing and unique. This is consistent with a serialized row index. Exclude it from model features; retain the original source CSV unchanged.

## 4. Critical update from the published USSQ validation paper

The paper describes the original instrument as 29 items across seven factors, with responses from 1 ("Not at all stressful") to 4 ("Very stressful"), where higher values indicate greater perceived stress.

However, the paper's final Spanish validated model contains **27 items across seven factors**. Items 21 and 25 were removed because they did not load above 0.40 on any factor. Item 9 was reassigned from factor 2 (academic performance) to factor 3 (fear of failure).

The paper reports that the initial 29-item model had mixed fit, while the revised 27-item model had improved fit and adequate reliability. It reports McDonald's omega values from 0.73 to 0.89 for the seven factors.

### Consequence for this project

Do not automatically use all EU1–EU29 as a validated seven-factor scale or invent a dimension mapping. We need the published factor-item mapping and the source analysis code/supplementary materials. For a replication of the validated Spanish USSQ model, the planned scale-based analysis should exclude items 21 and 25 and assign item 9 according to the revised model, subject to verifying the exact column-to-item correspondence.

For exploratory unsupervised pattern discovery, a separate analysis of all 29 observed items may be defensible if clearly labeled as item-level exploratory analysis, not as the validated 27-item factor score model. Report both analysis decisions transparently if both are conducted.

## 5. Published study context and limitations

The article reports a Spanish public-university census-style survey, with 4,925 valid cases from 5,083 invited students. It reports the final model's seven dimensions and associations with DASS-21 and Ryff PWB. These findings are prior published results, not results produced by this project.

The source study is Spanish-context validation evidence. It does not establish that the measure is validated for Pakistani students. Do not generalize its measurement properties to Pakistan without appropriate cross-cultural validation.

## 6. Next technical gate

1. Read the paper's full factor-item mapping, supplementary Table S1, and repository analysis scripts.
2. Verify the exact EU column correspondence with the CSV and questionnaire.
3. Document DASS-21 subscale scoring and Ryff PWB item/scale construction from the source paper/code.
4. Create a data dictionary and analysis plan before calculating factor scores.
5. Keep a separate, clearly labeled raw-item exploratory analysis if justified.
