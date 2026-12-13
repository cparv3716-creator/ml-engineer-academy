# Five-author integration preparation — 2026-12-09

Branch: `codex/five-author-preparation`, from clean `cb67c60`.

## Completed features

- Audited actual files in four ZIPs: agent 01 53, agent 02 52, agent 04 29, agent 05 55; 189 unique, owned lesson IDs. No canonical import or author-code execution.
- Consolidated source/archive/sidecar hashes, strict JSON, static MDX/KaTeX, actual fence/range checks, execution-evidence discrepancies and mathematical-evidence records for all 189 lessons.
- Preserved every original archive. Hash deduplication is implemented; no identical copies occurred in the current four deliveries. Oversized Plotly HTML evidence is streamed for hashes and quarantined, never extracted or rendered.
- Prepared `agent-03/chatgpt3-63-source.zip`: 37 exact frozen-main source files and 26 exact backend 684bb2c files, original metadata and per-file provenance; ZIP readback verified. Repeated preparation refuses to overwrite differing content.
- Verified agent 04 backend ZIP contains exactly 12 ensembles / 9 unsupervised / 12 evaluation sources; all 33 files match 684bb2c. They are not counted as completed author deliveries.
- Added all-five final coverage planner: requires five distinct authors and exact 285-ID coverage before external dry-run staging; provides no apply operation.
- Pinned the actual frontend's 42 confirmed presets with commit/path/SHA-256 provenance. Existing exact sidecar fields, unknown-preset rejection, source/range checks, strict MDX, archive limits and review/execution gates remain intact.

## Features currently being developed

Preparation is complete. No live import or author rewrite is active; waiting for the final agent 03 and agent 04 consolidated improvements and resolution of intake findings.

## Pending features

- ChatGPT 3: 63 completed author lessons. ChatGPT 4: remaining 33 improvements, then one final 62-lesson package. Missing delivered improvements total 96; exported sources do not satisfy that gate.
- Independent review, source/output reconciliation, external normalization to the existing import contract and fresh isolated execution of reviewer-approved candidates.
- Backend/coordinator publication-baseline coordination for the 59 planned entries, followed only later by one coordinated five-author integration.

## Known blockers

- 9 static MDX parse failures; 8 associated sidecar AST-range issues. No MDX security exceptions granted.
- 122 author execution records require reconciliation: 102 exact stdout mismatches, 20 source/fence mismatches, two exit discrepancies (overlap exists). Two Parquet runs explicitly lack PyArrow. Agent 04's 100 stdout differences are trailing newlines, not a reason to silently weaken matching.
- Five Plotly HTML assets exceed the unchanged importer member limit. Raw delivery layouts do not yet implement package.json import contracts. All 189 mathematical evidence records remain author-supplied, not independent sign-offs.

## Tests executed

- Final full pytest results: 155 passed, one opt-in Docker fixture skipped; see references/five-author-tests.log. New ownership/partial-set/duplicate/quarantine/confirmed-preset gates are tested together with existing importer safeguards.
- Canonical metadata validation passed: 18/54/285, 226 published / 59 planned; canonical MDX/KaTeX compilation checked separately.
- Author static audit: 180/189 MDX passes, 181/189 sidecar/range passes; 829 sidecar equations inspected. No author examples executed. Original archived checksums reverified after audit.

## Integration requirements and decisions

- Full handoff and every received/missing lesson ID: docs/curriculum/FIVE_AUTHOR_INTEGRATION_PLAN.md.
- Canonical manifest, lessons, overlays, original interactions and existing quality/provenance ledgers remain unchanged. Commits 46e952a, cb67c60 and their prior importer/validation history remain ancestors.
- This phase exports source and records audit metadata only. Do not run import apply, alter publication statuses, merge, push or deploy. Wait for complete final consolidated deliveries from all five authors.

---

# Curriculum quality and specialist integration — 2026-12-09

Branch: `codex/curriculum-quality-integration`. Preserved baseline: `46e952a`.

## Completed features

- Reusable specialist ZIP workflow: configured ownership, safe staging, sealed diffs, conflicts, static MDX/KaTeX, review gates, isolated Docker execution, exact stdout/intentional runtime errors, canonical/registry synchronization and recovery journals.
- Tested natural lesson validation with no mandatory 29-heading order or word-count gate. Identity, security, prerequisites, mathematics, execution and assessment validation remain in place. Legacy lessons remain compatible.
- Additive, source-bound quality/provenance tracker for all 285 IDs; original author review, specialist authorship, independent review, mathematical sign-off, code/sidecar verification, browser testing and teaching approval are distinct.
- Real Chromium acceptance of seven requested lessons at 1440x1000 and 390x844: six pass scripted workflows on both; Linear Regression fails on both. Saved 38 actual screenshots plus structured evidence, including edited Python, feedback/retry and numerical neuron training.
- All 226 published MDX sources, overlays, manifest, prerequisites, track mirrors and original sidecars remain byte-identical to 46e952a on this branch. No lesson regeneration, specialist import, publication promotion, push, merge or deployment.

## Features currently being developed

No additional lesson authoring is active. Integration preparation is implemented; specialist package acceptance and production/browser sign-off are pending external inputs and renderer fixes.

