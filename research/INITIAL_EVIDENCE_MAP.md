# Initial evidence map and dataset candidates

**Prepared:** 2026-12-03  
**Status:** Preliminary scoping note, not a completed systematic review. Search terms, databases, screening counts, and inclusion decisions must be recorded before making a formal novelty claim.

## 1. Initial literature signals

### Health behaviors and student mental health

A systematic review of prospective cohort studies in tertiary education students reported a consistent association between poor sleep and poorer psychological well-being, and between physical inactivity and poorer mental health outcomes. The review included 33 studies, but coverage varied across behaviors; this supports treating sleep and physical activity as candidate constructs while avoiding assumptions about less-studied factors.

- Source: [Are health behaviors associated with mental health among tertiary education students? A systematic review of cohort studies](https://pubmed.ncbi.nlm.nih.gov/37105759/) (2023).

A separate systematic review and meta-analysis of 34 studies reported moderate pooled associations between sleep quality/insomnia and stress in undergraduate students, alongside substantial heterogeneity. This supports careful measurement of sleep and stress and cautions against assuming one universal effect size.

- Source: [A systematic review and meta-analysis of poor sleep, insomnia symptoms and stress in undergraduate students](https://pubmed.ncbi.nlm.nih.gov/34922108/) (2021).

### Multi-behavior profiles

A 2025 open-access cross-sectional study of 1,340 college students used latent profile analysis on diet, sleep, physical activity, screen time, and sedentary behavior, then examined associations with DASS-21 outcomes. This is directly relevant to the broad idea of discovering combinations of lifestyle behaviors, so the project must not claim that lifestyle-profile analysis itself is novel.

- Source: [Clustering of lifestyle factors and the relationship with mental health among college students: a latent profile analysis](https://link.springer.com/article/10.1186/s12889-025-24501-6) (2025).

### Association-rule mining in student mental health

Recent work has applied Apriori or FP-Growth to student mental-health-related variables. A 2026 conference paper reports FP-Growth rules between mental-health measures and academic performance in a university sample. Another 2026 paper reports Apriori analysis of academic achievement, lifestyle, and mental-health risk. These works overlap strongly with a simple "apply Apriori to student mental health" project. The proposed contribution therefore needs to focus on rigorous measurement harmonization, stability, external/cross-dataset replication, and transparent interpretation rather than algorithm novelty alone.

- Source: [Mining Association Rules Between Mental Health and Academic Performance Among University Students Using FP-Growth](https://proceeding.oceri.org/oceri/article/view/174) (2026).
- Source: [Application of the Apriori Algorithm to Determine the Correlation of Academic Achievement and Lifestyle with the Risk of Mental Health Disorders Among University Students](https://ioinformatic.org/index.php/JAIEA/article/view/2928) (2026).

### Temporal and multimodal data

A 2026 Scientific Data article describes a longitudinal multimodal dataset collected from undergraduate volunteers at two Mexican universities during one semester. It combines daily self-reported stress/anxiety with wearable measurements such as sleep, heart-rate variability, oxygen saturation, physical activity, and step count. This offers a potentially valuable validation or extension dataset, but its longitudinal sensor data are not directly interchangeable with one-time questionnaire datasets.

- Article: [A Dataset of University Students' Stress and Anxiety Levels based on Questionnaires and Wearable Sensors](https://www.nature.com/articles/s41597-026-07085-7) (2026).
- Data record: [Zenodo record 18706837](https://zenodo.org/records/18706837), DOI: 10.5281/zenodo.18706837.

## 2. Candidate datasets to screen

These are candidates only. Do not download, merge, or analyze them until the license, data dictionary, population, measures, and file contents have been checked.

| Candidate | Public description | Potential use | Important caveat |
|---|---|---|---|
| Student Stress Factors (Kaggle) | 1,100 records, 20 ordinal features across psychological, physiological, environmental, academic, and social domains, as described in a 2026 comparative paper | Baseline exploration and clustering | Secondary description is not a substitute for checking the original dataset, its provenance, label construction, and license |
| Student Stress Monitoring (Kaggle) | 843 survey responses, 23 Likert items, described in a 2026 paper | Compare stress-domain patterns | Reported class imbalance and label construction require scrutiny |
| University of Northampton Health and Wellbeing Student Survey | Pilot cross-sectional higher-education survey; CC BY; DOI 10.24339/ed0d11de-790a-4b58-b523-8421c3eb8eeb | Lifestyle and well-being exploratory analysis | Pilot, single-institution context; inspect questionnaire and sample before use |
| SSAQS wearable + questionnaire dataset | Longitudinal data from undergraduate volunteers at two Mexican universities; daily self-reports plus Fitbit measures | Temporal/multimodal pattern exploration or separate replication track | Different observation unit and measurement cadence; avoid naive row-wise merging with cross-sectional surveys |
| Bangladesh private-university survey (2025) | 304 anonymized student responses; 36 structured/textual variables; CC BY 4.0, DOI 10.17632/7549hbcr92.1 | Regional comparison and possible NLP extension | Small, private-university, country-specific sample; self-reported measures; inspect instrument and ethics documentation |

### Dataset source links

- [Student Stress Factors — Kaggle](https://www.kaggle.com/datasets/samyakb/student-stress-factors)
- [Student Stress Monitoring Datasets — Kaggle](https://www.kaggle.com/datasets/mdsultanulislamovi/student-stress-monitoring-datasets)
- [University of Northampton survey dataset](https://pure.northampton.ac.uk/en/datasets/dataset-for-health-and-wellbeing-student-survey/)
- [SSAQS dataset — Zenodo](https://zenodo.org/records/18706837)
- [Bangladesh student mental health survey — Mendeley Data](https://doi.org/10.17632/7549hbcr92)

Supporting descriptions for the Kaggle datasets are summarized in this 2026 comparative study: [Frontiers in Computer Science article](https://www.frontiersin.org/journals/computer-science/articles/10.3389/fcomp.2026.1886274/full).

## 3. Preliminary research gap assessment

The initial search suggests that:
1. Lifestyle profiles and their association with student mental-health measures have already been studied using latent profile analysis.
2. Apriori and FP-Growth have already been applied to student mental-health-related survey variables.
3. Public datasets differ substantially in population, measurement instruments, observation frequency, and variable definitions.
4. A defensible project contribution may lie in a transparent, reproducible framework that compares pattern stability across genuinely compatible datasets, distinguishes cross-sectional from longitudinal data, and documents where replication fails.

This is a **candidate gap**, not yet a verified novelty claim. A broader structured search and full-text review are required.

## 4. Methodological decisions prompted by the evidence

- Do not pool cross-sectional survey rows with longitudinal wearable observations as if they were equivalent records.
- Keep dataset-specific analyses first; only compare constructs after inspecting instruments, units, reference periods, and sampling.
- Report clustering stability and sensitivity to preprocessing and hyperparameters.
- Treat association rules as exploratory co-occurrence, not causal relationships or clinical indicators.
- Do not use self-reported symptom scores as clinical diagnoses.
- Include null, weak, and non-replicating findings in the final report.

## 5. Immediate next actions

1. Obtain the original data dictionaries, questionnaires, and licenses for the strongest candidate datasets.
2. Create a formal screening log and dataset comparison matrix.
3. Select one primary dataset based on variable relevance, documentation, lawful access, and research fit.
4. Only then implement data loading and exploratory analysis.
