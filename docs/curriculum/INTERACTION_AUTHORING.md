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
The scope is all 18 tracks/54 modules/285 IDs, proceeding through published content
first and reviewing the remaining math/ML publications after their merge. Preserve
other agents' unfinished files and shared publication metadata.