## Pending features

- Five actual consolidated ZIPs and coordinator-configured exact author ownership. No ownership split or author review is invented.
- Frontend owner: normalize display math before source/fence parsing; preserve following source lines after walkthrough highlighting. Coordinate inline-code formatting of bare matrix expressions.
- Re-run the optimized build and browser acceptance after those fixes; current browser results use the actual development server, not a production build.
- Backend owner: integration of the 59 planned lessons. No competing files or shared publication metadata were edited.
- Independent specialist mathematical and teaching reviews; optional GPU/framework/external-service execution.

## Known bugs and limitations

- Production build compiles/typechecks but fails prerender. First blocker: bare matrix expressions become rejected mailto links. A temporary formatting correction in the isolated test tree exposed Linear Regression math parsing swallowing all three Python fences and invalidating sidecar references. The latter is not a walkthrough-step limit issue.
- Visual inspection and DOM measurements confirm highlighted line 2 and following line 3 share the same row, pushing line 3 rightward on desktop and mobile. Full browser acceptance is zero despite six routes passing scripted functional checks.
- Many assertion-only numeric examples show no intermediate output. Some generated walkthrough explanations remain too generic; retain correct checks while specialists improve visible workings.
- Reviewer JSON is a trusted local attestation, not authenticated identity or automatic independent approval. New assessment IDs need coordinated bank placement; syntax-error teaching examples require curation. Intentional runtime errors are supported.

## Tests executed

- 556 trusted registered core examples re-executed with exact stdout. Optional frameworks are not certified.
- All 226 MDX lessons and 557 sidecar equations compiled with direct strict KaTeX; executable MDX rejection preserved.
- Full final pytest run: 147 passed, no failures or skips, recorded in references/integration-pytest.log; fixture-only actual Docker success/error runs use a pinned local image, nonroot/no-network/no-mount containers.
- Import rejection, static compiler, source sealing, drift-safe rollback and actual fixture file-transaction recovery tested. Transaction tests explicitly mock validator process adapters; real static/Docker tests are separate.
- Browser evidence: seven lessons, fourteen lesson/viewport visits, ten derivation captures and two edited-code/training sessions. No execution/network mocks. Both neuron updates matched weight 0.1000 and BCE 0.5759.

## Integration requirements and decisions

- Tooling branch edits only curriculum-owned content/tools/docs. Runtime/test files on isolated branch `codex/curriculum-engine-test` are exact frontend snapshot 34a84a0 at 4096033; no independently authored frontend fixes.
- See docs/curriculum/QUALITY_INTEGRATION_ACCEPTANCE.md for actual blockers, screenshots, evidence scopes and acceptance gates.
- Legacy quality-tracker.json remains a historical checkpoint. quality-integration-tracker.json is the current integration ledger; seven tested, six scripted passes, zero visual/production acceptances or independent teaching approvals.
- Source and sidecar hashes bind evidence; completed verification is not copied blindly onto replacements. Accepted specialist transactions preserve the stronger curated content and record reviewer/package provenance.

---

# Interactive curriculum upgrade status — 2026-12-09

Branch: `learn/lesson-upgrades`. Worktree: `C:/Users/hp/projects/ml-ea-int-curriculum`.

## Completed features

- Upgraded all 226 currently published lessons with inspected teaching additions, readable code, line walkthroughs, worked practice and exact v1 interaction sidecars.
- Backpropagation reference teaches analytical derivatives before finite differences/autograd, with numerical forward/backward passes and a multilayer example.
- Coverage: 226 educationally reviewed/improved; 154 mathematical walkthroughs; 226 code walkthroughs/configurations/executed lesson receipts; five supported experiment configurations.
- Preserved every lesson ID and publication state: 18 tracks, 54 modules, 285 entries; 226 published, 59 planned. Manifest bytes match a1ed20e.
- Guarded source overlays survive regeneration. Refreshed generated statement explanations for 225 lessons while retaining all code/data fences, authored teaching prose and the hand-authored reference.
- Corrected forecast exercise arithmetic, a malformed nonzero-slope condition, debugger assignment timing, TF-IDF rounding, cosine dimension validation and command-versus-mathematics tracking.

## Features currently being developed

No remaining publication upgrade is available in this baseline. Current main still has 226 published / 59 planned entries; the owning agent's remaining publication merge has not arrived.

## Pending features

- Review the 59 planned lessons after their owning publication merge; their tracker dimensions remain pending.
- Frontend rendering/execution and browser accessibility/interaction verification for all 226 sidecars. Browser-verified count is zero.
- Additional subject-specific experiment presets in interactions-backlog.json. Only single-neuron, linear-regression and gradient-descent are used.
- Optional framework/GPU/external-model runs. Their syntax is checked; heavy/framework execution is not certified.

## Known bugs and limitations

No known validation failure remains in the delivered content scope. The premature acceptance of one retrieval batch and subsequent formatting fixes are documented in historical notes below. Command walkthroughs no longer inflate mathematical coverage; a regression test enforces this. Authored interaction data does not prove frontend implementation or browser testing.

## Tests executed

