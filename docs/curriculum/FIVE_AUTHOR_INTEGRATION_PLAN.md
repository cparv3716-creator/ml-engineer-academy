> Historical checkpoint preserved. Current acceptance: [Final 285-lesson integration report](FINAL_285_INTEGRATION_REPORT.md).

# Five-author coordinated integration plan

> Historical preparation snapshot at `8f30591`. The subsequently authorized four-author staging phase is documented in [FOUR_AUTHOR_INTEGRATION_REPORT.md](FOUR_AUTHOR_INTEGRATION_REPORT.md). The original observations below remain preserved; they describe the earlier 189-delivery inbox.

This is a preparation-only handoff. No author MDX, sidecar, example registry or
publication metadata has been imported into the canonical curriculum. No author
Python, supporting script, HTML asset or compiled MDX was executed. Keep the
coordinated import closed until ChatGPT 3 and ChatGPT 4 deliver complete final
packages, all blocking findings are resolved, and independent review approves the
curated candidates.

## Preserved baseline and authority

Worktree: `C:/Users/hp/projects/ml-ea-int-curriculum`.
Branch: `codex/five-author-preparation`, created from clean
`codex/curriculum-quality-integration` at `cb67c60`. Commit `46e952a`, the 226
Codex lesson upgrades, source overlays, original sidecars, quality/provenance
ledgers, importer and validation tooling are preserved. Canonical catalog remains
18 tracks / 54 modules / 285 entries: 226 published, 59 planned. No reset,
merge, push or deployment was performed.

The audit freezes main at `bb206dec270245d9376ad436ede043278851034b` and backend source at
`684bb2ceb56936d698f7340b2a9347b9c204a246` (`content/math-ml` / `684bb2c`). The actual main manifest determines
IDs, canonical paths and all five non-overlapping assignments; titles and author
reports are not used to invent IDs. This ownership map is saved in
`content/curriculum/imports/five-author-preparation/ownership.json`.

## Four-package audit

| Delivery | Actual unique MDX | Static MDX/KaTeX passes | Strict sidecar/range passes | Execution records | Records needing reconciliation |
|---|---:|---:|---:|---:|---:|
| agent-01 | 53 | 52 | 53 | 185 | 4 |
| agent-02 | 52 | 52 | 52 | 314 | 3 |
| agent-04 | 29 | 29 | 29 | 119 | 100 |
| agent-05 | 55 | 47 | 47 | 174 | 15 |

There are **189 unique delivered lesson IDs**, 189 actual sidecar files, no
cross-author overlaps, and no JSON parse/duplicate-key errors in the inspected
metadata. All 189 incoming lesson hashes differ from the preserved canonical
versions: this is a review conflict surface, not automatic replacement approval.
The consolidated inventory is
[imports/five-author-preparation/inventory.json](../../content/curriculum/imports/five-author-preparation/inventory.json).
It records archive/source/sidecar hashes, canonical comparisons, code-fence hashes
and line counts, parser failures, exact ranges, presets, execution discrepancies
and mathematical evidence paths for every delivered lesson.

All four original delivery ZIPs are SHA-256 hashed before processing. Identical
archive hashes are processed once while every original path is retained in the
inventory. The current four ZIPs have four distinct hashes, so none was skipped
as a byte-identical duplicate. The original ChatGPT 4 backend source ZIP is
separately hashed and never counted as a completed delivery. Original archives
were neither deleted nor repackaged.

### Concrete blockers

- Nine lessons fail static MDX parsing. One is Python introduction from agent 01;
  eight are agent 05 NLP/specialization lessons, listed below. Errors include
  unescaped brace expressions, an unescaped `<UNK>` token, and JSX-like `<` syntax.
  Fix authored source through its owner and restage; do not enable executable MDX
  or weaken the parser to accept them.
- Eight agent 05 sidecars have AST line-range failures associated with the
  rejected MDX sources. The inventory retains Markdown-only fallback fence
  inspection to diagnose them; it never treats that fallback as MDX acceptance.
  Repair MDX first, then regenerate/check intended indices and ranges explicitly.
