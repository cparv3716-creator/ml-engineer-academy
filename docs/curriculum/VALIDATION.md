# Curriculum validation evidence

## Python/data publication verification — 2026-12-09

On `content/python-data`, based on unified main `5d35571` (which contains `ba93b4e`): **65 newly published lessons**, **89 published total**, **232 executed Python blocks**, **89 strict MDX/KaTeX compilations**, **51 curriculum tests passed**, **89 frontend content-resolver cases passed** (21 unrelated cases skipped by the targeted selection), and **production build passed with 126 generated pages including all 89 lesson routes**. See [the publication report](PYTHON_DATA_PUBLICATION.md). Original published sources and unrelated track metadata were preserved; the earlier records below remain historical.

## Integration verification — 2026-12-09

On `integration/curriculum`, based on unified commit `8a48ccbb5578d9b32f351fe0dbc5782d2924da54`: **51 tests passed** without warnings (17.51 seconds); **66 example blocks passed** (45 published + 21 editorial draft); **24 published and 10 draft MDX sources compiled** with strict KaTeX and static-content enforcement. Quiz/project validation, the 285-node reviewed DAG and a temporary-copy rebuild check passed. `npm ci --ignore-scripts` reported zero vulnerabilities for the content-only dependency tree. The full audit and gaps are in `content/curriculum/INTEGRATION_STATUS.md`. The record below is retained as historical evidence rather than overwritten.

## Initial curriculum verification — 2026-12-08

Validation date: 2026-12-08. Branch: `codex/curriculum`. Scope: curriculum and curriculum documentation only.

## Environment observed

Windows x64; Python 3.12.10; Node.js 24.14.1; npm 11.5.2.

| Python package | Observed version |
|---|---|
| NumPy | 2.5.5 |
| Pandas | 3.1.2 |
| SciPy | 1.18.1 |
| Scikit-learn | 1.9.1 |
| jsonschema | 4.26.0 |
| pytest | 9.2.0 |

The exact top-level versions are in `requirements-tested.txt`; supported ranges are in `requirements-validation.txt`. They are not a complete Python transitive lock. The content-only npm dependencies have a committed lockfile. A local KaTeX override to 0.18.2 removes the advisory found in the default dependency tree; `npm install --ignore-scripts` reported zero vulnerabilities after that override. No root package or application dependency was changed.

## Checks observed

| Check | Observed result |
|---|---|
| `python -m pytest content/curriculum/tests -q` | 32 passed, no warnings; final run 111.88 seconds. |
| `npm run check:mdx` from curriculum directory | 24 authored MDX lessons compiled with strict KaTeX and no executable MDX nodes. |
| `python scripts/validate.py` | Manifest schema, graph, mirrors, published structure, question/assessment/project references and cached video metadata passed. |
| `python scripts/validate.py --execute --example-timeout 300` | All 45 trusted example blocks passed, including exact stdout checks and numerical assertions. |
| Offline regeneration | `python scripts/rebuild.py` completed; no external resources downloaded. |
| Staged whitespace check | `git diff --cached --check` passed after scoped LF normalization. |
| Public video verification | Four titles/authors verified via original YouTube oEmbed metadata; playlist membership remains unknown because no video rows were returned. |

The catalog contains 18 tracks, 54 modules and 285 lessons: 24 published, 261 planned and zero drafts. Structured banks contain 70 exercises and 40 quiz questions. There are five published assessment assemblies and 16 planned ones; the 27-project library contains six complete runnable projects and 21 planned specifications.

## What the checks establish

The tests reject status typos, unknown fields, duplicate IDs, invalid paths, missing published files, unknown prerequisites and prerequisite cycles. Project checks cover safe arithmetic and CLI errors, UTF-8 file processing, CSV schema/duplicate/value validation, missing-versus-zero behavior, SQL/Python aggregation parity, JSON/SQL round trips, SVG structure/escaping/overwrite protection and the neural classifier's evaluation/probability contracts. They do not hardcode a promised classification quality.

