"""Authored portfolio practice projects, batch one."""
from advanced_authoring import author

def run():
    author('portfolio','python-projects',
      title='Python portfolio project: a validated streaming file report',
      intro='A useful beginner portfolio project has a clear input contract, complete implementation and tests of failure behavior. This project reports study-session minutes from a documented synthetic CSV while preserving missing values and stable record identity.',
      objective='turn a file-processing problem into a reproducible CLI with explicit validation and observed/missing denominators.',
      why='Small file tools teach the engineering habits needed by larger ML pipelines: parsing, validation, deterministic output and meaningful errors. A decorative interface without correct edge behavior is weaker evidence than a small complete program.',
      use='An ingestion team may need a summary before loading records into analysis. The teaching fixture contains synthetic study sessions and must not be presented as evidence about actual learners.',
      intuition='Read records, distinguish absent measurements from real zeros, and report both the summary and how much information it uses. The report should explain its own denominator.',
      theory='Define required columns, unique session IDs, UTF-8 encoding and finite nonnegative minutes. Parse numeric values only when present. A missing value is not zero; zero minutes can be a legitimate observed value. Stream rows for validation and aggregate count/sum without retaining a full dataset when the report does not need it. Use a main entry point for CLI behavior and pure functions for calculations. Write JSON with nonfinite values rejected. The complete reference lives in projects/code/portfolio_lab.py under python_project and can be run with the python subcommand; the original calculator/file-processing projects remain useful earlier practice.',
      math=r'Observed mean is $\bar x=\sum_{i\in O}x_i/|O|$, where O contains only observed valid measurements. Missing count is $N-|O|$, not the number of zero-valued measurements.',
      symbols=r'N is total record count, O the set of observed valid rows, x_i minutes for row i and x-bar the observed mean. Empty O requires an explicit null/error policy instead of division by zero.',
      derive='Write a tiny fixture containing one positive value, one zero and one missing field. Parse and validate rows, counting total and observed separately. Accumulate observed values and compute the mean only when the observed count is positive. Compare the reference output with an independent hand calculation and add duplicate/nonfinite rejection tests.',
      numeric='For minutes [30,0,missing], total rows=3, observed=2, missing=1 and mean=15. Replacing missing with zero gives mean ten and silently changes the question.',
      code='''values=['30','0','']; observed=[float(v) for v in values if v!='']
report={'rows':len(values),'observed':len(observed),'missing':len(values)-len(observed),'mean':sum(observed)/len(observed)}
assert report=={'rows':3,'observed':2,'missing':1,'mean':15.}''',
      numpy='''import numpy as np
x=np.array([30.,0.,np.nan]); mask=np.isfinite(x)
assert mask.sum()==2 and (~mask).sum()==1
assert x[mask].mean()==15.''',
      framework='The complete CPU capstone command is `python projects/code/portfolio_lab.py python` from the curriculum directory. Its source includes dataset resolution, CSV parsing, duplicate checks and a JSON report. Standard-library CSV parsing handles quoted delimiters, unlike splitting every line on commas.\n\n```python\nimport csv,io\nrows=list(csv.DictReader(io.StringIO("id,note\\na,\\\"two, words\\\"\\n")))\nassert rows[0]["note"]=="two, words"\n```',
      output='The core fixtures verify missing/zero semantics and quoted CSV text. Actual capstone results are recorded in references/portfolio-results.json; they describe only the supplied synthetic fixture.',
      visual='UTF-8 CSV -> schema + ID validation -> observed-value aggregation -> deterministic JSON + documented limitations',
      practical='Provide a README with setup, command, input schema, expected fields and invalid-input examples. Include actual test output and avoid claiming arbitrary large-file performance without measuring it.',
      assumptions='The minutes field is optional and uses an empty string for missing values. Record identity and units are known. The bundled fixture is explicitly synthetic.',
      advantages='The project is offline, small and easy to reproduce. Its edge cases demonstrate skills directly relevant to later data ingestion.',
      limits='A summary does not explain why data are missing or prove a causal relationship. Whole-file materialization in a small reference can be replaced with bounded aggregation for larger inputs.',
      mistakes='Counting missing as zero, using eval to parse numbers, ignoring duplicate IDs and claiming a synthetic mean reflects learner behavior undermine the project.',
      compare='A calculator teaches local function contracts; file processing adds encoding and resource handling; a dataframe project adds tabular transformations and joins.',
      exercise='Reject negative and nonfinite minutes. Answer: after numeric conversion require finite values at least zero and include row/field context in the error without dumping sensitive records.',
      problem='If four rows contain observed values 10 and 20 plus two missing fields, what is the mean? Answer: fifteen over two observed values; report 2/4 coverage.',
      quiz='Should a legitimate zero be excluded from the observed count? A: yes; B: no. Answer B. Zero is an observed measurement, distinct from missing.',
      project='Deliver the complete CLI, the original synthetic fixture provenance, tests for quoted fields/duplicates/empty data and a README. Extend with a streaming implementation and compare outputs before benchmarking.',
      interview='Why report coverage? Answer: the mean alone conceals missing data. Why a pure aggregation function? Answer: it can be tested without filesystem side effects.',
      summary='A complete small project demonstrates contracts, resource handling and honest interpretation. Missingness and identity are part of correctness.',
      refs=[('Python CSV','https://docs.python.org/3/library/csv.html'),('Python command-line parsing','https://docs.python.org/3/library/argparse.html')])

    author('portfolio','data-analysis-projects',
      title='Data analysis portfolio: a reproducible EDA report with denominators',
      intro='An analysis project should answer a stated descriptive question and expose data quality limitations. This capstone compares observed study-session minutes by cohort in a synthetic fixture, with counts and missingness beside every aggregate.',
      objective='build a reproducible dataframe report, verify group denominators and distinguish descriptive findings from causal claims.',
      why='A chart without provenance, cleaning rules or denominators can look convincing while representing a different population than the reader expects. Reproducible analysis makes the transformations inspectable.',
      use='An analyst might summarize operational activity to identify data-quality issues. Cohort differences in this teaching dataset cannot establish that one learning method causes better outcomes.',
      intuition='Show the rows behind the chart, explain which values were observed and make every number traceable to a documented operation.',
      theory='Begin with dataset purpose, source, license and units. Inspect keys, dtypes, missingness, duplicates and date validity before aggregating. Pandas size counts rows while count excludes missing values in a selected column. Group summaries need both. Retain legitimate zeros and avoid unsupported imputation in a descriptive report. Visualize individual observations when sample sizes are tiny, use labeled units and explain exclusions. The complete data_project function in projects/code/portfolio_lab.py reads the bundled fixture and returns cohort counts/means; sql_project independently computes the same quantities. Cross-implementation parity is stronger evidence than repeating the same aggregate twice.',
      math=r'For cohort g, coverage is $c_g=n_g/N_g$ and observed mean is $\bar x_g=\sum_{i\in O_g}x_i/n_g$. A difference between observed means describes these samples and is not automatically a treatment effect.',
      symbols=r'N_g is cohort row count, n_g observed valid minutes count, O_g observed rows and c_g coverage. x_i is minutes. Different coverage can change which population a mean represents.',
      derive='Validate the source and key contract. Count rows per group, count observed values and compute mean on those observed values. Compare hand-calculated fixtures and a SQL implementation. Build a report containing dataset provenance, quality findings, descriptive summaries, visualization and explicit limitations.',
      numeric='The bundled cohort A has two observed minute values among three rows with mean 37.5. Cohort B has three observed among three rows with mean 35.0. The 2.5-minute observed difference is not evidence of an educational intervention effect.',
      code='''A=[30.,45.,None]; B=[60.,45.,0.]
def summary(values):
    x=[v for v in values if v is not None]
    return len(values),len(x),sum(x)/len(x)
assert summary(A)==(3,2,37.5)
assert summary(B)==(3,3,35.)''',
      numpy='''import numpy as np
X=np.array([30.,45.,np.nan]); mask=np.isfinite(X)
assert mask.sum()/len(X)==2/3
assert X[mask].mean()==37.5''',
      framework='Run `python projects/code/portfolio_lab.py data` for the complete report. The compact independent fixture below checks Pandas denominator semantics.\n\n```python\nimport pandas as pd\nf=pd.DataFrame({"cohort":["A","A","A"],"minutes":[30.,45.,None]})\nr=f.groupby("cohort").minutes.agg(["size","count","mean"])\nassert r.loc["A","size"]==3 and r.loc["A","count"]==2\nassert r.loc["A","mean"]==37.5\n```',
      output='Hand and dataframe calculations agree. Actual source-fixture results are stored in the portfolio execution record. Their small synthetic sample supports arithmetic checks only.',
      visual='source/provenance -> quality checks -> explicit exclusions -> group counts + summaries -> labeled visualization -> limitations',
      practical='Keep a data dictionary and transformation log. Explain missingness instead of hiding it, and label synthetic versus real observations in every shared report.',
      assumptions='Rows and cohort labels follow the fixture contract. Means use observed minutes without claiming the missing mechanism is harmless.',
      advantages='A reproducible report demonstrates data handling, critical interpretation and communication with traceable code.',
      limits='Small descriptive samples cannot establish population effects. Missingness and selection can limit even descriptive comparisons.',
      mistakes='Using count as total rows, dropping zero minutes, omitting units and writing causal conclusions from cohort averages overstate the analysis.',
      compare='EDA describes and diagnoses; hypothesis testing addresses a stated inferential design; predictive modeling estimates future outcomes under a split protocol.',
      exercise='Add an all-missing cohort. Answer: report zero observed count and an undefined/null mean, not zero mean. Test that the output distinguishes those states.',
      problem='Two groups have equal observed means but coverage 20% and 100%. Are they equally well-described? Answer: not necessarily; the first mean summarizes a much smaller observed fraction and missingness may be selective.',
      quiz='Does a group mean difference alone establish that cohort membership caused the difference? A: yes; B: no. Answer B. Confounding, selection and missingness require a suitable causal design.',
      project='Deliver a Markdown EDA report, source manifest, dataframe code, SQL parity checks and an accessible chart showing n/N. Extend with datetime checks and a sensitivity discussion rather than inventing extra observations.',
      interview='Why inspect keys first? Answer: duplicate records can distort every later aggregate. Why include raw-point plots for tiny samples? Answer: they expose variability and sample size hidden by bars.',
      summary='Good analysis makes provenance, denominators and limitations visible. Verify summaries independently and keep claims within the evidence.',
      refs=[('Pandas groupby','https://pandas.pydata.org/docs/user_guide/groupby.html'),('Pandas missing data','https://pandas.pydata.org/docs/user_guide/missing_data.html')])

    author('portfolio','sql-projects',
      title='SQL portfolio: validated ingestion, NULL-aware summaries and parity',
      intro='A SQL portfolio project should demonstrate reliable data modeling and query semantics, not only a long list of SELECT statements. This capstone loads a synthetic CSV into a constrained local SQLite table and verifies its report against an independent dataframe calculation.',
      objective='use parameterized ingestion, preserve NULL semantics and validate query cardinality and aggregate parity.',
      why='Operational analysis often belongs near stored data. Correct constraints and joins can prevent bad rows or misleading row multiplication before aggregates are computed.',
      use='A reporting job may summarize study sessions by cohort. Missing minutes must remain SQL NULL, and duplicate session IDs should fail rather than silently inflate counts.',
      intuition='Define the table\'s rules first, load values without building SQL strings and ask the database for a report whose denominators you can explain by hand.',
      theory='A primary key enforces session identity; a CHECK can constrain valid minutes, while NULL handling follows SQL three-valued logic. Parameterized statements separate values from executable SQL syntax. COUNT(*) counts rows, COUNT(column) counts non-NULL values and AVG ignores NULL inputs. GROUP BY defines result granularity. Joins require stated cardinality and post-join row-count checks; a many-to-many join can multiply observations. Use transactions for consistent ingestion and test empty/duplicate/invalid inputs. The complete sql_project function uses an in-memory SQLite database, so no external server or credentials are needed. Its result is compared directly with the data capstone.',
      math=r'For a group, missing count is $COUNT(*)-COUNT(minutes)$, and AVG is observed sum divided by non-NULL count when that count is positive. A join with a rows on one side and b matching rows on the other can produce a times b rows for that key.',
      symbols='COUNT(*) is total grouped rows, COUNT(minutes) observed minute values and a,b multiplicities of a joined key. SQL NULL is not numeric zero or an ordinary equality-comparable value.',
      derive='Declare table columns, types, key and domain constraints. Convert empty CSV measurements to Python None for SQL NULL. Insert through placeholders inside a transaction. Query grouped row/observed counts and means, then compare with hand and dataframe fixtures. Add a duplicate-key test and a join that intentionally reveals multiplication.',
      numeric='Rows with minutes 30,45,NULL produce COUNT(*)=3, COUNT(minutes)=2 and AVG=37.5. A two-row key joined with three matching rows yields six combinations, which can distort a later sum.',
      code='''import sqlite3
with sqlite3.connect(':memory:') as db:
    db.execute('CREATE TABLE s(id TEXT PRIMARY KEY,minutes REAL)')
    db.executemany('INSERT INTO s VALUES (?,?)',[('a',30.),('b',45.),('c',None)])
    row=db.execute('SELECT COUNT(*),COUNT(minutes),AVG(minutes) FROM s').fetchone()
    assert row==(3,2,37.5)''',
      numpy='''import numpy as np
left=np.array([1,1]); right=np.array([1,1,1])
matches=(left[:,None]==right[None,:])
assert matches.sum()==6''',
      framework='Run `python projects/code/portfolio_lab.py sql` for full CSV ingestion and the cohort report. SQLite is a real relational engine, though its typing and concurrency behavior differ from production database products.\n\n```python\nimport sqlite3\nwith sqlite3.connect(":memory:") as db:\n    db.execute("CREATE TABLE notes(id TEXT PRIMARY KEY,note TEXT)")\n    value="text with apostrophe: it is a user value"\n    db.execute("INSERT INTO notes VALUES (?,?)",("n1",value))\n    assert db.execute("SELECT note FROM notes WHERE id=?",("n1",)).fetchone()==(value,)\n```',
      output='The aggregate verifies NULL denominators, and the placeholder example round-trips a value without constructing SQL. This is local database execution, not a deployed analytical warehouse.',
      visual='CSV validation -> constrained table + transaction -> parameterized queries -> cardinality checks -> Python/dataframe parity',
      practical='Document table grain and join keys. Inspect query plans when scale matters, but establish correctness before adding indexes or optimization.',
      assumptions='The fixture has a stable session key and one row per session. SQLite behavior is used deliberately and portability requires database-specific checks.',
      advantages='The project is offline, reproducible and demonstrates constraints, safe values and independent query verification.',
      limits='An in-memory toy database does not establish production concurrency, storage or permission behavior. SQL dialect differences require review.',
      mistakes='Comparing NULL with equals, concatenating untrusted values into SQL, omitting join cardinality checks and equating row count with observed measurements cause common errors.',
      compare='Dataframe code is convenient in-process; SQL pushes operations into a relational engine. Use parity fixtures to confirm equivalent semantics rather than assuming syntax similarity is enough.',
      exercise='Attempt to insert the same session ID twice. Answer: the primary key should raise an integrity error; report the data-contract failure rather than replacing rows accidentally.',
      problem='What does AVG return for an all-NULL group in SQLite? Answer: NULL, not zero, because there are no observed numeric values to average.',
      quiz='Does COUNT(minutes) include rows with NULL minutes? A: yes; B: no. Answer B. COUNT(*) includes them; COUNT(column) excludes NULL values.',
      project='Deliver schema, parameterized loader, cohort queries, independent parity tests and a README. Extend with a mentor table and explicitly test many-to-one versus many-to-many joins.',
      interview='Why primary keys? Answer: enforce grain and identity. Why placeholders? Answer: separate values from SQL structure and avoid quoting/injection bugs.',
      summary='A credible SQL project proves schema, NULL and join semantics. Parameterize values and compare reports independently.',
      refs=[('Python SQLite','https://docs.python.org/3/library/sqlite3.html'),('SQLite aggregate functions','https://www.sqlite.org/lang_aggfunc.html')])

    author('portfolio','regression-projects',
      title='Regression capstone: a complete baseline-to-report experiment',
      intro='A regression portfolio project predicts a numeric target under a clear information boundary. This offline capstone uses a fully documented synthetic linear signal, a mean baseline and a train-only standardized Ridge model. It is not mislabeled as real house-price prediction.',
      objective='run a reproducible regression pipeline, compare held-out MAE/RMSE with a baseline and explain synthetic-data limitations.',
      why='A complete experiment demonstrates more than fitting an estimator: target construction, split policy, preprocessing, baseline and measured results must all be inspectable.',
      use='The synthetic signal is a controlled laboratory for model engineering. A real pricing or demand task would additionally need licensed data, prediction-time feature definitions and an appropriate geographic or chronological split.',
      intuition='First ask whether predicting the training mean is competitive. Then test whether a fitted relationship improves errors on observations never used for fitting, while keeping the data-generation assumptions visible.',
      theory='The complete regression_project function generates 160 three-feature Gaussian rows with seed 31, computes a known linear signal plus Gaussian noise and holds out 25%. A pipeline fits StandardScaler and Ridge only on training rows. DummyRegressor supplies a training-mean baseline. The report contains actual held-out MAE, RMSE, baseline MAE and row counts. The untouched test set is for a final fixed recipe; any tuning should use training-only cross-validation and a separate final test protocol. Synthetic data make assumptions explicit but cannot establish performance on real housing, finance or clinical decisions.',
      math=r'The generated target is $y=2x_0-x_1+0.5x_2+\epsilon$, with zero-mean noise standard deviation 0.2. Report $MAE=n^{-1}\sum|y_i-\hat y_i|$ and $RMSE=\sqrt{n^{-1}\sum(y_i-\hat y_i)^2}$.',
      symbols=r'x0,x1,x2 are synthetic input coordinates, epsilon independent generated noise, y target and y-hat prediction. n counts held-out rows. Ridge strength is a training hyperparameter, not the noise standard deviation.',
      derive='Generate and record the data recipe, split once and fit the baseline and pipeline on training rows. Predict test rows without refitting. Compute residuals, absolute errors and squared errors, then aggregate with stated units. Inspect residual slices and compare with the baseline under exactly the same test cases.',
      numeric='For true [2,4] and predictions [1,6], residuals are [1,-2], MAE=1.5 and RMSE=sqrt(2.5). Different sensitivity to large residuals explains why both metrics are useful.',
      code='''import math
y=[2.,4.]; pred=[1.,6.]; residual=[a-b for a,b in zip(y,pred)]
assert sum(abs(v) for v in residual)/2==1.5
assert abs(math.sqrt(sum(v*v for v in residual)/2)-math.sqrt(2.5))<1e-12''',
      numpy='''import numpy as np
x=np.array([[1.,2.,3.],[0.,1.,2.]])
signal=x@np.array([2.,-1.,.5])
np.testing.assert_allclose(signal,[1.5,0.])''',
      framework='Run `python projects/code/portfolio_lab.py regression` for the complete generation/split/baseline/model/evaluation code. The following pipeline check is a tiny deterministic contract, not its held-out result.\n\n```python\nfrom sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.linear_model import Ridge\nimport numpy as np\nm=make_pipeline(StandardScaler(),Ridge(alpha=.1)).fit([[0.],[1.],[2.]],[1.,3.,5.])\nassert m.predict([[1.]]).shape==(1,)\nassert np.isfinite(m.predict([[1.]])).all()\n```',
      output='The arithmetic fixtures verify metrics and target generation. The actual capstone MAE is recorded from execution in references/portfolio-results.json; no benchmark score is promised for another environment or dataset.',
      visual='documented synthetic recipe -> fixed split -> train-only baseline/pipeline -> test predictions -> residual and baseline report',
      practical='Save the recipe, seed, split and environment. Include units, baseline comparisons and errors rather than only R-squared. Explain what would change for correlated real records.',
      assumptions='The synthetic process follows the stated linear/noise design. Random splitting is justified only for that generated independent-row experiment.',
      advantages='Known signal and offline data support reproducible debugging and transparent baseline comparisons.',
      limits='Synthetic fit is not business validation. A real task may violate linearity, independence, coverage and stable target definitions.',
      mistakes='Calling generated values real house prices, fitting scaling before splitting, tuning against the final test set and omitting a baseline overstate the project.',
      compare='OLS omits Ridge shrinkage; tree ensembles represent nonlinear partitions; a constant mean baseline tests whether learned features add useful signal.',
      exercise='Increase generated noise and rerun with a fresh documented evaluation protocol. Answer: expect more irreducible error, but report actual measurements rather than guaranteeing a particular score.',
      problem='Can RMSE be smaller than MAE on the same residuals? Answer: not under their ordinary nonnegative finite definitions; the root-mean-square is at least the mean absolute value.',
      quiz='Should the scaler fit on all rows before holding out the test set? A: yes; B: no. Answer B. Its fitted state must be learned from training data only.',
      project='Deliver the complete runner, data recipe, split counts, actual metrics and residual visualization. Extend with train-only tuning and a model card stating that the experiment is synthetic.',
      interview='Why a mean baseline? Answer: it makes the contribution of learned relationships visible. Why a pipeline? Answer: it keeps fitted transformations inside the training boundary.',
      summary='A regression capstone needs a target contract, baseline, leakage-safe pipeline and actual held-out errors. Keep synthetic evidence honestly labeled.',
      refs=[('Scikit-learn Ridge','https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html'),('Scikit-learn model evaluation','https://scikit-learn.org/stable/modules/model_evaluation.html')])

    author('portfolio','classification-projects',
      title='Classification capstone: multiclass pipeline and error evidence',
      intro='A classification project should define labels, split independent records and report per-class errors. This capstone uses the bundled Iris dataset with a standardized logistic classifier and a majority-class baseline, requiring no network download.',
      objective='run stratified held-out classification, interpret a confusion matrix and distinguish accuracy from macro F1 and calibration.',
      why='A single accuracy number can conceal class failures or a weak baseline. A reproducible experiment needs predictions and class-level evidence tied to a fixed dataset and split.',
      use='Iris provides a small educational multiclass problem, not evidence about a deployed business classifier. The engineering pattern transfers, while real applications need appropriate grouping, timing and error-cost design.',
      intuition='Count which true classes are sent to each predicted class, then ask whether a simple default rule already performs well. The matrix is more informative than a screenshot of one score.',
      theory='The complete classification_project function loads 150 bundled rows and performs a stratified 80/20 split with seed 31. A StandardScaler plus LogisticRegression pipeline fits only training data. DummyClassifier predicts the most frequent training class. The report includes accuracy, macro F1, baseline accuracy and a fixed-label-order confusion matrix. Stratification helps preserve class composition but does not guarantee independence; a real repeated-subject dataset needs group-aware splitting. Probability calibration and decision costs are separate from label accuracy. Tune only within training data, leaving the final test result as evidence for a fixed recipe.',
      math=r'Accuracy is $\sum_i I(y_i=\hat y_i)/n$. Macro F1 averages $F_{1,c}=2TP_c/(2TP_c+FP_c+FN_c)$ equally across classes with an explicit zero-division convention.',
      symbols=r'y is the true label, y-hat predicted label, n test count and c a selected class treated one-versus-rest for its F1 calculation. Confusion-matrix rows and columns must be labeled as true and predicted under the chosen convention.',
      derive='Record class mapping and split IDs. Fit baseline and pipeline on training rows. Predict held-out rows, populate one matrix entry per true/predicted pair and verify the matrix totals equal test count. Compute metrics, inspect largest confusions and document uncertainty from the small sample.',
      numeric='A confusion matrix [[8,2],[1,9]] contains twenty cases and seventeen correct predictions, so accuracy is 0.85. Its two class recalls are 0.8 and 0.9; the aggregate does not erase their difference.',
      code='''matrix=[[8,2],[1,9]]
total=sum(map(sum,matrix)); correct=sum(matrix[i][i] for i in range(2))
assert total==20 and correct/total==.85
assert matrix[0][0]/sum(matrix[0])==.8''',
      numpy='''import numpy as np
y=np.array([0,0,1,1]); p=np.array([0,1,1,1])
matrix=np.zeros((2,2),dtype=int)
np.add.at(matrix,(y,p),1)
np.testing.assert_array_equal(matrix,[[1,1],[0,2]])
assert matrix.sum()==len(y)''',
      framework='Run `python projects/code/portfolio_lab.py classification` for the complete pipeline and actual test report. The metric check below verifies the small hand fixture.\n\n```python\nfrom sklearn.metrics import accuracy_score,confusion_matrix\ny=[0,0,1,1]; p=[0,1,1,1]\nassert accuracy_score(y,p)==.75\nassert confusion_matrix(y,p,labels=[0,1]).tolist()==[[1,1],[0,2]]\n```',
      output='The matrix checks preserve label ordering and denominators. The executed Iris result is stored in the capstone report; small fixed-split performance is not a universal quality estimate.',
      visual='bundled labeled data -> stratified split -> train-only baseline + pipeline -> held-out labels/probabilities -> class-aware report',
      practical='Include class names, counts and error examples. For real data, add temporal/group boundaries and cost-sensitive threshold selection on validation data where needed.',
      assumptions='The bundled educational rows support the stated fixed split. The project does not automate a high-stakes decision.',
      advantages='Offline data and a compact pipeline make the full experiment reproducible. Baseline and matrix totals provide useful sanity checks.',
      limits='Small curated data do not represent deployment shifts. A single split has sampling variability and cannot justify extensive model selection.',
      mistakes='Using test data to choose C, omitting class mapping, assuming stratification prevents subject leakage and treating confident probabilities as calibrated are unsupported.',
      compare='A majority baseline ignores features; logistic regression uses a linear decision structure in scaled inputs; nonlinear models need a fair validation budget and the same final cases.',
      exercise='Compute minority recall for a predictor that never selects that class. Answer: zero when positives exist; report the zero-prediction precision policy explicitly.',
      problem='Can identical accuracy hide different confusion matrices? Answer: yes. The same diagonal total can distribute errors differently across classes and costs.',
      quiz='Does stratification alone guarantee no repeated-subject leakage? A: yes; B: no. Answer B. Class proportions and independence boundaries are different concerns.',
      project='Deliver runnable source, dataset provenance, split policy, actual confusion matrix and baseline comparison. Extend with training-only cross-validation and a separate calibrated-probability evaluation.',
      interview='Why macro F1? Answer: equal class weighting can expose failures hidden by frequency. Why fixed labels in the matrix? Answer: absent classes should not silently reorder or shrink the report.',
      summary='A classification portfolio needs aligned labels, a baseline and class-aware held-out evidence. Preserve split and probability limitations.',
      refs=[('Scikit-learn Iris','https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html'),('Scikit-learn classification metrics','https://scikit-learn.org/stable/modules/model_evaluation.html#classification-metrics')])

    author('portfolio','clustering-projects',
      title='Clustering capstone: structure, stability and interpretation limits',
      intro='A clustering project groups observations without task labels for training. Its value comes from useful structure and stable interpretation, not merely producing colored points. This offline capstone uses explicit synthetic Gaussian blobs to separate algorithm checks from business claims.',
      objective='run reproducible K-Means, calculate clustering diagnostics and distinguish synthetic truth agreement from real segment usefulness.',
      why='Unlabeled data may need summarization or exploration. Clustering offers one representation of structure, but a partition is not automatically a meaningful or actionable set of customer categories.',
      use='A future customer-segmentation project would need permitted transactional data, defensible features and stakeholder validation. The provided Gaussian fixture is a mechanics lab and must never be described as discovered customer personas.',
      intuition='K-Means places centers and assigns each point to its nearest center. The geometry of the chosen features defines the groups, so changing units or representation can change the answer.',
      theory='The complete clustering_project function generates 120 two-dimensional points from three known blobs with seed 31, then fits KMeans with three clusters, ten initializations and the same seed. It reports silhouette and adjusted Rand agreement with the known synthetic generating labels. Real unsupervised tasks usually lack such truth labels, and using a true count in a synthetic lab does not solve model selection. Scale features when units demand it, inspect outliers and repeat seeds or resampling for stability. Cluster numeric IDs are arbitrary and can permute between runs. Evaluate usefulness and potential harms before attaching semantic names.',
      math=r'K-Means minimizes $J=\sum_i\|x_i-\mu_{c_i}\|^2$. Silhouette for a point is $s_i=(b_i-a_i)/\max(a_i,b_i)$ under its defined nondegenerate cases, where a is within-cluster average distance and b nearest-other-cluster average distance.',
      symbols=r'x_i is point i, c_i its assigned cluster and mu its center. a_i compares a point with its own cluster, b_i with other clusters. Silhouette needs more than one meaningful cluster and has conventions for singleton cases.',
      derive='Initialize centers, assign each point to its nearest center and recompute each center as its assigned mean. Repeat to a stopping criterion. Measure the resulting geometry and repeat under controlled perturbations. Compare clusterings through label-permutation-invariant metrics rather than exact numeric-ID equality.',
      numeric='For points [0,2] assigned to one scalar cluster, their squared-error-minimizing center is one and total squared distance is two. A silhouette with a=1 and b=4 is 0.75.',
      code='''points=[0.,2.]; center=sum(points)/len(points)
objective=sum((x-center)**2 for x in points)
assert center==1. and objective==2.
a,b=1.,4.; assert (b-a)/max(a,b)==.75''',
      numpy='''import numpy as np
X=np.array([[0.,0.],[2.,0.],[10.,0.]])
centers=np.array([[1.,0.],[10.,0.]])
dist=((X[:,None,:]-centers[None,:,:])**2).sum(axis=2)
assert dist.argmin(axis=1).tolist()==[0,0,1]''',
      framework='Run `python projects/code/portfolio_lab.py clustering` for the complete synthetic fit and actual diagnostic values. The small fixture checks deterministic geometry.\n\n```python\nfrom sklearn.cluster import KMeans\nm=KMeans(n_clusters=2,n_init=10,random_state=1).fit([[0.],[.1],[10.],[10.1]])\nassert len(set(m.labels_))==2\nassert m.labels_[0]==m.labels_[1] and m.labels_[2]==m.labels_[3]\nassert m.labels_[0]!=m.labels_[2]\n```',
      output='The fixture checks relative co-membership rather than arbitrary label numbers. Actual synthetic silhouette and ARI are in the execution record and do not establish customer usefulness.',
      visual='documented features + metric -> repeated clustering -> geometry / stability -> cautious interpretation -> domain validation',
      practical='Report feature units, scaling, k-selection and initialization. Inspect cluster sizes and profiles without inventing causal explanations or demographic identities.',
      assumptions='The synthetic blobs are compatible with Euclidean center-based grouping. Real clusters may have different shape, density and meaning.',
      advantages='The project is offline and exposes objective, initialization and label-permutation concepts clearly.',
      limits='K-Means favors particular geometry and can be sensitive to scale/outliers. Good internal scores do not prove an actionable segmentation.',
      mistakes='Naming random blobs customer personas, comparing raw cluster IDs across runs, choosing k only from one elbow picture and treating every partition as natural truth overstate findings.',
      compare='DBSCAN uses density and can label noise; mixtures model probabilistic components; hierarchical methods expose multiple levels. Compare against the intended structural assumptions.',
      exercise='Multiply one coordinate by one hundred and rerun. Answer: distances can be dominated by that coordinate; evaluate whether scaling should preserve or change that emphasis.',
      problem='Why is the mean the squared-distance center? Answer: differentiating the sum of squared residuals sets center equal to the assigned sample mean.',
      quiz='Do cluster IDs zero and one have stable semantic meanings across fits? A: yes; B: no. Answer B. Numeric IDs are arbitrary labels and can permute.',
      project='Deliver synthetic-generation code, actual diagnostics, repeated-seed stability and a feature-sensitivity report. A real segmentation extension must document licensed data and domain validation separately.',
      interview='Why internal and external metrics? Answer: geometry and agreement with known labels ask different questions. Why stability? Answer: fragile partitions may not support consistent decisions.',
      summary='Clustering is an assumption-driven representation. Test geometry and stability, preserve arbitrary-label semantics and avoid invented business interpretations.',
      refs=[('Scikit-learn clustering','https://scikit-learn.org/stable/modules/clustering.html'),('Scikit-learn silhouette','https://scikit-learn.org/stable/modules/generated/sklearn.metrics.silhouette_score.html')])

    author('portfolio','nlp-projects',
      title='NLP capstone: a complete lexical classifier with visible failures',
      intro='An NLP portfolio should include a complete reproducible baseline and inspect its mistakes. This project trains TF-IDF plus logistic regression on an original tiny synthetic sentiment corpus and intentionally includes negation challenges in the held-out fixture.',
      objective='package text preprocessing and classification together, record actual per-case outputs and explain why a weak result remains useful evidence.',
      why='Publishing only successful examples hides what the model learned. A small honest failure report demonstrates evaluation and debugging skills more clearly than unsupported claims about language understanding.',
      use='A feedback-routing application would need a licensed representative corpus and annotation policy. The authored strings are an offline smoke fixture, not product reviews or evidence of real customer sentiment quality.',
      intuition='Train a simple word/phrase model, then challenge it with cases where surface words and meaning diverge. Preserve its actual answers, including mistakes, so an improvement can be evaluated against the same rubric.',
      theory='The complete nlp_project function uses eight original training strings with positive/negative labels and four fixed test strings. TfidfVectorizer learns unigram/bigram features only on training text; LogisticRegression fits the labels. Two test cases contain negation absent from the training patterns. The recorded run has macro F1 0.5, illustrating a lexical generalization limit rather than hiding it. Case records include text, target and prediction. Any tuning after inspecting these cases turns them into development data; a new untouched evaluation pack is then needed. A larger real project also needs duplicate/source splits, label policy, language coverage and privacy review.',
      math=r'For document feature vector x, logistic prediction is $p=1/(1+e^{-(w^Tx+b)})$. Learned TF-IDF features and classifier weights form one pipeline. Macro F1 averages class-level F1 rather than interpreting this p as guaranteed calibrated confidence.',
      symbols=r'x is the sparse document vector, w weights, b bias and p positive-label model probability. Tokenizer, vocabulary and IDF are fitted pipeline state. The semantic target can differ from word association, especially under negation.',
      derive='Write labels and a tiny training corpus explicitly. Fit the text pipeline only on training strings. Predict every fixed test case and retain its label/output. Compute a confusion matrix and macro F1, then inspect false positives and negatives. Propose an improvement and evaluate it on newly held-out cases instead of rewriting the original targets to improve the score.',
      numeric='If test targets [1,0,0,1] receive predictions [1,0,1,0], each class has one correct and one missed case, giving class F1 0.5 and macro F1 0.5. This matches the observed failure pattern in the capstone run.',
      code='''target=[1,0,0,1]; prediction=[1,0,1,0]
correct=sum(a==b for a,b in zip(target,prediction))
assert correct==2 and correct/len(target)==.5''',
      numpy='''import numpy as np
y=np.array([1,0,0,1]); p=np.array([1,0,1,0])
cm=np.zeros((2,2),dtype=int); np.add.at(cm,(y,p),1)
np.testing.assert_array_equal(cm,[[1,1],[1,1]])''',
      framework='Run `python projects/code/portfolio_lab.py nlp` for full data, pipeline, predictions and metrics. The fixture metric is independently checked below.\n\n```python\nfrom sklearn.metrics import f1_score\nassert f1_score([1,0,0,1],[1,0,1,0],average="macro")==.5\n```\n\nA Transformer extension requires a pretrained checkpoint, matching tokenizer and an explicit download/compute budget; it is not included in the executed lexical result.',
      output='The observed weak score is retained, with negation cases in the report. It is evidence that the tiny training corpus is insufficient, not evidence that all lexical or neural models fail on sentiment.',
      visual='authored labeled train strings -> fitted text pipeline -> untouched challenge strings -> per-case predictions + error analysis',
      practical='Publish dataset provenance and labeling choices. Include domain and language limitations and do not call a few synthetic cases a representative test benchmark.',
      assumptions='Labels are deliberately authored for the simple English examples. The tiny corpus is a smoke fixture with known coverage limits.',
      advantages='The complete offline workflow is easy to reproduce and exposes failure analysis honestly. Sparse features permit inspection of learned associations.',
      limits='Eight training strings cannot support robust sentiment understanding. Negation, sarcasm, target ambiguity and domain shift remain.',
      mistakes='Deleting not during cleaning, hiding failed cases, tuning repeatedly on the four test strings and claiming a pretrained semantic model from TF-IDF misrepresent the project.',
      compare='Lexical baselines are inexpensive and interpretable. Contextual models may capture richer patterns but need fair data and compute comparisons, not assumed superiority.',
      exercise='Add new negated training examples but keep the old challenge set as development data. Answer: create a separate unseen evaluation set before reporting an improvement as held-out performance.',
      problem='Does a 0.5 macro F1 on this corpus establish random performance on real reviews? Answer: no. The fixture is tiny and synthetic; population claims require representative evaluation.',
      quiz='Should an actual weak baseline score be replaced with an expected better score in a portfolio report? A: yes; B: no. Answer B. Results must come from executed predictions and documented metrics.',
      project='Deliver the complete runner, original corpus, per-case outputs, actual confusion matrix and a failure-driven next-experiment plan. Extend with licensed real data only after documenting its source and split policy.',
      interview='Why retain failed cases? Answer: they explain model limits and support regression tests. Why new test data after tuning? Answer: inspected cases are no longer an untouched final evaluation.',
      summary='A credible NLP project reports what ran and what failed. Preserve train-only text state and keep synthetic evidence within its limits.',
      refs=[('Scikit-learn text tutorial','https://scikit-learn.org/stable/tutorial/text_analytics/working_with_text_data.html'),('Scikit-learn pipelines','https://scikit-learn.org/stable/modules/compose.html#pipeline')])

if __name__=='__main__': run()
