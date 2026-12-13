# Lesson upgrade progress — 2026-12-09

Branch: `learn/lesson-upgrades`. Worktree: `C:/Users/hp/projects/ml-ea-int-curriculum`.
Baseline: clean `main` at `a1ed20e`, containing advanced commit `44dea99`.
Manifest verified: 18 tracks, 54 modules, 285 IDs; 226 published and 59 planned.
No publication metadata or unfinished math/ML lesson is changed.

## Milestone 1: reference and reusable authoring checks

The actual reference ID is `deep-learning-backpropagation-and-chain-rule`.
Its revised lesson derives a half-squared-error identity neuron before checking
gradients, then derives a nonlinear hidden-layer backward pass. Analytical,
finite-difference and automatic differentiation have separate explanations.
All displayed values, update conventions and code lines have teaching context.
The PyTorch block is optional and explicitly not claimed executed.

Interaction sidecars follow the exact v1 contract and remain static data. Checks
reject extra fields, unsupported presets, duplicate IDs, invalid answer indices,
incorrect all-fence indices and out-of-range one-based line spans. KaTeX validates
sidecar derivation steps as well as lesson math. No UI components are invented.

`quality-tracker.json` covers every ID. Unreviewed dimensions remain pending,
including every browser-interaction result. Execution receipts are source-hashed;
authored sidecars are not proof of frontend implementation or browser testing.

Reviewed content is retained under `lesson-upgrades/content` as published-source
overlays, not new draft lessons. Regeneration restores those sources and exact
registered code checks. IDs, questions' objective links and publication states
remain stable. The normal curriculum validator also checks sidecar integrity.

## Ongoing systematic scope

1. Complete the reference lesson and initial ten-lesson foundation pilot.
2. Continue published Python/data lessons in batches of 10–15, then math/ML and
   advanced subjects; inspect actual sources before changing them.
3. Record unsupported subject interactions in a structured backlog. Only
   `single-neuron`, `linear-regression` and `gradient-descent` are confirmed presets.
4. Preserve unfinished math/ML work; review its remaining lessons after merge.
5. Validate examples, MDX, mathematics and regeneration; update tracker and commit
   every batch. No frontend/backend changes, main merge or push.

Coordination observation: the math/ML worktree had active changes in six supervised
metric lessons and their publication banks. Those paths are excluded from the pilot.
`supervised-gradient-descent` is currently planned; use the already-published
`deep-learning-sgd-momentum-and-rmsprop` for optimizer teaching without publishing
or modifying that unfinished classical lesson.

## Reference validation checkpoint

- All five new reference core blocks executed with exact stdout checks.
- 226 published MDX sources and eleven sidecar equations compiled under strict KaTeX.
- 77 tests passed, including source-overlay rebuild preservation and sidecar rejection tests.
- Whole-curriculum execution reached existing Python/data examples but stopped at a missing Seaborn dependency in the host interpreter. Declared validation dependencies are being installed in the existing isolated curriculum venv; no failed global run is called a pass.
- Tracker: one reviewed/improved/sidecar/executed lesson; all browser verification pending.

## Milestone 2: ten-lesson foundation pilot

Ten lessons now have reviewed teaching additions, line-by-line walkthroughs and v1 sidecars. Eight have mathematical walkthroughs; five have supported experiment data. All ten have source-hashed execution receipts. Browser verification remains pending for all lessons.

Validation: all 556 registered curriculum example blocks executed successfully in the curriculum venv; 77 tests passed. All 226 published MDX files and 45 sidecar mathematical steps compiled. The earlier missing-Seaborn environment issue is resolved by installing the declared validation dependencies in the isolated venv. Manifest remains unchanged: 226 published, 59 planned. Next: the thirteen remaining first-fortnight Python lessons.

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

## Milestone 22: final walkthrough preservation and verification

All 226 currently published lessons are reviewed and improved. The guarded refresh updated only generated statement explanations in 225 lessons, preserving every code/data fence, authored teaching paragraph and the manual backpropagation reference. The final current-source execution covered all 556 registered core blocks. All 94 tests, 226 MDX compilations, 557 strict sidecar equations and curriculum/schema/prerequisite/quiz/project checks passed. Final coverage is 154 math walkthroughs, 226 code walkthroughs/configurations/executed lessons, five experiment configurations and zero browser verifications. Current main still has 59 planned lessons; those remain pending until their owning publication merge. Evidence is in references/lesson-upgrade-validation.json.
