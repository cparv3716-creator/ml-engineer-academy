# Curriculum browser blocker fixes

Branch: `codex/fix-curriculum-browser-acceptance`. No curriculum edits.

## Changes

- Server parsing and browser rendering share display-boundary normalization. Compact and multiline display equations are normalized before server AST extraction, so math cannot swallow the original Python fences. Relative offsets refer to the same normalized Markdown provided to the browser; original fence indices, languages and code bytes are preserved.
- GFM can mistake bare Python transpose products for email addresses. A shared AST transform converts only literal `NAME.T@NAME.T` mailto autolinks into inline code, after verifying source positions match the exact literal. Explicit links are untouched. Math nodes have no link children and remain protected. Existing URL, raw HTML, executable MDX, component allowlist and attribute validation remain unchanged.
- Every walkthrough line is a block row. Highlighting keeps its background and inclusive line range; the following line can no longer sit at the right edge of an inline-block containing its own line break.

## Validation environment

The frontend worktree has an earlier curriculum snapshot. To test the actual upgraded content without modifying curriculum files, only the five changed frontend source files were copied to the existing isolated worktree at `C:/Users/hp/.codex/worktrees/curriculum-engine-test/ml-engineer-academy`, whose curriculum is exactly `46e952a`. Its optimized production build passed for all 226 publications / 263 generated pages. Browser tests use `next start` on port 3217, with real Pyodide and DuckDB downloads and execution.

Self-contained regression fixtures under `tests/fixtures/lesson-blockers` are byte copies of the two relevant lessons and Linear Regression sidecar from `46e952a`. They are read as data, never imported as executable MDX, and do not require that Git object in CI. Linear Regression has three Python fences followed by a text diagram: indices 0, 1, 2 and 3. Tests validate its actual sidecar against those original fences. Existing nested-fence, read-only, contract-range and security tests remain enabled.

## Evidence

`docs/frontend/browser-blockers` contains build/typecheck/lint/unit logs, browser scripts, structured results and actual before/after screenshots. The four before screenshots are unchanged captures from the curriculum team's `34a84a0` engine / `46e952a` content acceptance, reused with provenance rather than fabricated. After captures use the fixed production engine with the same curriculum.

The existing assessment-browser test hard-coded the old answer label `no`. The upgraded question uses analytical gradient pairs instead. The test now reads the correct option from the selected curriculum's actual registry (`CURRICULUM_TEST_ROOT` optionally selects the isolated test tree); it still requires correct feedback, lesson switching and removal of the preceding lesson's questions. No assessment content or grading behavior changed.

## Remaining scope limits

Only Chromium is covered; no full screen-reader or cross-browser certification is claimed. Examples requiring native frameworks, GPUs or external services remain explicitly unsupported by browser execution. The seven-lesson script executes the first original runnable Python fence, not every optional fence. Monitoring has no confirmed subject-specific experiment; its math, code, walkthrough and knowledge checks are tested without inventing a new preset.

## Final acceptance

- TypeScript and ESLint passed; optimized production build passed against all 226 unchanged upgraded lessons.
- Unit/component suite: 384 passed, one optional legacy HTTP simulation test skipped because no simulation origin was configured.
- Seven requested lessons x two viewport sizes x two themes: 28 production workflow passes, zero failures. Each checked first-fence real Python execution, math/derivation controls, exact walkthrough row order, knowledge feedback, applicable experiments and page overflow.
- Additional console/theme probe: 32 routes, zero console/page errors, zero KaTeX errors, zero accidental mailto links, correct actual theme in every case. Includes Transpose and Inverse in all four combinations; ordinary external reference links remain present.
- Real DuckDB filtering/grouping/join and assessment-browser regression tests: two passed without retries. The initial stale-answer-label test failure was corrected by using the actual authored registry, not by changing answers.
- 64 actual screenshots: four before captures with provenance, 56 after teaching/walkthrough views and four Linear Regression mathematical views.

See [structured acceptance](browser-blockers/acceptance.json), [per-visit results](browser-blockers/after/results.json), [console probe](browser-blockers/after/console-probe.json) and saved command logs.

Before: [mobile walkthrough](browser-blockers/before-mathematics-vector-spaces-mobile.png), [Linear Regression error](browser-blockers/before-supervised-simple-linear-regression-desktop.png).
After: [mobile walkthrough](browser-blockers/after/mathematics-vector-spaces-mobile-dark.png), [Linear Regression](browser-blockers/after/supervised-simple-linear-regression-desktop-light.png), [mobile dark mathematics](browser-blockers/after/linear-math-dark-mobile.png).

No curriculum, backend or shared root configuration was edited. No push or merge was performed. All three reported blockers are resolved within the tested Chromium scope.
