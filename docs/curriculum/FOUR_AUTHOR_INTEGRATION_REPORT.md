> Historical checkpoint preserved. Current acceptance: [Final 285-lesson integration report](FINAL_285_INTEGRATION_REPORT.md).

# Four-author integration report

Tested staging content commit: **`e7c9e326266326ec6f961d1a3c8049d1fc1fbd59`** (`e7c9e32`). Branch: **`codex/four-author-staging`**. Date: 2026-12-10.

The four final author packages are reconciled into website-ready staging: **222 accepted lesson IDs; zero primary lessons rejected**. The catalog contains **18 tracks, 54 modules and 285 entries: 259 published, 26 planned**. Exactly 33 newly published entries are ChatGPT 4's Ensembles (12), Unsupervised (9) and Evaluation (12) lessons. ChatGPT 3's 63 original lesson sources remain unchanged, including the absence of its 26 planned files. Its partial package was not imported. The full curriculum release remains pending its final consolidated 63-lesson delivery.

No push, main merge, deployment or backend infrastructure change was performed. Preparation commit `8f30591`, original upgrades at `46e952a`, earlier branches, archives and provenance remain preserved in history. The unrelated untracked `.authoring-inbox/` directory was left untouched.

## Final packages and ownership

| Author | Actual unique lesson IDs | Accepted | Selected SHA-256 |
|---|---:|---:|---|
| agent-01 | 53 | 53 | `dc2262183e50c1417c6382f3a034fd75daaf339ce170be638c25ac4e3f863ee4` |
| agent-02 | 52 | 52 | `e1ea89fb199762f92a4abefc771f901738dfdb0067c64fcee103b51e4bd877ed` |
| agent-04 | 62 | 62 | `fb3608dcb57eefca59ece75e07ca9ce62f7d146d42b897c284eab3fd18a6870d` |
| agent-05 | 55 | 55 | `a7638cadae03a98d41f23add708ec453f50e37d9a58d59475bc93229154eb0a4` |

ChatGPT 4's final archive is `ML_Engineer_Academy_ChatGPT4_Complete_62_Lessons.zip`, found in `C:/Users/hp/Downloads` and copied byte-for-byte to `C:/Users/hp/projects/ml-ea-authoring-inbox/agent-04/`. Its older 29-lesson delivery and separate 33-lesson backend source archive remain preserved and excluded as completed deliveries. Six inbox archives were hashed: four selected final archives have distinct hashes, so there was no duplicate processing. The Downloads original and inbox copy share the same hash.

See [package inventory](../../content/curriculum/references/four-author-package-inventory.json), [per-lesson decisions and provenance](../../content/curriculum/references/four-author-acceptance.json), and [exact content file inventory](../../content/curriculum/references/four-author-file-inventory.json).

## Reconciliation decisions

The import retained actual manifest IDs, canonical titles for the 222 selected lessons, existing prerequisites and module/track relationships. Only 33 planned statuses changed; schema/version and prerequisite graph did not change. All 222 lessons use canonical `lessons/<track>/<id>.mdx` and `interactions/<id>.json` paths. Matching source overlays protect them against legacy regeneration.

Incoming teaching text is the primary source, supplemented by the earlier worked derivations, numerical examples and assumptions in 189 previously published lessons. In total, 483 original regression fences were retained/appended; 467 portable core fixtures retain their earlier identities. Original incoming fence order is preserved. Seven unsupported read-only fence labels were mapped to `text` with their original language recorded; code bodies did not change. One explicit code repair normalizes a rounded bias's signed zero for display only, leaving Backpropagation training and gradients unchanged.

The earlier nine MDX blockers and eight range issues were rechecked rather than assumed. Prose-only escaping repairs literal braces, comparison syntax and `<UNK>` without permitting executable MDX. All 222 candidates now pass strict static compilation and the frontend's own sidecar validator. Authored walkthroughs were retained; uncovered source context was explained and all meaningful Python lines have walkthrough coverage. Only the 42 confirmed experiment presets are accepted.

The 122 previously flagged execution records were treated as reconciliation inputs, not accepted as passing evidence. Expected values were preserved; trailing-newline framing was reconciled explicitly against pre-existing captures. Two intentional errors have exact type/message contracts. Every accepted portable core check was independently replayed inside a nonroot, network-free, resource-limited Docker guest, with fresh interpreters and no host mounts. No incoming author code ran on the host or in the API process.

The first pass checked 1,236 examples: 216 lessons passed and six required review. Three lessons needed the canonical synthetic CSV fixture in the guest; two benchmarks printed hardware-dependent timings; Backpropagation printed `-0.0` instead of `0.0`. Fixture replay, explicit benchmark qualification and the display-only signed-zero repair produced **1,234 final passing core checks across all 222 lessons**. The two timing programs remain available as optional observations: their numerical-equivalence outputs passed, while their exact timings are not portable certifications. Initial failed results are preserved in [first-pass findings](../../content/curriculum/references/four-author-first-pass-findings.json).

There are **140 optional examples outside portable exact-output certification**, including the two observed timing benchmarks. Native frameworks, GPUs, external models/services, installation and missing capture-context examples remain explicitly qualified. Five oversized executable Plotly HTML evidence assets remain quarantined in the original ZIP; none was imported or rendered. Required examples and references do not depend on those HTML assets.

Question-bank IDs and assessment assemblies were retained. Backend questions from `684bb2c` were added only for the 33 newly published ChatGPT 4 lessons. Browser review exposed one existing mismatch: `backprop-coding` described squared error while its existing deterministic checker used sigmoid/BCE. Its stable ID now has matching instructions and a stable-sigmoid worked solution; the actual registered answer passes the browser checker. The retained MSE MCQ now names its loss explicitly, and the earlier MSE worked lab remains in the lesson.

The initial content transaction applied 685 files; the reviewed mobile/assessment amendment touched nine, including two additional question banks: **687 unique content paths** in total. These include 222 lessons, 222 sidecars, 222 source overlays, synchronized registries and publication mirrors. Earlier source versions remain in Git. All ChatGPT 3 source hashes, original archives, existing projects and backend files were preserved.

## Actual validation

