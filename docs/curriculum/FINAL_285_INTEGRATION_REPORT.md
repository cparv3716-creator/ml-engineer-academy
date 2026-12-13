# Final 285-lesson curriculum integration

Accepted staging content commit: `9f5c0edf1f2520efc6cdef2d7e319df36c4df6b0` on `codex/four-author-staging`.
Report date: 2026-12-13. This report is committed separately from the tested content. No push, merge into main or deployment was performed.

## Acceptance outcome

| Requirement | Observed result |
| --- | --- |
| Tracks / modules / unique lesson IDs | 18 / 54 / 285 |
| Published / planned / draft lessons | 285 / 0 / 0 |
| Missing published files / duplicate IDs | 0 / 0 |
| Broken prerequisites / cycles / self-dependencies | 0 / 0 / 0 |
| Invalid sidecars | 0 |
| Existing four-author lesson/sidecar pairs preserved byte-for-byte | 222 |
| Final ChatGPT 3 lessons accepted / rejected | 63 / 0 |
| Existing publications reconciled / newly published | 37 / 26 |

All canonical IDs, titles, paths, prerequisite lists and module/track relationships were retained. The only manifest changes from `69fc6e4` are the 26 planned-to-published statuses. Shared schemas and prerequisite metadata were not changed. All 285 frontmatter identities match the manifest. [Machine-readable inventory](../../content/curriculum/references/final-285-inventory.json) records every source and sidecar hash, package owner, module, prerequisite and execution count. [Validation summary](../../content/curriculum/references/final-285-validation.json) records the acceptance metrics.

## Package and reconciliation

Final source: `agent-03/ml-engineer-academy-chatgpt3-63-complete.zip` in the external author inbox, copied byte-identically from Downloads. SHA-256: `5f0eef8b8b3da65c19f857f205ae83e4641770eee858316fcb4334883539b6d6`. The safe reader inspected 711 archive members and matched 63 MDX files and 63 sidecars to the exact ownership: Mathematics 23, ML Foundations 13, Dimensionality 8, Supervised 19. No invented title corrections or quarantined oversized assets were needed. The original source ZIP and source-export ZIP remain intact.

Incoming explanations form the primary lesson text; reviewed earlier worked reasoning, objectives and regression programs are retained as clearly identified material. Existing incoming fence order is preserved; retained examples are appended and all references are source-bound. The 26 earlier absent lessons retain their original backend source material from `684bb2c` where applicable. [Per-lesson acceptance decisions](../../content/curriculum/references/chatgpt3-acceptance.json) include original/incoming/final hashes, exact execution IDs and reconciliation reasons. [File inventory](../../content/curriculum/references/final-285-file-inventory.json) lists the initial 206-file transaction and 204-file mobile amendment (206 unique curriculum paths); tooling, tests and evidence are additional Git changes.

Two reviewed source repairs were necessary: the MAE cases row delimiter was made unambiguous to KaTeX while preserving its subgradient interval; a literal dynamic math import was replaced with an explicit `expm1` import without changing calculations or expected output. Production mobile preflight then identified three oversized tables in distribution families, task-type comparisons and self-supervised objectives. Only those tables were rearranged vertically, preserving every original header/value in provenance. Their code and fence order remained unchanged; all 18 affected core checks were replayed.

The archive supplies no structured question-bank files. Its exercises, worked solutions and sidecar knowledge checks were retained. Existing stable assessment IDs were preserved; the 26 new lessons received the original source-bank questions. Execution records were moved into a separate final-author registry without recreating the earlier 222 lessons or changing their accepted receipts. Expected-output assertions remain independent of observed execution output. Intentional-error contracts remain validated.

## Validation evidence

| Check | Actual result | Evidence |
| --- | --- | --- |
| Curriculum suite, pinned isolated fixture enabled | 166 passed, zero skipped | [pytest](../../content/curriculum/references/final-285-pytest.log) |
| Frontend unit/component tests | 444 passed; one optional HTTP-simulation skip | [frontend tests](../../content/curriculum/references/final-285-frontend-tests.log) |
| TypeScript / ESLint | Passed / passed | [typecheck](../../content/curriculum/references/final-285-typecheck.log), [lint](../../content/curriculum/references/final-285-lint.log) |
| Production build | Passed, 322 pages | [build](../../content/curriculum/references/final-285-production-build.log) |
| Strict MDX / sidecar KaTeX | 285 lessons / 1,649 derivation steps passed | [compilation](../../content/curriculum/references/final-285-mdx.log) |
| Fresh final-author exact-output CPU checks | 348 passed across 63 lessons, including 127 retained fixtures | [execution receipts](../../content/curriculum/references/chatgpt3-execution.json) |
| Earlier source-bound exact-output CPU receipts | 1,234 preserved; total registry 1,582 | [earlier receipts](../../content/curriculum/references/four-author-execution.json) |
| Original author execution evidence | 222 records audited; zero source/fence/checksum binding issues | [evidence audit](../../content/curriculum/references/chatgpt3-execution-evidence-audit.json) |
| Production interaction regression tests | Seven passed | [E2E log](../../content/curriculum/references/final-285-e2e.log) |
| Representative desktop/mobile, light/dark | 44/44 sessions across 11 lessons; zero captured console errors | [combined browser results](final-285-browser/evidence/combined-results.json) |
| Imported-lesson mobile layout at 390px | 63/63 passed | [mobile preflight](final-285-browser/preflight/results.json) |
| Post-evidence integration/tracker replay | Six passed | [targeted replay](../../content/curriculum/references/final-285-post-evidence-tests.log) |

