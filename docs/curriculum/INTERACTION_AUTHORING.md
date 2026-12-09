# Current integration rule

Preserve `46e952a`; do not regenerate the 226 upgraded lessons. The commands in
the historical procedure below describe their original authoring workflow.
For incoming specialist edits use [reviewed imports](SPECIALIST_IMPORT.md).
Natural teaching structures are supported by the [validator migration](NATURAL_LESSON_VALIDATION.md).
Existing sidecars certify authored data, not browser success; current browser
findings and provenance will be recorded separately from the legacy tracker.

---

# Interaction v1 authoring and educational review

Sidecars live at `content/curriculum/interactions/<actual-lesson-id>.json` and use
exactly the supplied v1 root and four block kinds. They contain authored data,
never executable MDX components or proof of a rendered feature. Only the three
confirmed experiment IDs are accepted. Additional needs go into
`interactions-backlog.json`, not into invented preset configurations.

`fenceIndex` counts every fenced block, including text diagrams and expected
output blocks, in source order from zero. Walkthrough line spans are one-based
and inclusive within that fence. Check with `validate_interactions.py`; a strict
KaTeX pass in `check-mdx.mjs` also checks every sidecar derivation equation.

Reviewed overlays in `lesson-upgrades/content` are published authoring sources,
not a second set of draft lessons. The manifest remains authoritative. The
normal rebuild and the first-fortnight generator restore reviewed content and
refresh exact example fixtures, preventing old generators from erasing upgrades.
Edit a dedicated upgrade source and regenerate it, rather than editing only a
generated output. Keep existing question IDs and objective links intact.

Run from the repository root:

```text
python content/curriculum/scripts/upgrade_backprop.py
python content/curriculum/scripts/lesson_upgrade_tools.py
python content/curriculum/scripts/validate_interactions.py --execute
npm run check:mdx --prefix content/curriculum
python content/curriculum/scripts/validate.py --execute --example-timeout 300
python -m pytest content/curriculum/tests -q
```

The targeted execution command writes a source-hashed receipt only after all
selected core blocks pass their registered expected stdout. Optional framework
snippets are syntax checked and remain explicitly unexecuted unless separately
recorded. These tools run trusted repository examples locally; they are not a
security boundary for learner submissions.

`quality-tracker.json` contains every current manifest ID. Publication, review,
mathematics, code, exercise quality, authored configuration, execution and browser
verification are separate fields. Untouched lessons remain pending rather than
being certified by metadata presence. Every browser result is pending in this
content-only branch. Source changes invalidate the execution-receipt match.

Review actual source and related numerical/code checks before updating review
flags. Do not derive a complete-quality claim from heading count or a sidecar.
Code walkthroughs can also refer to a trusted command/Dockerfile fence. These
remain static authored instructions, not evidence those commands were executed.
Command walkthroughs must not increment mathematical-derivation coverage.

Batch authoring lives in `content/curriculum/scripts/upgrade_*.py`. Each batch
contains inspected, topic-specific traces, hints, solutions and checks. Its
optional `sourceFixes` must match either the old or already-corrected wording;
otherwise regeneration stops for inspection. `additionalWalkthroughs` uses the
same exact v1 line-range contract for commands. `visual` inserts a static text
diagram, without adding executable MDX components.

Use the curriculum venv's interpreter with the declared validation dependencies
for execution and pytest. Compile MDX/KaTeX before the longer execution checks,
and inspect each command's actual result before accepting or committing a batch.
The rebuild preservation test compares hashes of all JSON/MDX/Markdown content;
its bounded timeout allows the larger overlay set without relaxing that check.

The scope is all 18 tracks/54 modules/285 IDs, proceeding through published content
first and reviewing the remaining math/ML publications after their merge. Preserve
other agents' unfinished files and shared publication metadata.
