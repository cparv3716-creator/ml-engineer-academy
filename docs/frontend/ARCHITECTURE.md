# Frontend architecture

The unified repository currently hosts the Next.js app at its root beside backend and curriculum projects. This integration changes frontend files only; a workspace-layout migration remains coordinator-owned.

## Boundaries

- `src/app`: App Router layouts, route resolution, loading, error and not-found pages. Dynamic route params use the asynchronous Next.js API.
- `src/components/ui`: shadcn-style owned primitives using Radix Slot, CVA and Tailwind merge. `components.json` supports later shadcn additions.
- `src/components`: product experiences. Shell owns navigation/search; feature components consume typed adapters.
- `src/lib/curriculum.ts`: versioned validation of the actual curriculum manifest, complete track/module catalog and published-only lesson index. Planned metadata never becomes lesson content.
- `src/lib/progress.ts`: storage interface, versioned local records, calendar-date streak calculation and backup validation.
- `src/lib/execution.ts`: independent Python, SQL, script and remote execution providers.
- `public/workers/python.js`: dedicated Pyodide runtime, lazy packages, STDIN, captured output and plot artifacts.
- `src/lib/dataset.ts`, `src/lib/labs.ts`: pure calculations that can be unit tested without a browser.

## State and persistence

The provider hydrates local progress after the server render. Updates write through a `ProgressStorage` interface. Completion, bookmarks, notes, quiz scores, study sessions, goals, project checklists and revision dates persist under `mlea.progress.v1`. Notebook source persists separately under `mlea.notebook`; transient execution results are not saved. A corrupt progress record blocks writes so it cannot be silently replaced. Export remains available for in-memory work. Restore validates the entire backup before replacing state.

Progress is personal local activity, not seeded demo accomplishment. Study time is manually recorded. A session's date uses the browser's local calendar. A future authenticated store must define user identity, migrations, conflict handling and synchronization; changing the adapter alone does not implement those policies.

## Execution

Python runs in a dedicated worker using pinned Pyodide 0.27.7. Imports trigger supported package downloads. The 120-second wall limit includes initial download, and stopping terminates the worker and clears variables. Notebook cells share one runtime while mounted; the studio has a separate runtime. Pyodide workers are computational separation, not a security boundary for hostile code. Only run trusted code; workers can make network requests.

SQL uses DuckDB-WASM 1.32.0's selected compatible bundle in a worker. Connections close after each query; the database lives until the page unmounts. SQL cancellation and durable database storage are not implemented. Large/expensive queries can exhaust browser resources.

JavaScript and transpiled TypeScript run in disposable data-URL workers with no DOM or localStorage. A 10-second timer and Stop terminate them. This is not a hardened untrusted-code sandbox; networking remains possible. TypeScript transpilation checks syntax, not full semantic types. STDIN is for Python and remote languages.

Python (optional server provider), C++ and Java call the external execution API through `execution-api.ts`. `ExecutionAuthProvider` supplies a short-lived identity-provider access-token callback; without one no server job is submitted. The frontend neither issues JWTs nor stores them. This Next.js application exposes no code-execution server endpoint. The remote backend must isolate untrusted programs in ephemeral containers. Cancellation aborts the browser request; backend termination remains the service's responsibility.

Python and DuckDB runtime files currently use public CDNs. Internet/CDN availability is required on first use. Monaco is served locally from assets copied during npm postinstall. Self-host these assets and define CSP, network restrictions and deployment isolation before supporting arbitrary public code submissions.

## Dataset limits

CSV only, 5 MB and 50,000 rows. Parsing and statistics run on the main thread; these limits avoid unbounded work but do not replace a profiling-driven worker migration. Preview displays 200 rows. Filters, duplicate removal and dropping missing rows are reversible views; exports use the current view and neutralize formula prefixes. Numeric detection accepts finite JavaScript numbers; identifiers with numeric formatting may need explicit schema overrides in a future version. Correlations use pairwise complete observations and return null for constants or insufficient pairs.

## Rendering and accessibility

CSS variables define light/dark surfaces, contrast and state colors. Responsive navigation uses a mobile overlay; dialogs trap focus and restore it. Skip navigation, labelled inputs, live execution feedback, keyboard search and reduced motion are included. Plotly charts have text descriptions and computed metric summaries. A comprehensive screen reader audit and chart data-table alternatives remain release requirements.

`lesson-content.server.ts` resolves published IDs from the validated manifest under a fixed curriculum root, checks real paths and a 1 MiB file limit, and validates frontmatter. Unified parses MDX into data without compilation or evaluation. Imports, exports, expressions, raw HTML, unsafe URLs and unapproved code fences are rejected. Only standalone literal `MiniRegression` and `LessonMediaBlock` components are mapped to typed blocks. Markdown/KaTeX renders the remaining content safely. Keep the curriculum directory available at build and runtime.

## Performance

Monaco, Plotly, DuckDB and TypeScript load on demand. No runtime binaries are server-rendered. Route content is statically generated where possible. The current delivery includes 226 published lesson files and the full roadmap metadata. Measure bundle sizes and lab memory on target mobile devices before a large curriculum rollout. Tests cover pure boundaries, learning components and browser workflows; they are not load/security certification.

## Interactive teaching engine

All published lesson fences and question-bank entries use shared renderers, with optional strict `interactions/<lesson-id>.json` sidecars. `lesson-interactions.server.ts` validates sidecars and caches the server-side question bank. The client receives only the active lesson resources. Stable Markdown component identities and memoized parsing preserve edited source/output while local progress changes; the runtime provider is keyed by lesson ID.

One active Monaco editor and at most one in-flight Python/SQL run are allowed per lesson. Python defaults to isolated globals while retaining package downloads; shared variables require an explicit session switch. Python/SQL runtimes expire after 90 seconds idle, terminate on navigation, and have 120-second execution deadlines. SQL is independent per run and does not claim interactive cancellation. Standard runtime objects and results remain local.

The experiment registry uses numeric/string controls and approved functions only. Its 42 presets reuse 23 existing lab calculations; JSON cannot introduce JavaScript. Numerical feedback and deterministic coding checks are distinct from human self-review. Optional section views extend local version-1 progress without discarding notes, bookmarks or prior scores. See the interactive lesson contract and delivery report for exact scope and validation.
