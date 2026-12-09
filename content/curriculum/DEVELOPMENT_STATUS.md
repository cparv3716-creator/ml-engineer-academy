# Curriculum development status

Agent C owns `content/curriculum/**` and `docs/curriculum/**`. Current branch: `content/advanced-ai`; worktree: `C:/Users/hp/projects/ml-ea-int-curriculum`.

## Advanced publication batch 1 — 2026-12-09

Latest milestone: batch 13 adds seven portfolio units and ten complete offline
capstones. Eighty-five new lessons; catalog 109 published/176 planned. Project
library: sixteen runnable and 21 planned. Checks: 278 examples, 109 catalog + ten
draft compilations, 56 tests. Developing the last six portfolio/career lessons.

Latest milestone: batch 12 completes MLOps, sixteen of sixteen entries published.
Seventy-eight new lessons; catalog 102 published/183 planned. Tests: 257 trusted
blocks, 102 catalog + ten draft compilations, 53 tests. Developing thirteen portfolio
units plus ten runnable offline capstones. External deployment remains unclaimed.

Latest milestone: batch 11 adds delivery/cloud/orchestration/monitoring/retraining.
Seventy-three new lessons; catalog 97 published/188 planned. Checks: 242 examples,
97 catalog + ten draft sources, 53 tests. Developing the final five MLOps units;
portfolio lessons and reproducible capstones follow.

Latest milestone: batch 10 publishes five MLOps units. Sixty-eight new lessons;
catalog 92 published/193 planned. Tests: 230 executed blocks, 92 catalog + ten
draft compilations, 53 tests. Developing delivery/orchestration/monitoring and
retraining. Publisher preflight is now nonpartial on source-check failures.

Latest milestone: batch 9 completes Software Engineering, ten of ten published.
Sixty-three new lessons; catalog 87 published/198 planned. Validation: 218 examples,
87 catalog + ten draft strict MDX/KaTeX sources, 53 tests passed. Developing MLOps;
portfolio lessons and incomplete project implementations remain pending.

Latest milestone: batch 8 adds five Software Engineering foundations. Fifty-eight
new lessons; catalog 82 published/203 planned. Validation: 205 trusted examples,
82 catalog + ten draft strict compilations, 53 tests. Developing remaining five
Software Engineering units. MLOps and portfolio expansion remain pending.

Latest milestone: batch 7 completes all Specialized ML entries. Fifty-three new
lessons; Deep Learning 17/17, NLP/Generative AI 17/17, Specialized ML 21/21 published.
Catalog 77 published/208 planned; 191 executed blocks, 77 catalog + ten draft
compilations, 53 tests passed. Pending assigned entries: software engineering ten,
MLOps fifteen, portfolio thirteen. No incomplete project is promoted.

Latest milestone: batch 6 adds seven forecasting/recommendation lessons. Forty-six
new publications; catalog 70 published/215 planned. Checks: 176 trusted examples,
70 catalog + ten draft strict compilations, 53 tests passed. Developing the last
seven Specialized ML units. Optional Statsmodels training remains unexecuted.

Latest milestone: batch 5 adds seven Specialized ML units (all six computer-vision
entries plus time-series introduction). Thirty-nine new lessons; catalog 63/222
published/planned. Checks: 156 examples, 63 catalog + ten draft compilations,
53 tests passed. Developing remaining forecasting and recommendation/RL units.

Latest milestone: batch 4 completes Deep Learning and NLP/Generative AI (17 entries
each). Thirty-two new lessons, 74 new CPU checks and 96 new worked assessment items.
Catalog: 56 published/229 planned. Tests: 140 examples, 56 catalog + ten draft
MDX/KaTeX compilations, 53 tests passed. Developing Specialized ML; software
engineering, MLOps and portfolio remain pending. No new drafts were created.

Latest milestone: batch 3 publishes eight NLP foundations. Twenty-four new lessons
total; catalog 48 published/237 planned. All 120 trusted blocks and 53 tests passed;
48 catalog plus ten draft sources compiled. Remaining adaptation/retrieval/serving
lessons are being authored. Specialized ML and the other assigned tracks remain pending.

