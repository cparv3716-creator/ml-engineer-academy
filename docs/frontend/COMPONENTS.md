# Component guide

| Component                   | Responsibility                                                                           |
| --------------------------- | ---------------------------------------------------------------------------------------- |
| `Shell`                     | Responsive sidebar, page breadcrumbs, theme, Cmd/Ctrl+K global search                    |
| `Providers` / `useProgress` | Hydration, local persistence, storage errors and shared progress                         |
| `Button`                    | Radix Slot composition, variants, disabled/focus behavior                                |
| `PageHeading`               | Shared page eyebrow, title, description and action                                       |
| `Dashboard`                 | Live local progress, daily goal, rolling week, lesson recommendations and empty activity |
| `Academies` / `Roadmap`     | Catalog, sample lesson discovery and unpublished-track states                            |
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

`Markdown` deliberately rejects arbitrary JSX/HTML. Add interactive lesson blocks through a typed, trusted component registry rather than enabling unsafe HTML. Use the same `Plot` wrapper for charts to preserve cleanup and responsive behavior.

`MiniRegression` supplies a live SVG experiment inside lessons. `LessonMediaBlock` renders typed images, flow diagrams and allowlisted YouTube/Vimeo embeds. `Button` disables native actions until hydration; native shell search follows provider readiness. Browser tests wait for that readiness before sending keyboard shortcuts.