Lesson checks compare known outputs and assert numerical invariants, including finite-difference gradient agreement, regression implementation agreement, train-only transformations, exact Bayes fractions, retrieval metric calculations and local serialization parity. MDX compilation checks syntax and math, not browser layout. Static source checks reject unintended JavaScript/JSX; no learner submissions are executed.

## Failures found and corrected

- Raw braces and comparison symbols in Python prose were being interpreted as MDX expressions/JSX. Prose is now escaped while fenced and inline code remain unchanged; a static-MDX guard prevents recurrence.
- JSON date inference changed string dates into datetimes. The round-trip test now explicitly normalizes to the declared CSV date-string schema without deprecated Pandas arguments.
- Repeated scientific-library startup exceeded 30/60/120-second subprocess limits on this host. The checker now reuses a worker's module cache while giving each example fresh globals, limits BLAS workers, reports the failing example ID and supports a bounded configurable response timeout. The final check uses `--example-timeout 300`; module-cache sharing is not security isolation.
- Windows-generated CRLF produced whitespace-check noise. A curriculum-scoped attributes file and explicit LF writes make generated outputs consistent without changing root configuration.

## Limits and unexecuted work

These are developer content checks, not a security sandbox or proof of educational outcomes. No frontend/browser integration, API service, Docker build, cloud deployment, registry, drift monitor or real generator was tested. Optional Excel/Parquet engines were not installed/exercised. SVG structure was tested; a browser rendering/accessibility review remains an integration task. Planned project datasets need source/license review and acquisition before implementation. Remaining 261 lessons, 21 project solutions, later weekly tests and the full mock interview bank are not claimed as delivered.


## Advanced publication final evidence — 2026-12-09

Branch: `content/advanced-ai`; common baseline: `5d35571` (contains `ba93b4e`).
Worktree: `C:/Users/hp/projects/ml-ea-int-curriculum`.

- `python content/curriculum/scripts/validate.py --execute --example-timeout 300`: **296 blocks passed**: 275 published blocks (230 new), 21 earlier draft blocks. Schema, IDs, paths, graph/mirrors, visible requirements, questions/answers and project metadata passed.
- `npm run check:mdx --prefix content/curriculum`: **115 published plus ten editorial draft sources compiled** with strict KaTeX and static-only MDX.
- `python -m pytest content/curriculum/tests -q`: **59 passed in 13.84 seconds**. Includes unassigned-track metadata preservation, all 94 assigned entries published, 91 new lesson records, optional syntax/labels, six mixed packs, ten actual capstones, source-hash evidence and isolated-copy rebuild preservation.
- `python content/curriculum/projects/code/portfolio_lab.py all`: all ten complete offline capstones executed. Actual results/environment/source hashes: `content/curriculum/references/portfolio-results.json`.
- `git diff --check`: passed. Diff against baseline has no src/api/apps/services/root-configuration or shared-schema/prerequisite-graph edits; only curriculum-owned paths.

Catalog: 18 tracks, 54 modules, 285 entries; **115 published, 170 planned**. All 94 assigned-track entries published, including three prior units. New content: 91 lessons, 230 CPU blocks, 182 worked exercises and 91 MCQs. Overall: 252 exercises, 131 quiz questions, eleven published packs, sixteen planned weekly packs; 37 projects (sixteen runnable, 21 earlier planned specifications).

Observed capstone environment: Python 3.12.10, NumPy 2.5.5, Pandas 3.1.2, scikit-learn 1.9.1. Dataset/source hashes are recorded. Synthetic/bundled tasks are explicitly labeled; actual sentiment macro F1 0.5 and its negation failures remain visible. No quality threshold was invented to force success.

Thirty-two optional framework blocks are syntax checked and explicitly unexecuted. Two isolated CPU PyTorch downloads timed out (dependency download, then 126.6 MB wheel). No TensorFlow/Transformers/MLflow/Prefect/Gymnasium optional runtime, GPU training, external model download, paid API, Docker/cloud deployment or live registry is claimed. The local production capstone is a trusted temporary artifact round trip, not a hosted service. No new drafts were created, no frontend/backend changes were made, and no merge/push is included.
