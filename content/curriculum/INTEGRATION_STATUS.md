# GitHub main reconciliation — 2026-12-13

`codex/four-author-staging` reconciles original staging `2301fbc` with fetched main `cff35eb`, preserving `9f5c0ed` and all 285 accepted lesson/sidecar pairs. The requested backup preserves the original staging HEAD. All 285 lessons remain published with no missing files, duplicates, broken prerequisites or invalid sidecars.

Revalidation passed: 166 curriculum tests, 733 frontend tests (one optional HTTP-simulation skip), TypeScript, ESLint, strict compilation of 285 lessons / 1,649 sidecar math steps, production build (322 pages), seven production interaction tests and 44 representative desktop/mobile/light/dark sessions with zero captured console errors. Optional heavy examples and independent academic review remain outside certification.

The user explicitly authorized pushing this staging branch and creating a PR. See [reconciliation acceptance](../../docs/curriculum/MAIN_SYNC_PUBLICATION_REPORT.md) and the PR/completion report for the merge SHA and remote publication confirmation. No main push, PR merge or deployment. The untracked inbox is hash-verified, excluded from Git and unchanged. Historical checkpoints below remain intact.

---

# Final five-author staging — 2026-12-13

Tested content commit: `9f5c0edf1f2520efc6cdef2d7e319df36c4df6b0` on `codex/four-author-staging`. All 285 lessons are published; zero planned lessons, missing files, duplicate IDs, broken prerequisites or invalid sidecars. The prior 222 lesson/sidecar pairs remain byte-identical. ChatGPT 3 contributes 63 reconciled lessons, including the final 26 publications.

Passed: 166 curriculum tests, 444 frontend tests (one optional HTTP-simulation skip), TypeScript/ESLint, production build (322 pages), 285 strict MDX lessons, 1,649 sidecar math steps, seven production interaction tests, 44 representative desktop/mobile/light/dark sessions and 63 imported-lesson mobile layout checks. Fresh isolated replay passed 348 final-author checks; 1,234 earlier checks remain source-bound. Independent peer/teaching approval and optional heavyweight examples remain outside certification.

See [final report](../../docs/curriculum/FINAL_285_INTEGRATION_REPORT.md) for all 285 IDs, exact evidence, screenshots and limitations. No push, merge into main or deployment. Historical checkpoints below remain unchanged.

---

# Current four-author staging — 2026-12-10

Tested content commit: `e7c9e326266326ec6f961d1a3c8049d1fc1fbd59` on `codex/four-author-staging`. Accepted 222 lessons from authors 1/2/4/5; 259 published and 26 planned across the unchanged 285-ID catalog. All 63 ChatGPT 3 sources remain untouched. No main merge, push, deployment or backend infrastructure change.

Passed: 1,234 isolated core checks, strict compilation of 259 lessons and 1,206 sidecar equations, 161 curriculum tests plus one separately pinned isolation test, 417 frontend tests, typecheck/lint, production build (296 pages), seven production interaction tests and 28 desktop/mobile/light/dark sessions. Optional heavyweight examples and independent teaching approval remain explicitly outside these claims.

See [the complete report](../../docs/curriculum/FOUR_AUTHOR_INTEGRATION_REPORT.md) for all 222 decisions, actual screenshots, failure/retest evidence, rollback instructions and remaining gaps. The historical milestones below are preserved.

---

# Current five-author intake checkpoint

Preparation only: four original deliveries contain 189 unique lessons (53/52/29/55). No author content is imported and the canonical 226/59 publication split is unchanged. ChatGPT 3 source ZIP has been exported; ChatGPT 4 backend source verified separately. Await 63 + 33 completed improvements. See [complete handoff](../../docs/curriculum/FIVE_AUTHOR_INTEGRATION_PLAN.md) for all IDs, static blockers, evidence discrepancies, exact hashes and the coordinated all-five gate.

Historical reports follow unchanged.

---

# Current quality and integration checkpoint — 2026-12-09

Branch: `codex/curriculum-quality-integration`, preserving `46e952a`. No sources regenerated. Catalog remains 18 tracks / 54 modules / 285 IDs: 226 published, 59 planned. All original lesson files, source overlays, sidecars and catalog metadata are byte-identical on this branch.

