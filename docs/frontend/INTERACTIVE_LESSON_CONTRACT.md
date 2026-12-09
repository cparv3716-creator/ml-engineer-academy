# Interactive lesson contract

The existing lesson renderer applies this engine to every published lesson in the 285-entry, 18-track manifest. Planned entries remain inaccessible. No per-lesson React component is needed for Python/SQL fences, equations or registered question-bank practice.

## Sidecar location and trust

Optional file: `content/curriculum/interactions/<actual-lesson-id>.json`. The frontend resolves only a published manifest ID, checks the fixed directory and real path, limits a sidecar to 128 KiB, and validates every field before rendering. A missing sidecar leaves ordinary lessons functional. Invalid sidecars fail closed through the lesson error boundary. Unknown keys, versions, component kinds, presets, duplicate block IDs, invalid options and out-of-range fence/line references are rejected. LaTeX is checked with KaTeX, strict errors and trust disabled. No JSON or MDX value becomes JavaScript, an import, a callback or executable HTML.

```json
{
  "schemaVersion": "1.0.0",
  "lessonId": "actual-manifest-lesson-id",
  "blocks": []
}
```

Version 1 supports up to 40 blocks. IDs are unique lowercase kebab-case, up to 100 characters. Titles are nonempty, up to 200 characters. Explanations/instructions/prompts/equations are nonempty strings up to 4000 characters. Steps are arrays of 1–40 entries. Only the fields shown below are accepted.

### Derivation

```json
{
  "id": "gradient-derivation",
  "kind": "derivation",
  "title": "Derive the gradient",
  "steps": [
    {
      "latex": "z=wx+b",
      "explanation": "Define input x, weight w and bias b; calculate the weighted input."
    },
    {
      "latex": "z=0\\cdot2+0=0",
      "explanation": "Substitute the worked numerical values and interpret the result."
    }
  ]
}
```

Put symbol definitions in the initial explanation, transformations in subsequent steps, and a worked substitution/final interpretation in the last steps. The renderer provides Previous/Next and Show all. The reusable React component also accepts a `symbols` dictionary for separately authored UI use; that property is not part of the strict JSON v1 schema. Aligned KaTeX environments are supported. Ordinary compact `$$equation$$` lines are normalized to display blocks outside code fences, retaining the original fence indices. Equations scroll horizontally inside their own block on narrow screens.

### Code walkthrough

```json
{
  "id": "python-walkthrough",
  "kind": "codeWalkthrough",
  "title": "Understand the implementation",
  "fenceIndex": 0,
  "steps": [
    { "lineStart": 1, "lineEnd": 2, "explanation": "Initialize the inputs." }
  ]
}
```

`fenceIndex` is zero-based across **all** original MDX fenced blocks, including text diagrams, unsupported languages and nested fences. Line numbers are one-based and inclusive within the original fence. One walkthrough is permitted per fence. Source offsets remain tied to the original document even when display equations are normalized. Explanations highlight the immutable original source, not edited code or intermediate runtime variables. They are explicitly labelled authored walkthroughs, not runtime debugging.

### Experiment

```json
{
  "id": "neuron-lab",
  "kind": "experiment",
  "title": "Train a single neuron",
  "preset": "single-neuron",
  "instructions": "Change the weight and observe probability, loss and gradients. Train one step to apply the learning rate."
}
```

Initial IDs `single-neuron`, `linear-regression` and `gradient-descent` are supported. The registry is declared in `src/lib/interactive-contract.ts`; calculation/control implementations are in `src/lib/experiments.ts`. Other supported IDs are listed in the delivery report. Every lesson also exposes a collapsed registry selector so a learner can choose a mechanism without a new sidecar. Existing 23 algorithm models reuse `computeLab` rather than duplicating their calculations. Text, matrix, sampling and vector models are explicitly described as calculated teaching models. SQL table experiments execute actual DuckDB queries only after Run.

### Knowledge check

```json
{
  "id": "concept-check",
  "kind": "knowledgeCheck",
  "prompt": "What does a gradient represent?",
  "options": ["Local sensitivity", "A guaranteed global optimum"],
  "correctIndex": 0,
  "explanation": "A gradient describes local derivatives; an optimizer uses it to update parameters."
}
```

Options must contain 2–8 unique nonempty strings, up to 1000 characters each. `correctIndex` is a valid zero-based index. Sidecar practice uses local keys `<lesson-id>:<block-id>` to distinguish it from the canonical authored question bank.

## Automatic code-fence execution

All supported Python/py and SQL fences receive an inline playground. Editing lazily opens Monaco; only one editor is mounted per active lesson. Unopened cells retain highlighted source. Run/Stop/reset/copy/STDIN/output/errors/duration are provided. Expand increases editor height without creating another instance. No code runs on page load.