- 792 execution evidence records were inspected as data. There are 122 flagged
  records: 102 exact stdout discrepancies, 20 source/fence discrepancies, and
  two exit-status discrepancies (some records have multiple issues). Agent 04's
  100 stdout discrepancies are expected/actual trailing-newline differences.
  Preserve raw evidence and reconcile expected output explicitly; never silently
  strip output to manufacture a pass.
- Two agent 02 Parquet examples are explicitly recorded as blocked by missing
  PyArrow. Their supplied actual output is empty and exit status is nonzero.
  These are acknowledged runtime limitations, not independent passing execution.
- Eight Python-fence evidence gaps occur in the malformed agent 05 sources'
  fallback parsing. All parseable Python fences passed static `ast.parse` checks;
  this is syntax inspection, not proof of execution or mathematical correctness.
- Agent 02 contains five embedded Plotly HTML assets of roughly 4.85 MB each,
  exceeding the importer's unchanged 2 MiB member limit. Audit streamed their
  SHA-256 hashes within the total archive bound without extracting, opening or
  rendering them. They remain quarantined inside the preserved original ZIP.
  Curated import packages should exclude executable HTML evidence; keep it as
  separate review evidence with explicit asset-handling approval if needed.
- Mathematical evidence exists for all 189 lessons, but it is supplied by the
  authors. The audit strictly checks available Markdown mathematics and 829
  sidecar equations with KaTeX. The 4,119 Markdown math nodes counted are from
  successfully parsed sources; failed MDX has incomplete node coverage.
  Neither evidence presence nor KaTeX success is an independent proof or teaching
  approval. All independent execution/teaching flags remain false.

The nine static MDX blockers are:
- `python-python-introduction`: MDX parse: Could not parse expression with acorn
- `nlp-generative-chunking-and-retrieval`: MDX parse: Unexpected character `=` (U+003D) before name, expected a character that can start a name, such as a letter, `$`, or `_`
- `nlp-generative-hallucinations-and-guardrails`: MDX parse: Could not parse expression with acorn
- `nlp-generative-llm-fundamentals-and-tokenization`: MDX parse: Expected a closing tag for `<UNK>` (140:27-140:32) before the end of `paragraph`
- `nlp-generative-prompt-engineering`: MDX parse: Could not parse expression with acorn
- `nlp-generative-rag-architecture`: MDX parse: Could not parse expression with acorn
- `nlp-generative-reranking`: MDX parse: Could not parse expression with acorn
- `nlp-generative-tokenization-and-n-grams`: MDX parse: Could not parse expression with acorn
- `specialized-ranking-metrics`: MDX parse: Could not parse expression with acorn

### Registered presets

All requested experiment IDs are present in the actual frontend's 42-preset
registry, pinned to `8d74ba5`. The old curriculum validator had only three of
those IDs. A provenance-bearing, trusted repository registry now records the
confirmed IDs plus the frontend source commit/path/SHA-256. The validator and
importer accept only those confirmed IDs; arbitrary author-defined presets remain
rejected. Exact v1 fields, integer/range checks, duplicate detection, code review,
static MDX, KaTeX and execution gates are retained. No frontend integration or
new preset was invented. Registry synchronization is tested separately from
pedagogical approval.

## ChatGPT 3 original source ZIP

Location:
`C:/Users/hp/projects/ml-ea-authoring-inbox/agent-03/chatgpt3-63-source.zip`

SHA-256: `08d078a7a1d0294918b14e00512824aefedeedf7de800f4e94a3da2a0be2916f`.

The package contains exactly 63 original MDX lesson files, selected from the
actual manifest: Mathematics 23, ML Foundations 13, Dimensionality 8 and
Supervised Learning 19. It uses **37 existing publications from frozen main**
and **26 backend-authored lessons from 684bb2c**. Each file was retrieved as raw
Git blob bytes and verified after ZIP readback. `source-index.json` records each
lesson ID, exact path, full source commit, SHA-256, main status and source status.

