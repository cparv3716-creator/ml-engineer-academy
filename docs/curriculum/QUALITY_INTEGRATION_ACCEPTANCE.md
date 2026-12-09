# Curriculum quality and integration acceptance

Date: 2026-12-09. Curriculum branch: `codex/curriculum-quality-integration`.
Preserved baseline: `46e952a`. No specialist ZIPs have arrived.

## Preserved curriculum

All 226 published MDX files, canonical source overlays, sidecars and manifest
remain byte-identical to `46e952a` on the curriculum tooling branch. The catalog
still has 18 tracks, 54 modules and 285 entries: 226 published, 59 planned. No
publication metadata or unfinished lesson was changed. No generators were run
against the live lessons. Existing branches were preserved.

## Frontend integration and production build

The exact runtime/test files from `learn/interactive-ui` at `34a84a0` were copied
into a separate full-project worktree:
`C:/Users/hp/.codex/worktrees/curriculum-engine-test/ml-engineer-academy`, branch
`codex/curriculum-engine-test`, commit `4096033`. This was a tree snapshot,
not a merge. Dependency installation succeeded with the committed lockfile.

Production acceptance **failed**. Two real `npm run build` attempts compiled
and typechecked, then failed during static prerender:

1. `mathematics-transpose-and-inverse`: bare Python matrix expressions
   `B.T@A.T` and `A.T@B.T` become GFM mailto links. The frontend URL policy
   rejects them. This is a content-formatting/renderer compatibility issue,
   not a reason to allow arbitrary URL schemes. A temporary inline-code
   formatting correction in the isolated test worktree allowed diagnosis of
   the next blocker. It was not applied to the preserved curriculum branch and was restored after
   testing; both worktrees are clean at delivery.
2. `supervised-simple-linear-regression`: a display equation starts with
   `$$` followed immediately by formula text on one line, continues on the next,
   and closes with inline `$$`. The original frontend parser reads a math node
   spanning body lines 45–269, swallowing all three Python fences. Its sidecar
   then fails with `Invalid walkthrough reference`. The walkthrough step counts
   are 9, 18 and 8, within the frontend's limit; increasing that limit would not
   fix this issue. The frontend parser must normalize these display boundaries
   before extracting fences, while preserving source indices and offsets.

The new curriculum compiler normalizes both boundaries for parser input and
directly checks every math node with KaTeX. That does not establish that the
frontend currently does the same. No frontend security check was weakened and
no frontend source was independently patched by the curriculum agent.

The frontend branch remained at `34a84a0` when rechecked. During this session
main advanced independently to `bb206de`, the frontend merge. This agent did not
perform that merge or modify main.

## Actual desktop and mobile browser tests

Because the production build is blocked, Chromium tests used the actual
development server at `127.0.0.1:3217`. Results are **not production verification**.
Desktop viewport: 1440 × 1000. Mobile viewport: 390 × 844. Network, Python worker
and packages were real; no execution/network results were mocked.

| Requested lesson | Desktop scripted checks | Mobile scripted checks | Findings |
|---|---|---|---|
| Vector Spaces | Passed | Passed | NumPy executes; derivation, walkthrough, feedback and vector controls respond. |
| Python introduction | Passed | Passed | Original output is `cells: 36` then `int`; edited execution produces 42. |
| Broadcasting and vectorization | Passed | Passed | Shape experiment responds; numerical loss derivation renders. |
| Dot products and matrix multiplication | Passed | Passed | Projection derivation, NumPy execution and transformation controls respond. |
| Linear Regression | **Failed** | **Failed** | Error boundary replaces lesson; math parsing loses code fences. |
| Backpropagation and chain rule | Passed | Passed | Six walkthroughs, seven total fences, derivation, Python and neuron controls load. |
| Model monitoring and drift | Passed | Passed | NumPy execution and empirical-CDF derivation work; no confirmed monitoring-specific experiment. |

Each passing route was checked for rendered mathematics where applicable,
walkthrough advancement, the first original runnable Python example, authored
correct-answer feedback, applicable registered experiment controls and page-wide
overflow. No passing route overflowed the viewport. This is not a cross-browser,
screen-reader or complete optional-framework execution certification.

Supplemental real-browser tests on both viewports edited and ran a Python cell,
checked reset, observed wrong-answer feedback and retry, and trained the sigmoid
neuron once. With x=2, y=1, initial w=b=0 and learning rate 0.1, the expected
gradients are dw=-1 and db=-0.5. The actual next weight was `0.1000` and the
displayed BCE was `0.5759`, consistent with b=0.05, z=0.25 and p≈0.5621765.
Ten further screenshots show the second derivation step in five mathematical
lessons on both viewport sizes.

See [raw per-lesson results](browser-evidence/results.json),
[edited-code/training results](browser-evidence/supplement.json), and
[derivation captures](browser-evidence/derivations.json). All PNGs in that directory
are actual browser captures. Representative evidence:

