# Exploratory data analysis protocol

## Stage 1: univariate and bivariate descriptions

The first EDA stage describes the 29 raw ordinal EVAPSI items, demographics, DASS subscales, and PWB subscales. It writes aggregate summaries only. It does not calculate validated factor scores or assign psychological diagnoses.

### Separation of roles

- Candidate clustering inputs: EU1–EU29, after the instrument coding and analysis plan are confirmed.
- External profiling variables: DASS_D, DASS_A, DASS_S and PWB dimensions.
- Excluded from model features: `Unnamed: 0`; DASS/PWB when evaluating clusters formed from academic stressor items.

### Outputs

- `outputs/eda/eda_summary.json`: aggregate summary and item-outcome Spearman correlations.
- `outputs/eda/item_descriptives.csv`: item response counts and ordinal descriptive statistics.
- `outputs/eda/item_outcome_spearman.csv`: exploratory item/outcome rank correlations.

### Interpretation safeguards

- EU item means are ordinal descriptive summaries, not validated factor scores.
- Confirm response anchors, item wording, factor membership, and reverse coding from the instrument documentation.
- Spearman correlations are associations, not causal effects.
- DASS and PWB remain separate from clustering inputs to avoid circular profiling.
- Protect small demographic categories from disclosure in reports and visualizations.
- This stage does not select cluster count or claim that clusters exist.
