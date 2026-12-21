# Mental Health Pattern Discovery

**Research focus:** Discovering behavioral patterns associated with self-reported mental well-being among university students using hybrid data mining and explainable AI.

> **Important:** This is an academic research project for exploratory analysis, not a diagnostic, screening, or treatment tool. Clusters and associations must not be interpreted as psychiatric diagnoses or causal effects.

## Aim

Investigate whether combinations of lifestyle, academic, social, and self-reported well-being variables form interpretable and reproducible patterns among university students, and whether those patterns are consistent across datasets.

## Objectives

1. Review research on student mental well-being, behavioral factors, and data-mining methods.
2. Assess public datasets for provenance, population, measures, licensing, and limitations.
3. Design an ethically appropriate questionnaire for a possible Pakistani university-student sample.
4. Preprocess and harmonize datasets only where measures are genuinely comparable.
5. Discover groups using clustering and recurring combinations using association-rule mining.
6. Evaluate stability, interpretability, and cross-dataset reproducibility.
7. Communicate findings and uncertainty through reproducible analysis and visualization.

## Methods

- **Exploration:** descriptive statistics, missingness analysis, distribution checks, and justified association analysis.
- **Clustering:** K-Means and ordinal-distance hierarchical clustering.
- **Frequent patterns:** Apriori and FP-Growth, reporting support, confidence, lift, Fisher exact tests, and Benjamini-Hochberg adjusted q-values.
- **Validation:** internal metrics, stability and sensitivity analysis, and cross-dataset comparison only when measurement compatibility permits.

Methods are selected based on data properties, not applied mechanically.

## Repository structure

```text
data/                 Dataset register; raw and processed data stay local
notebooks/            Reproducible analysis notebooks
research/             Project charter, evidence map, protocols and experiment logs
src/                  Reusable preprocessing, mining, and evaluation code
dashboard/            Local Streamlit research dashboard
tests/                Automated tests
requirements.txt      Python dependencies
```

## Setup

Python 3.10–3.12 is recommended.

```bash
git clone https://github.com/amarabibi/mental_health_pattern_discovery.git
cd mental_health_pattern_discovery
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS / Linux:
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the dashboard

```bash
streamlit run dashboard/app.py
```

The dashboard accepts a local CSV upload, reports aggregate data quality, and conditionally runs EDA, clustering, and association mining when the required questionnaire schema is present. Uploaded data is processed in memory by the app and is not written to disk.

## Run tests

```bash
python -m pytest
```

## Data privacy and ethics

- Do not commit participant-level data, private survey responses, identifiable information, credentials, or restricted datasets.
- Keep raw and processed datasets locally; the folders are git-ignored.
- Document each dataset's source, license, population, sampling, variables, collection method, and limitations.
- Obtain supervisor guidance, institutional ethics approval, and informed consent before collecting new human-participant data, as required.
- Minimize collected data and protect it according to the approved data-management plan.

See [data/README.md](data/README.md), [data/DATASET_REGISTER.md](data/DATASET_REGISTER.md), and [research/LITERATURE_REVIEW_PROTOCOL.md](research/LITERATURE_REVIEW_PROTOCOL.md).

## Research status

**Implementation update:** A local Streamlit dashboard has been added. The repository contains exploratory analysis, clustering, association mining, preprocessing utilities, experiment protocols, and automated tests.

**Research status remains provisional:** The dataset register identifies a candidate dataset, but its local structural audit, codebook review, licensing and supervisor confirmation remain prerequisites to final analysis. The existing experiment logs report exploratory results, not definitive findings. Dashboard execution and end-to-end validation still need to be run in the user's local environment with the approved dataset.

## Reproducibility

Document transformations, use fixed random seeds where appropriate, test reusable functions, and link every reported result to its dataset version, code revision, and analysis configuration.

## License

A software license will be selected before reuse of project code is encouraged. Dataset licenses are separate and must be respected.
