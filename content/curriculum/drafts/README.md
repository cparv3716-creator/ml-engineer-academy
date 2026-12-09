# Editorial source archive

These ten editorial sources were promoted to their existing manifest-defined published paths in the 2026-12-09 Python/data publication session. The source files remain here as history, with their original draft frontmatter. They are not additional catalog entries. Current readiness is recorded only in `manifest.json`; all ten are now published.

The active `index.json`, `examples.json` and `assessments.json` are empty because no pending editorial units remain. Promoted examples and worked questions are registered in `quizzes/python-data-*.json`; the SQL publication includes an additional executable CTE/subquery/join/window exercise. The table below records the sources reused.

| Draft | Focus |
|---|---|
| python-lambda | Callables, stable key ordering, tie policies and closure binding. |
| python-recursion | Termination proofs, frame growth and iterative alternatives. |
| python-modules-and-packages | Import boundaries, side effects, caching and entry points. |
| python-exception-handling | Domain validation, specific errors, chaining and cleanup. |
| python-file-handling-and-context-managers | Modes, encodings, lifetimes and partial-output policy. |
| python-iterables-and-iterators | Cursor state, exhaustion and reusable sources. |
| python-generators | Deferred work, one-shot consumption and early resource release. |
| data-tools-broadcasting-and-vectorization | Shape proofs, accidental n-by-n losses and memory estimates. |
| data-tools-merge-join-and-concat | Cardinality, NULL-key behavior and event identity. |
| data-tools-sql | CSV loading, NULL denominators, grouping, parameterization and windows. |

All use the same static lesson structure and undergo MDX/KaTeX compilation and trusted Python checks. A passing check does not promote a draft. The OOP and other prerequisite units in the four owned tracks are now authored; no dependency edges were waived or changed.

Archived draft files are provenance, not the active lesson source. Edit the published MDX under `lessons/<track>/` together with its registered public example/question records. The normal rebuild leaves the retired draft indexes empty and preserves published guide sources. The validator checks published sources and `--execute` runs their registered examples. No learner-uploaded code is accepted.

Promotion was explicitly authorized for this session and completed after executable-example, metadata, MDX/math and frontend-resolver checks. The four-track publication report supersedes the historical 24/261 readiness count; the 18-track/54-module/285-entry catalog structure is unchanged.
