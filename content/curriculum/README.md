# ML Engineer Academy curriculum

This directory is the educational content owned by Agent C. It contains a complete master taxonomy, an 18-week accelerated first-pass roadmap and published educational units. Publication means the stated unit is authored and checked; it does not mean a learner has mastered a specialization or deployed its optional systems.

Current catalog: **18 tracks, 54 modules, 285 lesson entries: 285 published and zero planned**.

The final 285-lesson inventory is [references/final-285-inventory.json](references/final-285-inventory.json). ChatGPT 3 adds its 63 accepted lessons, including the 26 final publications. All 222 previously accepted author lesson files and sidecars remain byte-identical. The full corpus has 1,582 source-bound core checks; 348 were independently replayed for the final author. See [the final-author workflow](../../docs/curriculum/CHATGPT3_INTEGRATION_WORKFLOW.md).

The historical four-author staging ledger is [references/four-author-acceptance.json](references/four-author-acceptance.json); it records 222 source decisions and explicit optional-runtime boundaries. Isolated execution evidence covers 1,234 core checks; it does not certify optional frameworks, GPU examples or independent teaching approval. See [the staging workflow](../../docs/curriculum/FOUR_AUTHOR_IMPORT_WORKFLOW.md).

Current all-285 integration states are recorded in [quality-integration-tracker.json](quality-integration-tracker.json): 285 specialist-integrated lessons, source-bound core execution, and source-specific browser evidence. Independent teaching approval is explicitly pending. The older quality tracker is retained as a historical checkpoint.

Interactive teaching upgrades are tracked separately in [quality-tracker.json](quality-tracker.json) and [LESSON_UPGRADE_STATUS.md](LESSON_UPGRADE_STATUS.md). Static v1 sidecars live in `interactions/`; their existence does not certify frontend rendering or browser interaction. Reviewed source overlays and exact example checks survive regeneration. See [authoring guidance](../../docs/curriculum/INTERACTION_AUTHORING.md) and the [unsupported-capability backlog](interactions-backlog.json).

- Python/Data: 65 new lessons. See [publication evidence](../../docs/curriculum/PYTHON_DATA_PUBLICATION.md).
- Mathematics/ML: 46 new lessons. See [publication evidence](../../docs/curriculum/math-ml/PUBLICATION.md).
- Advanced AI: 91 new lessons. See [publication evidence](ADVANCED_PUBLICATION_STATUS.md) and [capstone results](references/portfolio-results.json).

All original lesson IDs and publications are preserved; their earlier source versions remain in Git. Four-author staging reconciles 222 author lessons with retained worked reasoning, assessment objectives and regression labs. Optional framework, GPU and external-service execution limitations remain documented in the individual publication reports.


## Start learning

Follow [the 18-week roadmap](roadmap-18-weeks.md). Week 1 starts at [Python introduction](lessons/python/python-python-introduction.mdx); week 2 completes collections, functions and problem solving. Consult [the master taxonomy](taxonomy.md) for long-term depth. An entry with `status: planned` is a topic commitment, not a readable lesson. Do not equate this first pass with mastery of LLMs, reinforcement learning or production ML.

## Structure

```text
manifest.json                  canonical track/module/lesson metadata
schema.json                    strict JSON Schema, Draft 2020-12
prerequisites.json             lesson ID → prerequisite lesson IDs (DAG)
taxonomy.md                    human-readable catalog and statuses
roadmap-18-weeks.md             daily rhythm, weekly topics and exit checks
tracks/*.json                  exact per-track mirrors of manifest
lessons/<track>/*.mdx          authored static lessons; no planned stub files
drafts/                        substantial editorial sources outside catalog lesson paths
projects/index.json            project metadata and explicit readiness
projects/*.md                  full briefs or transparently planned specs
projects/code/*.py             complete published educational project code
quizzes/*-topic.json           lesson question banks
quizzes/*-exercises.json       worked exercise banks
quizzes/*-examples.json        executable checks for trusted lesson examples
quizzes/assessment-bank.json   additional MCQs and nontrivial challenges
quizzes/assessments.json       weekly/module/cumulative assemblies
datasets/                      documented, explicitly synthetic CSV fixture
references/                    primary sources, built-ins, cached video metadata
scripts/                       authoring, regeneration and validation tools
tests/                         validator rejection cases and project tests
DEVELOPMENT_STATUS.md          milestone evidence, gaps and decisions
```