- 94 pytest checks passed, including full regeneration byte preservation and actual offline capstone executions.
- 556 registered trusted core Python blocks executed successfully with exact expected stdout checks; receipts match all 226 current source hashes.
- 226 published MDX sources compiled with static-MDX restrictions and strict KaTeX; 557 sidecar derivation equations rendered strictly.
- Manifest schema/version/IDs/paths, prerequisite synchronization/cycles, quizzes, projects and source/example registration validated.
- Ownership and whitespace checks passed. No frontend/backend or root configuration changes.

## Integration requirements

Use optional interactions/<actual-lesson-id>.json under the exact version 1 contract. fenceIndex counts every fenced block from zero; line ranges are one-based and inclusive. Treat derivation/code/knowledge data as authored, not browser verified. New renderers/presets belong to the frontend agent. Do not overwrite reviewed overlays or infer publication from a planned path.

## Decisions other agents need to know

The manifest remains authoritative and unchanged. Canonical reviewed sources live in lesson-upgrades/content; rebuild restores them and exact registered examples. The all-285 quality tracker keeps publication, review, mathematics, code, execution, experiment authoring and browser verification separate. See references/lesson-upgrade-validation.json for the final evidence snapshot and LESSON_UPGRADE_STATUS.md for milestones. No merge into main or push was performed.

## Historical progress notes

# Interactive upgrade milestone 2 — 2026-12-09

Completed: ten reviewed lessons, eight math walkthroughs, ten code walkthroughs, ten interaction sidecars and ten executed lesson receipts; five supported experiment configurations. Tests: 556/556 core examples, 77 pytest checks, 226 MDX sources, 45 sidecar equations passed. In development: thirteen foundational Python upgrades. Pending: remaining publications and later merged lessons; browser verification for every interaction. Known limitations: optional PyTorch examples not executed; no frontend rendering claim. Integration: static v1 sidecars only; unsupported presets remain in the backlog. Publication metadata unchanged.

# Curriculum development status

## Interactive upgrade milestone 1 — 2026-12-09

- Branch: learn/lesson-upgrades, clean main baseline a1ed20e containing 44dea99. Manifest remains 226 published/59 planned, 285 IDs across 18 tracks/54 modules.
- Completed: reference backpropagation rewrite, exact interaction-v1 validator and sidecar KaTeX checks, all-ID quality tracker, source-hashed execution receipts, canonical reviewed-source overlays and rebuild preservation.
- Tests: reference core examples pass; 77 tests pass, including sidecar rejection and all-fence range/coverage checks. Full curriculum execution outcome is recorded in LESSON_UPGRADE_STATUS.md.
- Developing: ten-lesson foundation pilot, then systematic batches of 10–15 across published content. Ultimate scope is all 285 lessons after remaining publications merge.
- Pending: educational review for untouched lessons, unsupported subject experiments, and all actual browser interaction verification.
- Known limitations: optional PyTorch is syntax checked, not claimed executed. Sidecar authorship is not UI implementation. No unfinished metric lessons or competing publication metadata are modified.
- Integration: only confirmed presets; exact root/block keys; zero-based all-fence indices; one-based inclusive lines. New requirements are in interactions-backlog.json. No frontend/backend changes, merge into main or push.

Agent C owns `content/curriculum/**` and `docs/curriculum/**`. Current branch: `content/advanced-ai`; worktree: `C:/Users/hp/projects/ml-ea-int-curriculum`.

## Advanced publication completed — 2026-12-09

- Completed: all 91 remaining assigned lessons published in fourteen batches. Deep Learning 17/17, NLP/Generative AI 17/17, Specialized ML 21/21, Software Engineering 10/10, MLOps 16/16, Portfolio/Interviews 13/13.
- Completed: 230 new tested CPU blocks, 182 worked exercises, 91 MCQs and six mixed applied track packs. Catalog: 18 tracks, 54 modules, 285 entries; 115 published and 170 planned. Overall banks: 252 exercises, 131 quiz questions, eleven published packs.
- Completed: ten complete offline capstones with code, READMEs, data/provenance, actual metrics, extensions and interview guidance. Project library: sixteen runnable, 21 earlier specifications still planned. Results include source/fixture hashes and Python/NumPy/Pandas/scikit-learn versions.
- Current development: completed this publication increment; no remaining planned lesson entries in assigned tracks.
- Pending: 170 entries in unassigned tracks; their unavailable prerequisites; 21 earlier real-data/deployment projects; later weekly packs; broader CampusX mapping; optional framework execution and frontend-owned display checks.
- Known limitations: 32 framework snippets are syntax checked and explicitly unexecuted. Two isolated CPU PyTorch downloads timed out. No GPU, paid API, cloud, Docker, external registry or orchestration run is claimed. Core capstones run offline.
- Tests executed: 296 trusted blocks; strict static MDX/KaTeX for 115 published plus ten earlier drafts; complete capstone runs and parity tests; schema/IDs/paths/graph/banks/project validation; rebuild preservation. Final pytest result: 59 passed in 13.84 seconds; exact commands are recorded in docs/curriculum/VALIDATION.md.
- Integration requirements: preserve existing schema, prerequisite graph and unassigned track metadata. Published content is eligible for the frontend's existing loader contract; actual display remains owned by frontend. No src/api/apps/services/root configuration edits.
- Decisions: branch content/advanced-ai starts at main 5d35571, containing ba93b4e. No branch reset, merge or push. No new draft collection. Original pending projects were not renamed or silently replaced. Exact batch evidence: ADVANCED_PUBLICATION_STATUS.md.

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