Original main manifest bytes are included at `content/curriculum/manifest.json`.
Unchanged manifests, prerequisites and track mirrors from both revisions are
included under labelled `source-metadata/` directories. The original backend
example/exercise/topic banks are included as supporting metadata; they also
contain other lessons and must not be counted as owned deliveries. The ZIP is
source material, **not ChatGPT 3's completed author delivery**. Backend lesson
frontmatter may say published while the frozen main entry is planned; exporting
source does not approve canonical publication changes. Repeated preparation
checks an existing ZIP's contents for equality and refuses to overwrite a
nonmatching source package.

## ChatGPT 4 backend source verification

Original ZIP:
`C:/Users/hp/projects/ml-ea-authoring-inbox/agent-04/backend-source/chatgpt4-backend-33-source.zip`

SHA-256: `d3a82b857328c6742158a17a765bf548e9ab0079c1dae0feb0ee883f478145ba`.

It contains exactly Ensembles 12, Unsupervised Learning 9 and Evaluation 12:
33 distinct owned lessons. Every lesson ID/path was checked against the manifest,
and all 33 lesson byte hashes match the original backend Git blobs at 684bb2c.
Per-file proof is in `chatgpt4BackendSource.lessons` in the consolidated inventory.
The original ZIP remains unchanged. **These are source materials for 33 pending
improvements, not 33 completed agent 04 deliveries.**

## Missing assignments and completion gate

| Author | Full assignment | Received author lessons | Still needed |
|---|---:|---:|---:|
| ChatGPT 1 | 53 | 53 | 0 |
| ChatGPT 2 | 52 | 52 | 0 |
| ChatGPT 3 | 63 | 0 | 63 |
| ChatGPT 4 | 62 | 29 | 33 |
| ChatGPT 5 | 55 | 55 | 0 |
| Total | 285 | 189 | 96 |

ChatGPT 4's final consolidated package must contain all **62** assigned lessons,
including its improved 33 backend lessons and the existing 29 improvements.
Do not append its source ZIP as if it were an author package. Likewise, ChatGPT
3's 63-file original source ZIP must never satisfy the completed-delivery gate.
The exact pending lesson IDs are listed at the end of this report.

## Importer readiness and coordinated procedure

The reusable pipeline is prepared, but **the received raw deliveries are not
import-ready**. They use `content/curriculum/` wrappers and evidence/report layouts,
not the exact `package.json` contract consumed by the strict replacement importer.
An independent reviewer must curate external candidates and normalize packaging
and registries without modifying or deleting the original ZIPs. This is an
explicit review step, not a blind automatic overwrite or a lossy conversion.

1. Wait for all five complete consolidated final author ZIPs. Hash-deduplicate
   exact archives without deleting originals. Re-run the safe preparation audit.
2. Confirm exact ownership against the manifest, 285 distinct IDs, source paths,
   declared files and expected author counts. Resolve all MDX, KaTeX, range,
   evidence and output discrepancies. Preserve correct Codex explanations,
   numerical workings, tests and interactions when curating the stronger combined
   version; use byte-hashed diffs rather than choosing by length.
3. Coordinate the canonical baseline for the 59 currently planned lessons with
   the backend owner. The existing transaction intentionally replaces only
   existing publications and never changes manifest statuses. The original
   684bb2c sources are not authorization to promote entries automatically.
   Publication coordination must be explicit before the final replacement pass.
4. Create external import-contract ZIPs as documented in
   [SPECIALIST_IMPORT.md](SPECIALIST_IMPORT.md), preserving original author ZIP
   hashes in review/provenance notes. Every Python fence needs an exact registry
   record, explicit dependencies, exact expected stdout and, where appropriate,
   exact intentional exception type/message. Do not assume evidence from native
   Python proves Pyodide, GPU, cloud or API execution.
