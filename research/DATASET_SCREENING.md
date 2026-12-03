# Dataset screening and provisional selection

**Screening date:** 2026-12-03  
**Status:** Provisional recommendation based on public metadata and a CSV preview. Full schema, sample size, scoring documentation, and data quality still require local inspection before analysis.

## 1. Provisional primary dataset: USSQ Validation Dataset

**Title:** University Student Stressors Questionnaire (USSQ): Validation Dataset  
**Source:** https://zenodo.org/records/20529873  
**DOI:** https://doi.org/10.5281/zenodo.20529873  
**Creators:** Marta Beranuy, Mark Beyebach, Diego Rivera  
**License shown by Zenodo:** Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International (CC BY-NC-ND 4.0).

### What metadata and preview establish

- Anonymized responses used for psychometric validation of the 29-item University Student Stressors Questionnaire.
- The USSQ measures seven dimensions of academic stress.
- Includes demographics (biological sex, gender identity, age, academic level, faculty).
- Includes DASS-21 Depression, Anxiety, and Stress scores and Ryff Psychological Well-Being scores.
- The preview exposes 29 USSQ items (EU1–EU29), DASS subscale/total scores, and six PWB dimensions.

### Why it is the strongest starting candidate

It has documented psychometric instruments and item-level stressor responses alongside external mental-health and well-being measures. This supports an initial study of stressor profiles and their co-occurrence with self-reported distress and psychological well-being, rather than relying on an undocumented generic stress label.

### Important limitations

- The sample is from a Spanish university; it is not representative of Pakistani university students.
- The public record describes the data as anonymized, but the research team must still respect source terms and institutional requirements.
- The license is NC-ND: do not redistribute the dataset, publish modified versions, or commit the CSV to this repository. Keep the downloaded file local and git-ignored; cite the creators and license.
- The 29 item labels need to be mapped using the original questionnaire/codebook before interpretation. Do not infer item meanings from EU1–EU29.
- Confirm participant count, missingness, duplicates, possible out-of-range values, scale scoring, and exclusions.
- Do not treat DASS-21 or PWB scores as clinical diagnoses.
- The CSV preview includes age values below 18; handle any under-18 records in accordance with supervisor and institutional ethics guidance. Avoid collecting new participant data until required approvals are obtained.

## 2. Secondary / replication candidate: SSAQS

**Title:** A Dataset of University Students' Stress and Anxiety Levels based on Questionnaires and Wearable Sensors  
**Data:** https://zenodo.org/records/18706837  
**Paper:** https://doi.org/10.1038/s41597-026-07085-7

This dataset contains daily self-reported stress/anxiety and wearable-derived measures (including sleep, activity, steps, heart-rate variability, oxygen saturation, and Fitbit stress scores) from undergraduate volunteers at two Mexican universities over one academic semester.

Use it as a separate longitudinal analysis or exploratory replication track, not as a row-wise pooled extension of cross-sectional USSQ data. The paper notes limitations including technical-program recruitment, end-of-day self-report recall, and proprietary Fitbit-derived metrics. The paper describes a small participant cohort (35); analyses must account for repeated measures nested within individuals and avoid treating daily records as independent people.

## 3. Other candidates to investigate

| Candidate | Potential value | Screening concern |
|---|---|---|
| Student Stress Factors (Kaggle) | 1,100 rows and 20 ordinal features spanning psychological, physiological, environmental, academic, and social domains | Recent published work already uses this dataset for explainable stress classification; verify provenance, item definitions, label construction, and license |
| Academic Stress, Sleep Quality, and Lifestyle Factors (Mendeley Data) | Directly relevant lifestyle and sleep variables | Inspect full data dictionary, sample, instrument validity, and license |
| Bangladesh private-university mental-health dataset (Mendeley Data) | Regional context may be closer to Pakistan than European or Mexican samples | Inspect raw versus augmented files separately; never treat synthetic/augmented rows as independent observations |

Links:
- https://www.kaggle.com/datasets/samyakb/student-stress-factors
- https://data.mendeley.com/datasets/srd3wmjd4r
- https://data.mendeley.com/datasets/vwxrgx78x4

## 4. Provisional study design

**Working focus:** Discovering academic-stressor profiles and their associations with self-reported distress and psychological well-being among university students.

1. Primary analysis: USSQ item-level stressor patterns and their relationship to DASS-21 and Ryff PWB dimensions.
2. Clustering: compare a small number of defensible approaches (e.g., hierarchical clustering and K-Means after appropriate scaling); evaluate cluster stability, not only silhouette score.
3. Association mining: discretize selected measures only with documented, defensible thresholds; report support, confidence, and lift; test rule stability and avoid causal language.
4. Explainability: profile clusters with original item meanings and scale documentation; use interpretable summaries rather than forcing SHAP onto an unsupervised model.
5. Separate replication: analyze SSAQS longitudinal data independently, if feasible, using participant-aware temporal methods. Compare only high-level constructs when measurement definitions support it.

## 5. Gate before coding

Do not begin substantive analysis until these checks are completed:

- [ ] Download the source CSV locally from the official Zenodo record.
- [ ] Obtain and read the USSQ item wording, seven-dimension mapping, scoring instructions, and DASS-21 / Ryff documentation.
- [ ] Record dataset license and citation in the dataset register.
- [ ] Confirm row count, column count, variable types, missingness, duplicates, ranges, and repeated IDs.
- [ ] Determine whether the first unnamed column is only a row index; never use it as a feature.
- [ ] Identify age-under-18 rows and agree on handling with supervisor/ethics requirements.
- [ ] Keep source data local; do not commit it to Git.
- [ ] Confirm study scope and dataset choice with academic supervisor.

After these checks, record a final include/exclude decision and freeze a versioned analysis dataset locally.