Specialist package staging/review/execution/recovery tooling and natural-structure validation are implemented. No ZIPs have arrived; exact five-author ownership assignments and independent teaching reviews remain pending. The additive [integration quality tracker](quality-integration-tracker.json) records all 285 lessons without treating Codex authorship as independent approval.

Actual Chromium tests covered the seven requested lessons on desktop and mobile; six passed scripted checks in both viewports, Linear Regression failed in both. Production prerender and visual walkthrough issues block full browser acceptance. The 38 screenshots, production failure diagnosis, reproducible commands and educational findings are in the [acceptance report](../../docs/curriculum/QUALITY_INTEGRATION_ACCEPTANCE.md).

Validation: 556 trusted core examples passed exact stdout, 226 MDX sources and 557 sidecar equations compiled with direct strict KaTeX, and 147 pytest checks passed without skips; evidence is saved in references/integration-pytest.log. Browser Python was real; optional heavyweight frameworks were not certified. No frontend/backend changes on this branch, push, merge or deployment.

Historical integration reports follow.

---

# Curriculum integration status

## Interactive lesson upgrades — current checkpoint, 2026-12-09

Branch `learn/lesson-upgrades` now contains reviewed teaching upgrades for every one of the 226 current publications. Catalog metadata is unchanged: 18 tracks, 54 modules, 285 IDs, 226 published and 59 planned. All 59 planned entries remain unreviewed pending their owner's publication merge; current main was checked again before this report.

Validation: 94 tests passed, including actual local capstones and regeneration byte preservation; 556 trusted core examples executed with current-source receipts; 226 static MDX sources and 557 sidecar equations compiled with strict KaTeX; schema, prerequisites, quizzes and projects validated. Mathematical walkthroughs: 154. Code walkthroughs/configurations/executed lessons: 226 each. Supported experiments authored: five. Browser interactions verified: zero.

The optional exact-v1 sidecars are content data, not a frontend implementation claim. Additional presets are a structured backlog; optional frameworks remain syntax-checked only. The hand-authored backpropagation reference is preserved. All changes remain curriculum-owned; no main merge or push. See [final validation evidence](references/lesson-upgrade-validation.json), [quality tracker](quality-tracker.json), [current development status](DEVELOPMENT_STATUS.md) and [milestones](LESSON_UPGRADE_STATUS.md).

The following integration/publication reports are historical checkpoints.


## Current authoring follow-up — 2026-12-09

Branch `content/advanced-ai` in the same worktree was created from main at
`5d35571`, which contains `ba93b4e`. All 91 remaining assigned-track lessons
are now published: 115 master-catalog publications, 170 planned entries in the
unassigned tracks. Ten additional offline capstones, actual results and six track
assessments are included. See [current publication status](ADVANCED_PUBLICATION_STATUS.md)
and [README](README.md). The integration report below is a historical checkpoint;
its 24/261 counts were intentionally superseded by authorized publication.
No frontend/backend changes, merge or push are included.

Date: **2026-12-09**. Agent: Codex C. Branch: **integration/curriculum**.

## Git setup and ownership

- The original workspace `C:/Users/hp/projects/ml-ea-curriculum` was clean on `codex/curriculum`.
- Verified local remote `academy` points to `C:/Users/hp/projects/ml-engineer-academy`; fetched it.
- Reused the existing clean `integration/curriculum` worktree at `C:/Users/hp/projects/ml-ea-int-curriculum` because that branch was already checked out there. No branch was reset or deleted and no worktree was displaced.
- Its starting HEAD exactly matched `academy/main`: `8a48ccbb5578d9b32f351fe0dbc5782d2924da54`, containing the unified frontend, backend and curriculum.
- Changes are confined to `content/curriculum/**` and `docs/curriculum/**`. No `src/**`, `api/**`, root configuration, merge into main or push is included.

## Preserved catalog

| Item | Count |
|---|---:|
| Schema version | 1.0.0 |
| Tracks | 18 |
| Modules | 54 |
| Lesson entries | 285 |
| Published lessons | 24 |
| Planned lessons | 261 |
| Draft statuses inside manifest | 0 |

Stable IDs, slugs and published paths are preserved. Published files exist; planned files are allowed to be absent. Canonical lesson paths must agree with their track and slug. No draft is silently promoted.

## Prerequisite audit

