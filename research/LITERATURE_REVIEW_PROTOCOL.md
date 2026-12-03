# Literature review protocol

## Purpose

Establish existing evidence on student mental well-being and behavioral correlates, how constructs are measured, which data-mining methods have been used, and where defensible gaps remain.

## Review questions

1. Which lifestyle, academic, social, and contextual variables have been studied alongside university students' mental well-being?
2. Which populations, countries, sampling approaches, and measurement instruments are represented?
3. Which clustering, frequent-pattern, and explainability methods have been used, and how were they evaluated?
4. What limitations recur, such as cross-sectional design, convenience sampling, self-report bias, or weak external validation?
5. Is there evidence for reproducible patterns across independent student datasets?

## Search sources

Use scholarly databases and publisher indexes available through the university library, such as PubMed, Google Scholar, Crossref, and relevant IEEE/ACM collections for computational methods. Consult official dataset repositories for provenance and terms of use.

## Search concepts

- Population: "university students", "college students", "higher education students"
- Constructs: "mental well-being", "psychological well-being", stress, anxiety, depression, distress
- Factors: sleep, physical activity, social support, academic pressure, financial stress, screen time, lifestyle
- Methods: "data mining", clustering, "association rule mining", Apriori, FP-Growth, explainable AI, interpretability, reproducibility

Example query:

`("university students" OR "college students") AND ("mental well-being" OR stress OR anxiety OR depression) AND (clustering OR "data mining" OR "association rule mining")`

## Inclusion criteria

- Peer-reviewed empirical studies or systematic reviews relevant to university students.
- Studies that define their population and describe measures or data sources.
- Computational studies that explain methods and evaluation.
- Dataset papers or official dataset documentation with clear provenance and usage terms.

## Exclusion criteria

- Studies with no relevant student population or well-being construct, except for methodological comparisons.
- Sources with unclear provenance or inadequate measure descriptions.
- Claims equating model output with clinical diagnosis without appropriate clinical validation.

## Screening and extraction

Maintain a review spreadsheet with: citation and DOI/URL; country and setting; study design and year; population, sample size, and sampling; construct and instrument; behavioral variables; dataset and access conditions; preprocessing and missing-data handling; methods; evaluation and validation; author-reported findings; limitations and bias; relevance; and evidence-supported research gap.

Screen titles/abstracts, then full text. Record exclusion reasons. Do not infer missing study details.

## Quality appraisal

Assess sampling clarity, measure validity, missing-data handling, leakage risks, method appropriateness, robustness checks, external validation, transparency, and whether conclusions match the study design.

## Synthesis and reporting

Organize evidence by construct, dataset, method, and limitation. Distinguish replicated findings, single-study findings, methodological recommendations, and gaps supported by the review. Do not claim novelty until screening supports it.
