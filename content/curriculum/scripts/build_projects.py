"""Create transparent project records and briefs; planned is never runnable."""
import json
from build_catalog import ROOT

COMPLETE = [
    ('python-calculator','Python calculator','calculator.py','Command-line numeric operands; no dataset.', ['python-functions'],
     'Make arithmetic available through a predictable command-line contract without executing input as code.',
     'Parse operation and two floats → validate → compute → display or explicit CLI error.',
     'python projects/code/calculator.py divide 7 2',
     'Result 3.5; division by zero, invalid operations, nonfinite inputs and overflow must fail.',
     'Add decimal arithmetic as an explicit mode and test rounding rules.'),
    ('file-processing','File processing application','file_processor.py','Any user-supplied UTF-8 text file; tests create temporary text.', ['python-basic-problem-solving'],
     'Produce reproducible word-count diagnostics for documents before an NLP ingestion pipeline.',
     'Open UTF-8 file → stream lines → whitespace tokenization + casefold → deterministic top counts → JSON.',
     'python projects/code/file_processor.py datasets/README.md',
     'Verify empty files, Unicode, repeated tokens and missing-file errors; punctuation remains attached by design.',
     'Add a documented punctuation tokenizer; compare token counts without claiming one policy is universally correct.'),
    ('csv-analysis','CSV analysis','csv_analysis.py','datasets/study_sessions.csv; synthetic teaching fixture, CC0-1.0.', ['python-basic-problem-solving','data-tools-series-dataframes-and-inspection'],
     'Summarize observed study time while exposing missing values and preserving legitimate zeros.',
     'CSV → schema/key/minutes validation → cohort aggregation → JSON with observed and missing denominators.',
     'python projects/code/csv_analysis.py',
     'A: mean 37.5, observed 2/3; B: mean 35.0, observed 3/3. Reject duplicate IDs and invalid minutes.',
     'Add a Pandas implementation and exact result comparison; report score missingness separately.'),
    ('data-visualization','Data visualization','visualization.py','datasets/study_sessions.csv; synthetic teaching fixture, CC0-1.0.', ['data-tools-series-dataframes-and-inspection'],
     'Communicate group summaries without concealing their denominators or suggesting causal effects.',
     'Validated CSV report → zero-based bars + labels + text description → accessible standalone SVG.',
     'python projects/code/visualization.py study-report.svg',
     'Parse output as XML; verify labels 37.5/35.0 and n=2/3, n=3/3; manually inspect at narrow and wide sizes.',
     'Recreate in Matplotlib or Plotly, show individual observations, and explain missingness in an adjacent panel.'),
    ('sql-analysis','SQL analysis','sql_analysis.py','datasets/study_sessions.csv loaded into an ephemeral in-memory SQLite table.', ['python-basic-problem-solving','data-tools-series-dataframes-and-inspection'],
     'Move aggregation toward stored data and understand the SQL distinction between rows and non-NULL values.',
     'Validate CSV → parameterized inserts → primary-key-constrained table → GROUP BY query → Python parity check.',
     'python projects/code/sql_analysis.py',
     'SQL report must equal the Python report exactly; COUNT(*) includes rows whose minutes are NULL, COUNT(minutes) does not.',
     'Add a mentor table and compare one-to-many vs many-to-one joins; test row multiplication explicitly.'),
    ('neural-network-classifier','Neural network classifier','neural_classifier.py','Bundled sklearn Iris dataset, originating with Fisher/UCI; see official load_iris documentation and its dataset description.', ['deep-learning-backpropagation-and-chain-rule','eda-data-leakage'],
     'Compare a train-only standardized multilayer perceptron to a simple baseline on a reproducible multiclass task.',
     'Bundled data → stratified 80/20 split → training-only scaler + 16-unit MLP → held-out accuracy, macro F1 and confusion matrix.',
     'python projects/code/neural_classifier.py',
     'Run records actual metrics. Tests check counts, finite normalized probabilities and confusion-matrix totals, not a hardcoded quality target.',
     'Select architecture only with cross-validation inside training; add a second untouched test evaluation protocol before any tuning.')
]