## Milestone 3: thirteen foundational Python lessons

Reviewed and improved thirteen additional published lessons: introduction/setup, types, operators, conditions, strings, collections, functions, comprehensions and problem solving. Each retains its original teaching content and adds a precise trace, debugging guidance, progressive hints, worked solution and explanatory knowledge check. All core and optional code fences have line walkthroughs. No unsupported Python experiment preset is used.

Cumulative tracker: 23 reviewed/improved, 23 code walkthroughs/configurations/executed lesson receipts, eight math walkthroughs, five supported experiments, zero browser-verified interactions. Validation: 226 published MDX sources and 45 sidecar equations compiled; 77 tests passed, including regeneration preservation. A set-notation MDX-expression error was corrected in both source and generated lesson before acceptance. Publication totals remain 226/59.

## Milestone 4: twelve Python design lessons

Added actual-state traces, internal workings, progressive hints, worked debugging solutions and explanatory checks for lambdas, recursion, OOP, inheritance, encapsulation, modules, exceptions, files, iterators, generators, decorators and type hints. Expanded compact executable statements and explained all meaningful code lines. Cumulative: 35 reviewed/improved lessons with code walkthroughs, sidecars and source-hashed core execution receipts; eight mathematical walkthroughs; five supported experiments; browser verification zero. Validation: 77 tests, 226 MDX sources, 45 sidecar equations and targeted core executions passed. Next batch: four reliable-Python lessons, five NumPy lessons and pandas ingestion. No publication metadata changed.

## Milestone 5: reliability and NumPy, ten lessons

Completed the remaining four Python lessons and five NumPy lessons, plus pandas format ingestion. Topic-specific walkthroughs distinguish logging filters, independent test oracles, descriptor state, view/copy behavior, broadcast cross-products, contractions, random state and benchmark units. Cumulative: 45 reviewed/improved/code/configuration/executed lessons, eleven mathematical walkthroughs, five supported experiment sidecars, zero browser verifications. All 31 published Python lessons and all six NumPy lessons are reviewed. Checks: 77 tests, 226 MDX sources, 56 sidecar derivation steps, and targeted core execution passed. Next: remaining pandas and scientific plotting/numerics. Publication metadata unchanged.

## Milestone 6: pandas and scientific computing, ten lessons

All eight pandas lessons now have specific tracing and debugging activities; this batch completed the remaining six and added Matplotlib, Seaborn, Plotly and SciPy. Worked examples explain label/position alignment, missingness, group transforms, join multiplication, calendar boundaries, numeric range checks and plot aggregation. Plotly serialization is explicitly separate from browser rendering. Cumulative: 55 reviewed/improved/code/configuration/executed lessons, fourteen mathematical walkthroughs, five supported experiments, zero browser verifications. Validation passed: 77 tests, 226 MDX sources, 67 sidecar equations and targeted core examples. Next: remaining data ecosystem and acquisition lessons. Manifest unchanged.

## Milestone 7: data ecosystem and acquisition, ten lessons

Completed every published data-tools lesson. This batch covers Statsmodels, SymPy, scikit-learn, Joblib, Requests, BeautifulSoup, SQLAlchemy, CSV/JSON, Excel/Parquet and SQL. Offline parsing is explicitly distinguished from live provider verification, and SQL execution is distinguished from browser execution. Cumulative: 65 reviewed/improved/code/configuration/executed lessons, seventeen mathematical walkthroughs, five supported experiments, zero browser verifications. Passed: 77 tests, 226 MDX sources, 80 sidecar equations and targeted core examples. A raw SQL less-than sign in prose was corrected to inline code before acceptance. Next: ten already-published algebra/linear-algebra lessons; unfinished math/ML publications remain untouched.

## Milestone 8: ten algebra and linear-algebra lessons

Added revealed mathematical steps with named symbols and actual calculations for affine inverses, stable log-sum-exp, weighted sums, tensors, projection, inverses, rank, bases, eigenvectors and SVD. Retained original checked examples and added code walkthroughs plus worked misconception checks. Fixed an existing broken nonzero-slope condition via the preserved source overlay. Cumulative: 75 reviewed/improved/code/configuration/executed lessons, 27 mathematical walkthroughs, five experiments, no browser verification. Validation: targeted core execution, 77 tests, 226 MDX sources and 125 sidecar equations passed. Next: eleven remaining calculus/statistics publications; planned lessons remain untouched.

## Milestone 9: eleven calculus/statistics lessons

Every published mathematics lesson now has a reviewed step-by-step mathematical walkthrough, named symbols, worked values and code walkthroughs. Added independent arithmetic regression checks for projection, mixed curvature, oscillation, changed targets, broadcast comparisons, confidence endpoints, asymmetric KL and rank truncation. Cumulative: 86 reviewed/improved/code/configuration/executed lessons, 38 mathematical walkthroughs, five supported experiments, zero browser verifications. Passed: 85 tests, 226 MDX sources, 179 sidecar equations and targeted core examples. Corrected an MDX-sensitive comparison in explanatory prose before acceptance. Next: twelve EDA publications. Manifest remains unchanged.

