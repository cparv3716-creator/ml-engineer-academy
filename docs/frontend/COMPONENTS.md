# Component guide

| Component                   | Responsibility                                                                           |
| --------------------------- | ---------------------------------------------------------------------------------------- |
| `Shell`                     | Responsive sidebar, page breadcrumbs, theme, Cmd/Ctrl+K global search                    |
| `Providers` / `useProgress` | Hydration, local persistence, storage errors and shared progress                         |
| `Button`                    | Radix Slot composition, variants, disabled/focus behavior                                |
| `PageHeading`               | Shared page eyebrow, title, description and action                                       |
| `Dashboard`                 | Live local progress, daily goal, rolling week, lesson recommendations and empty activity |
| `Academies` / `Roadmap`     | All 18 tracks, 54 modules and published-only navigation; locked planned metadata         |
| `Lesson` / `Markdown`       | Structured article, KaTeX, code copy, notes, bookmarks and completion                    |
| `Quiz`                      | Answer selection, explanation, retry and saved score                                     |
| `Studio` / `Output`         | Monaco, language/sample selection, execution, artifacts and provider status              |
| `Notebook`                  | Sequential shared-runtime code cells, editable Markdown, reordering and exports          |
| `Datasets`                  | CSV upload, reversible cleaning view, statistics, sorting, plots and export              |
| `Plot`                      | Lazy Plotly lifecycle, theme, resize, cleanup and loading failure                        |
| `Visualizations`            | Experiment selection and parameters backed by pure calculations                          |
| `Projects`                  | Project briefs and self-reported local milestone checklists                              |
| `ProgressPage`              | Session recording, deletion, backup restore/export and score history                     |
| `Revision`                  | Review scheduling, bookmark discovery and notes                                          |
| `Knowledge`                 | Searchable concept reference and interview explanations                                  |
| `Tutor`                     | Prompt shortcuts and explicit service configuration boundary                             |

Use `useProgress().update(p => next)` for changes, never direct localStorage writes in feature components. Notebook is intentionally separate from learning progress. Code execution adapters must not be called during render. A notebook's worker is not shared with Studio.

The server resolver validates MDX before `Lesson` receives typed `LessonContent` blocks. The component allowlist is declared in `src/lib/lesson-content.ts`; change server validation and typed rendering together. `Markdown` never evaluates JSX/HTML. Use the same `Plot` wrapper for charts to preserve cleanup and responsive behavior.

`ExecutionAuthProvider` accepts an `AccessTokenProvider` callback from the deployment's real identity SDK. `Studio` consumes it through `useExecutionAccessToken`; no provider means a clear sign-in requirement and no HTTP submission.

`MiniRegression` supplies a live SVG experiment inside lessons. `LessonMediaBlock` renders typed images, flow diagrams and allowlisted YouTube/Vimeo embeds. `Button` disables native actions until hydration; native shell search follows provider readiness. Browser tests wait for that readiness before sending keyboard shortcuts.

## Shared interactive components

- `LessonRuntimeProvider` / `SessionControls`: one active execution, one Monaco editor, isolated or explicit shared Python globals and bounded worker cleanup.
- `InlineCode`: actual Pyodide/DuckDB execution, editable/copy/reset source, stdin/output/errors, duration, Ctrl/Cmd+Enter and capability labels.
- `CodeWalkthrough`: source-order fence references and authored line highlights, with no runtime-debugger claims. Works with read-only fences too.
- `MathDerivation` / `Equation`: strict KaTeX, symbol definitions, sequential explanations, worked substitutions and all-step display.
- `RegisteredExperiment` / `ExperimentExplorer`: approved presets sharing the existing calculation/Plot wrapper and new pure models; no content-supplied callbacks.
- `AuthoredPractice` / `KnowledgeCheck` / `NumericalAnswer`: actual curriculum IDs, MCQ/numeric feedback, coding scratchpads, curated deterministic checks, hints and transparent self-review.
- `AssessmentBrowser`: a published-lesson selector over actual question-bank items. Legacy sample Quiz exports are retained for compatibility but are not substituted for live curriculum practice.
- `LessonNavigation`: objectives/theory/math/implementation/experiments/practice/revision links and local viewed-section progress.

The lesson renderer must retain stable component identities: never recreate a React component type inside a Markdown render callback. Remounting a code cell loses edits and output even when its text is unchanged. Browser regression tests exercise a mode switch and scrolling between edited cells to protect this behavior.
