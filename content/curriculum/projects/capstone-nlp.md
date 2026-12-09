# Sentiment failure analysis — project README

Status: published offline educational capstone. Complete source and automated tests
are included. No external service, paid API or cloud deployment is claimed.

## Problem statement and business motivation
Retain real predictions and negation failures from a small original smoke corpus. This provides an inspectable engineering baseline, not a claim of real
business impact. State the decision and additional real-data requirements before
adapting the project to users.

## Dataset and preprocessing
original synthetic English sentiment strings; tiny smoke corpus All generated data and seeds are visible in the complete source.
The study-session fixture is explicitly synthetic and documented under datasets/.
Bundled Iris origin and limitations are described by sklearn load_iris and the
existing neural classifier README. Fit learned transforms on training rows only;
missing values and legitimate zeros remain distinct in the reporting tasks.

## Prerequisites
Required lesson ID: `nlp-generative-text-classification-and-sentiment-analysis`. Read the corresponding portfolio lesson for the
architecture, mathematical interpretation and worked smaller checks.

## Architecture
Explicit local data -> validated/declared preprocessing -> baseline or core
operation -> independent evaluation/parity -> JSON evidence with limitations.
The production capstone uses a temporary local metadata dictionary, not a hosted
model registry, HTTP endpoint or container deployment.

## Implementation steps
1. Read the named function in the complete source and identify its input contract.
2. Reproduce its data generation or locate the documented bundled fixture.
3. Keep its split and fitted-transform boundaries intact.
4. Run the command below and inspect both results and failure/limitation fields.
5. Run tests, then change one hypothesis in a separate experiment with fresh evaluation.

## Complete code and execution
The complete runnable code is [portfolio_lab.py](code/portfolio_lab.py), with
shared neural code in [neural_classifier.py](code/neural_classifier.py) for that
subcommand. From content/curriculum:

```text
python projects/code/portfolio_lab.py nlp
python -m pytest tests/test_portfolio_capstones.py -q
```

Core dependencies are the curriculum validation requirements. All ten capstones
run on CPU, offline, without pretrained-model downloads or credentials. The CLI
resolves fixture paths relative to its own source, not the caller's working directory.

## Actual recorded results
The following values came from an executed local run, not expected/advertised
quality. Environment: Python 3.12.10, NumPy 2.5.5.
Full evidence is [portfolio-results.json](../references/portfolio-results.json).
Re-execution may differ across numerical-library versions; preserve contracts and
record actual metrics rather than forcing a particular score.

```json
{
  "dataset": "original synthetic English sentiment strings; tiny smoke corpus",
  "train_rows": 8,
  "test_rows": 4,
  "macro_f1": 0.5,
  "confusion_matrix": [
    [
      1,
      1
    ],
    [
      1,
      1
    ]
  ],
  "cases": [
    {
      "text": "good helpful reply",
      "target": 1,
      "prediction": 1
    },
    {
      "text": "bad broken support",
      "target": 0,
      "prediction": 0
    },
    {
      "text": "not good service",
      "target": 0,
      "prediction": 1
    },
    {
      "text": "not bad service",
      "target": 1,
      "prediction": 0
    }
  ],
  "limitations": "Negation cases deliberately expose a lexical baseline limitation; no real-world sentiment claim."
}
```

## Evaluation and limitations
Tests check independent dataframe/SQL parity, missingness denominators, finite
metrics, confusion-matrix totals, known seasonal-baseline arithmetic and reload
prediction equality. No test asserts a universal real-world quality score.
The tiny sentiment corpus deliberately reveals negation failure. Synthetic
regression/clustering/forecast data establish mechanics only. Curated Iris and
one fixed split do not certify deployment generalization.

## Expected deliverables
- Runnable source, dataset provenance and environment record.
- Actual JSON output, test command/output and a short result interpretation.
- Baseline comparison or independent parity as appropriate to the task.
- A README/model card stating synthetic/bundled-data and deployment limitations.

## Deployment guidance
Keep this an offline baseline first. Before serving, define feature schema,
artifact trust, authentication, resource limits and rollback tests. Those external
integrations are not implemented or claimed by this capstone.

## Common errors
Changing the split after seeing results, calling synthetic data real customer
records, hiding failed examples, losing row identity and loading untrusted pickle
artifacts. The local reload test only loads the file created by that same run.

## Extension challenges
Add training-only model selection and a fresh untouched evaluation set; compare
several seeds or temporal origins; inspect meaningful failure slices; measure
runtime/memory on stated hardware. A real dataset extension needs source, rights,
schema and availability review before performance claims.

## Interview questions and answer guidance
Why is this baseline useful? It supplies reproducible behavior and known limits.
What remains before production? Representative data, operational integration,
security, rollout and monitored quality evidence. Why preserve weak results?
They identify the next testable hypothesis and prevent misleading reporting.