## Milestone 10: twelve EDA lessons

Completed every published EDA lesson. Added explicit reasoning for observation units, overlapping quality flags, missing-data denominators, outlier investigation, paired rows, group reversals, moment conventions, covariance, histogram area, leakage and reproducible reporting. Cumulative: 98 reviewed/improved/code/configuration/executed lessons, fifty mathematical walkthroughs, five supported experiments, zero browser verifications. Passed: 85 tests, 226 MDX sources, 213 sidecar equations and targeted core execution. Next: thirteen already-published ML foundation lessons; all unfinished publications remain unchanged.

## Milestone 11: thirteen ML foundations lessons

Completed all published ML foundations: learning paradigms, task framing, parameters, evaluation boundaries, generalization, bias/variance and cost-sensitive decisions. Added actual intermediate arithmetic, source-preserving readable code, derivations and misconception feedback. Cumulative: 111 reviewed/improved/code/configuration/executed lessons, 63 mathematical walkthroughs, five supported experiments, zero browser verifications. Passed: 85 tests, 226 MDX sources, 264 sidecar equations and targeted core execution. Next: twelve preprocessing publications, then the remaining advanced and development publications. No publication metadata changed.

## Milestone 12: twelve preprocessing lessons

Completed all published preprocessing lessons with explicit training-only state, cross-fitted target statistics, missing-overlap/zero-scale policies, exact bin edges, and representation meaning. Added worked mathematical and code walkthroughs without changing the published IDs or statuses. Cumulative: 123 reviewed/improved/code/configuration/executed lessons, 75 mathematical walkthroughs, five supported experiments, zero browser verifications. Passed: 85 tests, 226 MDX sources and targeted core execution; strict sidecar KaTeX passed. Next: fourteen remaining deep-learning publications, preserving optional framework execution limitations.

## Milestone 13: fourteen deep-learning lessons

Every published deep-learning lesson is now reviewed, including the progressive backpropagation reference. This batch adds explicit neuron/window/state/attention traces and readable scratch implementations, while distinguishing gradient recording, optimizer updates, module mode and optional framework execution. Cumulative: 137 reviewed/improved/code/configuration/executed lessons, 89 mathematical walkthroughs, five supported experiments, zero browser verifications. Passed: 85 tests, 226 MDX sources, 367 sidecar equations and trusted core execution. Optional Torch/TensorFlow blocks remain syntax-checked only. Next: ten language/NLP lessons followed by retrieval and software engineering.

## Milestone 14: ten NLP/language-model lessons

Added Unicode/token-window traces, exact TF-IDF convention checks, embedding geometry, classification metrics, masked-token versus attention-mask distinctions, causal alignment, perplexity, LoRA parameter counts and structured-output validation. Corrected the existing TF-IDF norm rounding in its preserved source. Cumulative: 147 reviewed/improved/code/configuration/executed lessons, 97 mathematical walkthroughs, five experiments, zero browser verifications. Passed: 85 tests, 226 MDX sources, 391 sidecar equations and trusted core execution. Optional models remain syntax-checked only. Next: seven retrieval publications and five software foundations.

## Milestone 15: retrieval and engineering foundations, twelve lessons

All published NLP/Generative AI lessons are now reviewed. Added access-aware retrieval reasoning, source/answer evidence distinctions, chunk offsets, fusion/tie handling, macro/pooled metrics, KV capacity and five software foundation labs. Fixed cosine dimension truncation by explicitly rejecting mismatched vector widths. Read-only Git commands now have exact fence/line walkthroughs in the static interaction contract. Cumulative: 159 reviewed/improved/code/configuration/executed lessons, 108 mathematical walkthroughs, five experiments, zero browser verifications. Validation correction: this batch was committed before its failed MDX result was inspected. An unescaped comparison in the Big O exercise must be fixed and MDX/core/test checks rerun; the 159 reviewed records are authored, not yet all covered by current execution receipts. Next: eleven service/artifact lessons, then operations and specializations.

## Milestone 16: eleven service/artifact lessons and validation corrections

All published software-engineering lessons are reviewed. Added request-shape/feature semantics, explicit Pydantic coercion distinctions, configuration provenance, environment identity, debugging, release evidence, trusted serialization, batch alignment, Dockerfile and DVC command walkthroughs. Resolved the premature milestone-15 acceptance: both its formatting fix and this batch now pass validation. Fixed command walkthroughs incorrectly inflating four mathematical statuses; the new regression test enforces a real derivation for every complete mathematics flag.

Cumulative corrected totals: 170 reviewed/improved/code/configuration/executed lessons, 112 mathematical walkthroughs, five experiments, zero browser verifications. Passed: 86 tests, 226 MDX sources, 429 sidecar equations and trusted core execution. The first full-suite retry timed out at the prior 60-second rebuild limit; after allowing 300 bounded seconds for the larger filesystem workload, the full byte-hash preservation test passed unchanged. Next: ten MLOps operations lessons.

## Milestone 17: ten production-operations lessons