5. Preflight all five curated packages together with
   `scripts/plan_five_author_imports.py ZIP1 ZIP2 ZIP3 ZIP4 ZIP5 --ownership
   imports/five-author-preparation/ownership.json --output C:/external/five-author-plan.json`
   from the curriculum directory using its venv interpreter. The command requires
   five distinct authors and complete 285-ID coverage **before creating temporary
   external dry-run stages**. Partial, duplicate or conflicting sets fail. There
   is no apply operation in this batch planner. It never writes canonical content.
6. Use the existing stage/static compiler/review workflow for sealed per-package
   MDX/KaTeX, sidecar, source and assessment validation. Imported author Python
   must not use the host trusted-example runner: independently inspect code first,
   then run the approved candidates in the pinned, nonroot, network-disabled,
   read-only Docker adapter. Require fresh source-bound receipts. Preserve
   original question IDs and assembled-assessment links, and explicitly reconcile
   new IDs or new source registrations.
7. Complete independent mathematical and teaching review, decisions for all 285
   lessons and package/source/reviewer provenance. Retain current content where
   it is stronger; a curated candidate must be restaged and reverified. Provenance
   and browser approval must not be inherited from old hashes automatically.
8. Before any future authorized application, review all five plans and preserve
   a clean Git baseline. The existing transaction saves flushed, atomic recovery
   journals, synchronizes canonical source overlays, examples, assessments and
   review provenance, validates the result and rolls back on failure. Rollback
   refuses to overwrite intervening edits. No apply command is run in this task.
   After the coordinated application, run full curriculum and production/browser
   checks against the fixed frontend; seek approval before any merge or push.

Existing source overlays, authorship ledgers and the curriculum quality commits
remain untouched. The new preparation inventory deliberately records author
claims separately from independently verified execution and teaching approval.

## Reproduce the preparation audit

From the repository root:

```powershell
content/curriculum/.venv/Scripts/python.exe content/curriculum/scripts/prepare_five_authors.py --inbox C:/Users/hp/projects/ml-ea-authoring-inbox
content/curriculum/.venv/Scripts/python.exe -m pytest content/curriculum/tests -q
```

The audit inspects ZIP bytes safely, validates JSON, runs only trusted static
MDX/KaTeX tools and Python syntax parsing, and writes metadata reports plus the
requested ChatGPT 3 source ZIP. It does not run any author examples. Review the
saved test and audit logs under `content/curriculum/references/`. The original
importer still requires a declared package manifest and rejects oversized members;
quarantine for metadata-only inspection does not bypass replacement validation.

## All 189 received lesson IDs

### agent-01 — 53

- `development-computer-fundamentals`
- `development-cpu-ram-storage-and-gpu`
- `development-file-systems`
- `development-git-and-github`
- `development-google-colab`
- `development-jupyter`
- `development-operating-system-basics`
- `development-package-management`
- `development-python-installation`
- `development-terminal-and-command-line`
- `development-virtual-environments`
- `development-vs-code`
- `python-advanced-python-descriptors-and-concurrency`
- `python-basic-problem-solving`
- `python-comprehensions`
- `python-conditions`
- `python-data-types-and-type-conversion`
- `python-debugging`
- `python-decorators`
- `python-dictionaries`
- `python-encapsulation-and-abstraction`
- `python-exception-handling`
- `python-file-handling-and-context-managers`
- `python-functions`
- `python-generators`
- `python-inheritance-and-polymorphism`
- `python-installation-and-environment-setup`
- `python-iterables-and-iterators`
- `python-lambda`
- `python-lists`
- `python-logging`
- `python-loops`
- `python-modules-and-packages`
- `python-oop-classes-and-objects`
- `python-operators`
- `python-python-introduction`
- `python-recursion`
- `python-sets`
- `python-strings`
- `python-tuples`
- `python-type-hints`
- `python-unit-testing`
- `python-variables`
- `software-engineering-algorithms-and-big-o`
- `software-engineering-apis-and-rest`
- `software-engineering-clean-code-and-project-architecture`
- `software-engineering-data-structures`
- `software-engineering-debugging`
- `software-engineering-dependency-management`
- `software-engineering-fastapi-and-pydantic`
- `software-engineering-git-and-github`
- `software-engineering-logging-and-configuration`
- `software-engineering-unit-tests-and-integration-tests`