A lesson owns at most one Python runtime and one SQL runtime, with one execution in flight. Python reuses the downloaded interpreter/package cache but defaults to a fresh globals dictionary for each execution. The explicit shared-session switch retains Python variables between cells; toggling it clears the runtime. Stop terminates the Python worker and clears state. Leaving the lesson disposes workers; 90 seconds of idle time releases cached runtimes. Python executions have the existing 120-second wall limit. SQL uses an independent DuckDB database per run, is disposed afterward and has a 120-second limit. SQL Stop is visibly unavailable; no cancellation capability is invented.

NumPy arrays (up to 400 elements), DataFrame previews and Matplotlib PNGs use the actual worker results. Compatible NumPy, Pandas, Matplotlib, SciPy and scikit-learn imports load through pinned Pyodide package resolution with progress messages. Missing packages and invalid code produce actual errors. Network/CDN access is required on a cold run. The worker is computational separation, not a hardened sandbox; run trusted code only.

Capability labels are conservative source heuristics, not a Python parser or security boundary. Native processes, GPU/framework dependencies, known file paths and authenticated service operations are labelled unavailable inline. Dynamic imports or indirectly specified files can still fail at runtime. Authenticated backend execution remains in Coding Studio through the existing real Bearer-token interface; inline cells never invent credentials. Browser virtual files are not the curriculum repository's local filesystem. Plain SQL can run but missing source tables produce actual database errors; no tables are silently fabricated.

## Authored assessments and local progress

The server loads existing arrays in the curriculum question-bank directory, checks identity/required fields and MCQ correctness contracts, caches the bank per server process and sends only the current lesson's items. The assessments page selects one published lesson at a time. Example registries and assembly metadata are not substituted for questions.

- MCQs use authored options/correct indices, explanations, retry and the actual question ID.
- Output-prediction and reasoning answers support response writing, progressive hints and reveal/self-review. Natural-language equivalence is not falsely graded by string matching.
- Plain numeric authored answers use an explicit absolute tolerance; the component also supports configured expected values/tolerances. The Backpropagation coding item's numerical checkpoint is namespaced below its real question ID.
- Coding/debugging questions expose an editable real Python scratchpad and the authored solution. Running a generic solution is not claimed to grade it. Only registered deterministic harnesses report automatic test completion; the initial `backprop-coding` harness checks both labels and a nonzero logit. Public client-side checks are practice aids, not secure exam grading.
- Existing `Progress.scores` stores completion/feedback by question ID. Optional `sectionViews` preserves per-lesson viewed section IDs in the existing version-1 local progress/backup format. It is reading progress, not automatic lesson mastery or cloud synchronization. Legacy notes/bookmarks/completion are preserved.

## Backpropagation acceptance fixture

Until curriculum-owned sidecars arrive, `src/lib/backprop-companion.ts` supplies a clearly labelled frontend-authored companion for the real published Backpropagation and Chain Rule lesson. It references that file's actual first Python fence and line ranges. A real curriculum sidecar always takes precedence. No curriculum lesson or manifest is edited. Missing sidecars on every other lesson require no fallback content: universal fences, math, question banks and the registry selector still work.

## Extending safely

A curriculum author can add any validated sidecar using registered blocks/presets without touching frontend code. A new kind or calculation requires a reviewed registry/type/validator/renderer change plus tests. Keep native requirements explicit, include a data/parameter explanation and a hand-checkable result, and never execute content-supplied JavaScript. Content changes require rebuild/redeployment to refresh prerendered routes and cached question-bank metadata.

## Registered preset inventory

- `activation-functions`
- `learning-rate`
- `single-neuron`
- `variable-loop-tracing`
- `list-operations`
- `numpy-broadcasting`
- `dataframe-filtering`
- `groupby-aggregation`
- `sql-operations`
- `functions-derivatives`
- `vector-operations`
- `matrix-transformations`
- `probability-distributions`
- `sampling`
- `central-limit-theorem`
- `tokenization`
- `embedding-similarity`
- `chunking`
- `retrieval-ranking`
- `linear-regression`
- `gradient-descent`
- `logistic-regression`
- `loss-functions`
- `softmax`
- `bias-variance`
- `ridge-lasso`
- `knn`
- `k-means`
- `pca`
- `decision-trees`
- `entropy`
- `information-gain`
- `random-forest`
- `svm`
- `confusion-matrix`
- `roc-curve`
- `precision-recall`
- `forward-propagation`
- `backpropagation`
- `convolution`
- `attention`
- `transformer-architecture`

There are 42 registered presets. `learning-rate` adapts the existing gradient-descent calculation; it does not duplicate the optimizer. `activation-functions` compares sigmoid, ReLU, tanh and stable softplus. Labels explain each legacy model parameter, and unused legacy parameters are disabled. The Random Forest view remains a deterministic stump-voting illustration; transformer architecture isolates attention, not a complete trained transformer.
