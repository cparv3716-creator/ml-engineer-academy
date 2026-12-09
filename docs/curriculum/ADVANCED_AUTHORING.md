# Current integration rule

Do not rerun publication generators over specialist or Codex upgraded sources.
The historical authoring procedure below records the original publication, not
an instruction to overwrite the 226 source overlays. Natural topic-specific
structures are now accepted; see [validation migration](NATURAL_LESSON_VALIDATION.md)
and [reviewed imports](SPECIALIST_IMPORT.md). Fixed 29-section layouts remain
compatible but are not required. Accepted edits must update the canonical source
snapshot and execution registrations through the reviewed transaction workflow.

---

# Advanced publication authoring contract

Branch `content/advanced-ai` starts at unified main `5d35571`, containing the prior
curriculum integration `ba93b4e`. Ownership is content/curriculum and docs/curriculum.

The fourteen `author_advanced_batch*.py` sources compose static MDX through
`advanced_authoring.py`. Each lesson contains its title and the existing 29
educational sections, topic-specific intuition/theory, worked calculations,
independent CPU assertions, framework guidance, assumptions/limits, solved exercises,
an explicit MCQ, mini-project, interview guidance and primary references.
The 91 new units contain about 96,306 whitespace-delimited source words, with a
minimum of 958 each. Word count is not an educational certification; the examples
and explanations define each unit's actual scope.

## Reproduce an edit

1. Edit a topic's authored batch source and rerun that batch from the project root.
2. Run `python content/curriculum/scripts/publish_advanced.py`.
3. If capstone code changed, execute `portfolio_lab.py all`, capture its real JSON
   output in references/portfolio-results.json and run register_capstones.py.
4. Run schema/metadata, exact example, MDX/KaTeX and pytest checks.
5. Review scope and commit the validated batch. Never fabricate optional runtime results.

The publisher preflights every source before updating mirrors. It changes only
assigned lesson publication/minutes metadata and matching track mirrors, records
the 91 stable lesson IDs, extracts exact code and answer banks and assembles six
mixed track packs. The shared schema and prerequisite policy/graph are unchanged.
Tests compare unassigned metadata against the common baseline and require all 94
assigned entries, including three earlier publications, to remain published.

`rebuild.py` recreates generated metadata, re-registers advanced sources and
recreates the ten capstone READMEs from the observed result record. It does not
invent metrics, download models, execute optional frameworks or deploy anything.
An isolated-copy hash test verifies rebuild preservation.

## Evidence boundaries

- 230 new core blocks are executed; total published coverage is 275 blocks.
- 21 earlier editorial-draft fixtures remain separate, making 296 trusted checks.
- 32 `python optional` blocks are syntax checked and explicitly unexecuted.
- Ten complete capstones run on CPU with local/bundled or labeled synthetic data.
- Recorded capstone results include source/data SHA-256 values and actual Python,
  NumPy, Pandas and scikit-learn versions. Hash tests reject stale source evidence.
- The weak synthetic sentiment result is retained with its negation errors.
- External model weights, GPU training, paid APIs, Docker, cloud, MLflow/DVC
  runtime configuration and orchestration are not claimed executed.

The completed catalog granularity is a first-pass education, not mastery of every
specialization. Other-track foundations can still be planned, and the original
21 real-data/deployment projects remain specifications. Frontend display and
infrastructure integration remain outside this branch.