Author code was inspected before isolated execution. CPU runs used the existing immutable image `sha256:fbf3372fe7b75e5c1f5888116223c7154aa0ed773d20651f235420a75ab887fd`, network disabled, read-only root, non-root user, dropped capabilities and bounded resources. No author code ran in the host/API process. The fresh 348 checks are distinct from the retained 1,234 prior checks; neither implies certification of every optional program.

Both suites initially exposed a stale assumption that the live catalog must contain a planned lesson. The tests now use isolated planned-content fixtures and retain publication/path/security assertions. First-pass failure logs remain alongside final passing logs. A local PowerShell replay initially used a nonexistent `.venv` path; the actual Python replay then passed all six tests. Three nonfatal KaTeX warnings remain in the unchanged general-page/visualization build path; strict lesson/sidecar validation and browser KaTeX error-node checks passed. Eight whitespace warnings are restricted to exact raw command-log output; no unexpected source/JSON whitespace issues remain.

## Browser evidence and learning experience

The real production server used frontend engine snapshot `8d74ba5`. All 11 lessons were checked at desktop 1440px and mobile 390px, in light and dark themes. The original seven representative lessons were retained: Vector Spaces, Python introduction, Broadcasting and vectorization, Dot products and matrix multiplication, Simple Linear Regression, Backpropagation and chain rule, Model monitoring and drift. Confidence intervals, Training/validation/testing, PCA and Logistic Regression extend coverage of newly imported areas.

Scripted checks exercised rendered math, original-fence/line walkthrough placement and advancement, actual Python outputs, explanatory knowledge-check answers, supported experiment controls and page overflow. The seven regression tests also exercised Python editing/reset/state isolation/shared variables/stdin/stop/error handling and supported NumPy/Pandas/Matplotlib/scikit-learn packages, actual DuckDB SQL, native-code rejection and the registered assessment answer. Captures are actual browser screenshots, not generated mockups.

Initial parallel runs encountered Python package-load failures in nine sessions. The failed reports and screenshots are preserved under each viewport's `first-parallel-attempt-results.json` and `failed-package-loads/`. Serial retries cleared all nine without changing assertions or mocking execution. The combined report includes only source/sidecar-bound accepted sessions; intermediate failures are still inspectable. Desktop/mobile dark walkthrough screenshots were visually inspected for labels, intended highlighted lines, readable explanations/output and bounded code scrolling. Long code still needs horizontal scrolling on mobile. The earlier three wide-table captures remain under [preflight](final-285-browser/preflight/); the final read-only preflight confirms they no longer overflow.

Actual inspected screenshot pairs: [Backpropagation](final-285-browser/evidence/visual-review/02.jpg), [PCA](final-285-browser/evidence/visual-review/03.jpg), [Vector spaces](final-285-browser/evidence/visual-review/06.jpg), [Linear regression](final-285-browser/evidence/visual-review/11.jpg). Individual full-size captures and per-check details are linked in the combined results.

## Boundaries and preserved work

`69fc6e4` remains an ancestor of the tested commit. `0d9559761a025a87b1363260df03bd09b6a7f3e2` remains intact on the separate `codex/dsa-learning-studio` branch; it was not merged into this content branch. No frontend/backend source, public assets, root package configuration or DSA content was changed. Two existing frontend content tests were migrated to isolated planned-content fixtures. Unrelated pre-existing `.authoring-inbox/` remains untracked and unmodified.

[The all-285 quality tracker](../../content/curriculum/quality-integration-tracker.json) records 285 published/specialist-integrated/core-code-verified/sidecar-verified lessons, 250 authored mathematical walkthroughs and 285 code walkthroughs. It records only 11 browser-tested and accepted desktop/mobile lessons. Independent review, independent mathematical verification and teaching approval remain zero; author mathematical evidence and executable/static checks do not substitute for independent peer review. The 63 mobile layout checks are a separate narrower claim.

Three final-author optional examples remain uncertified: incoming and retained UMAP framework demonstrations, and a retained CLT demonstration lacking an exact-output registry baseline. The prior four-author optional/native/GPU/service boundaries remain unchanged. The package's 63 author mathematical-verification records are provenance, not independent certification. A model-monitoring-specific interactive preset remains a frontend capability gap; no unsupported preset was invented. There are 16 published and 21 planned project specifications, and 11 published and 16 planned assessment assemblies; those are separate from the fully published lesson catalog.

No remaining mandatory identity/publication/sidecar/compilation/test/build/browser acceptance blocker was observed in this scope. Optional runtimes, full-285 interactive browser coverage, independent peer review and coordinator release approval remain outside this acceptance.

## Recovery and handoff

See [integration workflow](CHATGPT3_INTEGRATION_WORKFLOW.md). External recovery journals remain in `C:/Users/hp/projects/ml-ea-authoring-inbox/_chatgpt3-candidates-v2/`: roll back `mobile-amendment-journal.json` first, then `apply-journal.json`, using the drift-safe importer recovery command. Original ZIPs, earlier branches, historical acceptance ledgers and previous report bodies remain preserved. Do not use a destructive Git reset for rollback. For sharing, both the tested content commit and this report-only commit must be reviewed; no release action is authorized by this report.