| Check | Observed result |
|---|---|
| Identity/schema/paths/prerequisites/track mirrors | Passed: 18 tracks, 54 modules, 285 unique lesson IDs; only 33 approved status changes |
| Strict static MDX and display-mode KaTeX | 259 published lessons, zero editorial drafts; 1,206 sidecar derivation steps passed |
| Frontend sidecar contract | All 222 imported lessons passed exact fields, limits, presets, original fence indices and inclusive line ranges |
| Isolated Python checks | 1,234/1,234 final portable core examples passed across 222 lessons; exact stdout/error comparisons |
| Curriculum suite | 161 passed, one opt-in Docker test skipped in the full run; that test subsequently passed separately against the pinned RepoDigest |
| Generic importer isolation supplement | One passed: actual container stdout and intentional-error contracts |
| Frontend unit/component suite | 417 passed, one optional HTTP-simulation test skipped because no simulation origin was configured |
| TypeScript and ESLint | Passed |
| Production build | Passed; 296 pages generated |
| Production interaction regressions | Seven passed in 2.7 minutes |
| Representative browser acceptance | 28/28 final sessions passed; seven lessons × desktop/mobile × light/dark; zero console errors |
| Source/overlay regeneration protection | Passed; immutable accepted snapshots and excluded-source hashes checked; legacy writers fail safely |
| Whitespace review | 47 retained exact code/output/raw-log warnings; zero unexpected prose issues |

The production interaction tests exercise real Python editing/reset, independent/shared namespaces, stdin, intentional errors, stop, NumPy/Pandas/Matplotlib/scikit-learn output, actual DuckDB SQL, native-code rejection, all 42 registered experiment controls, mobile themes, authored answers and assessment IDs. Network/execution outputs were not mocked. The generic isolation supplement uses the unchanged RepoDigest guard. The committed environment records Python 3.12.16 and immutable local image ID `sha256:fbf3372fe7b75e5c1f5888116223c7154aa0ed773d20651f235420a75ab887fd`.

The first frontend run found a stale Backpropagation fallback test. Browser regressions then exposed stale single-block/zero-fence selectors and a test paste/indentation problem; tests now resolve actual authored references, answers and intended cells, and use a real paste after restoring editor focus. Initial failures are retained in logs. A dependency junction initially failed Turbopack resolution, and a misplaced preserved backup caused typecheck memory exhaustion. A lockfile-exact local install and corrected ignored backup placement resolved both; root configuration/dependency manifests were not changed. The final build passes. Three nonfatal KaTeX warnings were emitted by the existing page/visualization rendering path; strict display-mode checks on all lesson/sidecar math pass, and the browser sessions have no KaTeX error nodes or console errors.

See [machine-readable acceptance results](../../content/curriculum/references/four-author-validation.json), [execution receipts](../../content/curriculum/references/four-author-execution.json), [environment](../../content/curriculum/references/four-author-environment.json), and the `four-author-*.log` files under `content/curriculum/references/`. Published banks contain 540 exercises and 275 quiz questions; 11 assessment assemblies are published and 16 remain planned. The existing project index retains 16 published and 21 planned projects; this integration does not represent planned project solutions as complete.

## Browser findings and screenshots

| Lesson | Desktop light/dark | Mobile light/dark | Teaching/layout observations |
|---|---|---|---|
| Vector Spaces | Passed | Passed | Basis/coordinate derivation, code and vector controls work; original ChatGPT 3 source retained |
| Python introduction | Passed | Passed | Clear source/interpreter distinction; actual output, walkthrough and feedback work |
| Broadcasting and vectorization | Passed | Passed | Shapes, feature centering, silent broadcasting bugs and controls are explicit |
| Dot products and matrix multiplication | Passed | Passed | Projection reasoning and matrix controls work; original ChatGPT 3 source retained |
| Linear Regression | Passed | Passed | Inline/display math, code fences and regression controls survive the full rendering pipeline; original ChatGPT 3 source retained |
| Backpropagation and chain rule | Passed | Passed | Forward values, gradients and update output agree; 15-step first derivation, hidden-layer reasoning and 11 code walkthroughs render |
| Model monitoring and drift | Passed | Passed after repair | First pass overflowed to 468 px at a 390 px viewport; five tables now use vertical cases with every value retained; retest document width is 390 px |

There are **120 actual PNG captures**, plus seven labelled contact sheets composed from those captures. Intro/math captures were visually inspected for readable layout and rendering in both themes; this is not a complete cross-browser, accessibility or independent teaching certification. Code and equations can scroll within their own blocks. Natural topic headings remain in place; the frontend's older learning-stage shortcut vocabulary recognizes fewer headings than its full section navigation. A monitoring-specific registered experiment remains unavailable; its generic selector is not counted as a drift experiment.

- [Final 28-session evidence](four-author-browser/evidence/results.json) and [preserved first attempt](four-author-browser/evidence/first-attempt-results.json).
- [Visual review evidence](four-author-browser/evidence/visual-review.json).
- [Backpropagation inspected captures](four-author-browser/evidence/review-contact-sheets/deep-learning-backpropagation-and-chain-rule.jpg).
- [Monitoring before, mobile](four-author-browser/evidence/mlops-model-monitoring-data-drift-and-concept-drift-mobile-light.png) and [after, mobile](four-author-browser/evidence/monitoring-retry/mlops-model-monitoring-data-drift-and-concept-drift-mobile-light.png).
- [Monitoring inspected captures](four-author-browser/evidence/review-contact-sheets/mlops-model-monitoring-data-drift-and-concept-drift.jpg).

## Quality states and remaining limits

The [all-285 tracker](../../content/curriculum/quality-integration-tracker.json) distinguishes **222 specialist-integrated lessons, 259 source/code/sidecar-verified lessons and seven browser-tested lessons**. The 37 unchanged ChatGPT 3 publications retain their source-bound prior execution receipts; this session's fresh core replay covers the 222 imports. Authored mathematical walkthroughs exist for 224 lessons and code walkthroughs for 259. Independent teaching approval and independent mathematical signoff are **pending**, not manufactured from syntax compilation, author claims or successful execution. The original 226-upgrade quality tracker remains a historical checkpoint.

No blocking identity, static compilation, core execution, build or representative browser defect remains in this staging set. Limits are the 26 planned ChatGPT 3 lessons, its pending final 63-lesson package, optional native/GPU/service environments, quarantined HTML evidence, browser coverage beyond the seven representatives, and independent educational signoff. No cloud deployment, paid model/API or optional heavy training run is claimed.

## Recovery and next integration

The [workflow](FOUR_AUTHOR_IMPORT_WORKFLOW.md) documents dry-run, exact ownership, comparisons, immutable receipts and drift-safe rollback. External recovery journals are retained under `C:/Users/hp/projects/ml-ea-authoring-inbox/_four-author-candidates-v4/`. To undo the staged import explicitly, roll back `mobile-assessment-amendment-journal.json` **before** `apply-journal.json`. Each refuses intervening changes; never reset away work.

Keep this branch local and unmerged. When ChatGPT 3's complete 63-lesson package arrives, verify exact ownership and source hashes, reconcile against its untouched 37 publications and 26 absent planned paths, then run the same safety, execution, mathematical, assessment, build and browser gates. Prepare the complete release only after that coordinated acceptance and explicit release approval. Do not import its partial package.

