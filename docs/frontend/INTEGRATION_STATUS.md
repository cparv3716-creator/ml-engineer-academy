# Frontend integration status

Integration date: 9 December 2026. Branch: `integration/frontend`, based on unified `academy/main` at `8a48ccb`.

## Repository setup

The original frontend worktree was clean on `codex/frontend` at `cc15424`. Added/fetched the local `academy` remote pointing to `C:/Users/hp/projects/ml-engineer-academy`. The requested branch already existed in the clean worktree `C:/Users/hp/projects/ml-ea-int-frontend` at unified main, so it was safely reused. No branch was reset/deleted, merged or pushed. The original frontend worktree was not switched or overwritten.

## Completed

- Real manifest import and runtime validation for schema 1.0.0, duplicate IDs/slugs/paths/orders, required metadata, prerequisite references and cycles. All 18 tracks, 54 modules and 285 lesson metadata entries are visible: 24 published and 261 planned.
- Published-only lesson links, search results, static routes and content resolution. Planned/unknown lessons return 404 and have no invented articles.
- Server-only lesson-ID resolver reads the real curriculum MDX with fixed-root/realpath containment, file-size and frontmatter checks. All 24 published files parse successfully. MDX is data, never evaluated; executable syntax and arbitrary HTML/imports/exports are rejected. Explicit literal component allowlist reuses MiniRegression and LessonMediaBlock. Actual math/code/tables render through existing KaTeX/Markdown components.
- Actual `POST /api/v1/code/run` adapter for Python/C++/Java, configured by backend origin. Injected Bearer token interface, request/response validation, five statuses, nullable exit codes, stdout/stderr, nonzero compiler/runtime results, 401/429/503, Retry-After/request IDs, bounded HTTP timeout, cancellation and failure states. No automatic job retries. Python offers explicit browser/server provider selection.
- Browser Pyodide Python, DuckDB SQL, script workers, notebook variables/DataFrames/plots and existing lab/dataset functionality retained.
- Local progress/bookmarks/notes retained. Legacy regression completion/bookmarks map to the canonical lesson; notes/revision copy without overwriting canonical records. Backup restore applies the same migration. No cloud synchronization or token persistence is claimed.
- Updated frontend architecture, component, installation/environment and integration documentation. Frontend lint now targets frontend-owned source/tests/scripts/config instead of scanning curriculum-owned scripts in the unified repository.

## Verification

Verified on Windows with Node 24. Commands completed in the integration worktree:

| Check                                                    | Recorded result                                                                                 |
| -------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| `npm ci`                                                 | Passed; local Monaco assets prepared                                                            |
| `npm run typecheck`                                      | Passed                                                                                          |
| `npm run lint`                                           | Passed; frontend scope                                                                          |
| `npm test`                                               | 103 passed; 1 optional HTTP simulation test explicitly skipped without its environment variable |
| `npm test` with the local Postman simulation             | 104 passed; all 5 modeled HTTP requests observed                                                |
| `npm run build`                                          | Passed; 61 generated pages, including 24 lesson and 18 academy routes                           |
| `npm run test:e2e` with PLAYWRIGHT_PRODUCTION=1 and CI=1 | 18 passed on first attempts in 2.6 minutes against a fresh managed production server            |
| `git diff --check`                                       | Passed                                                                                          |

Browser coverage includes all roadmap counts/published-only links, planned lesson 404, real MDX code/math/interactive regression, missing identity across Python server/C++/Java with zero submissions, local notes/bookmarks/completion across reload, keyboard search, real CDN-backed NumPy/DuckDB, notebook state/DataFrames/Matplotlib, script workers, Python stop, CSV export, and all 23 chart views. Layout checks cover 390/768/1440 pixels; the generated mobile dashboard screenshot was visually inspected. The historical 38-test/15-workflow MVP report remains in [VALIDATION.md](VALIDATION.md).

The HTTP stand-in is test-only, derived from `docs/frontend-integration.md` and `api/openapi.json`. Five actual HTTP requests verified completed, timeout, runtime-error, 429/rejected and 503/unavailable handling with the production client adapter. The opaque local transport fixture is not a JWT and is never sent to a deployment. The stand-in does not execute code or validate RS256 signatures. It is not a substitute backend. Reproduction commands and evidence assumptions are in [INTEGRATION.md](INTEGRATION.md) and `tests/fixtures/execution/`.

## Remaining integration limits

- No actual identity-provider configuration/session was supplied. The deployment must wrap its client subtree in ExecutionAuthProvider and supply a real SDK access-token callback for the backend's issuer/audience. Login/refresh/logout UI and live RS256 authenticated FastAPI/runner verification remain deployment integration work. Unauthenticated jobs are blocked before submission; no fabricated tokens or auth bypass are shipped.
- Backend runner isolation, quotas, database/artifact ownership, auth verification and production CORS were not certified by frontend tests. Exact frontend CORS origin and exposed response headers must be configured in the backend deployment.
- Remote artifact metadata is displayed; authenticated artifact-content download is not implemented. Stop aborts the browser request and cannot cancel a submitted backend job.
- 261 planned lessons remain unavailable. Assessments, project briefs and reference cards remain clearly identified frontend samples; authored lesson quizzes are displayed as content, not substituted with generic interactive questions.
- Progress/notebooks are local to the browser. No cloud progress API is called. AI tutor integration remains absent. Existing CDN, cross-browser, assistive-technology and large-dataset release checks remain applicable.
- Keep `content/curriculum` available at build/runtime; no repository layout migration or standalone-deployment packaging was attempted.

## Run

From `C:/Users/hp/projects/ml-ea-int-frontend`:

```powershell
npm ci
Copy-Item .env.example .env.local
npm run dev
```

Open http://localhost:3000. Set the public execution origin before building, and connect the real identity SDK as documented in [INTEGRATION.md](INTEGRATION.md) to enable server execution. Browser Python/SQL remain independent.