## Complete lesson inventory

Every row below is published. Source/sidecar hashes, prerequisite arrays and module IDs are in the machine-readable inventory. Rows owned by agent-03 are the 63 accepted reconciliations; all other rows retain their previous acceptance decisions unchanged.

| Lesson ID | Track | Author | Core checks | Final-round publication |
| --- | --- | --- | ---: | --- |
| `development-computer-fundamentals` | development | agent-01 | 5 | Preserved publication |
| `development-cpu-ram-storage-and-gpu` | development | agent-01 | 7 | Preserved publication |
| `development-operating-system-basics` | development | agent-01 | 3 | Preserved publication |
| `development-file-systems` | development | agent-01 | 7 | Preserved publication |
| `development-terminal-and-command-line` | development | agent-01 | 3 | Preserved publication |
| `development-vs-code` | development | agent-01 | 4 | Preserved publication |
| `development-python-installation` | development | agent-01 | 1 | Preserved publication |
| `development-jupyter` | development | agent-01 | 4 | Preserved publication |
| `development-google-colab` | development | agent-01 | 2 | Preserved publication |
| `development-git-and-github` | development | agent-01 | 3 | Preserved publication |
| `development-virtual-environments` | development | agent-01 | 2 | Preserved publication |
| `development-package-management` | development | agent-01 | 6 | Preserved publication |
| `python-python-introduction` | python | agent-01 | 10 | Preserved publication |
| `python-installation-and-environment-setup` | python | agent-01 | 1 | Preserved publication |
| `python-variables` | python | agent-01 | 4 | Preserved publication |
| `python-data-types-and-type-conversion` | python | agent-01 | 4 | Preserved publication |
| `python-operators` | python | agent-01 | 4 | Preserved publication |
| `python-conditions` | python | agent-01 | 5 | Preserved publication |
| `python-loops` | python | agent-01 | 5 | Preserved publication |
| `python-strings` | python | agent-01 | 5 | Preserved publication |
| `python-lists` | python | agent-01 | 5 | Preserved publication |
| `python-tuples` | python | agent-01 | 4 | Preserved publication |
| `python-sets` | python | agent-01 | 4 | Preserved publication |
| `python-dictionaries` | python | agent-01 | 4 | Preserved publication |
| `python-functions` | python | agent-01 | 5 | Preserved publication |
| `python-comprehensions` | python | agent-01 | 6 | Preserved publication |
| `python-basic-problem-solving` | python | agent-01 | 4 | Preserved publication |
| `python-lambda` | python | agent-01 | 5 | Preserved publication |
| `python-recursion` | python | agent-01 | 5 | Preserved publication |
| `python-oop-classes-and-objects` | python | agent-01 | 6 | Preserved publication |
| `python-inheritance-and-polymorphism` | python | agent-01 | 6 | Preserved publication |
| `python-encapsulation-and-abstraction` | python | agent-01 | 6 | Preserved publication |
| `python-modules-and-packages` | python | agent-01 | 4 | Preserved publication |
| `python-exception-handling` | python | agent-01 | 5 | Preserved publication |
| `python-file-handling-and-context-managers` | python | agent-01 | 5 | Preserved publication |
| `python-iterables-and-iterators` | python | agent-01 | 5 | Preserved publication |
| `python-generators` | python | agent-01 | 5 | Preserved publication |
| `python-decorators` | python | agent-01 | 7 | Preserved publication |
| `python-type-hints` | python | agent-01 | 6 | Preserved publication |
| `python-logging` | python | agent-01 | 7 | Preserved publication |
| `python-debugging` | python | agent-01 | 7 | Preserved publication |
| `python-unit-testing` | python | agent-01 | 7 | Preserved publication |
| `python-advanced-python-descriptors-and-concurrency` | python | agent-01 | 6 | Preserved publication |
| `data-tools-array-creation-dimensions-and-shape` | data-tools | agent-02 | 12 | Preserved publication |
| `data-tools-reshaping-indexing-and-slicing` | data-tools | agent-02 | 9 | Preserved publication |
| `data-tools-broadcasting-and-vectorization` | data-tools | agent-02 | 12 | Preserved publication |
| `data-tools-aggregation-and-matrix-operations` | data-tools | agent-02 | 8 | Preserved publication |
| `data-tools-random-operations-and-linear-algebra` | data-tools | agent-02 | 10 | Preserved publication |
| `data-tools-performance-comparisons` | data-tools | agent-02 | 7 | Preserved publication |
| `data-tools-series-dataframes-and-inspection` | data-tools | agent-02 | 11 | Preserved publication |
| `data-tools-csv-excel-json-and-sql-integration` | data-tools | agent-02 | 10 | Preserved publication |
| `data-tools-filtering-sorting-loc-and-iloc` | data-tools | agent-02 | 10 | Preserved publication |
| `data-tools-missing-values-and-duplicates` | data-tools | agent-02 | 9 | Preserved publication |
| `data-tools-groupby-apply-and-transform` | data-tools | agent-02 | 10 | Preserved publication |
| `data-tools-merge-join-and-concat` | data-tools | agent-02 | 8 | Preserved publication |
| `data-tools-pivot-tables-and-datetime-operations` | data-tools | agent-02 | 10 | Preserved publication |
| `data-tools-memory-optimization` | data-tools | agent-02 | 9 | Preserved publication |
| `data-tools-matplotlib` | data-tools | agent-02 | 3 | Preserved publication |
| `data-tools-seaborn` | data-tools | agent-02 | 3 | Preserved publication |
| `data-tools-plotly` | data-tools | agent-02 | 3 | Preserved publication |
| `data-tools-scipy` | data-tools | agent-02 | 8 | Preserved publication |
| `data-tools-statsmodels` | data-tools | agent-02 | 8 | Preserved publication |
| `data-tools-sympy` | data-tools | agent-02 | 9 | Preserved publication |
| `data-tools-scikit-learn` | data-tools | agent-02 | 9 | Preserved publication |
| `data-tools-joblib` | data-tools | agent-02 | 9 | Preserved publication |
| `data-tools-requests-and-apis` | data-tools | agent-02 | 9 | Preserved publication |
| `data-tools-beautifulsoup-and-web-scraping` | data-tools | agent-02 | 8 | Preserved publication |
| `data-tools-sqlalchemy` | data-tools | agent-02 | 9 | Preserved publication |
| `data-tools-csv-and-json` | data-tools | agent-02 | 9 | Preserved publication |
| `data-tools-excel-and-parquet` | data-tools | agent-02 | 8 | Preserved publication |
| `data-tools-sql` | data-tools | agent-02 | 10 | Preserved publication |
| `mathematics-basic-algebra-and-functions` | mathematics | agent-03 | 5 | Preserved publication |
| `mathematics-exponents-and-logarithms` | mathematics | agent-03 | 5 | Preserved publication |
| `mathematics-summation-notation` | mathematics | agent-03 | 5 | Preserved publication |
| `mathematics-scalars-vectors-matrices-and-tensors` | mathematics | agent-03 | 5 | Preserved publication |
| `mathematics-dot-products-and-matrix-multiplication` | mathematics | agent-03 | 10 | Preserved publication |
| `mathematics-transpose-and-inverse` | mathematics | agent-03 | 6 | Preserved publication |
| `mathematics-determinants-and-rank` | mathematics | agent-03 | 6 | Preserved publication |
| `mathematics-vector-spaces` | mathematics | agent-03 | 5 | Preserved publication |
| `mathematics-eigenvalues-and-eigenvectors` | mathematics | agent-03 | 5 | Preserved publication |
| `mathematics-svd` | mathematics | agent-03 | 5 | Preserved publication |
| `mathematics-limits-and-derivatives` | mathematics | agent-03 | 6 | Preserved publication |
| `mathematics-partial-derivatives-and-chain-rule` | mathematics | agent-03 | 5 | Preserved publication |
| `mathematics-gradients-jacobians-and-hessians` | mathematics | agent-03 | 5 | Preserved publication |
| `mathematics-optimization` | mathematics | agent-03 | 5 | Preserved publication |
| `mathematics-conditional-probability-and-bayes-theorem` | mathematics | agent-03 | 7 | Preserved publication |
| `mathematics-random-variables-and-probability-distributions` | mathematics | agent-03 | 6 | Preserved publication |
| `mathematics-expected-value-and-variance` | mathematics | agent-03 | 6 | Preserved publication |
| `mathematics-sampling-and-central-limit-theorem` | mathematics | agent-03 | 4 | Preserved publication |
| `mathematics-hypothesis-testing-and-p-values` | mathematics | agent-03 | 7 | Preserved publication |
| `mathematics-confidence-intervals` | mathematics | agent-03 | 6 | Preserved publication |
| `mathematics-maximum-likelihood-estimation` | mathematics | agent-03 | 6 | Preserved publication |
| `mathematics-entropy-and-cross-entropy` | mathematics | agent-03 | 7 | Preserved publication |
| `mathematics-kl-divergence-and-mutual-information` | mathematics | agent-03 | 6 | Preserved publication |
| `eda-data-types-and-dataset-understanding` | eda | agent-02 | 7 | Preserved publication |
| `eda-data-quality` | eda | agent-02 | 8 | Preserved publication |
| `eda-missing-data` | eda | agent-02 | 7 | Preserved publication |
| `eda-outliers-and-distribution-analysis` | eda | agent-02 | 7 | Preserved publication |
| `eda-univariate-analysis` | eda | agent-02 | 7 | Preserved publication |
| `eda-bivariate-analysis` | eda | agent-02 | 7 | Preserved publication |
| `eda-multivariate-analysis` | eda | agent-02 | 8 | Preserved publication |
| `eda-skewness-and-kurtosis` | eda | agent-02 | 7 | Preserved publication |
| `eda-correlation-and-covariance` | eda | agent-02 | 8 | Preserved publication |
| `eda-visualization` | eda | agent-02 | 4 | Preserved publication |
| `eda-data-leakage` | eda | agent-02 | 9 | Preserved publication |
| `eda-eda-reports` | eda | agent-02 | 7 | Preserved publication |
| `ml-foundations-ai-vs-ml-vs-dl` | ml-foundations | agent-03 | 6 | Preserved publication |
| `ml-foundations-traditional-programming-vs-ml` | ml-foundations | agent-03 | 6 | Preserved publication |
| `ml-foundations-supervised-learning` | ml-foundations | agent-03 | 6 | Preserved publication |
| `ml-foundations-unsupervised-learning` | ml-foundations | agent-03 | 6 | Preserved publication |
| `ml-foundations-semi-supervised-learning` | ml-foundations | agent-03 | 6 | Preserved publication |
| `ml-foundations-self-supervised-learning` | ml-foundations | agent-03 | 6 | Preserved publication |
| `ml-foundations-reinforcement-learning` | ml-foundations | agent-03 | 6 | Preserved publication |
| `ml-foundations-regression-classification-and-clustering` | ml-foundations | agent-03 | 6 | Preserved publication |
| `ml-foundations-features-labels-parameters-and-hyperparameters` | ml-foundations | agent-03 | 6 | Preserved publication |
| `ml-foundations-training-validation-and-testing` | ml-foundations | agent-03 | 7 | Preserved publication |
| `ml-foundations-generalization-overfitting-and-underfitting` | ml-foundations | agent-03 | 6 | Preserved publication |
| `ml-foundations-bias-variance-trade-off-and-regularization` | ml-foundations | agent-03 | 5 | Preserved publication |
| `ml-foundations-ml-lifecycle-and-problem-framing` | ml-foundations | agent-03 | 6 | Preserved publication |
| `preprocessing-mcar-mar-and-mnar` | preprocessing | agent-02 | 7 | Preserved publication |
| `preprocessing-mean-median-and-mode-imputation` | preprocessing | agent-02 | 8 | Preserved publication |
| `preprocessing-knn-and-iterative-imputation` | preprocessing | agent-02 | 7 | Preserved publication |
| `preprocessing-z-score-and-iqr-outlier-handling` | preprocessing | agent-02 | 7 | Preserved publication |
| `preprocessing-label-ordinal-and-one-hot-encoding` | preprocessing | agent-02 | 8 | Preserved publication |
| `preprocessing-target-encoding` | preprocessing | agent-02 | 5 | Preserved publication |
| `preprocessing-standardization-normalization-and-robust-scaling` | preprocessing | agent-02 | 8 | Preserved publication |
| `preprocessing-log-box-cox-and-yeo-johnson-transformations` | preprocessing | agent-02 | 7 | Preserved publication |
| `preprocessing-binning` | preprocessing | agent-02 | 8 | Preserved publication |
| `preprocessing-feature-creation-selection-and-extraction` | preprocessing | agent-02 | 9 | Preserved publication |
| `preprocessing-polynomial-and-interaction-features` | preprocessing | agent-02 | 8 | Preserved publication |
| `preprocessing-scikit-learn-pipelines` | preprocessing | agent-02 | 9 | Preserved publication |
| `dimensionality-curse-of-dimensionality` | dimensionality | agent-03 | 5 | Newly published |
| `dimensionality-feature-selection-vs-extraction` | dimensionality | agent-03 | 5 | Newly published |
| `dimensionality-pca-covariance-matrix-and-principal-components` | dimensionality | agent-03 | 5 | Newly published |
| `dimensionality-eigenvectors-eigenvalues-and-explained-variance` | dimensionality | agent-03 | 5 | Newly published |
| `dimensionality-svd` | dimensionality | agent-03 | 5 | Newly published |
| `dimensionality-lda` | dimensionality | agent-03 | 4 | Newly published |
| `dimensionality-t-sne` | dimensionality | agent-03 | 5 | Newly published |
| `dimensionality-umap` | dimensionality | agent-03 | 3 | Newly published |
| `supervised-simple-linear-regression` | supervised | agent-03 | 10 | Preserved publication |
| `supervised-multiple-linear-regression-and-ordinary-least-squares` | supervised | agent-03 | 5 | Newly published |
| `supervised-polynomial-regression` | supervised | agent-03 | 5 | Newly published |
| `supervised-ridge-lasso-and-elasticnet` | supervised | agent-03 | 5 | Newly published |
| `supervised-gradient-descent` | supervised | agent-03 | 5 | Newly published |
| `supervised-sgd-and-mini-batch-gradient-descent` | supervised | agent-03 | 5 | Newly published |
| `supervised-perceptron` | supervised | agent-03 | 5 | Newly published |
| `supervised-logistic-regression-sigmoid-and-log-odds` | supervised | agent-03 | 5 | Newly published |
| `supervised-maximum-likelihood-and-binary-cross-entropy` | supervised | agent-03 | 5 | Newly published |
| `supervised-multiclass-classification-and-softmax` | supervised | agent-03 | 5 | Newly published |
| `supervised-decision-thresholds` | supervised | agent-03 | 5 | Newly published |
| `supervised-k-nearest-neighbors` | supervised | agent-03 | 5 | Newly published |
| `supervised-support-vector-machines-and-kernels` | supervised | agent-03 | 5 | Newly published |
| `supervised-naive-bayes` | supervised | agent-03 | 5 | Newly published |
| `supervised-mae-mse-and-rmse` | supervised | agent-03 | 5 | Newly published |
| `supervised-r-squared-and-adjusted-r-squared` | supervised | agent-03 | 5 | Newly published |
| `supervised-confusion-matrix-accuracy-and-specificity` | supervised | agent-03 | 5 | Newly published |
| `supervised-precision-recall-and-f1` | supervised | agent-03 | 5 | Newly published |
| `supervised-roc-auc-and-pr-auc` | supervised | agent-03 | 5 | Newly published |
| `ensembles-decision-trees` | ensembles | agent-04 | 3 | Preserved publication |
| `ensembles-entropy-gini-and-information-gain` | ensembles | agent-04 | 3 | Preserved publication |
| `ensembles-tree-pruning` | ensembles | agent-04 | 3 | Preserved publication |
| `ensembles-voting` | ensembles | agent-04 | 3 | Preserved publication |
| `ensembles-bootstrap-sampling-and-bagging` | ensembles | agent-04 | 3 | Preserved publication |
| `ensembles-random-forest-and-out-of-bag-evaluation` | ensembles | agent-04 | 3 | Preserved publication |
| `ensembles-adaboost` | ensembles | agent-04 | 3 | Preserved publication |
| `ensembles-gradient-boosting` | ensembles | agent-04 | 3 | Preserved publication |
| `ensembles-stacking-and-blending` | ensembles | agent-04 | 3 | Preserved publication |
| `ensembles-xgboost` | ensembles | agent-04 | 1 | Preserved publication |
| `ensembles-lightgbm` | ensembles | agent-04 | 1 | Preserved publication |
| `ensembles-catboost` | ensembles | agent-04 | 1 | Preserved publication |
| `unsupervised-distance-metrics` | unsupervised | agent-04 | 3 | Preserved publication |
| `unsupervised-k-means` | unsupervised | agent-04 | 3 | Preserved publication |
| `unsupervised-elbow-method-and-silhouette-score` | unsupervised | agent-04 | 3 | Preserved publication |
| `unsupervised-hierarchical-clustering-and-dendrogram` | unsupervised | agent-04 | 3 | Preserved publication |
| `unsupervised-dbscan` | unsupervised | agent-04 | 3 | Preserved publication |
| `unsupervised-gaussian-mixture-models` | unsupervised | agent-04 | 3 | Preserved publication |
| `unsupervised-isolation-forest` | unsupervised | agent-04 | 3 | Preserved publication |
| `unsupervised-local-outlier-factor` | unsupervised | agent-04 | 3 | Preserved publication |
| `unsupervised-one-class-svm` | unsupervised | agent-04 | 3 | Preserved publication |
| `evaluation-train-validation-test-splitting` | evaluation | agent-04 | 3 | Preserved publication |
| `evaluation-k-fold-and-stratified-k-fold` | evaluation | agent-04 | 3 | Preserved publication |
| `evaluation-time-series-validation` | evaluation | agent-04 | 3 | Preserved publication |
| `evaluation-cross-validation` | evaluation | agent-04 | 3 | Preserved publication |
| `evaluation-learning-curves-and-validation-curves` | evaluation | agent-04 | 3 | Preserved publication |
| `evaluation-grid-search-and-random-search` | evaluation | agent-04 | 3 | Preserved publication |
| `evaluation-bayesian-optimization-and-optuna` | evaluation | agent-04 | 1 | Preserved publication |
| `evaluation-class-imbalance-and-class-weights` | evaluation | agent-04 | 3 | Preserved publication |
| `evaluation-undersampling-oversampling-and-smote` | evaluation | agent-04 | 3 | Preserved publication |
| `evaluation-threshold-tuning` | evaluation | agent-04 | 3 | Preserved publication |
| `evaluation-calibration` | evaluation | agent-04 | 3 | Preserved publication |
| `evaluation-model-selection` | evaluation | agent-04 | 3 | Preserved publication |
| `deep-learning-artificial-neurons-and-perceptrons` | deep-learning | agent-05 | 6 | Preserved publication |
| `deep-learning-neural-networks-and-forward-propagation` | deep-learning | agent-05 | 5 | Preserved publication |
| `deep-learning-backpropagation-and-chain-rule` | deep-learning | agent-05 | 10 | Preserved publication |
| `deep-learning-sigmoid-tanh-relu-leaky-relu-gelu-and-softmax` | deep-learning | agent-05 | 6 | Preserved publication |
| `deep-learning-loss-functions` | deep-learning | agent-05 | 5 | Preserved publication |
| `deep-learning-sgd-momentum-and-rmsprop` | deep-learning | agent-05 | 4 | Preserved publication |
| `deep-learning-adam-and-adamw` | deep-learning | agent-05 | 4 | Preserved publication |
| `deep-learning-weight-initialization` | deep-learning | agent-05 | 4 | Preserved publication |
| `deep-learning-dropout-and-regularization` | deep-learning | agent-05 | 4 | Preserved publication |
| `deep-learning-batch-normalization-and-layer-normalization` | deep-learning | agent-05 | 4 | Preserved publication |
| `deep-learning-pytorch` | deep-learning | agent-05 | 4 | Preserved publication |
| `deep-learning-tensorflow-and-keras` | deep-learning | agent-05 | 4 | Preserved publication |
| `deep-learning-cnn` | deep-learning | agent-05 | 4 | Preserved publication |
| `deep-learning-rnn` | deep-learning | agent-05 | 4 | Preserved publication |
| `deep-learning-lstm-and-gru` | deep-learning | agent-05 | 4 | Preserved publication |
| `deep-learning-attention` | deep-learning | agent-05 | 4 | Preserved publication |
| `deep-learning-transformers` | deep-learning | agent-05 | 3 | Preserved publication |
| `nlp-generative-text-preprocessing-stemming-and-lemmatization` | nlp-generative | agent-05 | 4 | Preserved publication |
| `nlp-generative-tokenization-and-n-grams` | nlp-generative | agent-05 | 6 | Preserved publication |
| `nlp-generative-bag-of-words-and-tf-idf` | nlp-generative | agent-05 | 6 | Preserved publication |
| `nlp-generative-word2vec-glove-and-embeddings` | nlp-generative | agent-05 | 4 | Preserved publication |
| `nlp-generative-text-classification-and-sentiment-analysis` | nlp-generative | agent-05 | 6 | Preserved publication |
| `nlp-generative-transformers-and-bert` | nlp-generative | agent-05 | 3 | Preserved publication |
| `nlp-generative-llm-fundamentals-and-tokenization` | nlp-generative | agent-05 | 6 | Preserved publication |
| `nlp-generative-attention-and-pretraining` | nlp-generative | agent-05 | 4 | Preserved publication |
| `nlp-generative-fine-tuning` | nlp-generative | agent-05 | 3 | Preserved publication |
| `nlp-generative-prompt-engineering` | nlp-generative | agent-05 | 6 | Preserved publication |
| `nlp-generative-semantic-search-and-vector-databases` | nlp-generative | agent-05 | 6 | Preserved publication |
| `nlp-generative-rag-architecture` | nlp-generative | agent-05 | 5 | Preserved publication |
| `nlp-generative-chunking-and-retrieval` | nlp-generative | agent-05 | 5 | Preserved publication |
| `nlp-generative-reranking` | nlp-generative | agent-05 | 4 | Preserved publication |
| `nlp-generative-rag-evaluation` | nlp-generative | agent-05 | 6 | Preserved publication |
| `nlp-generative-hallucinations-and-guardrails` | nlp-generative | agent-05 | 5 | Preserved publication |
| `nlp-generative-llm-deployment` | nlp-generative | agent-05 | 4 | Preserved publication |
| `specialized-image-processing-pixels-and-channels` | specialized | agent-05 | 5 | Preserved publication |
| `specialized-convolution-kernels-and-pooling` | specialized | agent-05 | 5 | Preserved publication |
| `specialized-cnn-classification` | specialized | agent-05 | 3 | Preserved publication |
| `specialized-object-detection` | specialized | agent-05 | 4 | Preserved publication |
| `specialized-segmentation` | specialized | agent-05 | 4 | Preserved publication |
| `specialized-transfer-learning` | specialized | agent-05 | 3 | Preserved publication |
| `specialized-trend-seasonality-and-stationarity` | specialized | agent-05 | 6 | Preserved publication |
| `specialized-autocorrelation-and-differencing` | specialized | agent-05 | 6 | Preserved publication |
| `specialized-lag-features` | specialized | agent-05 | 6 | Preserved publication |
| `specialized-arima-and-sarima` | specialized | agent-05 | 5 | Preserved publication |
| `specialized-forecasting-and-evaluation` | specialized | agent-05 | 6 | Preserved publication |
| `specialized-content-based-filtering` | specialized | agent-05 | 6 | Preserved publication |
| `specialized-collaborative-filtering-and-user-item-matrices` | specialized | agent-05 | 6 | Preserved publication |
| `specialized-similarity` | specialized | agent-05 | 6 | Preserved publication |
| `specialized-matrix-factorization` | specialized | agent-05 | 4 | Preserved publication |
| `specialized-ranking-metrics` | specialized | agent-05 | 6 | Preserved publication |
| `specialized-agent-environment-states-actions-and-rewards` | specialized | agent-05 | 4 | Preserved publication |
| `specialized-policies-and-mdp` | specialized | agent-05 | 5 | Preserved publication |
| `specialized-q-learning` | specialized | agent-05 | 5 | Preserved publication |
| `specialized-exploration-and-exploitation` | specialized | agent-05 | 5 | Preserved publication |
| `specialized-deep-q-networks` | specialized | agent-05 | 4 | Preserved publication |
| `software-engineering-data-structures` | software-engineering | agent-01 | 7 | Preserved publication |
| `software-engineering-algorithms-and-big-o` | software-engineering | agent-01 | 7 | Preserved publication |
| `software-engineering-git-and-github` | software-engineering | agent-01 | 3 | Preserved publication |
| `software-engineering-clean-code-and-project-architecture` | software-engineering | agent-01 | 6 | Preserved publication |
| `software-engineering-unit-tests-and-integration-tests` | software-engineering | agent-01 | 7 | Preserved publication |
| `software-engineering-apis-and-rest` | software-engineering | agent-01 | 6 | Preserved publication |
| `software-engineering-fastapi-and-pydantic` | software-engineering | agent-01 | 3 | Preserved publication |
| `software-engineering-logging-and-configuration` | software-engineering | agent-01 | 7 | Preserved publication |
| `software-engineering-dependency-management` | software-engineering | agent-01 | 3 | Preserved publication |
| `software-engineering-debugging` | software-engineering | agent-01 | 9 | Preserved publication |
| `mlops-ml-lifecycle-in-production` | mlops | agent-04 | 6 | Preserved publication |
| `mlops-model-serialization` | mlops | agent-04 | 6 | Preserved publication |
| `mlops-batch-inference-and-real-time-inference` | mlops | agent-04 | 7 | Preserved publication |
| `mlops-docker-and-containers` | mlops | agent-04 | 4 | Preserved publication |
| `mlops-mlflow-experiment-tracking-and-model-registry` | mlops | agent-04 | 5 | Preserved publication |
| `mlops-dvc-and-dataset-versioning` | mlops | agent-04 | 4 | Preserved publication |
| `mlops-ci-cd-and-deployment` | mlops | agent-04 | 5 | Preserved publication |
| `mlops-cloud-fundamentals-aws-azure-and-google-cloud` | mlops | agent-04 | 5 | Preserved publication |
| `mlops-workflow-orchestration-airflow-and-prefect` | mlops | agent-04 | 5 | Preserved publication |
| `mlops-model-monitoring-data-drift-and-concept-drift` | mlops | agent-04 | 12 | Preserved publication |
| `mlops-retraining` | mlops | agent-04 | 6 | Preserved publication |
| `mlops-logging-and-alerting` | mlops | agent-04 | 6 | Preserved publication |
| `mlops-model-rollback` | mlops | agent-04 | 6 | Preserved publication |
| `mlops-feature-stores` | mlops | agent-04 | 7 | Preserved publication |
| `mlops-ml-system-design-and-scalability` | mlops | agent-04 | 7 | Preserved publication |
| `mlops-security-and-responsible-ai` | mlops | agent-04 | 9 | Preserved publication |
| `portfolio-python-projects` | portfolio | agent-04 | 6 | Preserved publication |
| `portfolio-data-analysis-projects` | portfolio | agent-04 | 7 | Preserved publication |
| `portfolio-sql-projects` | portfolio | agent-04 | 7 | Preserved publication |
| `portfolio-regression-projects` | portfolio | agent-04 | 7 | Preserved publication |
| `portfolio-classification-projects` | portfolio | agent-04 | 7 | Preserved publication |
| `portfolio-clustering-projects` | portfolio | agent-04 | 8 | Preserved publication |
| `portfolio-nlp-projects` | portfolio | agent-04 | 7 | Preserved publication |
| `portfolio-deep-learning-projects` | portfolio | agent-04 | 7 | Preserved publication |
| `portfolio-time-series-projects` | portfolio | agent-04 | 8 | Preserved publication |
| `portfolio-production-ml-projects` | portfolio | agent-04 | 6 | Preserved publication |
| `portfolio-ml-system-design` | portfolio | agent-04 | 7 | Preserved publication |
| `portfolio-interview-questions` | portfolio | agent-04 | 10 | Preserved publication |
| `portfolio-resume-projects-and-github-portfolio` | portfolio | agent-04 | 6 | Preserved publication |