### agent-02 — 52

- `data-tools-aggregation-and-matrix-operations`
- `data-tools-array-creation-dimensions-and-shape`
- `data-tools-beautifulsoup-and-web-scraping`
- `data-tools-broadcasting-and-vectorization`
- `data-tools-csv-and-json`
- `data-tools-csv-excel-json-and-sql-integration`
- `data-tools-excel-and-parquet`
- `data-tools-filtering-sorting-loc-and-iloc`
- `data-tools-groupby-apply-and-transform`
- `data-tools-joblib`
- `data-tools-matplotlib`
- `data-tools-memory-optimization`
- `data-tools-merge-join-and-concat`
- `data-tools-missing-values-and-duplicates`
- `data-tools-performance-comparisons`
- `data-tools-pivot-tables-and-datetime-operations`
- `data-tools-plotly`
- `data-tools-random-operations-and-linear-algebra`
- `data-tools-requests-and-apis`
- `data-tools-reshaping-indexing-and-slicing`
- `data-tools-scikit-learn`
- `data-tools-scipy`
- `data-tools-seaborn`
- `data-tools-series-dataframes-and-inspection`
- `data-tools-sql`
- `data-tools-sqlalchemy`
- `data-tools-statsmodels`
- `data-tools-sympy`
- `eda-bivariate-analysis`
- `eda-correlation-and-covariance`
- `eda-data-leakage`
- `eda-data-quality`
- `eda-data-types-and-dataset-understanding`
- `eda-eda-reports`
- `eda-missing-data`
- `eda-multivariate-analysis`
- `eda-outliers-and-distribution-analysis`
- `eda-skewness-and-kurtosis`
- `eda-univariate-analysis`
- `eda-visualization`
- `preprocessing-binning`
- `preprocessing-feature-creation-selection-and-extraction`
- `preprocessing-knn-and-iterative-imputation`
- `preprocessing-label-ordinal-and-one-hot-encoding`
- `preprocessing-log-box-cox-and-yeo-johnson-transformations`
- `preprocessing-mcar-mar-and-mnar`
- `preprocessing-mean-median-and-mode-imputation`
- `preprocessing-polynomial-and-interaction-features`
- `preprocessing-scikit-learn-pipelines`
- `preprocessing-standardization-normalization-and-robust-scaling`
- `preprocessing-target-encoding`
- `preprocessing-z-score-and-iqr-outlier-handling`

### agent-04 — 29

- `mlops-batch-inference-and-real-time-inference`
- `mlops-ci-cd-and-deployment`
- `mlops-cloud-fundamentals-aws-azure-and-google-cloud`
- `mlops-docker-and-containers`
- `mlops-dvc-and-dataset-versioning`
- `mlops-feature-stores`
- `mlops-logging-and-alerting`
- `mlops-ml-lifecycle-in-production`
- `mlops-ml-system-design-and-scalability`
- `mlops-mlflow-experiment-tracking-and-model-registry`
- `mlops-model-monitoring-data-drift-and-concept-drift`
- `mlops-model-rollback`
- `mlops-model-serialization`
- `mlops-retraining`
- `mlops-security-and-responsible-ai`
- `mlops-workflow-orchestration-airflow-and-prefect`
- `portfolio-classification-projects`
- `portfolio-clustering-projects`
- `portfolio-data-analysis-projects`
- `portfolio-deep-learning-projects`
- `portfolio-interview-questions`
- `portfolio-ml-system-design`
- `portfolio-nlp-projects`
- `portfolio-production-ml-projects`
- `portfolio-python-projects`
- `portfolio-regression-projects`
- `portfolio-resume-projects-and-github-portfolio`
- `portfolio-sql-projects`
- `portfolio-time-series-projects`

### agent-05 — 55

