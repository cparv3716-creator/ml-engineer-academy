# ML Engineer Academy

A responsive Next.js learning workspace for understanding machine learning through lessons, code and experiments. The Next.js app currently runs at the unified repository root, alongside the backend and curriculum.

## Run locally

Requires Node.js 20.9+ (Node 24 used for development) and npm.

```powershell
npm ci
Copy-Item .env.example .env.local
npm run dev
```

Open http://localhost:3000 for the landing page, or http://localhost:3000/dashboard for the workspace. Public environment values are build-time settings. Restart the dev server or rebuild after changing them.

```powershell
npm run typecheck
npm run lint
npm test
npx playwright install chromium
npm run test:e2e
npm run build
npm start
```

## Implemented

- Light/dark design system, responsive navigation, keyboard search, error/loading/empty states and skip navigation.
- Landing page and dashboard with actual local lesson completion, minutes, daily goal, rolling weekly activity, streak, recommendations and revision entry points.
- Complete track catalog/roadmap covering Python, libraries, math, data science, ML, deep learning, NLP, GenAI, vision, time series, recommendations, MLOps, deployment and system design. Unpublished tracks clearly say so.
- Validated real curriculum: 18 tracks, 54 modules, 285 lesson entries (226 published, 59 planned). Published MDX resolves server-side by lesson ID with an explicit component allowlist, KaTeX, highlighted code/copy, tables and media. Planned lessons return 404.
- Monaco Coding Studio with Python, SQL, JavaScript, TypeScript, C++ and Java; samples, STDIN, output/errors, timing, reset, copy, supported formatting, fullscreen and Ctrl/Cmd+Enter. Browser Python uses Pyodide, SQL uses DuckDB-WASM, and scripts use disposable workers. Python also offers server execution; C++/Java use the authenticated remote adapter. An identity-provider token callback is required.
- Universal inline Python/SQL playgrounds, lazy singleton Monaco, bounded Pyodide/DuckDB workers, real rich outputs, isolated/default and explicit shared sessions, stable code edits across reading-progress updates, authored walkthroughs and stepwise KaTeX derivations. Optional strict JSON sidecars configure any lesson without per-lesson frontend work.
- Notebook code/Markdown cells, individual/sequential execution, shared variables, plot output, reordering/deletion, explicit local save and `.py` / `.ipynb` export.
- CSV explorer: 5 MB / 50,000 row limits, preview, type inference, missing/duplicate counts, summaries, sorting, filtering, deduplication, missing-row removal, cleaned CSV export, histograms, box/scatter plots and correlation heatmap.
- Forty-two registered lesson experiment presets, reusing the 23 Visualization Lab calculations and adding Python/data, mathematics/statistics, activations, learning-rate and NLP mechanisms. Simplified models are explicitly described.
- Local progress adapter for completion, scores, bookmarks, notes, sessions, streak, goals, project checklists and revision dates. Validated backup/restore included.
- Actual authored question banks in lessons and assessments: MCQs, numerical tolerance checks, output prediction, editable coding practice, hints, worked solutions and honest self-review. Revision/reference/interview/project tools and the future tutor boundary remain available.

## Integration and documentation

- [Architecture](docs/frontend/ARCHITECTURE.md)
- [Components](docs/frontend/COMPONENTS.md)
- [Interactive lesson contract](docs/frontend/INTERACTIVE_LESSON_CONTRACT.md)
- [Interactive engine delivery and validation](docs/frontend/INTERACTIVE_DELIVERY.md)
- [Backend, curriculum and persistence integration](docs/frontend/INTEGRATION.md)
- [Integration status and current verification](docs/frontend/INTEGRATION_STATUS.md)
- [Historical MVP validation report](docs/frontend/VALIDATION.md)

The generic remote execution endpoint follows the latest role request: `POST /api/v1/code/run`. The earlier Python-only endpoint in `AGENTS.md` is not substituted. No backend or curriculum-owned files are modified. No API keys are required or included.

## Current limitations

- This is a functional frontend MVP, not the full authored academy. The merged curriculum supplies 226 published lessons; 59 planned lessons have metadata only. Reference/project briefs retain their existing readiness labels.
- No identity-provider login/refresh UI, cloud sync, grading service or AI integration is included. The RS256 execution token interface must be connected to a real identity provider; missing authentication blocks server submissions. Live authenticated execution remains unverified.
- Lesson MDX is parsed as data, never evaluated. Only literal MiniRegression and LessonMediaBlock blocks are approved; imports, exports, executable expressions and arbitrary HTML are rejected. Authenticated remote artifact downloads remain a future integration; metadata is displayed.
- Python/SQL runtime downloads require CDN access on first use. Monaco assets are prepared locally by npm postinstall. Browser-compatible NumPy/Pandas/Matplotlib/SciPy/scikit-learn depend on Pyodide's available builds, not arbitrary pip package compatibility.
- Browser workers are not hardened security sandboxes. Use trusted code. A public multi-user release requires deployment isolation, authentication, quotas and network restrictions.
- SQL cannot currently be interrupted from the UI. Large queries can exhaust browser resources. Dataset parsing/statistics run on the main thread within explicit size limits.
- Study time and project completion are self-reported. Notebook runtime state does not survive reload; saved cell sources do. Notebook exports preserve text output, not every rich artifact or execution history.
- Visualizations use small educational examples. Random forest, neural network and transformer views isolate specific mechanisms and are not complete training frameworks. Chart data-table alternatives and a full assistive-technology audit remain future work.
- Full lesson content search, cross-tab progress reconciliation, multi-notebook library/import, automatic spaced-repetition intervals and semantic TypeScript checking remain extensions.

Dependencies are lockfile-pinned. Heavy libraries load on demand. No changes are pushed or merged automatically.
