# Data management

## Data policy

This repository does not store participant-level datasets. Keep permitted source files locally in `data/raw/` and derived files in `data/processed/`. Both folders are excluded from Git. Never commit names, email addresses, student IDs, phone numbers, exact addresses, private survey responses, or restricted data.

## Dataset register

Before analysis, record the following for each candidate dataset:

| Field | Documentation required |
|---|---|
| Dataset name | Exact published title |
| Source and access date | Official landing page and date accessed |
| License / terms | Permitted use and redistribution conditions |
| Population | Who the records represent |
| Sample and unit | Sample size and observation unit |
| Collection method | Survey, administrative record, wearable, etc. |
| Time structure | Cross-sectional, repeated, or longitudinal |
| Variables | Original names, definitions, units, response scales |
| Missingness | Missing values and known data-quality issues |
| Limitations | Sampling, representativeness, measurement, label validity |
| Decision | Include, exclude, or investigate, with rationale |

## Harmonization

Do not merge datasets merely because column names look similar. Compare question wording, response options, units, reference periods, populations, and collection methods. Preserve original values and document every recoding decision.
