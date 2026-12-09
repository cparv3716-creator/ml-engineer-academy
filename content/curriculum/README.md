# ML Engineer Academy curriculum

This directory is the educational content owned by Agent C. It contains a complete master taxonomy and an 18-week accelerated first-pass roadmap, plus an authored foundation. It is a growing curriculum, not a claim that every advanced track is finished.

Current catalog: **18 tracks, 54 modules, 285 lesson entries: 89 published and 196 planned**. All catalog lessons in Development fundamentals (12), Python programming (31), Data tools and libraries (28), and EDA (12) are published. The six existing published lessons in other tracks are preserved. There are **200 structured exercises, 105 quiz questions, 5 published assessment assemblies, 6 runnable projects and 21 planned project specifications**. Counts exclude reused questions, mini-project prompts and interview prompts inside lessons.

The 2026-12-09 publication session adds **65 published lessons**, reusing all ten editorial drafts and preserving their source history. All **232 published Python example blocks** execute successfully; the new public banks add 130 worked exercises and 65 explained MCQs. See [publication evidence](../../docs/curriculum/PYTHON_DATA_PUBLICATION.md). The earlier [integration status](INTEGRATION_STATUS.md) remains historical evidence.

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

The checker compiles all 89 published lessons and zero pending editorial drafts with `remark-frontmatter`, `remark-math` and `rehype-katex`, rejects executable MDX expressions/JSX, and enables strict KaTeX errors. These dependencies belong solely to content validation. The unified frontend has its own Markdown/math renderer; this workflow does not wire the 285-entry catalog into that application or change its code. The owning frontend agent must review catalog loading and readiness adaptation separately.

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
```

The visualization refuses to overwrite an existing file. The neural classifier prints actual metrics from a fixed Iris split; no benchmark score is promised. Generated output is not committed. The CSV is a synthetic teaching fixture, explicitly labeled and not used as evidence about real learners.

## Authoring and regeneration

1. Edit the topic/module map in `scripts/build_catalog.py` for catalog changes and the reviewed concept requirements in `scripts/prerequisite_policy.py` for dependency changes. Display order creates no dependency edges.
2. Edit `scripts/author_python.py` for the first-fortnight sources. Edit hand-authored guide MDX directly.
3. Run `python scripts/rebuild.py` to regenerate the catalog, source-derived Python lessons, guide banks, project briefs, assessment packs, visible requirements and draft indexes. After a prerequisite-policy edit, also run `python scripts/audit_prerequisites.py` to refresh the complete review against the recorded integration baseline.
4. Re-run all relevant checks and review the diff. These scripts replace their documented generated files; do not hand-edit those files and expect changes to survive regeneration.
5. Publish only after explanation, worked solutions, assumptions, references and execution checks exist. A heading-count check cannot establish pedagogical quality; review the actual content.

`python scripts/rebuild.py` runs the complete offline regeneration sequence above. It does not refresh video observations or download datasets. Generated text uses UTF-8 with LF line endings across platforms.

Catalog regeneration preserves publication metadata and takes all prerequisite edges from the reviewed policy, including transitive reduction. It synchronizes graph/track mirrors; the rebuild synchronizes visible requirement lists. New hand-authored guides must be registered with an objective ID, runnable assertion-based examples and worked assessment answers. The four-track publication records live in `authoring/`; their authoring helper refuses to overwrite existing files. `scripts/publish_python_data.py` promotes only explicitly selected owned planned IDs and registers their Python fences and worked questions. Existing published MDX and its registered checks must be reviewed together when editing; the normal rebuild preserves these hand-authored units. MCQs require explicit options and a matching correctOption/answer. All Python fences must have execution checks. Add tests for meaningful edge behavior, not merely for matching code structure. No network is required for normal content/project checks after dependencies are installed; the audit uses the local recorded Git baseline.

## Remaining gaps

The complete master curriculum is **not fully authored**. The four assigned tracks are complete at the existing catalog granularity; 196 lessons in the other tracks remain planned, including substantial mathematics/statistics, classical ML, evaluation, deep learning, NLP/LLMs, specialized ML and operations material. The advanced foundation lessons do not replace those tracks. Twenty-one projects still require complete implementations and evaluation; weeks 3–18 need authored assessment packs; a full role-specific mock interview bank is pending. Four CampusX titles are verified, while playlist membership and broader mapping remain unresolved. Excel/openpyxl and Parquet/pyarrow round trips are now executed checks. Live deployment integrations, hosted notebook sign-in, editor GUI workflows and GPU execution have not been exercised.

No frontend/backend files, root configuration or shared architecture are modified. No merge or push is performed by the curriculum workflow.

## Execution environment for the published expansion

Run examples from this curriculum directory using local CPython 3.12+ and `requirements-validation.txt`. Some blocks use native subprocesses, Git, temporary files, virtual environments or optional scientific/I/O libraries; they are not all compatible with browser Pyodide. Browser package availability and native runtime support are separate from safe lesson rendering. The Git lesson requires an installed Git executable and creates temporary local repositories only. API/HTML lessons use offline fixtures, not live services. GUI/hosted notebook steps are learner activities, not claimed automated UI checks. The exact observed dependency versions are in `requirements-tested.txt`.