All published MLOps lessons are reviewed. Added concrete static architecture/state diagrams, release-evidence identity, DAG retries, no-data monitoring, label maturity, compatibility-aware rollback and point-in-time feature availability. Cumulative: 180 reviewed/improved/code/configuration/executed lessons, 119 mathematical walkthroughs, five experiments, zero browser verifications. Passed: 86 tests, 226 MDX sources, 450 sidecar equations and trusted core execution. Next: eleven vision/time-series lessons, then recommendations/RL, portfolio and development fundamentals. Planned publications and publication metadata remain untouched.

## Milestone 18: eleven vision/time-series lessons

Added pixel/dtype, local kernel, pooled classification, box overlap, segmentation, transfer-state, temporal decomposition, ACF/difference, lag availability and rolling forecast teaching activities. Corrected the forecasting exercise and registered answer from inconsistent one/two errors to the displayed two/four errors, mean three. The kernel exercise now explicitly chooses an asymmetric kernel to expose a transpose error. Cumulative: 191 reviewed/improved/code/configuration/executed lessons, 130 mathematical walkthroughs, five experiments, zero browser verifications. Passed: 86 tests, 226 MDX sources, 486 sidecar equations and trusted core execution. Next: ten recommendation/RL lessons, then thirteen portfolio and twelve development lessons.

## Milestone 19: ten recommendation/RL lessons

Completed every published specialized-ML lesson. Added observation masks, metric geometry, simultaneous factor gradients, ranking conventions, environment stopping flags, policy averaging, terminal backups, epsilon-greedy probabilities and detached DQN targets. Cumulative: 201 reviewed/improved/code/configuration/executed lessons, 140 mathematical walkthroughs, five experiments, zero browser verifications. Passed: 86 tests, 226 MDX sources, 519 sidecar equations and trusted core execution. Next: thirteen portfolio and twelve development publications. A focused correction to shared generator/mutation wording is prepared and will receive its own tests and walkthrough-only refresh before final acceptance.

## Milestone 20: thirteen portfolio lessons

Completed published portfolio teaching around the real local capstone commands: CSV/report/SQL contracts, baseline comparisons, class/cluster metrics, visible negation failures, bounded neural fitting, chronological forecasts, trusted packaging and evidence-backed resume claims. Added topic-specific architecture diagrams and progressive hints with scoped results. Cumulative: 214 reviewed/improved/code/configuration/executed lessons, 152 mathematical walkthroughs, five experiments, zero browser verifications. Passed: 92 tests in the full suite, eight focused statement/walkthrough tests, 226 MDX sources, 552 sidecar equations and trusted core execution. Generator/coroutine, mutation, decorator and docstring explanations are corrected in the reusable authoring helper; a guarded walkthrough-only refresh will apply them to earlier batches while preserving code, teaching prose and the hand-authored reference. Next: twelve development publications and final validation.

## Milestone 21: twelve development lessons; all available publications covered

Completed computer/encoding/resource, process/environment, filesystem, CLI, editor/interpreter, notebook, hosted-runtime, Git, venv and packaging activities. Added concrete state diagrams and a precise debugger assignment-time correction. Current main was checked at e6a94cf and still contains 226 published / 59 planned entries. The 59 unfinished publications remain untouched and pending in the all-285 tracker.

Cumulative: 226 reviewed/improved/code/configuration/executed lessons, 154 mathematical walkthroughs, five supported experiments, zero browser verifications. Passed: 94 tests, 226 MDX sources, 557 sidecar equations and trusted core examples. Recorded the nonsecret Python/package validation environment. Next: guarded refresh of earlier generated statement walkthroughs, preserving every code/data fence and the hand-authored reference, followed by final source-hashed execution and curriculum validation.


## Four-author staging milestone 1 — 2026-12-10

- Preserved preparation commit `8f30591`, upgrades at `46e952a`, original archives and all provenance; branch `codex/four-author-staging`.
- Found the final ChatGPT 4 consolidated 62-lesson ZIP in Downloads and copied it byte-for-byte to the inbox. The older 29-lesson ZIP and 33-lesson source ZIP remain intact and are excluded as deliveries.
- Prepared 222 external candidates: 53 + 52 + 62 + 55. Canonical lessons/manifest are still unchanged at this checkpoint; no ChatGPT 3 delivery is selected.
- All 222 candidates pass static MDX/KaTeX and the actual trusted frontend sidecar contract. Prose repairs preserve incoming code bytes and fence order; retained worked reasoning, assessment objectives and regression labs supplement author sources.
- Isolated Docker execution is in progress. Exact timing output is hardware-dependent; two observed benchmark discrepancies require explicit qualification, not replacement with fabricated expected values. Three lessons require the canonical CSV fixture in the disposable guest.
- Tests: pre-import curriculum suite 158 passed / 1 skipped; four focused curation/guard tests pass; frontend typecheck and lint pass. Full frontend unit run initially found one stale Backpropagation fallback test; the test now validates the actual authored sidecar against exact source lines.
- Integration: reuse the existing frontend engine snapshot `8d74ba5`; no independently rebuilt renderer or backend changes. Legacy generators are blocked from overwriting a staged specialist snapshot. Independent teaching approval and optional native/GPU execution remain separate, pending states.
- Pending: finish isolated execution, transactional apply with external rollback journal, final canonical tests/build and real production desktop/mobile checks before staging acceptance.


