# Mathematics and classical ML publication

Latest checkpoint: **46 new lessons published in seven batches**. Mathematics,
ML foundations and preprocessing are fully authored at the manifest-entry level.
**59 assigned entries remain planned** in the other five tracks. Latest checks:
158 executed examples, 70 lessons plus 10 drafts compiled, 52 tests passed.
See batch 7 and the dependency qualifications below; the entire assignment is
not claimed complete.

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

## Batch 5 — estimation and evaluation foundations

Six lessons published: regression/classification/clustering; features, labels,
parameters and hyperparameters; training/validation/testing; generalization;
bias–variance and regularization; lifecycle and problem framing. All **13 ML
foundations entries are now published**. The session delivers **34 newly published
lessons in five committed batches**, completing mathematics and ML foundations.

Batch 5 checks on 9 December 2026:

- **134 Python example blocks executed successfully**, including all 68 newly
  authored blocks. See [batch 5 execution](batch-05-execution.txt).
- **58 published lessons and 10 editorial drafts** compiled with static MDX and
  strict KaTeX. Every Python fence has a registered check.
- **52 curriculum tests passed**, including regeneration and a new negative test
  rejecting hidden control characters in published source.
- **68 new worked exercise records and 34 explained MCQs** registered. Total
  structured exercise count is 138 and quiz-question count is 74. Exercises also
  remain visible with solutions inside their lessons.
- Catalog: **18 tracks, 54 modules, 285 entries; 58 published / 227 planned**.
- All new lessons' immediate prerequisites are published. Unassigned manifest
  tracks and the shared schema are byte-equivalent in meaning/unchanged,
  respectively; no dependency edges were waived. See [scope audit](final-audit.json).

An additional source audit found Python string escapes had introduced a backspace
in a mean symbol and a bell in an alpha symbol. Static compilation alone had not
rejected them. Author prose now uses raw strings, source rendering rejects control
characters, the catalog validator rejects nonprinting controls, and the corrected
lessons passed the complete execution/MDX/test sequence again. The RBF graph
correction from batch 4 remains explained in the lesson itself.

Reproduce the last batch with `python content/curriculum/scripts/author_ml_workflow.py`
and the validation commands above. To regenerate every newly authored lesson and
all structured banks, run the five author scripts in batch order. Running the
standard curriculum rebuild preserves these authored files and banks.

## Remaining assigned work after batch 5

This session exceeds the 30-publication target but **does not complete every
assigned track**. The following **71 entries remain planned**, with no published
stubs or invented implementations:

| Track | Planned entries remaining |
|---|---:|
| Data preprocessing | 12 |
| Dimensionality reduction | 8 |
| Supervised learning | 18 |
| Ensemble learning | 12 |
| Unsupervised learning | 9 |
| Model evaluation | 12 |

Mathematics and ML foundations have zero planned entries remaining. Frontend,
backend, infrastructure, unrelated tracks and the common schema were not modified.
No browser-layout certification, production model benchmark or complete
remaining-track publication is claimed. No merge or push was performed.

## Batch 6 — missingness and encoding

Six further lessons published: MCAR/MAR/MNAR; mean/median/mode; KNN and iterative
imputation; z-score/IQR outliers; categorical encoding; cross-fitted target
encoding. The target-encoding example tests that changing a row’s own label cannot
change its out-of-fold feature. Missingness assumptions and imputation uncertainty
are distinguished explicitly.

Checks: **146 example blocks executed**, **64 lessons plus 10 drafts** compiled
with strict KaTeX, **52 tests passed**. See [execution](batch-06-execution.txt).
Cumulative new publications: **40**; assigned planned remaining: **65**. Catalog:
64 published / 221 planned; 150 worked exercises and 80 explained quiz questions.
Reproduce with `author_preprocessing_missing.py`, then the validation commands.

## Batch 7 — transformations and leakage-safe pipelines

Six lessons published: standardization/normalization/robust scaling; log/Box-Cox/
Yeo-Johnson; binning; feature creation/selection/extraction; polynomial and
interaction features; scikit-learn pipelines. All **12 preprocessing manifest
entries are now published**. The pipeline example verifies fitted scaler means
against each cross-validation fold's actual training indices.

Actual final checks for this batch:

- **158 registered Python blocks executed successfully**, including all **92 new
  blocks** from this session. See [execution](batch-07-execution.txt).
- **70 published lessons and 10 editorial drafts** compiled with static MDX and
  strict KaTeX. Every Python fence has a matching execution fixture.
- **52 curriculum tests passed**, including rebuild preservation and control-
  character rejection. Git whitespace checks passed.
- **92 new worked exercises and 46 explained MCQs**; whole-catalog totals are
  162 structured exercises and 86 quiz questions.
- Catalog remains 18 tracks, 54 modules and 285 entries, now **70 published and
  215 planned**. Scope audit confirms unassigned manifest tracks unchanged and no
  frontend/backend/infrastructure/shared-schema changes.

Reproduce with `author_preprocessing_transforms.py` and the validation commands.
To reproduce all seven batches, run the five mathematics/foundations sources
listed earlier, then the two preprocessing sources in order.

Publication of a unit is not completion of its whole prerequisite pathway.
The existing reviewed graph still lists planned prerequisites for preprocessing:
evaluation splitting/CV, unsupervised distance metrics, EDA missing-data/outlier
units and the data-tools scikit-learn unit. **These edges were preserved rather
than waived**. EDA and data-tools are outside this assignment's track ownership.
[The current audit](final-audit.json) lists each affected lesson and prerequisite.
The initial mathematics/foundations publications have published immediate
prerequisites; do not generalize that claim to preprocessing.

Remaining owned entries after batch 7:

| Track | Planned |
|---|---:|
| Dimensionality reduction | 8 |
| Supervised learning | 18 |
| Ensemble learning | 12 |
| Unsupervised learning | 9 |
| Model evaluation | 12 |
| **Total** | **59** |

No stub publication, waived prerequisite or fake optional-library implementation
is used to reduce these remaining counts. Work remains beyond this checkpoint.