PLANNED = [
    ('house-price-prediction','House price prediction','California Housing via sklearn fetch_california_housing; district median values, not individual sale prices. Verify source and redistribution terms.', 'District-level MAE/RMSE with geographic split, mean baseline, residual maps; avoid individual-home claims.'),
    ('student-performance','Student performance prediction','UCI Student Performance; verify license, consent context and sensitive features.', 'MAE with school/time split; prohibit post-outcome features and decision automation without domain review.'),
    ('customer-churn','Customer churn','A licensed public churn dataset or approved organization export; source selection pending.', 'PR-AUC, calibration and cost-sensitive validation threshold; group repeated accounts.'),
    ('loan-default','Loan default prediction','A legally usable, documented public lending dataset; source selection pending.', 'Temporal evaluation, calibration, subgroup analysis and explicit label-maturity windows; no lending advice.'),
    ('fraud-detection','Fraud detection','A permitted public transaction dataset with documented anonymization; source selection pending.', 'PR curve, recall at investigation budget, delayed-label policy and temporal validation.'),
    ('customer-segmentation','Customer segmentation','UCI Online Retail, subject to source/license review; handle cancellations and personal data.', 'Document RFM features, scaling, stability and business usefulness; no invented segment labels.'),
    ('recommendation-system','Recommendation system','GroupLens MovieLens with its original use terms.', 'User/time-aware split, popularity baseline, recall@k/nDCG and cold-start slices.'),
    ('image-classifier','Image classifier','Fashion-MNIST from its official source; verify source terms.', 'CNN vs simple baseline, held-out accuracy/macro F1 and class-level errors.'),
    ('transfer-learning','Transfer learning project','A licensed image dataset with provenance and subject-aware splits; selection pending.', 'Frozen vs fine-tuned comparison with the same validation budget, resource report and test split.'),
    ('sentiment-analysis','Sentiment analysis','Stanford Large Movie Review Dataset subject to original use terms.', 'TF-IDF baseline, leakage/duplicate audit, macro F1 and negation error analysis.'),
    ('text-classification','Text classification','20 Newsgroups from sklearn with origin/use review; remove headers/footers/quotes when justified.', 'Compare sparse baseline and transformer under fixed splits; audit shortcut metadata.'),
    ('semantic-search','Semantic search','Original or appropriately licensed documents with human relevance labels.', 'Lexical baseline vs embeddings; recall@k, MRR, latency and query-slice errors.'),
    ('document-question-answering','Document question-answering','Original/licensed documents and answerability judgments.', 'Cited evidence, answer correctness, abstention and prompt-injection checks; requires a real generator.'),
    ('rag-application','RAG application','Versioned permitted corpus with document-level permissions.', 'Ingestion, chunking, index, retrieval, reranking, generator, citations and access controls; evaluate stages separately.'),
    ('evaluation-pipeline','Evaluation pipeline','Versioned query/relevance/reference-answer pack from an approved corpus.', 'Reproducible retrieval and answer rubrics, human calibration, regression comparison and confidence reporting.'),
    ('train-register-model','Train and register a model','A versioned licensed training dataset and an actual configured model registry.', 'Record run, environment and artifact; verify registry state and a retrieved-artifact parity test.'),
    ('prediction-api','Build a prediction API','A trusted fitted artifact and explicit feature contract.', 'Schema, invalid-input, timeout, concurrency and model-version tests; actual API implementation remains pending.'),
    ('dockerize-service','Dockerize the service','An implemented tested prediction service and environment lock.', 'Build reproducible image, run as non-root, verify readiness and inference; no secrets in image.'),
    ('deploy-model','Deploy the model','A tested image, approved provider/account and staged data contract.', 'Real staging smoke test, resource/latency check and rollback drill; deployment is not implemented here.'),
    ('monitor-performance','Monitor performance','A deployed service with permitted input/prediction/label telemetry.', 'Separate data drift from concept drift, define delayed-label metrics and actionable alerts.'),
    ('retrain-model','Retrain the model','Versioned fresh labeled data, registry and an implemented orchestration system.', 'Retrain with leakage-safe validation, compare incumbent, require release criteria and retain rollback version.')
]