## Four-author staging milestone 2 — 2026-12-10

The transactional import applied 685 files after all 222 candidate lessons passed 1,234 isolated core checks and the trusted frontend interaction contract. Two hardware-dependent benchmark examples are explicitly optional; a display-only signed-zero normalization leaves Backpropagation training unchanged. Three fixture-dependent lessons now pass with the canonical synthetic CSV streamed into the disposable guest. Initial failures are retained as evidence.

Canonical validation passes with 18 tracks / 54 modules / 285 IDs: 259 published, 26 planned. Exactly 33 new publications belong to ChatGPT 4's Ensembles, Unsupervised and Evaluation tracks. All 63 ChatGPT 3 lesson source hashes remain unchanged, including absent planned files. Prerequisites are unchanged. Strict compilation passes all 259 MDX lessons and 1,206 sidecar derivation steps. The external journal preserves pre-import bytes and supports drift-safe rollback.

In development: final full suites, production build and production browser acceptance. Optional native/GPU/service examples and independent teaching/mathematical approval are not represented as passing execution or human review. No known remaining canonical identity, range or static compilation blocker at this checkpoint.


## Four-author staging milestone 3 — production acceptance, 2026-12-10

Completed the production build (296 routes), strict display-mode KaTeX validation (259 lessons / 1,206 sidecar steps), 1,234 isolated core checks, 161 curriculum tests and 417 frontend unit/component tests. Each suite has one documented skip. Frontend typecheck and lint pass. A local dependency junction initially blocked Turbopack; it was preserved under ignored dist/node_modules and a lockfile-exact local install succeeded without root configuration changes. A misplaced backup also caused a typecheck heap failure before its path was corrected; the final build passes.

The first 28-session browser pass found two real mobile overflows in Model Monitoring. Reformatting its five tables into vertical cases preserves every label/value and code fence. All 12 core checks were replayed, compilation repeated, and the four monitoring viewport/theme sessions now pass. Final combined acceptance is 28/28 sessions with zero console errors. Actual intro/math screenshots and inspected contact sheets are retained. Backpropagation's original public coding question described MSE while the engine checked sigmoid/BCE; its stable ID now has matching instructions and a stable-sigmoid worked solution. The MSE MCQ now names its loss explicitly; its earlier worked lab remains in the lesson.

The browser regression tests were updated to use actual sidecar titles/ranges, actual registered answers, the intended Python cell and scoped experiment controls. Initial stale-selector and paste-indentation failures are preserved in logs. Final regression replay passed all seven tests (2.7 minutes), including the actual registered stable-sigmoid answer through its public deterministic checker. The authored solution is tested in the actual browser checker rather than a replacement solution.

The all-285 tracker distinguishes 259 source/code/sidecar-verified lessons, 222 specialist integrations and seven browser-tested lessons from independent review: independent teaching/mathematical approval remains pending. Optional native/GPU/service examples are not certified; a monitoring-specific experiment is still a frontend capability gap. ChatGPT 3's 63 sources and all backend infrastructure remain untouched. No push, merge or deployment.

The opt-in generic importer isolation fixture also passed separately against the explicit local RepoDigest (one additional test); the original digest guard was preserved. Whitespace review retained 47 warnings from exact original code/output spacing and raw command logs, with zero unexpected prose issues. All seven final production regression tests pass.


## Final ChatGPT 3 integration milestone 1 — 2026-12-10

Located and hash-verified the final 63-lesson ZIP in Downloads, preserving a byte-identical inbox copy. Exact ownership is 23 Mathematics / 13 ML Foundations / 8 Dimensionality / 19 Supervised lessons; all 63 IDs, canonical paths and matching sidecars were checked. The accepted 222 lesson sources and their ledgers remain untouched. Commit 69fc6e4 remains the branch ancestor; 0d95597 remains preserved on the separate DSA frontend branch, which is not merged or modified here.

Prepared external candidates retaining earlier worked reasoning, objectives and regression programs. Added a strict adapter for the author's snake_case execution evidence, preserving expected and actual values separately. Repaired one malformed MAE cases-row delimiter without changing its subgradient interval. All 63 candidates now pass static MDX/display-mode KaTeX and the actual frontend sidecar contract. The isolated 347-check core replay is in progress; four explicitly qualified optional examples remain outside that core at this checkpoint.

In progress: source-bound final-author receipt migration, publication of only the remaining 26 entries after execution acceptance, full tests/build and fresh browser evidence. The historical four-author snapshots will remain immutable; final-author authorization is recorded separately. No frontend/backend source or root configuration changes.


## Final ChatGPT 3 integration milestone 2 — 2026-12-10

Applied the reviewed 206-file final-author transaction. Exactly 26 statuses changed; all 285 entries are now published with zero planned/draft entries. The existing 222 author lesson/sidecar bytes and historical receipt records are preserved. Canonical validation passes: 18 tracks / 54 modules / 285 unique IDs; 592 exercises, 301 quiz questions, and 1,582 registered core blocks. Strict compilation passes all 285 MDX lessons and 1,649 sidecar math steps. No lesson source is missing.

