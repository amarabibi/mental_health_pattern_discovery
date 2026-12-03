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

## Planned methods

- **Exploration:** descriptive statistics, missingness analysis, distribution checks, and justified association analysis.
- **Clustering:** K-Means and hierarchical clustering; DBSCAN where its density assumptions are appropriate.
- **Frequent patterns:** Apriori and FP-Growth, reporting support, confidence, and lift.
- **Explainability:** interpretable cluster profiles and feature summaries; model explanations only if a predictive model is justified.
- **Validation:** internal metrics, stability and sensitivity analysis, and cross-dataset comparison when measurement compatibility permits.

Methods will be selected based on data properties, not applied mechanically.

## Repository structure

```text
data/                 Dataset register; raw and processed data stay local
notebooks/            Reproducible analysis notebooks
research/             Project charter, research questions, literature protocol
src/                  Reusable preprocessing, mining, and evaluation code
dashboard/            Planned Streamlit dashboard
tests/                Automated tests
requirements.txt      Python dependencies
```

## Setup

Python 3.10–3.12 is recommended for broad scientific-package compatibility.

```bash
git clone https://github.com/amarabibi/mental_health_pattern_discovery.git
cd mental_health_pattern_discovery
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Data privacy and ethics

- Do not commit participant-level data, private survey responses, identifiable information, credentials, or restricted datasets.
- Keep raw and processed datasets locally; the folders are git-ignored.
- Document each dataset's source, license, population, sampling, variables, collection method, and limitations.
- Obtain supervisor guidance, institutional ethics approval, and informed consent before collecting new human-participant data, as required.
- Minimize collected data and protect it according to the approved data-management plan.

See [data/README.md](data/README.md) and [research/LITERATURE_REVIEW_PROTOCOL.md](research/LITERATURE_REVIEW_PROTOCOL.md).

## Research status

**Stage 1 — Repository and research design.** No definitive primary dataset has yet been selected and no empirical findings have been produced.

## Reproducibility

Document transformations, use fixed random seeds where appropriate, test reusable functions, and link every reported result to its dataset version, code revision, and analysis configuration.

## License

A software license will be selected before reuse of project code is encouraged. Dataset licenses are separate and must be respected.