Latest milestone: batch 2 completes all 17 Deep Learning lesson entries. Sixteen
new publications total; catalog 40 published/245 planned. Validation: 100 executed
blocks, 40 catalog plus ten draft MDX/KaTeX compilations, 53 passing tests.
Currently developing NLP/Generative AI. Both isolated PyTorch download attempts
timed out; optional framework code is syntax checked, not claimed executed.

- Completed: eight new published Deep Learning lessons, 18 checked CPU blocks, 24 worked assessment items. Catalog: 32 published, 253 planned; track/module/lesson totals unchanged.
- Developing: remaining Deep Learning architecture/framework lessons, followed by NLP and generative AI.
- Pending: assigned specialized ML, software engineering, MLOps and portfolio units; external-track foundations remain the other authors' responsibility.
- Known issues: optional framework snippets are syntax checked and explicitly labeled; first PyTorch dependency download timed out. A second isolated installation is in progress. No heavy execution is claimed.
- Tests executed: 84 trusted examples; strict compilation of 32 catalog lessons plus ten existing drafts; 51 existing tests. Additional scope/optional-example checks run before commit.
- Integration: publication is now allowed beyond the historical 24-lesson snapshot. Exact registered publication counts and unassigned-track metadata are protected. Shared schema and frontend/backend files are unchanged.
- Decisions: main contained ba93b4e, so branch was created from main at 5d35571. Source generation and publication are separate; optional snippets never count as executed blocks. See ADVANCED_PUBLICATION_STATUS.md.

## Integration increment — 2026-12-09

- Completed: clean-worktree/remote/baseline checks; reused the existing unified integration worktree without resetting a branch. Base is unified commit `8a48ccbb5578d9b32f351fe0dbc5782d2924da54`.
- Completed: all 285 prerequisite lists reviewed; 232 corrected; automatic catalog-order chains replaced with an explicit concept policy and transitive reduction. Zero missing IDs, self-dependencies or cycles. Graph, mirrors and visible requirements stay synchronized through rebuilds.
- Completed: all 24 published lessons reviewed; targeted Python/derivative/regression/RAG fixes; explicit guide MCQ choices; strict whole-source code coverage and question-only assessment references.
- Completed: ten substantial editorial drafts, 21 draft code blocks and 30 draft assessment items. Catalog counts remain 18 tracks, 54 modules, 285 lessons, 24 published and 261 planned.
- Tests executed: 51 tests passed without warnings; all 66 published/draft blocks passed; 24 published + 10 draft sources passed strict MDX/KaTeX compilation; isolated rebuild preserved authored/generated content. Project contracts and quiz metadata checks passed.
- Current development: this integration increment is ready for coordinator review; further foundation authoring and draft promotion remain pending.
- Pending: 261 planned catalog entries (ten now have editorial drafts), 21 project implementations, later weekly assessment packs, complete mock interviews, browser integration/accessibility checks and broader CampusX verification.
- Known issues: six published units depend directly on still-planned foundations; the frontend's embedded adapter does not yet consume this planned-aware master catalog. Both are documented gaps, not silently bypassed. Local trusted execution remains unsuitable for learner submissions.
- Integration requirements/decisions: preserve publication counts; review draft promotion separately; frontend owns catalog adaptation and UI verification. No source/API/root edits, main merge or push. Full evidence: `INTEGRATION_STATUS.md` and `docs/curriculum/PUBLISHED_REVIEW.md`.

## Prior snapshot — 2026-12-08 (historical)

- Completed: master taxonomy, schema, prerequisite DAG, 18-week roadmap; 24 fully authored lessons including the first 15 Python lessons; 70 exercises, 40 quiz questions, five published assessment packs and six runnable projects.
- Current development: this milestone's authoring and validation work is complete; the next authoring increment is pending, not claimed as delivered.
- Pending: 261 planned lessons, 21 project implementations, later weekly assessments, full mock interviews and broader CampusX mapping. Four video titles are verified; original playlist membership is unknown.
- Known bugs: no unresolved failures in the declared final checks. Slow scientific-library startup is mitigated by one reusable worker, one BLAS thread and configurable bounded response time. The checker is not a sandbox.
- Final tests: 32 tests passed without warnings; all 45 lesson code blocks passed; all 24 authored MDX lessons compiled with strict KaTeX and static-content checks. Validation evidence is in `docs/curriculum/VALIDATION.md`.
- Integration requirements and coordinator decisions: see `docs/curriculum/CONTENT_CONTRACT.md`. Consumers must respect readiness and implement their own renderer/accessibility checks. No application integration, root configuration change, merge or push is included.

