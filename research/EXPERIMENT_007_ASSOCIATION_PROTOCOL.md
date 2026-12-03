# Experiment 007: association rule mining protocol

## Research question
Which combinations of high perceived academic stressors co-occur in the 27-item EFA-derived USSQ feature set?

## Transaction construction
For each respondent, encode each retained questionnaire item as a binary transaction item, EUx=high, when the original 1-4 response is 3 or 4. This combines the two upper response categories. This is an explicit analytic threshold, not a clinical cut-off. DASS, PWB, demographics, and the export index are excluded from transactions.

## Algorithms
- Apriori: breadth-wise candidate generation and support counting, maximum itemset length 3 by default.
- FP-Growth: FP-tree conditional pattern mining, then compare counts with Apriori for itemsets up to the same maximum length.
- A non-zero algorithm count mismatch is a validation failure requiring investigation.

## Metrics
- Support: proportion of all respondents containing the itemset.
- Confidence: proportion of antecedent transactions also containing the consequent.
- Lift: confidence divided by the consequent's marginal support.
- Fisher exact test: one-sided enrichment test for each generated rule.
- Benjamini-Hochberg q-values: control false discovery rate across generated rules.

Default thresholds: minimum support 0.05, minimum confidence 0.50, maximum itemset length 3. Threshold sensitivity should be checked before final interpretation.

## Interpretation safeguards
Rules are descriptive associations, not causal pathways, diagnoses, or evidence of temporal sequence. Statistical significance does not establish practical importance. The instrument's Spanish-derived structure has not been shown here to be measurement-invariant in Pakistani students. Findings must be described as patterns in this dataset.

## Outputs
Aggregate JSON only: `outputs/association/experiment_007.json`. No respondent-level records are exported.