Final author CPU replay: 348 exact-output core checks across all 63 lessons, including 127 retained regression fixtures. The dynamic math import was replaced by explicit expm1 and replayed; the MAE interval delimiters were repaired in source and sidecar. Three optional examples remain qualified: two UMAP framework demonstrations and one retained CLT demonstration without a registered exact-output baseline. None is claimed as independently executed. Historical four-author optional/runtime boundaries remain unchanged.

In progress: complete curriculum suite with pinned Docker fixture, frontend checks/unit tests, production build and representative browser acceptance. No frontend/backend/root configuration changes. The final report will be committed separately after acceptance.


## Final ChatGPT 3 integration milestone 3 — final acceptance checks

All 166 curriculum tests pass, including the pinned Docker fixture; 444 frontend unit/component tests pass with one optional HTTP-simulation skip. Typecheck/lint and production build pass; 322 pages are generated. Both test suites contained an old assumption that the live catalog always has a planned lesson. That coverage now uses isolated catalog/filesystem fixtures, preserving rejection/path/publication checks while the live catalog correctly has zero planned entries. Original failed attempts are retained in logs.

A production mobile preflight across every new author-03 lesson found three wide tables: distribution families, regression/classification/clustering comparisons and self-supervised objectives. Only those tables were rearranged vertically; their full original header/cell matrices are retained in provenance. Code bytes/fence order remain unchanged. All 18 affected core checks were replayed, source-bound receipts refreshed, and an external amendment journal recorded the change. The fresh preflight passes all 63 lessons at 390px with no page overflow.

All seven production interaction regression tests pass, including real Python editing/reset/isolation/sharing/stdin/stop, package outputs, DuckDB SQL, native-code rejection, supported teaching controls, theme/layout and authored assessments. Representative viewport/theme acceptance is completing in independent browser contexts; completed identical-source sessions are reused explicitly, never inferred. Final report and report-only commit remain pending that last check.


## Final ChatGPT 3 integration milestone 4 — 2026-12-13

Acceptance complete: 285 published lessons, zero planned/draft/missing files, no duplicate IDs or broken prerequisites. All 44 source-bound representative sessions pass across 11 lessons in desktop/mobile and light/dark themes, with zero captured console errors. Dark desktop/mobile walkthrough screenshots were visually inspected; full independent teaching approval remains pending. Initial parallel Python package-load failures were retained and cleared by serial retries. All 63 imported lessons separately pass production mobile layout checks at 390px.

Completed tests: 166 curriculum tests, 444 frontend tests (one optional HTTP-simulation skip), TypeScript, ESLint, production build (322 pages), strict MDX (285 lessons), strict sidecar KaTeX (1,649 steps), seven production interaction regression tests. Fresh Docker replay passed 348 final-author core examples; 1,234 earlier core receipts remain source-bound and unchanged. Three final-author optional examples remain uncertified. No frontend/backend infrastructure changes, push, main merge or deployment.

Integration requirements: coordinator review and release approval remain external. Recovery journals support amendment-first, initial-transaction-second rollback. All 285 lesson IDs are tracked separately from optional examples, project/assessment publication and independent peer review. The final report is committed separately from the tested content.


## Main reconciliation milestone 1 — 2026-12-13

Preserved original staging HEAD and created the requested backup before merging fetched `origin/main` (`cff35eb`). Resolved only the two test conflicts semantically: actual current sidecars/questions/solutions and exact ranges coexist with frontend companion/fallback and browser behavior coverage. The 285 lesson/sidecar pairs, manifest, prerequisites and provenance remain unchanged. The inbox is read-only, hash-checked and untracked; frontend/backend/DSA implementation trees match main.

Passed so far: canonical validation, all 166 curriculum tests with the pinned Docker fixture, strict compilation of 285 lessons / 1,649 sidecar math steps, and production build (322 pages). In development: final parameterized unit-test replay, TypeScript/lint replay, production browser acceptance, merge commit and explicitly authorized staging push/PR. No validator has been weakened. Initial test fixture failures are retained in logs. No main push, PR merge or deployment.


## Main reconciliation milestone 2 — acceptance complete, 2026-12-13

All checks now pass: 166 curriculum tests with pinned isolation fixture, 733 frontend tests (one optional HTTP-simulation skip), TypeScript/ESLint, strict MDX (285 lessons) and KaTeX (1,649 sidecar steps), production build (322 pages), seven production interaction tests and 44/44 representative sessions across 11 lessons / two viewports / two themes. No captured browser console errors. The completed desktop-light checkpoint was preserved before bounded viewport sharding; the final source/hash/assertion/screenshot union passed. Two fresh captures were visually inspected separately; independent academic review remains pending.

Completed semantic conflict reconciliation, canonical/provenance preservation and reproducible command documentation. Known limitations remain optional heavyweight runtimes, unconfigured HTTP simulation, generic build-path KaTeX warnings and independent academic/teaching approval. Next: final Git review, explicit two-parent merge commit, authorized staging push and draft PR. Do not push main, merge the PR or deploy. The inbox remains untracked and hash-identical. No backend or DSA worktree changes.