- `deep-learning-adam-and-adamw`
- `deep-learning-artificial-neurons-and-perceptrons`
- `deep-learning-attention`
- `deep-learning-backpropagation-and-chain-rule`
- `deep-learning-batch-normalization-and-layer-normalization`
- `deep-learning-cnn`
- `deep-learning-dropout-and-regularization`
- `deep-learning-loss-functions`
- `deep-learning-lstm-and-gru`
- `deep-learning-neural-networks-and-forward-propagation`
- `deep-learning-pytorch`
- `deep-learning-rnn`
- `deep-learning-sgd-momentum-and-rmsprop`
- `deep-learning-sigmoid-tanh-relu-leaky-relu-gelu-and-softmax`
- `deep-learning-tensorflow-and-keras`
- `deep-learning-transformers`
- `deep-learning-weight-initialization`
- `nlp-generative-attention-and-pretraining`
- `nlp-generative-bag-of-words-and-tf-idf`
- `nlp-generative-chunking-and-retrieval`
- `nlp-generative-fine-tuning`
- `nlp-generative-hallucinations-and-guardrails`
- `nlp-generative-llm-deployment`
- `nlp-generative-llm-fundamentals-and-tokenization`
- `nlp-generative-prompt-engineering`
- `nlp-generative-rag-architecture`
- `nlp-generative-rag-evaluation`
- `nlp-generative-reranking`
- `nlp-generative-semantic-search-and-vector-databases`
- `nlp-generative-text-classification-and-sentiment-analysis`
- `nlp-generative-text-preprocessing-stemming-and-lemmatization`
- `nlp-generative-tokenization-and-n-grams`
- `nlp-generative-transformers-and-bert`
- `nlp-generative-word2vec-glove-and-embeddings`
- `specialized-agent-environment-states-actions-and-rewards`
- `specialized-arima-and-sarima`
- `specialized-autocorrelation-and-differencing`
- `specialized-cnn-classification`
- `specialized-collaborative-filtering-and-user-item-matrices`
- `specialized-content-based-filtering`
- `specialized-convolution-kernels-and-pooling`
- `specialized-deep-q-networks`
- `specialized-exploration-and-exploitation`
- `specialized-forecasting-and-evaluation`
- `specialized-image-processing-pixels-and-channels`
- `specialized-lag-features`
- `specialized-matrix-factorization`
- `specialized-object-detection`
- `specialized-policies-and-mdp`
- `specialized-q-learning`
- `specialized-ranking-metrics`
- `specialized-segmentation`
- `specialized-similarity`
- `specialized-transfer-learning`
- `specialized-trend-seasonality-and-stationarity`

## Exact pending author assignments

### agent-03 — 63

