# Project charter

## Working title

**Discovering Hidden Behavioral Patterns Associated with Mental Well-being Among University Students Using Hybrid Data Mining and Explainable AI**

## Aim

Discover, interpret, and assess the reproducibility of behavioral patterns associated with self-reported mental well-being among university students.

## Rationale

Students may experience overlapping academic, social, financial, lifestyle, and personal pressures. This project investigates whether data-mining methods can reveal interpretable combinations and subgroups without treating statistical patterns as diagnoses or causal explanations.

## Scope

The initial population is university students. Begin with secondary public datasets. A questionnaire involving Pakistani university students is a possible later phase, conditional on supervisor guidance, institutional ethics approval, informed consent, feasible recruitment, and a suitable data-protection plan.

## Objectives

1. Conduct a structured literature review.
2. Assess candidate datasets for relevance, provenance, quality, and ethical/legal usability.
3. Define defensible variable harmonization.
4. Compare suitable clustering and frequent-pattern mining methods.
5. Evaluate stability and interpretability.
6. Compare patterns across datasets only where measurement compatibility supports comparison.
7. Communicate findings, uncertainty, and limitations reproducibly.

## Initial methodology

1. Literature review and evidence mapping.
2. Dataset screening and data dictionary creation.
3. Data quality assessment and exploratory analysis.
4. Preprocessing with documented missingness handling, encoding, and scaling.
5. Clustering experiments and cluster profiling.
6. Association-rule mining after defensible discretization.
7. Stability, sensitivity, and cross-dataset assessment.
8. Interpretation and reporting.

## Research boundaries

- Not a clinical diagnostic, screening, or treatment system.
- Self-reported survey measures are not equivalent to clinical diagnoses.
- Observational associations do not establish causality.
- No individual-level risk scores or clinical judgments.
- Do not infer sensitive attributes absent from source data.

## Success criteria

- Transparent, reproducible dataset inclusion decisions.
- Documented definitions and rationale for every transformation.
- Clustering assessed with appropriate metrics and stability analysis.
- Association rules reported with support, confidence, and lift, with safeguards against overinterpretation.
- Cross-dataset comparisons account for measurement differences.
- Results traceable to code, data version, and analysis configuration.

## Risks and mitigations

| Risk | Mitigation |
|---|---|
| Incompatible variables | Maintain source-specific dictionaries; compare only defensible common constructs |
| Non-representative samples | Describe sampling; avoid broad population claims |
| Self-report limitations | Report instrument and measurement limitations |
| Unstable clusters | Conduct stability and sensitivity analyses |
| Spurious rules | Use justified thresholds and validation; consider multiple-testing issues |
| Sensitive data exposure | Minimize collection; protect data; never commit raw participant data |
| Clinical overclaiming | Keep conclusions exploratory and non-diagnostic |

## Current status

Repository setup and research design. No final dataset or empirical conclusion has been established.