def build_projects():
    records = []
    for pid,title,code,dataset,prereqs,motivation,architecture,command,evaluation,extension in COMPLETE:
        record = dict(id=pid,title=title,status='published',path=f'projects/{pid}.md',code=f'projects/code/{code}',prerequisites=prereqs,dataset=dataset)
        records.append(record)
        text = f'''# {title}

Status: published educational project. Code and automated tests are included; this is not an application integration.

## Problem statement and business motivation
{motivation}

## Dataset
{dataset}

## Prerequisites
{', '.join(prereqs)}. Python 3.12 or newer for the tested environment; see the curriculum README for dependency installation.

## Architecture
{architecture}

## Implementation steps
1. Read the complete solution and write the input/output contract in your own words.
2. Reimplement it in a separate learner directory, preserving edge behavior.
3. Run the normal example, then attempt empty/invalid inputs before reading the tests.
4. Compare against the reference solution and explain differences.
5. Record environment, command, inputs and results; do not invent success metrics.

## Complete code and execution
The complete runnable implementation is [code/{code}](code/{code}). From `content/curriculum` run:

```text
{command}
```

For visualization, choose a new output filename each time: existing files are intentionally not overwritten.

## Evaluation
{evaluation}

Run `python -m pytest tests -q` from the curriculum directory for automated checks. Rubric: correct normal behavior 40%, edge cases 30%, clear contract and limitations 20%, reproducible execution 10%. A solution must handle its critical failure cases to pass, regardless of total points.

## Expected deliverables
- Runnable source and dependency/environment record.
- One normal output plus tests of boundary and invalid input.
- A short explanation of denominators, types, assumptions and limitations.
- No private data or generated artifact committed by default.

## Common errors
Confusing missing with zero, assuming file paths are relative to the repository root, catching every exception silently, and claiming real-world quality from a tiny teaching example. Preserve the specific input validation and avoid `eval` for any input.

## Extension challenges
{extension}

Extensions are assessed separately; they are not included in the published solution or claimed test coverage.
'''
        (ROOT/record['path']).write_text(text,encoding='utf-8', newline='\n')
    for pid,title,dataset,evaluation in PLANNED:
        record = dict(id=pid,title=title,status='planned',path=f'projects/{pid}.md',code=None,prerequisites=[],dataset=dataset)
        records.append(record)
        text = f'''# {title}

Status: planned. This is a project specification, not a completed implementation.

## Problem statement and business motivation
Build and evaluate a reproducible {title.lower()} workflow that informs a clearly stated decision. Define the target, prediction time, users and error costs before training.

## Dataset
{dataset} Data is not bundled. Before implementation, record source URL, version/date, license, checksum, schema, sensitive fields and allowed use. Dataset availability and terms require review; no fabricated observations or results are supplied.

## Prerequisites
Python, tabular analysis, leakage-safe splitting, relevant modeling track and evaluation. Exact lesson prerequisites will be assigned when the implementation is authored; an empty prerequisite list is not a claim that this is beginner-ready.

## Architecture
Permitted data → schema/provenance audit → task-appropriate split → baseline → proposed model/system → independent evaluation → versioned deliverables. Production projects additionally require tested deployment and rollback evidence.

## Implementation steps
1. Settle the data rights, target and prediction-time contract.
2. Create a small reproducible input and baseline with an explicit split policy.
3. Implement preprocessing and the relevant model/system without crossing evaluation boundaries.
4. Run the evaluation below and inspect failure slices.
5. Package tested source, environment, provenance and a limitations report.

## Complete code
Pending. No runnable solution, training result, integration or deployment is claimed.

## Evaluation
{evaluation}

## Expected deliverables
Source, rerunnable checks, data manifest, environment record, baseline comparison, actual evaluation output and limitations/model card. Production variants require observed operational evidence as well.

## Common errors
Data leakage, unverified licenses, test-set tuning, unsupported performance claims, exposing private data, and confusing a prototype with production evidence.

## Extension challenges
Investigate distribution shift, resource costs, subgroup failures and reproducibility under an independently recreated environment after the core implementation passes.
'''
        (ROOT/record['path']).write_text(text,encoding='utf-8', newline='\n')
    (ROOT/'projects'/'index.json').write_text(json.dumps(dict(schemaVersion='1.0.0',projects=records),indent=2)+'\n',encoding='utf-8', newline='\n')


if __name__ == '__main__':
    build_projects()
