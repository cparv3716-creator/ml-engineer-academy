# Natural lesson validation migration

The validator no longer requires 29 fixed H2 headings in a particular order,
a 650-word minimum, or manufactured Python in a reviewed conceptual lesson.
No lesson was regenerated or rewritten. All existing teaching structures remain
valid; the original `SECTIONS` constant remains for old authoring generators.

`lesson_structure.py` validates exact stable identity and status, unique literal
frontmatter keys, one matching authored title, explicit objective declarations,
explanatory prose and visible prerequisites. Authored descriptive titles may differ
from short catalog labels, as they already do in existing publications. An explicit
`Objective ID: ` declaration works under any natural heading. Legacy objective
bullets under `Learning objectives` remain supported without assuming which section
comes next. Assessment references must resolve to an actual declared objective.
An example mentioning an objective in a fenced block does not declare one.

Every Python fence still needs an exact matching example-registry record.
`lesson-applicability.json` permits a conceptual unit to omit Python only with an
explicit reviewer, substantive reason and current source SHA-256. It is empty in
this delivery; no current execution requirement was waived. Source edits invalidate
the exception. This declaration is not an educational quality approval.

Security, manifest JSON Schema/version/paths, prerequisite DAG and mirrors, published
file presence, question IDs and answer consistency, project readiness and strict v1
interaction validation remain in force. Static compilation still rejects executable
MDX nodes. Python parsing is not code execution or a security sandbox.

Direct KaTeX checking of each Markdown math node was added because `rehype-katex`
can report rendering errors as nonfatal diagnostics despite rendering options.
An actual regression test verifies that an unknown LaTeX command is rejected.
Display delimiters on compact or multiline formula boundaries are normalized only
in parser input, outside fenced examples; source files are not rewritten. Every
resulting math node is checked with `throwOnError`, strict mode and `trust: false`.
This establishes parse/render correctness, not a proof of the derivation's meaning.
The frontend engine currently has a narrower normalization rule; its compatibility
findings are recorded separately in browser acceptance.

The specialist compiler uses the same normalization and direct mathematical
checks. It still seals original source bytes, so transformations cannot change
review hashes or example registrations. Natural candidate structures must pass
the independent teaching-review rubric before replacement. Heading/word counts,
successful compilation and passing snippets are never sufficient for teaching
approval.

Validation at migration: 136 Python tests passed, one opt-in container test skipped
in the general run and passed separately against a pinned local image; all 226
catalog MDX sources and 557 sidecar equations compiled. Manifest and all lesson
source bytes remain equal to `46e952a` on the tooling branch.

The optional `expectedError` example field supports intentional runtime failures
without changing legacy success-only records. The trusted worker reports the
actual exception type/message and output before failure; the parent requires an
exact match. Missing or unexpected errors fail. Package execution remains gated
through the separate reviewed Docker adapter before any local replacement.
