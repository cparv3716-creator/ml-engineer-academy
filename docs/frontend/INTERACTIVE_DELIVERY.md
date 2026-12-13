# Interactive teaching engine delivery

Implemented on `learn/interactive-ui` in `C:/Users/hp/projects/ml-ea-int-frontend`, from clean current main `a1ed20e`. Main contained the merged Python/data publications and 226 published lessons. Previous branches and commits were preserved. No curriculum, backend or runner files were edited; no merge or push was performed.

## Delivered

- Universal Python/py and SQL fence enhancement through the shared Markdown renderer. Original source-order fence IDs include text diagrams and nested fences. No per-lesson frontend implementation is required.
- Lazy single active Monaco editor, syntax highlighting, source editing, copy/reset, expansion, Ctrl/Cmd+Enter, Python stdin, stdout/stderr/duration, real package-loading feedback, Stop by worker termination and explicit native/GPU/service/file capability labels.
- Actual Pyodide NumPy/Pandas/Matplotlib/scikit-learn execution, DataFrame/array/PNG previews, isolated globals by default and an explicit shared Python notebook session. One run per lesson, bounded workers, navigation cleanup, 90-second idle expiry and 120-second deadlines. DuckDB uses independent real databases; SQL Stop and stdin are not falsely offered as supported operations.
- Stable, memoized Markdown component identities. Browser tests caught and now protect against code/output loss when reading-progress updates rerender a lesson. Lesson identity keys reset resources across navigation.
- Authored CodeWalkthrough line ranges on original fences, including read-only fence types. Step explanations are not claimed to inspect runtime state.
- MathDerivation with definitions, sequential transformations, numerical substitutions, interpretation, Previous/Next and Show all. Ordinary compact display equations and aligned environments render as readable KaTeX blocks with contained mobile scrolling.
- Strict optional JSON sidecars, exact v1 validation and registered block/preset IDs; missing sidecars leave ordinary lessons operational. Question banks are cached server-side and filtered to the active lesson. Sidecar data never becomes executable JavaScript or MDX.
- Actual curriculum questions in lesson practice and the assessment browser: MCQs, numerical tolerances, prediction/reasoning responses, editable challenges, progressive hints, authored solutions, retries and local scores. Only registered deterministic harnesses claim automatic checks; other reasoning/coding answers use explicit self-review. The Backpropagation coding harness checks both labels and a nonzero logit.
- 42 registered experiment presets spanning Python/data, mathematics/statistics, ML, neural mechanisms and NLP/retrieval. All 23 existing visualization calculations are reused. Activation comparisons and a learning-rate adapter add direct controls; unused legacy controls are disabled and model axes are labelled. SQL filter/group/join views run actual DuckDB queries. Each model explains controls, observations and causes; simplified forests/transformer views remain explicitly scoped illustrations.
- Objectives/theory/math/implementation/experiments/practice/revision navigation and local viewed-section tracking. Stage links are above the article so the existing narrow-screen sidebar rules cannot hide them. Existing notes/bookmarks/completion and themes remain intact.

The Backpropagation and Chain Rule acceptance lesson uses its real published MDX. A clearly labelled frontend companion supplies the initial derivation, walkthrough and neuron preset until a curriculum-owned sidecar arrives; a real sidecar overrides it. Other published lessons automatically receive supported fences, equations, question-bank practice and the registry selector. The engine covers the entire 285-entry/18-track structure, while the 59 planned lessons remain inaccessible and receive no invented content.

## Validation

- Strict TypeScript and ESLint: passed.
- Unit/component suite: **379 passed**, **1 explicitly skipped** optional legacy HTTP simulation test (no simulation origin configured). Includes all 226 published resolvers, strict sidecar rejection cases, original fence-index/line references, compact/aligned equations, preserved state on rerender, model boundary calculations, canonical question persistence and numerical tolerance.
- Optimized production build: passed, **263 generated pages**, including all **226 published lesson routes**.
- Production Chromium targeted run: **12 passed without retries**, covering existing curriculum/auth safeguards, notebook worker termination and seven interactive-engine workflows. Actual Pyodide packages and DuckDB downloads were not mocked. The preset sweep rendered all 42 registered models without browser exceptions. The SQL check executed filtering, grouped means and a left join.
- Final navigation, keyboard execution, registry and authored-assessment checks passed against the final production build.
- Dark mobile math screenshot was visually inspected; 390-pixel viewport checks passed in both themes. This is not a complete assistive-technology or cross-browser audit.

The initial acceptance run exposed a test input-target mistake (Monaco uses native EditContext, not its hidden IME textarea). Browser tests now paste through the labelled editor. A session test also exposed a real Markdown component-remount bug, which was fixed and regression-tested. One run was interrupted by a long host pause and a CDN failure; fresh uninterrupted runs passed, including the final 12-test suite. These tests establish browser behavior, not CDN uptime guarantees.

Reproduce from the frontend root:

```powershell
npm run typecheck
npm run lint
npm test
npm run build
$env:PLAYWRIGHT_PRODUCTION = '1'
$env:CI = '1'
npm run test:e2e -- tests/e2e/interactive-learning.spec.ts tests/e2e/integration.spec.ts tests/e2e/execution-limits.spec.ts --retries=0
```

Run the app with `npm run dev`, or `npm start` after a build. Open `/lessons/deep-learning-backpropagation-and-chain-rule` for the acceptance demonstration, any other published lesson for universal controls, and `/assessments` for the authored question browser.

## Boundaries and limitations

- Not every lesson has a curated derivation or walkthrough yet. The optional sidecar contract enables curriculum authors to add them without new frontend code; generic explanations are not fabricated for absent sidecars.
- Native frameworks, GPU programs, filesystem-dependent snippets and authenticated services are labelled; they are not simulated. Capability detection is a conservative source heuristic, not a complete Python parser or security boundary. Unsupported/dynamic imports can still return real errors.
- Browser workers are not hardened hostile-code sandboxes. Only run trusted code. Runtime/package downloads need network access. SQL is not interactively cancellable, although inline SQL has a wall-time bound.
- Most coding-bank entries contain worked prose rather than executable grading contracts. They have real scratchpad execution and explicit self-review, not invented automatic grading. Plain numerical-answer metadata is supported; prose derivations are not graded by approximate string matching. Public client-side harnesses are practice aids, not secure exams.
- Numerical text models and two-dimensional embeddings are declared teaching models; no pretrained tokenizer, embedding service, LLM, full forest trainer or complete transformer is falsely claimed. Sampling plots illustrate assumptions, not universal statistical proofs.
- Progress is local only. No cloud sync, identity/login implementation, backend auth bypass or AI integration was added. Existing native/authenticated Coding Studio integration remains separate.

See [INTERACTIVE_LESSON_CONTRACT.md](INTERACTIVE_LESSON_CONTRACT.md) for the exact data contract, registry inventory, lifecycle and extension rules.
