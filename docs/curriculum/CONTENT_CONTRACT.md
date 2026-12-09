# Curriculum content contract

Agent C's files are confined to `content/curriculum` and `docs/curriculum`. This is an educational artifact and metadata contract; no frontend loader, API route, database or execution integration is implemented.

## Reading metadata

`manifest.json` is canonical. `tracks/*.json`, `prerequisites.json` and `taxonomy.md` are generated mirrors. Paths are relative to the curriculum root, never to the process working directory. IDs/slugs are stable lowercase kebab-case identifiers. Track order starts at zero, module order at one. Lesson `topics` lists the intended subject coverage, including grouped subtopics.

Every lesson has a readiness state:

| State | File expectation | Consumer behavior |
|---|---|---|
| planned | No lesson file required | May show roadmap metadata; do not show a functioning “read lesson” action. |
| draft | A real MDX file exists | Editorial review only unless the product explicitly supports drafts. |
| published | Full educational unit, examples and assessments validated | Eligible to render after the owning frontend implements and tests a renderer. |

The schema does not encode arbitrary track counts as a generic platform feature: this version deliberately requires the 18 requested tracks. Changes to shared application contracts remain the coordinator's responsibility.

## Prerequisites and learning paths

Prerequisite edges run from a lesson to the lessons it expects before study. The graph is validated as acyclic and references only known IDs. `scripts/prerequisite_policy.py` explicitly reviews entry concepts for every module and individual exceptions, independently of display order; redundant direct edges are transitively reduced. Visible published prerequisite lists and draft indexes follow the same policy. Availability must be checked separately: advanced units can still rely on foundations planned in another owner's track. The publication branch preserves those edges rather than bypassing them. The accelerated roadmap interleaves tracks and is not an automatic execution of all graph nodes.

The master catalog groups some requested subtopics into a single lesson. For example, the NumPy creation/shape guide currently consolidates the module; later standalone labs remain planned. Do not infer that every topic mentioned in an authored guide has a separate complete lesson.

## MDX and mathematics

Authored lessons are static prose, tables, fenced code and KaTeX-compatible math using `$...$` and `$$...$$`. Frontmatter contains `id`, `title` and `status`. The validation pipeline uses `remark-frontmatter`, `remark-math` and `rehype-katex` and rejects all executable MDX nodes. Literal braces/comparisons in prose must be escaped or enclosed in inline code. Code blocks are not executed by the renderer.

Advanced units distinguish core `python` fences, which have exact registered execution checks, from `python optional` framework fences. Optional snippets are parsed as Python for syntax, labeled as unexecuted and excluded from executed-example counts. This explicit boundary covers unavailable heavyweight dependencies, not a claim that framework behavior was verified. No arbitrary MDX imports or expressions are introduced.

A future UI must supply accessible typography, responsive code/table handling, KaTeX styles and any interactive visualizations. No custom MDX component names are invented in this content. Text diagrams are the current visual fallback. A successful compiler check does not prove browser layout or accessibility; those are integration checks for the owning frontend.

## Questions and project records

Question records have an ID, type, prompt, answer, explanation, difficulty, related lesson and learning-objective ID. All public and editorial-draft MCQs now provide explicit `options` and a zero-based `correctOption`, with `answer` equal to that option and a separate explanation. Assessment assemblies reference only question IDs, never executable fixtures. Answers are present in local learning content; this is not a secure exam delivery service or an automated submission grader.

Assessment assemblies reference bank IDs and do not duplicate questions for counting. Published assemblies require a nonempty selection and a time allowance. Suggested pass thresholds are teaching policies, not validated credential standards. Lesson interview prompts have answer guidance; a complete role-specific mock interview bank remains pending.

The advanced publication adds one mixed applied pack per assigned track, with five MCQs, three coding tasks and two mathematical/reasoning tasks each. Worked interview practice is published in the portfolio track; broader role-specific simulations remain extensible.

Projects have readiness, a brief path, optional code path, prerequisite IDs and dataset description. Published projects require real runnable code and tests. Planned specifications explicitly contain no complete solution. Do not present planned prediction APIs, Docker deployments or registry workflows as live features.

Ten additional `capstone-*` records link the complete offline `portfolio_lab.py` runner, observed result evidence and individual READMEs. Several share the runner file but use distinct documented subcommands. Earlier project specifications retain their original dataset and readiness commitments; synthetic capstones do not silently satisfy those separate real-data/deployment specifications.

`drafts/index.json` is an editorial worklist rather than a second catalog. Each draft uses an existing planned lesson ID and a path under `drafts/lessons`; it does not change the manifest's planned status or populate the published path. Draft examples and answer banks are validated separately and are not counted as published material.

## Execution and trust

`validate.py --execute` runs trusted repository examples in a local worker with fresh per-example global namespaces, a bounded response timeout and limited BLAS threads. Imported module caches are shared to avoid repeated library startup. It is a developer content check and provides no security isolation for untrusted code. The project's separate execution-service rule remains unchanged. Never connect these tools to learner uploads.

Package installation is needed before offline checks. Normal tests use only the local synthetic fixture, temporary files and bundled Iris data. No paid services or external API keys are needed. Network access is optional and explicit for rechecking public video metadata. The original playlist returned no usable video rows during verification, so membership is unknown even though four individual video titles and authorship were verified.

## Editing and review

Generated files name their source in the curriculum README. Rebuild after editing sources and inspect the diff. Validate the schema, graph, readiness, assessment IDs, project paths, Python examples and MDX/math compilation before publishing. Meaningful project and validator rejection tests are kept in `tests`. Author review must still check mathematical reasoning, learner sequencing, provenance and actual explanatory quality; automated structure checks cannot certify those properties.
