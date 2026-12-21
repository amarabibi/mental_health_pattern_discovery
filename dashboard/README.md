# Research Dashboard

A local Streamlit interface for aggregate, exploratory analysis of the project's approved CSV dataset.

## Run

From the repository root:

```bash
pip install -r requirements.txt
streamlit run dashboard/app.py
```

Open the local URL printed by Streamlit, then upload a de-identified CSV.

## Features

- Aggregate dataset overview: row/column counts, missing cells and duplicate rows.
- Column-level schema and missingness report.
- EDA visualizations when the complete USSQ schema is present.
- Optional K-Means and ordinal-distance hierarchical clustering.
- Optional Apriori association mining, with FP-Growth count comparison.
- Adjustable support and confidence thresholds.

## Data requirements

The EDA module requires the 29 EU items, DASS/PWB summary fields and listed demographic/context columns. Clustering and association mining require the 27 retained EU item columns described in the analysis modules. Invalid response codes and missing feature values are rejected by the underlying analysis functions.

## Privacy

The app processes the uploaded CSV in memory and does not write the upload to disk. Run it locally. Do not upload identifiable, private, or restricted participant data. The repository's data policy remains authoritative.

## Interpretation

This is an academic research interface, not a clinical tool. Clusters and association rules are descriptive and do not diagnose, screen, predict individual risk, establish causation, or recommend treatment. Verify dataset provenance, instrument wording, scoring, licensing, and measurement comparability before interpreting outputs.

## Validation status

The dashboard code has been committed, but it has not yet been executed against the approved local dataset in this environment. Run the test suite and validate the complete workflow locally before reporting empirical results.