IDs and slugs are stable within the catalog. All stored content paths are relative to this directory. The schema requires `planned`, `draft` or `published`; draft/published entries require real files, and published lessons require consistent identity/title, explicit stable objective IDs, synchronized visible prerequisites and registered examples (or a source-bound reviewed conceptual exception). Natural topic-specific section names and ordering are supported; the legacy 29-heading structure remains compatible. A published status means this educational unit is authored and passes the declared checks. It does not certify a platform integration, production system or teaching-outcome study.

## Install and run checks

Python 3.12 was used for recorded checks. Create a virtual environment rather than changing a shared application environment. From this directory, Windows:

```powershell
py -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements-validation.txt
.venv/Scripts/python.exe scripts/validate.py
.venv/Scripts/python.exe scripts/validate.py --execute
.venv/Scripts/python.exe -m pytest tests -q
```

macOS/Linux: replace `py` with `python3` when creating the environment and use `.venv/bin/python` for subsequent commands. Requirements give supported ranges; exact versions used in this session are recorded in [validation evidence](../../docs/curriculum/VALIDATION.md). Do not use optimized `python -O` for the validation script because its invariant checks use assertions.

MDX and mathematics checks use Node.js 24 in the recorded environment:

```text
npm ci --ignore-scripts
npm run check:mdx
```

The checker compiles published lessons and pending editorial drafts with remark-frontmatter, remark-math and rehype-katex. It rejects unsupported executable MDX and enables strict KaTeX validation.


`--execute` runs **trusted repository-authored examples locally**, each in a fresh global namespace in one worker process with a 60-second response timeout and exact stdout checks. The worker reuses imported libraries to avoid repeated startup costs; module caches are shared. `-I` isolates Python import/environment configuration; it is not an operating-system security sandbox. Never use this script to execute learner submissions or uploaded code. The API must continue to use its separately isolated runner. Assertion-based guide examples intentionally emit no output when successful; their text explains the computed values.

The execution check limits BLAS/OpenMP worker counts to one for these tiny examples. If cold library imports exceed the default on a busy machine, use `--example-timeout 120` or, at most, `--example-timeout 300`; the timeout includes interpreter and dependency startup. Run heavyweight checks sequentially when diagnosing startup delays.

## Run the projects

```text
python projects/code/calculator.py divide 7 2
python projects/code/file_processor.py datasets/README.md
python projects/code/csv_analysis.py
python projects/code/sql_analysis.py
python projects/code/visualization.py study-report.svg
python projects/code/neural_classifier.py
python projects/code/portfolio_lab.py all
```

The visualization refuses to overwrite an existing file. The neural classifier prints actual metrics from a fixed Iris split; no benchmark score is promised. Generated output is not committed. The CSV is a synthetic teaching fixture, explicitly labeled and not used as evidence about real learners.

The ten `capstone-*` project READMEs link complete code, data descriptions, actual recorded results, tests, limitations and extensions. `portfolio_lab.py` accepts one of `python`, `data`, `sql`, `regression`, `classification`, `clustering`, `nlp`, `deep-learning`, `time-series`, `production`, or `all`. Regression/clustering/forecasting and sentiment fixtures are explicitly synthetic. The production subcommand verifies a trusted temporary artifact; it does not deploy a service or configure MLflow.

## Authoring and regeneration