- [Linear Regression error boundary](browser-evidence/supervised-simple-linear-regression-desktop.png)
- [Vector Spaces walkthrough on mobile](browser-evidence/mathematics-vector-spaces-mobile.png)
- [Backpropagation teaching sequence](browser-evidence/deep-learning-backpropagation-and-chain-rule-desktop-teaching.png)
- [Backpropagation derivation on mobile](browser-evidence/deep-learning-backpropagation-and-chain-rule-mobile-derivation.png)
- [Actual neuron update on mobile](browser-evidence/backprop-training-mobile.png)
- [Broadcasting explanation on mobile](browser-evidence/data-tools-broadcasting-and-vectorization-mobile-teaching.png)

## Visual and educational review

**Visual acceptance remains blocked**, even on routes whose scripted controls pass.
When line 2 is highlighted in the walkthrough, line 3 is placed on the same row,
off to the right. In the desktop Python capture their coordinates are (330,355.7)
and (1092,355.7); on mobile they are (54,196.1) and (339,196.1). The screenshot
visibly loses the third source line. Frontend `.highlight-line` is an inline-block
of minimum width 100% with its `<br>` inside the inline block. The frontend owner
should make each original source line retain its own block row and test the
following line after every highlight change. This agent did not patch that CSS.

The Backpropagation lesson has a strong progression from an identity-activation
regression neuron to derivatives, analytical backpropagation, gradient checking,
multilayer calculations and autograd. It explicitly distinguishes gradient
checking from explaining the chain rule. Its sigmoid/BCE experiment is labelled
as a different loss/activation pairing; the two numerical examples must continue
to be distinguished during specialist revision.

Python introduction is readable and produces visible output. Broadcasting explains
the important distinction between shape compatibility and matching observations.
Monitoring correctly separates input-distribution evidence from predictive loss
and causal claims. These are useful explanations to retain during integration.

Several core numerical examples primarily contain assertions, so learners see
`No standard output` after a successful run. That proves checks ran but gives
little visibility into intermediate calculations. Specialist versions should
retain these assertions and add printed/visualized intermediate quantities and
their interpretation. Some generated walkthrough explanations describe assignment
syntax generically rather than the topic-specific role of the variable; they need
stronger conceptual explanation. Literal backticks in plain walkthrough feedback
are also visible rather than formatted as code.

The generic experiment selector starts from Linear Regression; selecting a vector
or broadcasting preset works, but context-specific defaults would aid beginners.
No drift-specific preset was assumed or invented. A real drift experiment needs
separate input-distribution and labelled-performance signals, with explicit delay
and sampling assumptions. It remains a frontend/content backlog item.

These are observations by the original Codex author using independent execution
and browser methods. They are **not an independent pedagogical reviewer sign-off**,
a learner study or approval of every mathematical derivation.

## Import and validator acceptance

The [specialist import workflow](SPECIALIST_IMPORT.md) provides staged comparison,
exact configured ownership, archive/path/size checks, duplicate and conflict
detection, static MDX/KaTeX validation, sealed review decisions, isolated execution,
registry reconciliation, canonical-source synchronization and recoverable local
transactions. Trusted fixture tests exercise dry-run, malformed packages, actual
static compilation, real Docker success/error execution, file apply, validator
failure recovery and drift-safe rollback. Apply/rollback lifecycle tests use
explicitly mocked validator adapters; real static/Docker checks are separate.
No real author package has been accepted or executed.

The [natural-structure migration](NATURAL_LESSON_VALIDATION.md) removes mandatory
heading order and artificial word-count gates while retaining identity, safety,
prerequisites, source/example synchronization, math and assessment checks.
Existing lessons remain unchanged. Deliberate runtime errors have optional exact
type/message expectations; missing or unexpected errors still fail.

Current-source checks executed all 556 registered trusted core blocks with exact
stdout. Static compilation passed for all 226 lessons and all 557 sidecar equations.
The final full Python suite passed all 147 tests without skips, including the real
Docker fixtures. See [validation receipt](../../content/curriculum/references/quality-integration-validation.json)
and the saved test log.
Optional heavyweight frameworks, GPUs, paid APIs and external-service examples
were not certified as executed.

## Tracker and remaining acceptance gates

[quality-integration-tracker.json](../../content/curriculum/quality-integration-tracker.json)
contains all 285 IDs. It is additive to the preserved historical tracker:

- 226 original publications / Codex upgrades / source-bound core execution records.
- 226 structurally verified sidecars; 154 authored mathematical walkthroughs.
- Seven browser-tested lessons, six passing scripted checks at both viewports.
- Zero full visual/production browser acceptances.
- Zero received specialist upgrades, independent teaching reviews, independent
  mathematical sign-offs or teaching approvals.

Source changes invalidate matching execution/review evidence; sidecar changes
invalidate browser matches. A specialist acceptance transaction records its author,
reviewer, package, source hash, rubric and actual execution receipt. Browser testing
never follows automatically from sidecar presence. Reviewers must complete
`quality-review-evidence.json` from actual evidence, not populate it mechanically.

Remaining blockers: the three frontend/content compatibility issues above,
coordinator-supplied ownership assignments and five packages, actual specialist
review/curation, optional runtime environments, and backend integration of the
remaining 59 publications. No push, merge, deployment or website infrastructure
modification is included in this delivery.