## Reproduce validation after reconciling GitHub main

The 2026-12-13 user instruction authorizes merging `origin/main` into the staging branch, pushing that branch and creating a PR. Earlier no-push statements above describe the original checkpoint. The separate [main reconciliation report](MAIN_SYNC_PUBLICATION_REPORT.md) records the new verification and preservation evidence.

From `C:/Users/hp/projects/ml-ea-int-curriculum` in PowerShell:

```powershell
$env:AUTHOR_TEST_IMAGE='mlea-curriculum-review@sha256:fbf3372fe7b75e5c1f5888116223c7154aa0ed773d20651f235420a75ab887fd'
python content/curriculum/scripts/validate.py
python -m pytest content/curriculum/tests -q
npm test
npm run typecheck
npm run lint
npm --prefix content/curriculum run check:mdx
npm run build
```

The strict MDX command also validates every sidecar derivation with strict KaTeX. Validation verifies all source-bound execution receipts; do not use host `--execute` for imported author code. The isolation test requires the explicit local image RepoDigest above. Optional HTTP simulation and heavyweight runtimes are separately qualified.

After a successful production build, start the production server in another terminal, then run:

```powershell
npm run start -- --hostname 127.0.0.1 --port 3229
# In a second terminal:
npx playwright test --config docs/curriculum/final-285-browser/playwright.config.ts
node docs/curriculum/main-sync-browser/run-acceptance.cjs C:/Users/hp/projects/ml-ea-int-curriculum http://127.0.0.1:3229 docs/curriculum/main-sync-browser/evidence
```

The new browser evidence directory is separate from the historical final-author evidence. The harness's accepted state covers its explicitly recorded scripted checks, not independent academic approval or execution of all optional code.


For bounded parallel replay, `VIEWPORT_FILTER` accepts `desktop-light`, `desktop-dark`, `mobile-light` or `mobile-dark`. Use a distinct output subdirectory per viewport, at most two active processes, and validate the union as 44 unique source/sidecar-bound sessions. The reconciliation retained a completed serial checkpoint before splitting viewport work; no in-flight session was counted as passing.