## Milestone 1 — catalog foundation (historical checkpoint)

- Completed: reviewed all 18 tracks; encoded topics and subtopics in `scripts/build_catalog.py`; strict manifest schema; explicit planned states; prerequisite graph generation.
- Developing: first two weeks of Python, execution checks and assessment system.
- Pending: deep NumPy/Pandas, mathematics, EDA, classical ML; advanced specializations and production projects.
- Known bugs: none identified in the validated first-fortnight examples; advanced coverage remains incomplete.
- Tests executed: Draft 2020-12 manifest validation; duplicate/path/structure checks; prerequisite DAG checks; all 15 Python examples executed with exact stdout equality.
- Integration: manifest paths are relative to this directory. Planned lessons intentionally have no file. Consumers must filter on status and must not offer planned lessons as readable.
- Decisions: no frontend/backend changes; no frontend integration assumed. Catalog is curriculum metadata, not an application API. Supplementary videos require verified titles and original URLs.

## Milestone 2 — applied foundations (historical checkpoint)

- Completed: consolidated NumPy and Pandas guides; explicit teaching-fixture provenance; derivatives, Bayes, leakage and least-squares lessons with stepwise derivations; backpropagation, RAG evaluation and serialization foundations.
- Tests executed: the first six applied guides passed 18 runnable blocks, including finite-difference gradient agreement and scratch/NumPy/library comparisons (33 blocks total with Python).
- Developing: project library, weekly/cumulative assessments, negative validator tests and reference verification.
- Pending: standalone deeper NumPy/Pandas labs; most advanced mathematical, ML, specialized and production lessons; real generative serving and deployment projects.
- Decisions: guides may cover several planned subtopics, but their later standalone lessons remain planned. Synthetic examples are explicitly identified and do not represent measured real-world results. RAG evaluation uses a lexical baseline and makes no claim of a working generator. Serialization exercises operate locally and do not deploy or register a model.

## Milestone 3 — projects, assessments and delivery checks

- Completed: 27 project briefs with explicit readiness; six complete runnable solutions (calculator, file processor, CSV analysis, visualization, SQL analysis and neural classifier); 70 structured exercises; 40 quiz questions; five published assessment assemblies; 16 later weekly tests explicitly planned.
- Completed: four CampusX video titles and authorship verified from original YouTube metadata, preserving links; taxonomy extended with k-NN, SVM and Naive Bayes; 18 tracks, 54 modules and 285 total lesson entries (24 published, 261 planned).
- Tests executed: all 45 trusted lesson blocks passed in a separate worker with fresh per-example globals and shared import cache, using a 300-second per-response bound on this slow-startup host. All 24 authored MDX lessons compiled with strict KaTeX and rejection of executable MDX nodes. Final project/validator suite including the worker regression test: 32 passed without warnings.
- Completed: offline rebuild command, strict readiness/reference/path/DAG checks, meaningful validator rejection tests, installation/execution instructions, exact observed top-level Python versions, npm lockfile and content-only integration contract. Node dependency installation reported zero vulnerabilities after the local KaTeX override.
- Known issues: repeated cold scientific-library imports can be very slow on this machine; the worker reuses imports and offers a bounded configurable timeout. It is a developer checker, not a sandbox. Playlist membership could not be established because YouTube returned no video rows; this is recorded as unknown.
- Pending: 261 lesson entries, 21 project implementations, weeks 3–18 assessment authoring, complete mock interview bank, broader CampusX mapping/membership verification and optional Excel/Parquet execution labs. Advanced foundation lessons do not imply completed advanced tracks.
- Integration requirements: consumers must respect planned/draft/published; support static MDX math and code without executing it; provide independent UI/accessibility checks. No frontend, API, runner, registry, cloud or real generator integration was added. See `docs/curriculum/CONTENT_CONTRACT.md`.
- Decisions for other agents: synthetic CSV is explicitly labeled CC0 teaching data; Iris is actual bundled data with provenance links. No fabricated benchmark results or live-service claims. Changes stay inside curriculum ownership; no root configuration, merge or push.
