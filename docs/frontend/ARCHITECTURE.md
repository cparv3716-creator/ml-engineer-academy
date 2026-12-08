# Frontend architecture

This repository is the frontend working copy. Per the delivery instruction, the Next.js app is rooted here; it can later be moved intact to `apps/web/`. No backend or curriculum-owned files are modified.

## Boundaries

- `src/app`: App Router layouts, route resolution, loading, error and not-found pages. Dynamic route params use the asynchronous Next.js API.
- `src/components/ui`: shadcn-style owned primitives using Radix Slot, CVA and Tailwind merge. `components.json` supports later shadcn additions.
- `src/components`: product experiences. Shell owns navigation/search; feature components consume typed adapters.
- `src/lib/curriculum.ts`: versioned manifest validation, catalog and three explicitly labelled sample lessons. It does not claim the full curriculum is available.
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

C++ and Java call the external execution API. This Next.js application exposes no code-execution server endpoint. The remote backend must isolate untrusted programs in ephemeral containers. Cancellation aborts the browser request; backend termination remains the service's responsibility.

Python and DuckDB runtime files currently use public CDNs. Internet/CDN availability is required on first use. Monaco is served locally from assets copied during npm postinstall. Self-host these assets and define CSP, network restrictions and deployment isolation before supporting arbitrary public code submissions.

## Dataset limits

CSV only, 5 MB and 50,000 rows. Parsing and statistics run on the main thread; these limits avoid unbounded work but do not replace a profiling-driven worker migration. Preview displays 200 rows. Filters, duplicate removal and dropping missing rows are reversible views; exports use the current view and neutralize formula prefixes. Numeric detection accepts finite JavaScript numbers; identifiers with numeric formatting may need explicit schema overrides in a future version. Correlations use pairwise complete observations and return null for constants or insufficient pairs.

## Rendering and accessibility

CSS variables define light/dark surfaces, contrast and state colors. Responsive navigation uses a mobile overlay; dialogs trap focus and restore it. Skip navigation, labelled inputs, live execution feedback, keyboard search and reduced motion are included. Plotly charts have text descriptions and computed metric summaries. A comprehensive screen reader audit and chart data-table alternatives remain release requirements.

Lessons currently use a safe Markdown/KaTeX renderer, supporting the Markdown subset of MDX: headings, math, syntax-highlighted fenced code, images, links and GFM tables. Raw HTML and arbitrary JSX are not executed. The separate lesson block renderer supports images, flow diagrams and allowlisted YouTube/Vimeo iframes. Compile trusted MDX server-side with an allowlisted component registry when curriculum files arrive; do not compile user-supplied MDX.

## Performance

Monaco, Plotly, DuckDB and TypeScript load on demand. No runtime binaries are server-rendered. Route content is statically generated where possible. The fixture is intentionally small. Measure bundle sizes and lab memory on target mobile devices before a large curriculum rollout. Tests cover pure boundaries, learning components and browser workflows; they are not load/security certification.
