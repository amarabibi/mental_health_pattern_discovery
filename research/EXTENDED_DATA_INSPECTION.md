# Extended dataset inspection: distributions and coding questions

**Inspection date:** 2026-12-03  
**Source:** Console output supplied from the local inspection of data/raw/evapsi_data.csv. No participant-level rows were committed.

## 1. Dataset dimensions and missingness

- Shape: 4,925 rows × 45 columns.
- The prior structural audit reported zero missing cells and zero exact duplicate rows.
- The first values in Unnamed: 0 are 1 through 10. This strongly suggests a serialized row index, but source documentation should confirm it. Exclude it from analysis features.

## 2. Demographic/context distributions

| Variable | Observed categories / summary |
|---|---|
| sexo_bio | Mujer 2,951; Hombre 1,964; Otro 10 |
| id_genero | Mujer 2,946; Hombre 1,955; Otro 24 |
| study_level | undergraduate 4,374; postgraduate 551 |
| facultad | Human/Social/Education 1,244; Industrial/Computer/Telecommunication Engineering 1,174; Health Sciences 785; Economics/Business 696; Agronomy/Biosciences Engineering 649; Legal Sciences 348; Doctorado 29 |
| edad | Mean 20.53; SD 3.51; median 20; Q1 19; Q3 21; min 16; max 65 |

The dataset includes ages below 18 and a wide upper age range. Do not silently exclude or recode these records. Ask the supervisor/ethics contact how age eligibility and subgroup handling should be addressed. The sample is not simply a homogeneous 18–25 undergraduate cohort.

The counts for sexo_bio and id_genero are not interchangeable: preserve their distinct source definitions. The small Otro groups should be described carefully and not reported in ways that could risk identifiability.

The facultad category Doctorado appears to be a study/academic category rather than a faculty name; verify the source codebook before recoding.

## 3. EU1–EU29 item distributions

Every EU item has four observed integer categories (1–4), and no missing responses were reported. Category counts differ substantially across items. For example, EU8 has 3,859 responses in category 1, while EU11 has 1,908 in category 4.

These distributions are descriptive only. Do not infer which end means more stress, assume all items are keyed in the same direction, or calculate dimension scores until the official questionnaire and scoring key identify exact item wording, response anchors, item-to-dimension mapping, reverse-coded items, and approved scoring procedures.

## 4. DASS and PWB descriptive ranges

| Measure | Mean | SD | Min | Median | Max |
|---|---:|---:|---:|---:|---:|
| DASS_D | 3.81 | 4.16 | 0 | 2 | 21 |
| DASS_A | 4.38 | 4.35 | 0 | 3 | 21 |
| DASS_S | 6.62 | 4.92 | 0 | 6 | 21 |
| DASS_total | 29.63 | 24.61 | 0 | 24 | 126 |
| PWB_sel | 30.79 | 7.50 | 7 | 32 | 42 |
| PWB_pos | 33.70 | 7.55 | 7 | 35 | 42 |
| PWB_aut | 28.02 | 6.54 | 7 | 28 | 42 |
| PWB_env | 29.77 | 6.17 | 7 | 30 | 42 |
| PWB_pur | 33.33 | 6.56 | 7 | 34 | 42 |
| PWB_per | 30.00 | 7.15 | 7 | 30 | 42 |

The DASS subscales each range from 0 to 21 in this file. The observed DASS total ranges from 0 to 126. Its mean (29.63) is exactly twice the sum of the three reported subscale means (3.81 + 4.38 + 6.62 = 14.81). This is consistent with a total constructed as twice the sum of the three raw subscales, but the formula must be checked against source documentation or by comparing row-level values locally before relying on it.

Do not use DASS_total as a single clinical severity measure. Keep depression, anxiety, and stress subscales separate unless instrument documentation and research rationale justify another approach. DASS scores are self-report measures, not diagnoses.

The PWB variables all have observed minima of 7 and maxima of 42. Confirm the exact six dimension names, item mapping, and scoring procedure from the source instrument documentation before assigning labels or interpreting higher scores.

## 5. Immediate methodological decisions

1. Drop Unnamed: 0 from model features after confirming it is only an export index.
2. Preserve original demographic variables and labels; do not collapse rare categories without a documented analytical and disclosure-control reason.
3. Do not standardize or cluster the EU items until item direction, dimension mapping, and response anchors are verified.
4. Keep DASS_D, DASS_A, and DASS_S as distinct outcome/profile variables. Validate the DASS_total formula locally and in the documentation.
5. Treat age as a variable requiring an eligibility/sensitivity decision, not as a reason for automatic row deletion.
6. Do not run cross-dataset merging or infer clinical severity at this stage.

## 6. Next gate

Obtain the USSQ questionnaire and scoring key, DASS-21 scoring documentation, and Ryff PWB short-form documentation. Then create a versioned data dictionary and an explicit analysis inclusion plan with supervisor input. Only after that should the feature matrix and exploratory plots be finalized.