1. Edit the topic/module map in `scripts/build_catalog.py` for catalog changes and the reviewed concept requirements in `scripts/prerequisite_policy.py` for dependency changes. Display order creates no dependency edges.
2. Edit `scripts/author_python.py` for the first-fortnight sources. Edit hand-authored guide MDX directly. Advanced publication sources are `scripts/author_advanced_batch1.py` through `author_advanced_batch14.py`; rerun a changed batch, then `scripts/publish_advanced.py`. They compose static MDX only, without executable imports or renderer extensions.
3. Run `python scripts/rebuild.py` to regenerate the catalog, source-derived Python lessons, guide banks, project briefs, assessment packs, visible requirements and draft indexes. After a prerequisite-policy edit, also run `python scripts/audit_prerequisites.py` to refresh the complete review against the recorded integration baseline.
4. Re-run all relevant checks and review the diff. These scripts replace their documented generated files; do not hand-edit those files and expect changes to survive regeneration.
5. Mathematics and ML foundations author sources are `scripts/author_math_linear.py`, `author_math_calculus.py`, `author_math_statistics.py`, `author_ml_paradigms.py` and `author_ml_workflow.py`. The preprocessing sources are `author_preprocessing_missing.py` and `author_preprocessing_transforms.py`. Run the seven scripts in that order to reproduce the new lessons and their banks; the scoped publisher changes only assigned track entries and mirrors.
6. Publish only after explanation, worked solutions, assumptions, references and execution checks exist. A heading-count check cannot establish pedagogical quality; review the actual content.

`python scripts/rebuild.py` runs the complete offline regeneration sequence above. It does not refresh video observations or download datasets. Generated text uses UTF-8 with LF line endings across platforms.

The rebuild also re-registers authored advanced sources, their six mixed track assessments, and capstone metadata/READMEs. Capstone results are measured separately by executing `portfolio_lab.py all`; they are never invented during metadata rebuilding. The evidence record includes source/fixture hashes and actual Python/NumPy/Pandas/scikit-learn versions. Recompute it after changing those sources and rerun tests.

Catalog regeneration preserves publication metadata and takes all prerequisite edges from the reviewed policy, including transitive reduction. It synchronizes graph/track mirrors; the rebuild synchronizes visible requirement lists. New hand-authored guides must be registered with an objective ID, runnable assertion-based examples and worked assessment answers. The four-track publication records live in `authoring/`; their authoring helper refuses to overwrite existing files. `scripts/publish_python_data.py` promotes only explicitly selected owned planned IDs and registers their Python fences and worked questions. Existing published MDX and its registered checks must be reviewed together when editing; the normal rebuild preserves these hand-authored units. MCQs require explicit options and a matching correctOption/answer. All Python fences must have execution checks. Add tests for meaningful edge behavior, not merely for matching code structure. No network is required for normal content/project checks after dependencies are installed; the audit uses the local recorded Git baseline.

## Remaining gaps

59 lessons remain planned, primarily classical ML, dimensionality reduction, ensembles, unsupervised learning and evaluation.

Twenty-one earlier project specifications still require implementation. Interactive lesson upgrades and optional framework execution remain future work. See the publication reports for detailed limitations.


No frontend/backend files, root configuration or shared architecture are modified. No merge or push is performed by the curriculum workflow.

## Execution environment for the published expansion

Run examples from this curriculum directory using local CPython 3.12+ and `requirements-validation.txt`. Some blocks use native subprocesses, Git, temporary files, virtual environments or optional scientific/I/O libraries; they are not all compatible with browser Pyodide. Browser package availability and native runtime support are separate from safe lesson rendering. The Git lesson requires an installed Git executable and creates temporary local repositories only. API/HTML lessons use offline fixtures, not live services. GUI/hosted notebook steps are learner activities, not claimed automated UI checks. The exact observed dependency versions are in `requirements-tested.txt`.

Final interactive-content evidence: [validation snapshot](references/lesson-upgrade-validation.json), [source-hashed execution receipts](references/lesson-upgrade-execution.json), and [observed validation environment](references/lesson-upgrade-environment.json). Every currently published lesson is reviewed; the 59 planned units and all browser interaction checks remain pending.

## Specialist integration and natural structures

Use the [reviewed specialist import workflow](../../docs/curriculum/SPECIALIST_IMPORT.md); never run uploaded code through the trusted repository example runner. See [validator migration](../../docs/curriculum/NATURAL_LESSON_VALIDATION.md). Existing lessons are preserved, not regenerated by this migration.

Current integration provenance is recorded in [quality-integration-tracker.json](quality-integration-tracker.json), separately from the historical authoring tracker. See [actual browser acceptance and screenshots](../../docs/curriculum/QUALITY_INTEGRATION_ACCEPTANCE.md) and [current validation receipt](references/quality-integration-validation.json). Seven lessons were browser-tested; production and visual acceptance remain blocked by documented renderer issues.
