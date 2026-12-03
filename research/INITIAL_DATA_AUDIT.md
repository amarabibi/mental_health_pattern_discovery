# Initial structural audit: USSQ validation dataset

**Audit date:** 2026-12-03  
**Input filename:** `evapsi_data.csv`  
**Audit command:** `python -m src.preprocessing.audit_dataset data/raw/evapsi_data.csv`

## Results reported by the local audit

| Check | Result |
|---|---:|
| Rows | 4,925 |
| Columns | 45 |
| Duplicate complete rows | 0 |
| Columns with missing values | 0 |
| Missing cells | 0 |

### Observed schema

- One unnamed integer column: `Unnamed: 0`, 4,925 unique values.
- Demographic/context columns: `sexo_bio`, `id_genero`, `edad`, `study_level`, `facultad`.
- 29 questionnaire item columns: `EU1` through `EU29`; each is integer with four distinct observed values.
- DASS columns: `DASS_D`, `DASS_A`, `DASS_S`, `DASS_total`.
- Psychological well-being columns: `PWB_sel`, `PWB_pos`, `PWB_aut`, `PWB_env`, `PWB_pur`, `PWB_per`.

## What this audit supports

The local CSV has 4,925 records and 45 columns, with no missing cells or exact duplicate rows detected by the script. All 29 EU item columns have four distinct observed integer values. The file contains separate DASS and PWB summary columns.

## What this audit does not establish

- It does not prove there are no duplicate participants; no participant identifier or repeated-measures structure has been verified.
- It does not establish that the unnamed column is safe to use or what it represents.
- Four unique values do not establish the EU response coding, direction, or item meaning.
- It does not verify the DASS-21 or Ryff scoring implementation, clinical cutoffs, or instrument validity.
- It does not establish that demographic categories are balanced or appropriate for inference.
- The pasted audit output does not include minimum/maximum values, frequency distributions, or the exact category labels.
- No empirical relationship, cluster, or association has been tested yet.

## Next required checks

1. Confirm the meaning of `Unnamed: 0` from the original dataset documentation. Exclude it from model features unless there is a documented reason otherwise.
2. Inspect category labels and frequencies for the five demographic/context variables.
3. Inspect min/max and frequency distributions for `edad`, all EU items, DASS, and PWB scores.
4. Obtain the official USSQ item wording and seven-dimension mapping, plus DASS-21 and Ryff scoring documentation.
5. Check whether the dataset contains minors and consult the supervisor about the approved analysis population.
6. Only after these checks, define a feature set and proceed to EDA.

## Reproducibility note

These are descriptive results supplied by the local structural-audit run. The CSV itself is not stored in this repository because its source license prohibits redistribution of modified copies and the project data policy keeps participant-level files local.
