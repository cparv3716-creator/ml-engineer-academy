# ML Engineer Academy curriculum

This directory is the educational content owned by Agent C. It contains a complete master taxonomy, an 18-week accelerated first-pass roadmap and published educational units. Publication means the stated unit is authored and checked; it does not mean a learner has mastered a specialization or deployed its optional systems.

Current catalog: **18 tracks, 54 modules, 285 lesson entries: 115 published and 170 planned**. All catalog entries in Deep Learning (17), NLP/Generative AI (17), Specialized ML (21), Software Engineering (10), MLOps (16) and Portfolio/Interviews (13) are published. This increment adds **91 lessons**, **230 tested CPU blocks** and **273 worked assessment items**. Overall: **252 structured exercises, 131 quiz questions, 11 published assessment packs, 16 runnable projects and 21 planned project specifications**. Counts exclude reused questions and in-lesson mini-project/interview prompts.

The earlier integration increment's **10 editorial drafts**, **21 draft blocks** and **30 draft assessment items** remain separate under [drafts](drafts/README.md); none were created by this publication increment. See [publication status](ADVANCED_PUBLICATION_STATUS.md) for fourteen validated authoring batches and [actual capstone results](references/portfolio-results.json). Thirty-two optional framework blocks are syntax checked but explicitly unexecuted; two isolated PyTorch downloads timed out. No GPU, paid API or live deployment execution is claimed.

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

IDs and slugs are stable within the catalog. All stored content paths are relative to this directory. The schema requires `planned`, `draft` or `published`; draft/published entries require real files, and published lessons require all 29 section headings plus their title. A published status means this educational unit is authored and passes the declared checks. It does not certify a platform integration, production system or teaching-outcome study.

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

The checker compiles all 115 published lessons and ten editorial drafts with `remark-frontmatter`, `remark-math` and `rehype-katex`, rejects executable MDX expressions/JSX, and enables strict KaTeX errors. These dependencies belong solely to content validation. Frontend catalog loading and UI behavior remain the frontend owner's responsibility; this content branch changes no application code.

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
5. Publish only after explanation, worked solutions, assumptions, references and execution checks exist. A heading-count check cannot establish pedagogical quality; review the actual content.

`python scripts/rebuild.py` runs the complete offline regeneration sequence above. It does not refresh video observations or download datasets. Generated text uses UTF-8 with LF line endings across platforms.

The rebuild also re-registers authored advanced sources, their six mixed track assessments, and capstone metadata/READMEs. Capstone results are measured separately by executing `portfolio_lab.py all`; they are never invented during metadata rebuilding. The evidence record includes source/fixture hashes and actual Python/NumPy/Pandas/scikit-learn versions. Recompute it after changing those sources and rerun tests.

Catalog regeneration preserves publication metadata and takes all prerequisite edges from the reviewed policy, including transitive reduction. It synchronizes graph/track mirrors; the rebuild synchronizes visible requirement lists. New hand-authored guides must be registered with an objective ID, runnable assertion-based examples and worked assessment answers. MCQs require explicit options and a matching correctOption/answer. All Python fences must have execution checks. Add tests for meaningful edge behavior, not merely for matching code structure. No network is required for normal content/project checks after dependencies are installed; the audit uses the local recorded Git baseline.

## Remaining gaps

The complete master curriculum is **not fully authored**: 170 entries in the twelve unassigned tracks remain planned, including foundational prerequisites for some advanced units. Their metadata was preserved. Twenty-one earlier real-data/deployment project specifications still need their declared implementations; the ten new offline capstones do not silently replace them. Weeks 3–18 still need dedicated weekly packs, although all six assigned tracks now have applied assessments. Interview practice and worked guidance are published; broader role-specific simulations can expand. Four CampusX titles remain cached, with broader playlist verification unresolved. Optional framework execution, model downloads, Excel/Parquet engines, cloud/runtime integration and UI checks are not certified by this branch.

No frontend/backend files, root configuration or shared architecture are modified. No merge or push is performed by the curriculum workflow.