## Complete 222-lesson acceptance inventory

All entries below are accepted with preserved canonical identity/prerequisites, passing strict sidecar/static checks and source-bound core execution. Optional counts refer to examples excluded from portable exact-output certification. Full hashes, original/accepted comparisons and detailed runtime reasons are in the per-lesson JSON ledger.

| Author | Actual lesson ID | Core checks | Optional | Publication |
|---|---|---:|---:|---|
| agent-01 | [development-computer-fundamentals](../../content/curriculum/lessons/development/development-computer-fundamentals.mdx) | 5 | 1 | preserved published |
| agent-01 | [development-cpu-ram-storage-and-gpu](../../content/curriculum/lessons/development/development-cpu-ram-storage-and-gpu.mdx) | 7 | 0 | preserved published |
| agent-01 | [development-file-systems](../../content/curriculum/lessons/development/development-file-systems.mdx) | 7 | 0 | preserved published |
| agent-01 | [development-git-and-github](../../content/curriculum/lessons/development/development-git-and-github.mdx) | 3 | 3 | preserved published |
| agent-01 | [development-google-colab](../../content/curriculum/lessons/development/development-google-colab.mdx) | 2 | 4 | preserved published |
| agent-01 | [development-jupyter](../../content/curriculum/lessons/development/development-jupyter.mdx) | 4 | 2 | preserved published |
| agent-01 | [development-operating-system-basics](../../content/curriculum/lessons/development/development-operating-system-basics.mdx) | 3 | 4 | preserved published |
| agent-01 | [development-package-management](../../content/curriculum/lessons/development/development-package-management.mdx) | 6 | 0 | preserved published |
| agent-01 | [development-python-installation](../../content/curriculum/lessons/development/development-python-installation.mdx) | 1 | 5 | preserved published |
| agent-01 | [development-terminal-and-command-line](../../content/curriculum/lessons/development/development-terminal-and-command-line.mdx) | 3 | 3 | preserved published |
| agent-01 | [development-virtual-environments](../../content/curriculum/lessons/development/development-virtual-environments.mdx) | 2 | 3 | preserved published |
| agent-01 | [development-vs-code](../../content/curriculum/lessons/development/development-vs-code.mdx) | 4 | 2 | preserved published |
| agent-01 | [python-advanced-python-descriptors-and-concurrency](../../content/curriculum/lessons/python/python-advanced-python-descriptors-and-concurrency.mdx) | 6 | 1 | preserved published |
| agent-01 | [python-basic-problem-solving](../../content/curriculum/lessons/python/python-basic-problem-solving.mdx) | 4 | 0 | preserved published |
| agent-01 | [python-comprehensions](../../content/curriculum/lessons/python/python-comprehensions.mdx) | 6 | 0 | preserved published |
| agent-01 | [python-conditions](../../content/curriculum/lessons/python/python-conditions.mdx) | 5 | 0 | preserved published |
| agent-01 | [python-data-types-and-type-conversion](../../content/curriculum/lessons/python/python-data-types-and-type-conversion.mdx) | 4 | 0 | preserved published |
| agent-01 | [python-debugging](../../content/curriculum/lessons/python/python-debugging.mdx) | 7 | 0 | preserved published |
| agent-01 | [python-decorators](../../content/curriculum/lessons/python/python-decorators.mdx) | 7 | 0 | preserved published |
| agent-01 | [python-dictionaries](../../content/curriculum/lessons/python/python-dictionaries.mdx) | 4 | 0 | preserved published |
| agent-01 | [python-encapsulation-and-abstraction](../../content/curriculum/lessons/python/python-encapsulation-and-abstraction.mdx) | 6 | 0 | preserved published |
| agent-01 | [python-exception-handling](../../content/curriculum/lessons/python/python-exception-handling.mdx) | 5 | 0 | preserved published |
| agent-01 | [python-file-handling-and-context-managers](../../content/curriculum/lessons/python/python-file-handling-and-context-managers.mdx) | 5 | 0 | preserved published |
| agent-01 | [python-functions](../../content/curriculum/lessons/python/python-functions.mdx) | 5 | 0 | preserved published |
| agent-01 | [python-generators](../../content/curriculum/lessons/python/python-generators.mdx) | 5 | 0 | preserved published |
| agent-01 | [python-inheritance-and-polymorphism](../../content/curriculum/lessons/python/python-inheritance-and-polymorphism.mdx) | 6 | 0 | preserved published |
| agent-01 | [python-installation-and-environment-setup](../../content/curriculum/lessons/python/python-installation-and-environment-setup.mdx) | 1 | 1 | preserved published |
| agent-01 | [python-iterables-and-iterators](../../content/curriculum/lessons/python/python-iterables-and-iterators.mdx) | 5 | 0 | preserved published |
| agent-01 | [python-lambda](../../content/curriculum/lessons/python/python-lambda.mdx) | 5 | 0 | preserved published |
| agent-01 | [python-lists](../../content/curriculum/lessons/python/python-lists.mdx) | 5 | 0 | preserved published |
| agent-01 | [python-logging](../../content/curriculum/lessons/python/python-logging.mdx) | 7 | 0 | preserved published |
| agent-01 | [python-loops](../../content/curriculum/lessons/python/python-loops.mdx) | 5 | 0 | preserved published |
| agent-01 | [python-modules-and-packages](../../content/curriculum/lessons/python/python-modules-and-packages.mdx) | 4 | 1 | preserved published |
| agent-01 | [python-oop-classes-and-objects](../../content/curriculum/lessons/python/python-oop-classes-and-objects.mdx) | 6 | 0 | preserved published |
| agent-01 | [python-operators](../../content/curriculum/lessons/python/python-operators.mdx) | 4 | 0 | preserved published |
| agent-01 | [python-python-introduction](../../content/curriculum/lessons/python/python-python-introduction.mdx) | 10 | 0 | preserved published |
| agent-01 | [python-recursion](../../content/curriculum/lessons/python/python-recursion.mdx) | 5 | 0 | preserved published |
| agent-01 | [python-sets](../../content/curriculum/lessons/python/python-sets.mdx) | 4 | 0 | preserved published |
| agent-01 | [python-strings](../../content/curriculum/lessons/python/python-strings.mdx) | 5 | 0 | preserved published |
| agent-01 | [python-tuples](../../content/curriculum/lessons/python/python-tuples.mdx) | 4 | 0 | preserved published |
| agent-01 | [python-type-hints](../../content/curriculum/lessons/python/python-type-hints.mdx) | 6 | 0 | preserved published |
| agent-01 | [python-unit-testing](../../content/curriculum/lessons/python/python-unit-testing.mdx) | 7 | 1 | preserved published |
| agent-01 | [python-variables](../../content/curriculum/lessons/python/python-variables.mdx) | 4 | 0 | preserved published |
| agent-01 | [software-engineering-algorithms-and-big-o](../../content/curriculum/lessons/software-engineering/software-engineering-algorithms-and-big-o.mdx) | 7 | 0 | preserved published |
| agent-01 | [software-engineering-apis-and-rest](../../content/curriculum/lessons/software-engineering/software-engineering-apis-and-rest.mdx) | 6 | 0 | preserved published |
| agent-01 | [software-engineering-clean-code-and-project-architecture](../../content/curriculum/lessons/software-engineering/software-engineering-clean-code-and-project-architecture.mdx) | 6 | 0 | preserved published |
| agent-01 | [software-engineering-data-structures](../../content/curriculum/lessons/software-engineering/software-engineering-data-structures.mdx) | 7 | 0 | preserved published |
| agent-01 | [software-engineering-debugging](../../content/curriculum/lessons/software-engineering/software-engineering-debugging.mdx) | 9 | 0 | preserved published |
| agent-01 | [software-engineering-dependency-management](../../content/curriculum/lessons/software-engineering/software-engineering-dependency-management.mdx) | 3 | 2 | preserved published |
| agent-01 | [software-engineering-fastapi-and-pydantic](../../content/curriculum/lessons/software-engineering/software-engineering-fastapi-and-pydantic.mdx) | 3 | 3 | preserved published |
| agent-01 | [software-engineering-git-and-github](../../content/curriculum/lessons/software-engineering/software-engineering-git-and-github.mdx) | 3 | 1 | preserved published |
| agent-01 | [software-engineering-logging-and-configuration](../../content/curriculum/lessons/software-engineering/software-engineering-logging-and-configuration.mdx) | 7 | 0 | preserved published |
| agent-01 | [software-engineering-unit-tests-and-integration-tests](../../content/curriculum/lessons/software-engineering/software-engineering-unit-tests-and-integration-tests.mdx) | 7 | 0 | preserved published |
| agent-02 | [data-tools-aggregation-and-matrix-operations](../../content/curriculum/lessons/data-tools/data-tools-aggregation-and-matrix-operations.mdx) | 8 | 0 | preserved published |
| agent-02 | [data-tools-array-creation-dimensions-and-shape](../../content/curriculum/lessons/data-tools/data-tools-array-creation-dimensions-and-shape.mdx) | 12 | 0 | preserved published |
| agent-02 | [data-tools-beautifulsoup-and-web-scraping](../../content/curriculum/lessons/data-tools/data-tools-beautifulsoup-and-web-scraping.mdx) | 8 | 0 | preserved published |
| agent-02 | [data-tools-broadcasting-and-vectorization](../../content/curriculum/lessons/data-tools/data-tools-broadcasting-and-vectorization.mdx) | 12 | 1 | preserved published |
| agent-02 | [data-tools-csv-and-json](../../content/curriculum/lessons/data-tools/data-tools-csv-and-json.mdx) | 9 | 0 | preserved published |
| agent-02 | [data-tools-csv-excel-json-and-sql-integration](../../content/curriculum/lessons/data-tools/data-tools-csv-excel-json-and-sql-integration.mdx) | 10 | 0 | preserved published |
| agent-02 | [data-tools-excel-and-parquet](../../content/curriculum/lessons/data-tools/data-tools-excel-and-parquet.mdx) | 8 | 0 | preserved published |
| agent-02 | [data-tools-filtering-sorting-loc-and-iloc](../../content/curriculum/lessons/data-tools/data-tools-filtering-sorting-loc-and-iloc.mdx) | 10 | 0 | preserved published |
| agent-02 | [data-tools-groupby-apply-and-transform](../../content/curriculum/lessons/data-tools/data-tools-groupby-apply-and-transform.mdx) | 10 | 0 | preserved published |
| agent-02 | [data-tools-joblib](../../content/curriculum/lessons/data-tools/data-tools-joblib.mdx) | 9 | 0 | preserved published |
| agent-02 | [data-tools-matplotlib](../../content/curriculum/lessons/data-tools/data-tools-matplotlib.mdx) | 3 | 5 | preserved published |
| agent-02 | [data-tools-memory-optimization](../../content/curriculum/lessons/data-tools/data-tools-memory-optimization.mdx) | 9 | 0 | preserved published |
| agent-02 | [data-tools-merge-join-and-concat](../../content/curriculum/lessons/data-tools/data-tools-merge-join-and-concat.mdx) | 8 | 0 | preserved published |
| agent-02 | [data-tools-missing-values-and-duplicates](../../content/curriculum/lessons/data-tools/data-tools-missing-values-and-duplicates.mdx) | 9 | 0 | preserved published |
| agent-02 | [data-tools-performance-comparisons](../../content/curriculum/lessons/data-tools/data-tools-performance-comparisons.mdx) | 7 | 1 | preserved published |
| agent-02 | [data-tools-pivot-tables-and-datetime-operations](../../content/curriculum/lessons/data-tools/data-tools-pivot-tables-and-datetime-operations.mdx) | 10 | 0 | preserved published |
| agent-02 | [data-tools-plotly](../../content/curriculum/lessons/data-tools/data-tools-plotly.mdx) | 3 | 5 | preserved published |
| agent-02 | [data-tools-random-operations-and-linear-algebra](../../content/curriculum/lessons/data-tools/data-tools-random-operations-and-linear-algebra.mdx) | 10 | 0 | preserved published |
| agent-02 | [data-tools-requests-and-apis](../../content/curriculum/lessons/data-tools/data-tools-requests-and-apis.mdx) | 9 | 0 | preserved published |
| agent-02 | [data-tools-reshaping-indexing-and-slicing](../../content/curriculum/lessons/data-tools/data-tools-reshaping-indexing-and-slicing.mdx) | 9 | 0 | preserved published |
| agent-02 | [data-tools-scikit-learn](../../content/curriculum/lessons/data-tools/data-tools-scikit-learn.mdx) | 9 | 0 | preserved published |
| agent-02 | [data-tools-scipy](../../content/curriculum/lessons/data-tools/data-tools-scipy.mdx) | 8 | 1 | preserved published |
| agent-02 | [data-tools-seaborn](../../content/curriculum/lessons/data-tools/data-tools-seaborn.mdx) | 3 | 5 | preserved published |
| agent-02 | [data-tools-series-dataframes-and-inspection](../../content/curriculum/lessons/data-tools/data-tools-series-dataframes-and-inspection.mdx) | 11 | 0 | preserved published |
| agent-02 | [data-tools-sql](../../content/curriculum/lessons/data-tools/data-tools-sql.mdx) | 10 | 0 | preserved published |
| agent-02 | [data-tools-sqlalchemy](../../content/curriculum/lessons/data-tools/data-tools-sqlalchemy.mdx) | 9 | 0 | preserved published |
| agent-02 | [data-tools-statsmodels](../../content/curriculum/lessons/data-tools/data-tools-statsmodels.mdx) | 8 | 1 | preserved published |
| agent-02 | [data-tools-sympy](../../content/curriculum/lessons/data-tools/data-tools-sympy.mdx) | 9 | 0 | preserved published |
| agent-02 | [eda-bivariate-analysis](../../content/curriculum/lessons/eda/eda-bivariate-analysis.mdx) | 7 | 3 | preserved published |
| agent-02 | [eda-correlation-and-covariance](../../content/curriculum/lessons/eda/eda-correlation-and-covariance.mdx) | 8 | 1 | preserved published |
| agent-02 | [eda-data-leakage](../../content/curriculum/lessons/eda/eda-data-leakage.mdx) | 9 | 0 | preserved published |
| agent-02 | [eda-data-quality](../../content/curriculum/lessons/eda/eda-data-quality.mdx) | 8 | 0 | preserved published |
| agent-02 | [eda-data-types-and-dataset-understanding](../../content/curriculum/lessons/eda/eda-data-types-and-dataset-understanding.mdx) | 7 | 0 | preserved published |
| agent-02 | [eda-eda-reports](../../content/curriculum/lessons/eda/eda-eda-reports.mdx) | 7 | 1 | preserved published |
| agent-02 | [eda-missing-data](../../content/curriculum/lessons/eda/eda-missing-data.mdx) | 7 | 1 | preserved published |
| agent-02 | [eda-multivariate-analysis](../../content/curriculum/lessons/eda/eda-multivariate-analysis.mdx) | 8 | 1 | preserved published |
| agent-02 | [eda-outliers-and-distribution-analysis](../../content/curriculum/lessons/eda/eda-outliers-and-distribution-analysis.mdx) | 7 | 1 | preserved published |
| agent-02 | [eda-skewness-and-kurtosis](../../content/curriculum/lessons/eda/eda-skewness-and-kurtosis.mdx) | 7 | 1 | preserved published |
| agent-02 | [eda-univariate-analysis](../../content/curriculum/lessons/eda/eda-univariate-analysis.mdx) | 7 | 1 | preserved published |
| agent-02 | [eda-visualization](../../content/curriculum/lessons/eda/eda-visualization.mdx) | 4 | 4 | preserved published |
| agent-02 | [preprocessing-binning](../../content/curriculum/lessons/preprocessing/preprocessing-binning.mdx) | 8 | 1 | preserved published |
| agent-02 | [preprocessing-feature-creation-selection-and-extraction](../../content/curriculum/lessons/preprocessing/preprocessing-feature-creation-selection-and-extraction.mdx) | 9 | 1 | preserved published |
| agent-02 | [preprocessing-knn-and-iterative-imputation](../../content/curriculum/lessons/preprocessing/preprocessing-knn-and-iterative-imputation.mdx) | 7 | 1 | preserved published |
| agent-02 | [preprocessing-label-ordinal-and-one-hot-encoding](../../content/curriculum/lessons/preprocessing/preprocessing-label-ordinal-and-one-hot-encoding.mdx) | 8 | 0 | preserved published |
| agent-02 | [preprocessing-log-box-cox-and-yeo-johnson-transformations](../../content/curriculum/lessons/preprocessing/preprocessing-log-box-cox-and-yeo-johnson-transformations.mdx) | 7 | 1 | preserved published |
| agent-02 | [preprocessing-mcar-mar-and-mnar](../../content/curriculum/lessons/preprocessing/preprocessing-mcar-mar-and-mnar.mdx) | 7 | 1 | preserved published |
| agent-02 | [preprocessing-mean-median-and-mode-imputation](../../content/curriculum/lessons/preprocessing/preprocessing-mean-median-and-mode-imputation.mdx) | 8 | 1 | preserved published |
| agent-02 | [preprocessing-polynomial-and-interaction-features](../../content/curriculum/lessons/preprocessing/preprocessing-polynomial-and-interaction-features.mdx) | 8 | 1 | preserved published |
| agent-02 | [preprocessing-scikit-learn-pipelines](../../content/curriculum/lessons/preprocessing/preprocessing-scikit-learn-pipelines.mdx) | 9 | 0 | preserved published |
| agent-02 | [preprocessing-standardization-normalization-and-robust-scaling](../../content/curriculum/lessons/preprocessing/preprocessing-standardization-normalization-and-robust-scaling.mdx) | 8 | 1 | preserved published |
| agent-02 | [preprocessing-target-encoding](../../content/curriculum/lessons/preprocessing/preprocessing-target-encoding.mdx) | 5 | 1 | preserved published |
| agent-02 | [preprocessing-z-score-and-iqr-outlier-handling](../../content/curriculum/lessons/preprocessing/preprocessing-z-score-and-iqr-outlier-handling.mdx) | 7 | 1 | preserved published |
| agent-04 | [ensembles-adaboost](../../content/curriculum/lessons/ensembles/ensembles-adaboost.mdx) | 3 | 0 | newly published |
| agent-04 | [ensembles-bootstrap-sampling-and-bagging](../../content/curriculum/lessons/ensembles/ensembles-bootstrap-sampling-and-bagging.mdx) | 3 | 0 | newly published |
| agent-04 | [ensembles-catboost](../../content/curriculum/lessons/ensembles/ensembles-catboost.mdx) | 1 | 3 | newly published |
| agent-04 | [ensembles-decision-trees](../../content/curriculum/lessons/ensembles/ensembles-decision-trees.mdx) | 3 | 0 | newly published |
| agent-04 | [ensembles-entropy-gini-and-information-gain](../../content/curriculum/lessons/ensembles/ensembles-entropy-gini-and-information-gain.mdx) | 3 | 0 | newly published |
| agent-04 | [ensembles-gradient-boosting](../../content/curriculum/lessons/ensembles/ensembles-gradient-boosting.mdx) | 3 | 0 | newly published |
| agent-04 | [ensembles-lightgbm](../../content/curriculum/lessons/ensembles/ensembles-lightgbm.mdx) | 1 | 3 | newly published |
| agent-04 | [ensembles-random-forest-and-out-of-bag-evaluation](../../content/curriculum/lessons/ensembles/ensembles-random-forest-and-out-of-bag-evaluation.mdx) | 3 | 0 | newly published |
| agent-04 | [ensembles-stacking-and-blending](../../content/curriculum/lessons/ensembles/ensembles-stacking-and-blending.mdx) | 3 | 0 | newly published |
| agent-04 | [ensembles-tree-pruning](../../content/curriculum/lessons/ensembles/ensembles-tree-pruning.mdx) | 3 | 0 | newly published |
| agent-04 | [ensembles-voting](../../content/curriculum/lessons/ensembles/ensembles-voting.mdx) | 3 | 0 | newly published |
| agent-04 | [ensembles-xgboost](../../content/curriculum/lessons/ensembles/ensembles-xgboost.mdx) | 1 | 3 | newly published |
| agent-04 | [evaluation-bayesian-optimization-and-optuna](../../content/curriculum/lessons/evaluation/evaluation-bayesian-optimization-and-optuna.mdx) | 1 | 3 | newly published |
| agent-04 | [evaluation-calibration](../../content/curriculum/lessons/evaluation/evaluation-calibration.mdx) | 3 | 0 | newly published |
| agent-04 | [evaluation-class-imbalance-and-class-weights](../../content/curriculum/lessons/evaluation/evaluation-class-imbalance-and-class-weights.mdx) | 3 | 0 | newly published |
| agent-04 | [evaluation-cross-validation](../../content/curriculum/lessons/evaluation/evaluation-cross-validation.mdx) | 3 | 0 | newly published |
| agent-04 | [evaluation-grid-search-and-random-search](../../content/curriculum/lessons/evaluation/evaluation-grid-search-and-random-search.mdx) | 3 | 0 | newly published |
| agent-04 | [evaluation-k-fold-and-stratified-k-fold](../../content/curriculum/lessons/evaluation/evaluation-k-fold-and-stratified-k-fold.mdx) | 3 | 0 | newly published |
| agent-04 | [evaluation-learning-curves-and-validation-curves](../../content/curriculum/lessons/evaluation/evaluation-learning-curves-and-validation-curves.mdx) | 3 | 0 | newly published |
| agent-04 | [evaluation-model-selection](../../content/curriculum/lessons/evaluation/evaluation-model-selection.mdx) | 3 | 0 | newly published |
| agent-04 | [evaluation-threshold-tuning](../../content/curriculum/lessons/evaluation/evaluation-threshold-tuning.mdx) | 3 | 0 | newly published |
| agent-04 | [evaluation-time-series-validation](../../content/curriculum/lessons/evaluation/evaluation-time-series-validation.mdx) | 3 | 0 | newly published |
| agent-04 | [evaluation-train-validation-test-splitting](../../content/curriculum/lessons/evaluation/evaluation-train-validation-test-splitting.mdx) | 3 | 0 | newly published |
| agent-04 | [evaluation-undersampling-oversampling-and-smote](../../content/curriculum/lessons/evaluation/evaluation-undersampling-oversampling-and-smote.mdx) | 3 | 0 | newly published |
| agent-04 | [mlops-batch-inference-and-real-time-inference](../../content/curriculum/lessons/mlops/mlops-batch-inference-and-real-time-inference.mdx) | 7 | 0 | preserved published |
| agent-04 | [mlops-ci-cd-and-deployment](../../content/curriculum/lessons/mlops/mlops-ci-cd-and-deployment.mdx) | 5 | 0 | preserved published |
| agent-04 | [mlops-cloud-fundamentals-aws-azure-and-google-cloud](../../content/curriculum/lessons/mlops/mlops-cloud-fundamentals-aws-azure-and-google-cloud.mdx) | 5 | 0 | preserved published |
| agent-04 | [mlops-docker-and-containers](../../content/curriculum/lessons/mlops/mlops-docker-and-containers.mdx) | 4 | 0 | preserved published |
| agent-04 | [mlops-dvc-and-dataset-versioning](../../content/curriculum/lessons/mlops/mlops-dvc-and-dataset-versioning.mdx) | 4 | 0 | preserved published |
| agent-04 | [mlops-feature-stores](../../content/curriculum/lessons/mlops/mlops-feature-stores.mdx) | 7 | 0 | preserved published |
| agent-04 | [mlops-logging-and-alerting](../../content/curriculum/lessons/mlops/mlops-logging-and-alerting.mdx) | 6 | 0 | preserved published |
| agent-04 | [mlops-ml-lifecycle-in-production](../../content/curriculum/lessons/mlops/mlops-ml-lifecycle-in-production.mdx) | 6 | 0 | preserved published |
| agent-04 | [mlops-ml-system-design-and-scalability](../../content/curriculum/lessons/mlops/mlops-ml-system-design-and-scalability.mdx) | 7 | 0 | preserved published |
| agent-04 | [mlops-mlflow-experiment-tracking-and-model-registry](../../content/curriculum/lessons/mlops/mlops-mlflow-experiment-tracking-and-model-registry.mdx) | 5 | 1 | preserved published |
| agent-04 | [mlops-model-monitoring-data-drift-and-concept-drift](../../content/curriculum/lessons/mlops/mlops-model-monitoring-data-drift-and-concept-drift.mdx) | 12 | 0 | preserved published |
| agent-04 | [mlops-model-rollback](../../content/curriculum/lessons/mlops/mlops-model-rollback.mdx) | 6 | 0 | preserved published |
| agent-04 | [mlops-model-serialization](../../content/curriculum/lessons/mlops/mlops-model-serialization.mdx) | 6 | 0 | preserved published |
| agent-04 | [mlops-retraining](../../content/curriculum/lessons/mlops/mlops-retraining.mdx) | 6 | 0 | preserved published |
| agent-04 | [mlops-security-and-responsible-ai](../../content/curriculum/lessons/mlops/mlops-security-and-responsible-ai.mdx) | 9 | 0 | preserved published |
| agent-04 | [mlops-workflow-orchestration-airflow-and-prefect](../../content/curriculum/lessons/mlops/mlops-workflow-orchestration-airflow-and-prefect.mdx) | 5 | 2 | preserved published |
| agent-04 | [portfolio-classification-projects](../../content/curriculum/lessons/portfolio/portfolio-classification-projects.mdx) | 7 | 0 | preserved published |
| agent-04 | [portfolio-clustering-projects](../../content/curriculum/lessons/portfolio/portfolio-clustering-projects.mdx) | 8 | 0 | preserved published |
| agent-04 | [portfolio-data-analysis-projects](../../content/curriculum/lessons/portfolio/portfolio-data-analysis-projects.mdx) | 7 | 0 | preserved published |
| agent-04 | [portfolio-deep-learning-projects](../../content/curriculum/lessons/portfolio/portfolio-deep-learning-projects.mdx) | 7 | 1 | preserved published |
| agent-04 | [portfolio-interview-questions](../../content/curriculum/lessons/portfolio/portfolio-interview-questions.mdx) | 10 | 1 | preserved published |
| agent-04 | [portfolio-ml-system-design](../../content/curriculum/lessons/portfolio/portfolio-ml-system-design.mdx) | 7 | 0 | preserved published |
| agent-04 | [portfolio-nlp-projects](../../content/curriculum/lessons/portfolio/portfolio-nlp-projects.mdx) | 7 | 0 | preserved published |
| agent-04 | [portfolio-production-ml-projects](../../content/curriculum/lessons/portfolio/portfolio-production-ml-projects.mdx) | 6 | 1 | preserved published |
| agent-04 | [portfolio-python-projects](../../content/curriculum/lessons/portfolio/portfolio-python-projects.mdx) | 6 | 0 | preserved published |
| agent-04 | [portfolio-regression-projects](../../content/curriculum/lessons/portfolio/portfolio-regression-projects.mdx) | 7 | 0 | preserved published |
| agent-04 | [portfolio-resume-projects-and-github-portfolio](../../content/curriculum/lessons/portfolio/portfolio-resume-projects-and-github-portfolio.mdx) | 6 | 1 | preserved published |
| agent-04 | [portfolio-sql-projects](../../content/curriculum/lessons/portfolio/portfolio-sql-projects.mdx) | 7 | 0 | preserved published |
| agent-04 | [portfolio-time-series-projects](../../content/curriculum/lessons/portfolio/portfolio-time-series-projects.mdx) | 8 | 0 | preserved published |
| agent-04 | [unsupervised-dbscan](../../content/curriculum/lessons/unsupervised/unsupervised-dbscan.mdx) | 3 | 0 | newly published |
| agent-04 | [unsupervised-distance-metrics](../../content/curriculum/lessons/unsupervised/unsupervised-distance-metrics.mdx) | 3 | 0 | newly published |
| agent-04 | [unsupervised-elbow-method-and-silhouette-score](../../content/curriculum/lessons/unsupervised/unsupervised-elbow-method-and-silhouette-score.mdx) | 3 | 0 | newly published |
| agent-04 | [unsupervised-gaussian-mixture-models](../../content/curriculum/lessons/unsupervised/unsupervised-gaussian-mixture-models.mdx) | 3 | 0 | newly published |
| agent-04 | [unsupervised-hierarchical-clustering-and-dendrogram](../../content/curriculum/lessons/unsupervised/unsupervised-hierarchical-clustering-and-dendrogram.mdx) | 3 | 0 | newly published |
| agent-04 | [unsupervised-isolation-forest](../../content/curriculum/lessons/unsupervised/unsupervised-isolation-forest.mdx) | 3 | 0 | newly published |
| agent-04 | [unsupervised-k-means](../../content/curriculum/lessons/unsupervised/unsupervised-k-means.mdx) | 3 | 0 | newly published |
| agent-04 | [unsupervised-local-outlier-factor](../../content/curriculum/lessons/unsupervised/unsupervised-local-outlier-factor.mdx) | 3 | 0 | newly published |
| agent-04 | [unsupervised-one-class-svm](../../content/curriculum/lessons/unsupervised/unsupervised-one-class-svm.mdx) | 3 | 0 | newly published |
| agent-05 | [deep-learning-adam-and-adamw](../../content/curriculum/lessons/deep-learning/deep-learning-adam-and-adamw.mdx) | 4 | 1 | preserved published |
| agent-05 | [deep-learning-artificial-neurons-and-perceptrons](../../content/curriculum/lessons/deep-learning/deep-learning-artificial-neurons-and-perceptrons.mdx) | 6 | 0 | preserved published |
| agent-05 | [deep-learning-attention](../../content/curriculum/lessons/deep-learning/deep-learning-attention.mdx) | 4 | 1 | preserved published |
| agent-05 | [deep-learning-backpropagation-and-chain-rule](../../content/curriculum/lessons/deep-learning/deep-learning-backpropagation-and-chain-rule.mdx) | 10 | 1 | preserved published |
| agent-05 | [deep-learning-batch-normalization-and-layer-normalization](../../content/curriculum/lessons/deep-learning/deep-learning-batch-normalization-and-layer-normalization.mdx) | 4 | 2 | preserved published |
| agent-05 | [deep-learning-cnn](../../content/curriculum/lessons/deep-learning/deep-learning-cnn.mdx) | 4 | 1 | preserved published |
| agent-05 | [deep-learning-dropout-and-regularization](../../content/curriculum/lessons/deep-learning/deep-learning-dropout-and-regularization.mdx) | 4 | 2 | preserved published |
| agent-05 | [deep-learning-loss-functions](../../content/curriculum/lessons/deep-learning/deep-learning-loss-functions.mdx) | 5 | 1 | preserved published |
| agent-05 | [deep-learning-lstm-and-gru](../../content/curriculum/lessons/deep-learning/deep-learning-lstm-and-gru.mdx) | 4 | 1 | preserved published |
| agent-05 | [deep-learning-neural-networks-and-forward-propagation](../../content/curriculum/lessons/deep-learning/deep-learning-neural-networks-and-forward-propagation.mdx) | 5 | 1 | preserved published |
| agent-05 | [deep-learning-pytorch](../../content/curriculum/lessons/deep-learning/deep-learning-pytorch.mdx) | 4 | 3 | preserved published |
| agent-05 | [deep-learning-rnn](../../content/curriculum/lessons/deep-learning/deep-learning-rnn.mdx) | 4 | 1 | preserved published |
| agent-05 | [deep-learning-sgd-momentum-and-rmsprop](../../content/curriculum/lessons/deep-learning/deep-learning-sgd-momentum-and-rmsprop.mdx) | 4 | 1 | preserved published |
| agent-05 | [deep-learning-sigmoid-tanh-relu-leaky-relu-gelu-and-softmax](../../content/curriculum/lessons/deep-learning/deep-learning-sigmoid-tanh-relu-leaky-relu-gelu-and-softmax.mdx) | 6 | 1 | preserved published |
| agent-05 | [deep-learning-tensorflow-and-keras](../../content/curriculum/lessons/deep-learning/deep-learning-tensorflow-and-keras.mdx) | 4 | 2 | preserved published |
| agent-05 | [deep-learning-transformers](../../content/curriculum/lessons/deep-learning/deep-learning-transformers.mdx) | 3 | 2 | preserved published |
| agent-05 | [deep-learning-weight-initialization](../../content/curriculum/lessons/deep-learning/deep-learning-weight-initialization.mdx) | 4 | 1 | preserved published |
| agent-05 | [nlp-generative-attention-and-pretraining](../../content/curriculum/lessons/nlp-generative/nlp-generative-attention-and-pretraining.mdx) | 4 | 1 | preserved published |
| agent-05 | [nlp-generative-bag-of-words-and-tf-idf](../../content/curriculum/lessons/nlp-generative/nlp-generative-bag-of-words-and-tf-idf.mdx) | 6 | 0 | preserved published |
| agent-05 | [nlp-generative-chunking-and-retrieval](../../content/curriculum/lessons/nlp-generative/nlp-generative-chunking-and-retrieval.mdx) | 5 | 0 | preserved published |
| agent-05 | [nlp-generative-fine-tuning](../../content/curriculum/lessons/nlp-generative/nlp-generative-fine-tuning.mdx) | 3 | 2 | preserved published |
| agent-05 | [nlp-generative-hallucinations-and-guardrails](../../content/curriculum/lessons/nlp-generative/nlp-generative-hallucinations-and-guardrails.mdx) | 5 | 0 | preserved published |
| agent-05 | [nlp-generative-llm-deployment](../../content/curriculum/lessons/nlp-generative/nlp-generative-llm-deployment.mdx) | 4 | 2 | preserved published |
| agent-05 | [nlp-generative-llm-fundamentals-and-tokenization](../../content/curriculum/lessons/nlp-generative/nlp-generative-llm-fundamentals-and-tokenization.mdx) | 6 | 0 | preserved published |
| agent-05 | [nlp-generative-prompt-engineering](../../content/curriculum/lessons/nlp-generative/nlp-generative-prompt-engineering.mdx) | 6 | 0 | preserved published |
| agent-05 | [nlp-generative-rag-architecture](../../content/curriculum/lessons/nlp-generative/nlp-generative-rag-architecture.mdx) | 5 | 0 | preserved published |
| agent-05 | [nlp-generative-rag-evaluation](../../content/curriculum/lessons/nlp-generative/nlp-generative-rag-evaluation.mdx) | 6 | 0 | preserved published |
| agent-05 | [nlp-generative-reranking](../../content/curriculum/lessons/nlp-generative/nlp-generative-reranking.mdx) | 4 | 0 | preserved published |
| agent-05 | [nlp-generative-semantic-search-and-vector-databases](../../content/curriculum/lessons/nlp-generative/nlp-generative-semantic-search-and-vector-databases.mdx) | 6 | 0 | preserved published |
| agent-05 | [nlp-generative-text-classification-and-sentiment-analysis](../../content/curriculum/lessons/nlp-generative/nlp-generative-text-classification-and-sentiment-analysis.mdx) | 6 | 0 | preserved published |
| agent-05 | [nlp-generative-text-preprocessing-stemming-and-lemmatization](../../content/curriculum/lessons/nlp-generative/nlp-generative-text-preprocessing-stemming-and-lemmatization.mdx) | 4 | 1 | preserved published |
| agent-05 | [nlp-generative-tokenization-and-n-grams](../../content/curriculum/lessons/nlp-generative/nlp-generative-tokenization-and-n-grams.mdx) | 6 | 0 | preserved published |
| agent-05 | [nlp-generative-transformers-and-bert](../../content/curriculum/lessons/nlp-generative/nlp-generative-transformers-and-bert.mdx) | 3 | 2 | preserved published |
| agent-05 | [nlp-generative-word2vec-glove-and-embeddings](../../content/curriculum/lessons/nlp-generative/nlp-generative-word2vec-glove-and-embeddings.mdx) | 4 | 1 | preserved published |
| agent-05 | [specialized-agent-environment-states-actions-and-rewards](../../content/curriculum/lessons/specialized/specialized-agent-environment-states-actions-and-rewards.mdx) | 4 | 1 | preserved published |
| agent-05 | [specialized-arima-and-sarima](../../content/curriculum/lessons/specialized/specialized-arima-and-sarima.mdx) | 5 | 0 | preserved published |
| agent-05 | [specialized-autocorrelation-and-differencing](../../content/curriculum/lessons/specialized/specialized-autocorrelation-and-differencing.mdx) | 6 | 0 | preserved published |
| agent-05 | [specialized-cnn-classification](../../content/curriculum/lessons/specialized/specialized-cnn-classification.mdx) | 3 | 1 | preserved published |
| agent-05 | [specialized-collaborative-filtering-and-user-item-matrices](../../content/curriculum/lessons/specialized/specialized-collaborative-filtering-and-user-item-matrices.mdx) | 6 | 0 | preserved published |
| agent-05 | [specialized-content-based-filtering](../../content/curriculum/lessons/specialized/specialized-content-based-filtering.mdx) | 6 | 0 | preserved published |
| agent-05 | [specialized-convolution-kernels-and-pooling](../../content/curriculum/lessons/specialized/specialized-convolution-kernels-and-pooling.mdx) | 5 | 1 | preserved published |
| agent-05 | [specialized-deep-q-networks](../../content/curriculum/lessons/specialized/specialized-deep-q-networks.mdx) | 4 | 2 | preserved published |
| agent-05 | [specialized-exploration-and-exploitation](../../content/curriculum/lessons/specialized/specialized-exploration-and-exploitation.mdx) | 5 | 0 | preserved published |
| agent-05 | [specialized-forecasting-and-evaluation](../../content/curriculum/lessons/specialized/specialized-forecasting-and-evaluation.mdx) | 6 | 0 | preserved published |
| agent-05 | [specialized-image-processing-pixels-and-channels](../../content/curriculum/lessons/specialized/specialized-image-processing-pixels-and-channels.mdx) | 5 | 0 | preserved published |
| agent-05 | [specialized-lag-features](../../content/curriculum/lessons/specialized/specialized-lag-features.mdx) | 6 | 0 | preserved published |
| agent-05 | [specialized-matrix-factorization](../../content/curriculum/lessons/specialized/specialized-matrix-factorization.mdx) | 4 | 1 | preserved published |
| agent-05 | [specialized-object-detection](../../content/curriculum/lessons/specialized/specialized-object-detection.mdx) | 4 | 1 | preserved published |
| agent-05 | [specialized-policies-and-mdp](../../content/curriculum/lessons/specialized/specialized-policies-and-mdp.mdx) | 5 | 0 | preserved published |
| agent-05 | [specialized-q-learning](../../content/curriculum/lessons/specialized/specialized-q-learning.mdx) | 5 | 0 | preserved published |
| agent-05 | [specialized-ranking-metrics](../../content/curriculum/lessons/specialized/specialized-ranking-metrics.mdx) | 6 | 0 | preserved published |
| agent-05 | [specialized-segmentation](../../content/curriculum/lessons/specialized/specialized-segmentation.mdx) | 4 | 1 | preserved published |
| agent-05 | [specialized-similarity](../../content/curriculum/lessons/specialized/specialized-similarity.mdx) | 6 | 0 | preserved published |
| agent-05 | [specialized-transfer-learning](../../content/curriculum/lessons/specialized/specialized-transfer-learning.mdx) | 3 | 2 | preserved published |
| agent-05 | [specialized-trend-seasonality-and-stationarity](../../content/curriculum/lessons/specialized/specialized-trend-seasonality-and-stationarity.mdx) | 6 | 0 | preserved published |
