# Editorial lesson drafts

These ten substantial learning units expand the accelerated roadmap while preserving the integration contract: **18 tracks, 54 modules, 285 catalog entries, 24 published and 261 planned**. They are not new catalog entries. Each draft corresponds to one existing planned ID and remains outside its manifest lesson path.

`index.json` records draft paths, actual prerequisite IDs, objectives and estimated study time. `examples.json` contains all 21 runnable Python fences. `assessments.json` contains 30 worked items: ten coding exercises, ten reasoning/mathematical exercises and ten MCQs with explicit options and explanations. These counts are separate from published assessment counts.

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

All use the same static lesson structure and undergo MDX/KaTeX compilation and trusted Python checks. A passing check does not promote a draft. Editorial prerequisites such as the OOP unit remain real authoring gaps; dependencies are not waived to make a draft appear complete as a whole learning pathway.

Edit the MDX directly, then run `python scripts/rebuild.py` from the curriculum directory to refresh the indexes and answer banks. This also synchronizes requirements with the reviewed policy. The normal validator includes these drafts and `--execute` runs their examples. No learner-uploaded code is accepted.

Promotion is a future deliberate catalog change: move the source to its declared lesson path, review its prerequisite pathway, register examples/questions in the public banks, change status and update integration-count expectations together. It is not authorized by this increment's requirement to preserve publication counts.