- `dimensionality-curse-of-dimensionality`
- `dimensionality-eigenvectors-eigenvalues-and-explained-variance`
- `dimensionality-feature-selection-vs-extraction`
- `dimensionality-lda`
- `dimensionality-pca-covariance-matrix-and-principal-components`
- `dimensionality-svd`
- `dimensionality-t-sne`
- `dimensionality-umap`
- `mathematics-basic-algebra-and-functions`
- `mathematics-conditional-probability-and-bayes-theorem`
- `mathematics-confidence-intervals`
- `mathematics-determinants-and-rank`
- `mathematics-dot-products-and-matrix-multiplication`
- `mathematics-eigenvalues-and-eigenvectors`
- `mathematics-entropy-and-cross-entropy`
- `mathematics-expected-value-and-variance`
- `mathematics-exponents-and-logarithms`
- `mathematics-gradients-jacobians-and-hessians`
- `mathematics-hypothesis-testing-and-p-values`
- `mathematics-kl-divergence-and-mutual-information`
- `mathematics-limits-and-derivatives`
- `mathematics-maximum-likelihood-estimation`
- `mathematics-optimization`
- `mathematics-partial-derivatives-and-chain-rule`
- `mathematics-random-variables-and-probability-distributions`
- `mathematics-sampling-and-central-limit-theorem`
- `mathematics-scalars-vectors-matrices-and-tensors`
- `mathematics-summation-notation`
- `mathematics-svd`
- `mathematics-transpose-and-inverse`
- `mathematics-vector-spaces`
- `ml-foundations-ai-vs-ml-vs-dl`
- `ml-foundations-bias-variance-trade-off-and-regularization`
- `ml-foundations-features-labels-parameters-and-hyperparameters`
- `ml-foundations-generalization-overfitting-and-underfitting`
- `ml-foundations-ml-lifecycle-and-problem-framing`
- `ml-foundations-regression-classification-and-clustering`
- `ml-foundations-reinforcement-learning`
- `ml-foundations-self-supervised-learning`
- `ml-foundations-semi-supervised-learning`
- `ml-foundations-supervised-learning`
- `ml-foundations-traditional-programming-vs-ml`
- `ml-foundations-training-validation-and-testing`
- `ml-foundations-unsupervised-learning`
- `supervised-confusion-matrix-accuracy-and-specificity`
- `supervised-decision-thresholds`
- `supervised-gradient-descent`
- `supervised-k-nearest-neighbors`
- `supervised-logistic-regression-sigmoid-and-log-odds`
- `supervised-mae-mse-and-rmse`
- `supervised-maximum-likelihood-and-binary-cross-entropy`
- `supervised-multiclass-classification-and-softmax`
- `supervised-multiple-linear-regression-and-ordinary-least-squares`
- `supervised-naive-bayes`
- `supervised-perceptron`
- `supervised-polynomial-regression`
- `supervised-precision-recall-and-f1`
- `supervised-r-squared-and-adjusted-r-squared`
- `supervised-ridge-lasso-and-elasticnet`
- `supervised-roc-auc-and-pr-auc`
- `supervised-sgd-and-mini-batch-gradient-descent`
- `supervised-simple-linear-regression`
- `supervised-support-vector-machines-and-kernels`

### agent-04 — 33

- `ensembles-adaboost`
- `ensembles-bootstrap-sampling-and-bagging`
- `ensembles-catboost`
- `ensembles-decision-trees`
- `ensembles-entropy-gini-and-information-gain`
- `ensembles-gradient-boosting`
- `ensembles-lightgbm`
- `ensembles-random-forest-and-out-of-bag-evaluation`
- `ensembles-stacking-and-blending`
- `ensembles-tree-pruning`
- `ensembles-voting`
- `ensembles-xgboost`
- `evaluation-bayesian-optimization-and-optuna`
- `evaluation-calibration`
- `evaluation-class-imbalance-and-class-weights`
- `evaluation-cross-validation`
- `evaluation-grid-search-and-random-search`
- `evaluation-k-fold-and-stratified-k-fold`
- `evaluation-learning-curves-and-validation-curves`
- `evaluation-model-selection`
- `evaluation-threshold-tuning`
- `evaluation-time-series-validation`
- `evaluation-train-validation-test-splitting`
- `evaluation-undersampling-oversampling-and-smote`
- `unsupervised-dbscan`
- `unsupervised-distance-metrics`
- `unsupervised-elbow-method-and-silhouette-score`
- `unsupervised-gaussian-mixture-models`
- `unsupervised-hierarchical-clustering-and-dendrogram`
- `unsupervised-isolation-forest`
- `unsupervised-k-means`
- `unsupervised-local-outlier-factor`
- `unsupervised-one-class-svm`

## Validation and repository boundary

The final full Python suite passed **155 tests**, with one explicitly opt-in Docker
fixture skipped. Canonical validation and strict compilation passed for all 226
published lessons and 557 existing sidecar equations. The nine author MDX failures
are intake findings, not failures of the preserved canonical curriculum. See
[preparation validation receipt](../../content/curriculum/references/five-author-preparation-validation.json)
and the saved logs. Every original input archive and both source ZIPs were rehashed
after preparation. Git confirms canonical lessons, manifest/schema/prerequisites,
track mirrors, source overlays, existing interactions and all existing quality/
provenance ledgers are unchanged from cb67c60; 46e952a remains an ancestor.

An unrelated untracked `.authoring-inbox/agent-04` directory appeared in the worktree
during this task. It was neither modified nor included in this commit or the
189-delivery count; the explicit external inbox remains the audit authority.
