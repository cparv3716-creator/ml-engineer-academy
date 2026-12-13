# Reconcile and publish the complete curriculum staging branch

Date: 2026-12-13. Branch: `codex/four-author-staging`.

## Safety and merge inputs

Staging parent: `2301fbcd910327eb9d8df7a5151cc0cd8a36a089`, preserving content commit `9f5c0edf1f2520efc6cdef2d7e319df36c4df6b0`. Fetched main: `cff35eb72b53511e0394125f0f592c7fb0e551ab`. Backup branch `backup/four-author-staging-before-main-sync-20261213` points to the original staging parent. No reset, force-push, stash or clean was used.

The user explicitly authorized this reconciliation, branch push and pull request. Main must never be pushed directly, and the PR must not be merged or deployed by this task. The existing untracked `.authoring-inbox/` is excluded from every staging command. A read-only external before/after file-name/size/SHA-256 comparison verifies its preservation; it remains untracked.

[Preservation evidence](../../content/curriculum/references/main-sync-preservation.json) verifies all 285 accepted lesson and sidecar hashes, unchanged manifest/prerequisites, and application/backend/DSA trees identical to fetched main. All five author provenance records remain retained. Other worktrees and original author packages were not changed.

## Semantic conflict resolution

Only `tests/e2e/interactive-learning.spec.ts` and `tests/interactive.test.ts` conflicted. The other main changes were automatically merged and reviewed. Frontend/backend implementation trees were not edited during resolution.

The browser test retains clipboard-based Monaco paste, focuses before clipboard permissions and refocuses after clipboard writes, then checks the actual editor text. It keeps current hydrated page behavior, current mobile derivation/experiment selectors and scoped controls. Sidecar titles, derivation counts, original-fence line ranges, registered question answers and the authored coding solution come from actual current curriculum files rather than stale constants.

The contract suite keeps companion validation against the original exact seven-line fallback fixture, tests fallback only for a missing sidecar, verifies current sidecar precedence and rejects invalid sidecars without fallback. It separately validates every published sidecar against parsed original source fences and every nonempty highlighted range. Nested/text-fence/security/current contract tests remain intact. The first fallback attempt exposed that native ESM exports cannot be spied on; a scoped module mock now provides only the missing-file fixture. The initial combined all-lesson assertion exceeded the existing 20-second test budget, so it was split into one case per lesson without changing validation assertions or the timeout.

## Validation and release status

All 285 lessons remain published across 18 tracks / 54 modules, with zero planned/draft entries, missing files, duplicate IDs, broken prerequisites or invalid sidecars. Historical provenance and 1,582 source-bound core execution receipts remain intact. This reconciliation did not change imported code; it does not claim to replay all 1,582 examples afresh.

| Check | Result | Evidence |
| --- | --- | --- |
| Canonical identity/path/prerequisite/sidecar/receipt checks | Passed | [canonical validation](../../content/curriculum/references/main-sync-curriculum-validation.log) |
| Curriculum suite with pinned Docker isolation fixture | 166 passed, zero skipped | [pytest](../../content/curriculum/references/main-sync-pytest.log) |
| Frontend unit/component suite | 733 passed, one optional HTTP-simulation skip | [final unit replay](../../content/curriculum/references/main-sync-unit-final.log) |
| TypeScript and ESLint | Passed | [TypeScript](../../content/curriculum/references/main-sync-typecheck-final.log), [ESLint](../../content/curriculum/references/main-sync-lint-final.log) |
| Strict MDX / KaTeX | 285 lessons / 1,649 sidecar derivation steps passed | [compilation](../../content/curriculum/references/main-sync-mdx.log) |
| Production build | Passed, 322 pages | [build](../../content/curriculum/references/main-sync-build.log) |
| Production interaction regression suite | Seven passed in 5.5 minutes | [E2E](../../content/curriculum/references/main-sync-e2e.log) |
| Representative viewport/theme sweep | 44/44 passed across 11 lessons, both viewports/themes; zero captured console errors | [combined source-bound evidence](main-sync-browser/evidence/combined-results.json) |

The browser regression suite uses real Python execution (editing, reset, notebook sharing, stdin, errors, stop, arrays/DataFrames/charts/scikit-learn), real DuckDB SQL, the authored MCQ/coding answer, registered experiment controls and mobile light/dark layout assertions. Expected outputs and registered answers are not replaced with test-specific alternate solutions. The separate representative sweep retains source/sidecar hashes, check details, screenshots and console errors per session.

Three nonfatal display-newline KaTeX warnings remain in the unchanged general-page/visualization build path, as at the prior accepted checkpoint. Strict lesson/sidecar validation passes. Optional native/GPU/cloud/model examples and independent academic/teaching approval remain uncertified. The optional HTTP simulation was not configured; no backend infrastructure was modified to create a misleading passing substitute.

The original integration report now includes [exact rerun commands](FINAL_285_INTEGRATION_REPORT.md#reproduce-validation-after-reconciling-github-main). Initial ESM-mocking and combined-test timeout failures are retained alongside the final passing logs. No validator, publication gate or assertion was removed to obtain passing results.

All validation gates have passed. The explicit two-parent merge is prepared for the authorized staging-branch push and draft PR. The merge SHA, push confirmation and PR URL are returned in the completion report. No push to main, PR merge or deployment is authorized by this acceptance.


The representative sweep checkpointed 11 accepted desktop-light sessions, then resumed with viewport filters and separate output directories at a maximum concurrency of two. The checkpoint, original process log and final viewport logs are retained. This changes test scheduling only; the complete 44-session union must still pass every original assertion before publication.


Two fresh captures were inspected directly: [Linear Regression desktop experiment](main-sync-browser/evidence/supervised-simple-linear-regression-desktop-light-teaching.png) and [Vector Spaces mobile walkthrough](main-sync-browser/evidence/mobile-light/mathematics-vector-spaces-mobile-light.png). The graph, original-line highlights, prose and outputs are readable. This limited visual review is separate from the full scripted matrix and is not independent academic approval.


The final viewport union passed `combine-results.py`: 44 unique accepted combinations, all mandatory checks passed, current source/sidecar checksums, and real contained screenshot paths. All four viewport runs exited successfully. The old serial process was deliberately stopped after saving 11 accepted sessions to enable bounded sharding; its interruption is not treated as a completed 44-session run. No failed browser session was hidden, discarded or relabeled.
