# Mathematics and classical ML publication

Baseline: unified main `5d35571`, containing curriculum audit `ba93b4e`.
Branch `content/math-ml` is checked out in `C:\Users\hp\projects\ml-ea-int-backend`.
Backend integration work remains preserved on `integration/backend`.

Assigned tracks: mathematics, ml-foundations, preprocessing, dimensionality,
supervised, ensembles, unsupervised and evaluation. Baseline remaining work:
105 lessons. No shared schema, frontend, backend or infrastructure changes.

## Batch 1 — algebra and linear algebra

Seven new published lessons: algebra/functions, exponents/logarithms, summation,
scalars/vectors/matrices/tensors, dot products/matrix multiplication,
transpose/inverse, determinants/rank. Each contains 29 sections, worked derivations,
numerical examples, two assertion-based Python blocks, measured Iris data,
exercises with answers, an explained MCQ and interview answers.

Actual checks on 9 December 2026:

- Full metadata/schema/prerequisite/assessment validation and **80 trusted example
  blocks executed successfully**, including all 14 new blocks. See
  [execution output](batch-01-execution.txt).
- Static MDX and strict KaTeX compiled **31 published lessons and 10 drafts**.
- Curriculum tests: **51 passed**. Rebuild preserves authored bytes and metadata.
- Counts: 18 tracks, 54 modules, 285 entries; **31 published, 254 planned**.

The obsolete fixed-24-publication assertions were replaced by a nonregression
baseline and a real draft-immutability assertion. Schema/readiness, complete
Python-fence registration, graph and track-mirror checks remain enforced.
The publication renderer follows the existing prerequisite synchronization format.

Reproduce from the checkout root using an environment with the versions in
`content/curriculum/requirements-tested.txt`:

```powershell
python content/curriculum/scripts/author_math_linear.py
python content/curriculum/scripts/validate.py --execute --example-timeout 120
python -m pytest content/curriculum/tests -q
npm --prefix content/curriculum run check:mdx
```

Python 3.12.10 with the already installed NumPy/SciPy/scikit-learn validation
environment was used after fresh dependency installation encountered download
timeouts. These are trusted author examples, not a learner-code execution service.
Normal validation downloads no datasets. Silent assertions are not fabricated
console output or performance benchmarks. This record is incremental; the other
98 assigned planned entries are not claimed complete.

## Batch 2 — geometry and multivariable calculus

Seven more lessons published: vector spaces, eigenpairs, SVD, partial derivatives
and chain rule, gradients/Jacobians/Hessians, optimization, random variables and
distributions. Derivations include eigenpair equations, singular-vector geometry,
quadratic Taylor expansions and the exact scalar gradient-descent stability range.

Full validation executed **94 example blocks** successfully; strict MDX/KaTeX
compiled **38 lessons plus 10 drafts**; **51 tests passed**. See
[batch 2 execution](batch-02-execution.txt). Catalog: 38 published / 247 planned.
Cumulative newly published: **14**; assigned planned entries remaining: **91**.
Reproduce with `python content/curriculum/scripts/author_math_calculus.py`, followed
by the validation commands above.

## Batch 3 — probability, inference and information

Seven lessons published: expectation/variance, sampling/CLT, hypothesis testing,
confidence intervals, MLE, entropy/cross entropy, KL/mutual information. Worked
derivations distinguish assumptions, sampling statements and posterior claims.
All **23 mathematics entries are published**, including two pre-existing units.

Full validation executed **108 blocks**; strict MDX/KaTeX compiled **45 lessons
plus 10 drafts**; **51 tests passed**. See [execution](batch-03-execution.txt).
Catalog: 45 published / 240 planned. Cumulative new publications: **21**; assigned
remaining planned: **84**. Reproduce with `author_math_statistics.py`.

## Batch 4 — learning paradigms

Seven lessons published: AI/ML/DL, traditional programming versus ML, supervised,
unsupervised, semi-supervised, self-supervised and reinforcement learning. The RL
lesson explicitly distinguishes a genuine tabular update from a one-step Iris
reward-table illustration; no nonexistent scikit-learn RL agent is claimed.

Validation found unanchored nodes in a sparse label-propagation example. The
lesson records that failure and uses connected RBF similarities for its checked
library example. Final checks: **122 example blocks executed**, strict MDX/KaTeX
compiled **52 lessons plus 10 drafts**, and **51 tests passed**. See
[execution](batch-04-execution.txt). Catalog: 52 published / 233 planned.
Cumulative new publications: **28**; assigned remaining planned: **77**.
Reproduce with `author_ml_paradigms.py`, then the full validation commands.
