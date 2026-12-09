# Python and data publication — 9 December 2026

Published **65 new lessons**, completing every existing entry in the four assigned tracks. The master catalog now contains **89 published / 196 planned** lessons; its 18 tracks, 54 modules and 285 IDs are unchanged.

| Track | Previously published | Newly published | Published now | Remaining planned |
| --- | ---: | ---: | ---: | ---: |
| Development fundamentals | 0 | 12 | 12 | 0 |
| Python programming | 15 | 16 | 31 | 0 |
| Data tools and libraries | 2 | 26 | 28 | 0 |
| Exploratory data analysis | 1 | 11 | 12 | 0 |
| Assigned tracks total | 18 | **65** | **83** | **0** |

The six previously published units outside these tracks are preserved. All ten existing editorial drafts were reused, published at their manifest paths, and retired from active draft indexes while retaining their original sources.

## Coverage delivered

- Python callables/recursion, classes/objects, inheritance/polymorphism, encapsulation/abstraction, modules, exceptions, files/context managers, iteration/generation, decorators, hints, logging, debugging, tests, descriptors and concurrency.
- NumPy indexing/reshape/copy behavior, broadcasting/vectorization, reductions/matrix products, random generators, linear algebra and measured timing methodology.
- Pandas ingestion (including actual Excel/JSON/SQL round trips), selection/filtering/sorting, missingness/duplicates, grouping/apply/transform, joins, pivots/datetime and measured memory changes.
- SQL SELECT/WHERE/ORDER BY/GROUP BY/HAVING, joins, subqueries, CTEs, row numbering, explicit running-window frames, parameterization, indexes and query-plan inspection. Exercises use the repository's synthetic study-session CSV and independent small SQLite fixtures; no external database or invented service is required.
- Matplotlib, Seaborn, Plotly, SciPy, Statsmodels, SymPy, scikit-learn, Joblib, Requests, Beautiful Soup, SQLAlchemy, CSV/JSON, Excel/Parquet.
- Dataset semantics, quality/missingness, outliers/distributions, univariate/bivariate/multivariate exploration, moments, covariance/correlation, visualization and reproducible reports.
- Computing/hardware/OS/filesystem/terminal concepts, editor and Python setup, Jupyter/Colab, local Git, virtual environments and dependencies.

Every published lesson has the prescribed 29 sections, worked reasoning, multiple independently executable Python examples with checked expected results, exercises/solutions, an explained MCQ, interview guidance, limitations and a mini-project brief. The new public banks register **187 new Python blocks**, **130 worked exercises** and **65 MCQs**. Whole-curriculum totals are 232 blocks, 200 exercises and 105 quiz questions. Project briefs inside lessons are practice tasks, not claims of completed deployed projects.

## Validation recorded

Windows, CPython 3.12.10, Node 24.14.1. Additional scientific dependencies were installed in a content-local ignored virtual environment; observed versions are recorded in `content/curriculum/requirements-tested.txt`.

| Check | Result |
| --- | --- |
| Manifest/schema, prerequisites/DAG, mirrors, assessment registration, all Python-fence coverage | Passed |
| Trusted-example execution with independent namespaces and exact stdout checks | **232 passed** |
| Static MDX compilation with strict KaTeX | **89 passed**, zero active drafts |
| Curriculum pytest suite, including temporary-copy rebuild stability | **51 passed** |
| Existing frontend server resolver, targeted actual-published-content cases | **89 passed**; 21 unrelated cases explicitly skipped by selection |
| Existing frontend production build | Passed; **126 generated pages**, including **89 lesson routes** |
| Scope/protection audit | 24 original published MDX files byte-for-byte unchanged; unrelated track metadata unchanged; only 65 owned manifest status fields changed |

Real execution includes PNG encoding, Plotly HTML serialization, scientific calculations, Excel/openpyxl and Parquet/pyarrow, local SQLite transactions, temporary local Git commits and a real temporary virtual environment. No live HTTP/provider authentication, hosted notebook account, editor GUI or GPU execution is claimed. Those workflow steps are explicit learner activities. Native subprocess/Git/venv examples and some optional packages require local CPython; browser Pyodide support is not promised for every block.

From the repository root:

```powershell
content/curriculum/.venv/Scripts/python.exe content/curriculum/scripts/validate.py --execute --example-timeout 180
npm run check:mdx --prefix content/curriculum
content/curriculum/.venv/Scripts/python.exe -m pytest content/curriculum/tests -q
npx vitest run tests/content.test.ts -t 'resolves actual published MDX'
npm run build
```

Install validation dependencies using the curriculum README before running these commands. The temporary environment used for this session inherited existing core packages and added optional content dependencies locally. It is not committed or presented as a portable environment artifact.

## Branch and boundaries

Used the requested worktree `C:/Users/hp/projects/ml-ea-int-frontend`. `main` at `5d35571` contained `ba93b4e`; the pre-existing `content/python-data` branch was at that same baseline. Its other clean checkout was detached without modifying files so this worktree could use the branch. Previous integration work remains on its existing branch. Ten successful publication batches were separately validated and committed (7, 9, 7, 6, 7, 6, 6, 5, 6, 6 lessons).

Only curriculum content/validation and curriculum documentation changed. No frontend, backend, runner, shared schema, root configuration, prerequisite edges or unrelated manifest entries changed. No merge or push was performed. The obsolete validator assertion freezing readiness at 24/261 was replaced with continued baseline protection plus the existing per-lesson readiness/structure/example checks. Tests that assumed the first development lesson must remain planned now select an actually planned lesson or an intentionally empty temporary content root.

The publication inventory and original-source/unrelated-track hashes are in `content/curriculum/references/python-data-publication.json`. They record this audit, not an instruction to freeze other teams' future work. Existing frontend aggregate-count test snapshots still encode the earlier 24/261 catalog; those frontend-owned fixtures were left untouched. The targeted content resolver checks and production build above validate actual lesson rendering without claiming that the full old frontend test suite was updated.

The remaining 196 planned lessons belong to other tracks. No content was invented for them. All examples use declared teaching inputs; no statistical, benchmark, hosted-service or production-reliability claim follows from passing these small checks.