Reviewed all **285** lesson relationships. **232** prerequisite lists changed. The original 289 direct edges became 410 concept-based edges; this is not a target to minimize edge count. Many one-edge catalog chains omitted multiple necessary foundations. The revised DAG removes unrelated requirements and transitively redundant direct edges while adding required concepts.

- Basic algebra requires no Python descriptors, concurrency or advanced programming.
- SQL does not require SQLAlchemy; the ORM depends on SQL.
- Evaluation splitting precedes metrics-based model tuning rather than depending on the end of the supervised track.
- Classical tokenization/TF-IDF does not require transformers.
- Vision, time series, recommendations and RL have independent entry points.
- Python projects no longer depend on the end of MLOps.
- Backpropagation requires forward propagation and the mathematical chain rule.

Missing references: **0**. Self-dependencies: **0**. Cycles: **0**. Manifest, graph, all track mirrors, visible published requirements and draft indexes are synchronized. Rebuilds cannot restore the former automatic chains. Full per-lesson before/after lists and the six published units with planned immediate prerequisites are in [the audit](references/prerequisite-audit.json).

## Published content review

Inspected all 24 published units for technical/mathematical accuracy, code, outputs, KaTeX, objectives, prerequisites, applications, assumptions, limitations, exercises, answers and references. See [the 24-row review](../../docs/curriculum/PUBLISHED_REVIEW.md).

Corrections include explicit collection previews in early Python, a central-difference error derivation, zero-mean Gaussian qualification and Euclidean-norm explanation in regression, and integer-only k validation in recall@k. Guide MCQs now have explicit options and a consistent selected answer. Every Python fence is covered by an execution fixture, and assessment packs cannot refer to executable examples as questions.

## Content expansion

Added **10 detailed editorial drafts** for seven remaining Python units plus broadcasting, Pandas joins and SQL. They contain **21 executable blocks** and **30 worked assessment items**, each with an objective, answer, explanation and difficulty. Drafts retain the static lesson structure and are indexed under [drafts](drafts/README.md), outside published catalog paths. Public exercise/question counts remain 70/40.

## Final validation

| Command/check | Result |
|---|---|
| `python -m pytest content/curriculum/tests -q` | **51 passed** in 17.51 seconds; no warnings. Includes manifest rejection cases, pedagogical boundary regressions, project tests, draft validation and a rebuild in an isolated temporary copy. |
| `python content/curriculum/scripts/validate.py --execute --example-timeout 300` | **66 blocks passed**: 45 published and 21 draft blocks. Exact stdout and independent numerical/assertion checks passed. |
| `npm run check:mdx` from curriculum directory | **24 catalog lessons + 10 editorial drafts compiled** with strict KaTeX and rejection of executable MDX/JSX. |
| Quiz/assessment validation | 70 public exercises, 40 public quiz questions, 30 draft items; explicit MCQ options/answer agreement, objectives and assembly references checked. |
| Project validation | All 27 records validated; six complete runnable project contracts tested; 21 specifications remain planned. |
| Offline rebuild | Temporary-copy rebuild preserved generated metadata and authored content byte-for-byte. |
| Dependency installation | Content-only `npm ci --ignore-scripts` completed; audit reported zero vulnerabilities. |

The execution checker is a trusted developer tool with fresh per-example globals and shared module caches, not a sandbox for learner submissions. Package versions remain those recorded in `requirements-tested.txt`; no application dependencies were changed.

## Remaining gaps and integration requirements

- **261 catalog lessons remain planned**, including the ten editorial drafts. Nine remaining Python units have no new draft in this increment; most dedicated data, mathematical, statistical, EDA and ML units still require authoring.
- Six published units have planned immediate foundations. Correct requirements do not make those unavailable pathways complete.
- **21 project implementations**, later weekly tests, full mock interviews, optional Excel/Parquet labs and broader CampusX verification remain unfinished. Cached video titles are verified observations from 2026-12-08; original playlist membership is unknown.
- The existing frontend uses an embedded catalog and an adapter accepting published/draft statuses. Loading this larger planned-aware catalog is a separate frontend-owned task. Its Markdown/math renderer was inspected read-only; no UI integration or browser accessibility certification is claimed.
- Draft promotion, frontend adapters and any publication-count change require a separate deliberate change. No executable MDX imports, custom runtime components or fake integrations were introduced.
