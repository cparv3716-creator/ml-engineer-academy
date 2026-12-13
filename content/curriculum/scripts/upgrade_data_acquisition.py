"""Ten inspected data ecosystem lessons, preserving offline reproducibility."""
from upgrade_pilot import augment
from upgrade_python_foundations import profile

PROFILES={
'data-tools-statsmodels':profile(
 'A regression design matrix is a table of the quantities the model multiplies by coefficients. An intercept needs its own constant-one column when using this numeric OLS interface.',
 'add_constant makes the design columns [one,x]. OLS.fit minimizes squared residuals and returns a results object; params and resid are learned outputs. A perfect synthetic fit checks algebra, not uncertainty estimates or future accuracy. Model rank and error assumptions must be considered before interpreting inferential summaries.',
 'For x=[1,2,3,4], y=1+2*x is [3,5,7,9]. Parameters [1,2] multiply [one,x] and reproduce every target. The independent prediction row [1,4] gives nine. Four observations minus two independent fitted coefficients leave two residual degrees of freedom.',
 'Predict at x=5 using the same fitted design. Hint 1: retain the intercept column. Hint 2: the prediction row is [1,5], not [5]. Worked solution: 1*1+5*2=11. For the separate proportional exercise y=3*x, a one-column no-intercept model correctly learns three; do not remove an intercept from an arbitrary real relationship merely to simplify code.',
 'Supplying only x does not add an intercept automatically. Do not treat a zero residual on constructed data as evidence of generalization or causal validity. Check response/design alignment and use suitable validation data.',
 'What does prediction design row [1,4] represent?',['Intercept value one and feature value four.','Two independent observations.','A label and a missing marker.'],0,'The columns correspond to the fitted intercept and slope coefficients; their order must remain consistent.'),
'data-tools-sympy':profile(
 'Symbolic computation manipulates an exact expression tree. Numerical computation evaluates a representation at particular values. Both can check one another, but their roles differ.',
 'symbols creates formal variables; diff transforms an expression using derivative rules; subs supplies a value afterward. Rational constructs exact fractions before floating rounding can occur. Domain assumptions restrict the meanings under which simplifications are valid.',
 'For x cubed plus two x, differentiation gives three x squared plus two. At x=2 this is 3*4+2=14. The exact integral of x squared from zero to one is 1/3. The positive-symbol example simplifies sqrt(x*x) to x; for a general real negative x that expression instead equals its absolute value.',
 'Derive the chain-rule exercise before asking SymPy. Hint 1: let u=2*x+1. Hint 2: multiply derivative of u squared by derivative of u. Worked solution: 2*u*2=4*(2*x+1), giving twelve at x=1. Simplify the difference between your expression and the symbolic result to zero; checking one point alone would not prove identity.',
 'Python 1/3 is already a float before a library receives it; use Rational(1,3) for exact fractions. Do not assume power/log/square-root identities hold without domains. Parsing untrusted expressions is not a security sandbox.',
 'Why is Rational(1,3) different from an ordinary Python 1/3 input?',['It constructs an exact fraction before floating-point approximation.','It always executes on a GPU.','It makes every equation solvable.'],0,'The representation retains numerator and denominator exactly, so multiplying by three gives exactly one.'),
'data-tools-scikit-learn':profile(
 'A fitted pipeline is a saved sequence of learned decisions. Prediction should reuse those decisions rather than relearning how to interpret each new batch.',
 'Constructors set configuration; fit learns training state. The pipeline fits its scaler on training x, transforms that training data, then fits the regressor. Prediction runs transform with the saved scaler followed by the saved predictor. A validation batch must never use fit_transform to define its own feature scale.',
 'Training x values [-3,-1,1,3] have mean zero; the target rule is one plus twice x. Predictions at zero and four are one and nine. In the independent scaler example, [0,2] has mean one and population standard deviation one. Held-out 100 therefore transforms to 99 while the learned mean remains one.',
 'Predict what happens if the held-out singleton is mistakenly passed to fit_transform. Hint 1: its own mean is one hundred. Hint 2: StandardScaler maps a constant fitted feature to zero. Worked solution: the singleton transforms to zero and the fitted training state is replaced. That is a different representation from the correct transformed value ninety-nine.',
 'A reproducible random split can still violate temporal or entity boundaries. score is estimator-dependent, so name the actual evaluation metric. Keep prediction columns in the training order.',
 'Which method should be used on a held-out batch after fitting preprocessing on training data?',['transform','fit_transform','fit again with its labels'],0,'Transform reuses training statistics, preserving the intended held-out boundary.'),
'data-tools-joblib':profile(
 'Serialization stores an object’s representation; it does not prove the object is trustworthy or compatible. Loading an artifact is an execution boundary, not just reading passive text.',
 'dump and load round-trip the trusted locally created object graph. Schema metadata helps decide whether an already trusted artifact has the expected payload contract. That check occurs after loading and cannot make a hostile pickle safe. Parallel results preserve input order while scheduling and overhead remain separate considerations.',
 'The local artifact contains schema_version one and weights [1,2]. Reloading must preserve both the metadata and array values. The independent square jobs receive [3,1,2] and return [9,1,4] in corresponding input order. No speed improvement is claimed for these tiny jobs.',
 'Change the artifact schema version to two. Hint 1: inspect the accepted version before using weights. Hint 2: acceptance should fail explicitly. Worked solution: accept raises ValueError. Explain why this check is useful for compatibility yet too late to protect against arbitrary code execution from an untrusted serialized object.',
 'Do not accept uploaded joblib/pickle models merely because they include a plausible schema version. Compression is neither authentication nor compatibility validation. Small parallel tasks can be slower than sequential evaluation.',
 'Does checking schema_version after joblib.load make an untrusted artifact safe to load?',['Yes, metadata prevents all loading effects.','No, loading may already have executed code.','Only if compression is enabled.'],1,'The trust decision must precede pickle-based loading; post-load metadata checks serve a different purpose.'),
'data-tools-requests-and-apis':profile(
 'Preparing a request is writing an envelope; sending it and receiving a valid response are later steps. Parsing a response is also different from verifying its schema.',
 'Request.prepare encodes method, URL and parameters locally without network I/O. The synthetic Response tests status handling and JSON parsing only. A successful status does not establish required fields; the row_ids function validates the mapping, list and per-record identifier types separately.',
 'The query linear algebra becomes linear+algebra in the prepared URL and limit remains two. The prepared GET body is None. The constructed 200 response contains one record with ID a. Changing status to 429 makes raise_for_status raise HTTPError, even though the old JSON body is still parseable.',
 'Compare payloads with rows as a string, as an empty list, and as a list containing an integer ID. Hint 1: inspect each validation stage. Hint 2: an empty list satisfies all over zero items. Worked solution: string rows is rejected; [] returns []; a numeric ID is rejected. State separately whether an empty result is acceptable to the business task.',
 'The examples contact no live service and prove neither authentication nor provider availability. A connect/read timeout is not a strict overall deadline. Retrying a non-idempotent write can duplicate effects.',
 'What has Request.prepare proved in this lesson?',['Local query encoding and request structure.','A successful connection to the provider.','The provider’s schema and uptime.'],0,'No request is sent. Live status, authentication and business validity need separate evidence.'),
'data-tools-beautifulsoup-and-web-scraping':profile(
 'HTML parsing turns markup into a searchable tree. The tree can only contain what the supplied markup contains; it does not run a website’s JavaScript.',
 'select finds matching article nodes. find returns a matching node or None, so the optional anchor is checked before accessing its href. Required headings need a different policy: fail with context when absent instead of fabricating a title. Relative URL resolution depends on both the base and whether the reference begins with a slash.',
 'The first article yields title Python and relative link /python. The second yields SQL and None because there is no anchor. Resolving /lesson against https://example.invalid/catalog/ produces the host-root path /lesson. Without the leading slash, lesson would resolve under /catalog/.',
 'Remove the first article’s heading and predict the failure. Hint 1: find("h2") now returns None. Hint 2: do not call get_text on None. Worked solution: use the provided title helper, which raises the explicit required-heading error. Preserve optional-link absence as None instead of treating every missing node identically.',
 'An empty selector result can mean a source-layout change, not a genuinely empty catalog. Validate expected structure and counts. These offline fixtures do not establish authorization or live-site accessibility.',
 'What does the absent anchor in the SQL article produce?',['None under the explicit optional-link policy.','A fabricated /sql URL.','A JavaScript navigation event.'],0,'The conditional checks for a link before reading its href and represents absence directly.'),
'data-tools-sqlalchemy':profile(
 'A transaction groups changes into a unit: finish normally to keep them, or fail to roll them back. Constructing an engine only configures a route to a database.',
 'engine.begin opens a transactional connection. execute receives a statement plus bound values separately. On normal exit it commits; on the demonstrated exception it rolls back. A later query checks the actual outcome, rather than assuming that successful statement execution alone means committed persistence.',
 'The first fixture inserts IDs one/two with values three/five, then a strict threshold greater than three selects (2,5). The rollback fixture inserts event one and raises before leaving its transaction. A later count is zero. The suspicious-looking bound string is returned literally by SELECT :value.',
 'Move the deliberate ValueError outside the transaction context and predict the count. Hint 1: identify whether the context already exited normally. Hint 2: committed work is not automatically undone by later failures. Worked solution: the normal context commits one event, so a later unrelated exception leaves count one. Keep error handling around the intended atomic unit.',
 'Bind values, not interpolated SQL text. Named parameters do not safely substitute arbitrary table names or clauses. In-memory SQLite behavior is a teaching fixture, not proof of production connection or pooling behavior.',
 'Why is the rollback fixture’s final count zero?',['The exception exits the begin context before commit.','INSERT never ran.','Every connection always clears all tables.'],0,'The inserted row belonged to the failed transaction and was rolled back.'),
'data-tools-csv-and-json':profile(
 'A delimiter inside a field is data, not a column boundary. Use a parser that understands quoting rather than guessing by splitting strings.',
 'csv.writer encodes delimiter and quote characters according to the format. DictReader maps parsed fields to header names, leaving numeric conversion explicit. JSON preserves structured primitive values under its mapping; allow_nan=False enforces a stricter finite-number encoding policy than the Python encoder default.',
 'The note contains both a comma and quoted yes, but the CSV reader still reconstructs one note field. JSON maps None to null and True to true in serialized text, then restores the corresponding Python values on parsing. The count string three converts to integer three; bad raises ValueError.',
 'Predict the result of splitting the encoded note row directly on commas. Hint 1: one comma is inside the quoted note. Hint 2: split has no quoting state. Worked solution: the naive operation produces an extra apparent field and loses the declared two-column structure. Round-trip the same note with csv.reader and compare its exact content.',
 'Successful CSV/JSON parsing does not enforce required keys or field types. JSON is not arbitrary Python-object persistence. Use explicit encoding/newline policies and reject non-finite numeric exchange when the contract requires strict JSON.',
 'Why is a literal comma in the note safe in the actual CSV round trip?',['The writer quotes it and the parser understands CSV quoting.','CSV removes every comma in data.','DictReader converts notes into integers.'],0,'Format-aware writing and reading distinguish delimiters from quoted data characters.'),
'data-tools-excel-and-parquet':profile(
 'Choose storage for the workflow: a workbook is a human-facing collection of sheets, while Parquet is typed columnar data suited to analytical reads.',
 'The Parquet round trip checks string identifiers and nullable integer metadata in addition to values. Buffer seek resets the read position after writing. Excel uses a named sheet and an explicit engine. Projection reads selected columns; it does not reconstruct excluded fields or missing provenance.',
 'The source has IDs 001/002 and counts one/missing. The Parquet result must keep both spelling and Int64 missingness. The independent Excel fixture has values two/four. The projection exercise returns only value=[2,4]; it deliberately omits the id column.',
 'Remove buffer.seek(0) and explain the contract risk before running. Hint 1: a buffer has a current cursor. Hint 2: writers advance it and readers may seek internally. Worked solution: reset explicitly rather than rely on a particular engine’s internal seeking. Then project only value and assert both the returned column list and row values.',
 'A preserved row count does not prove preserved schema. Check zero-padded IDs, missing values and relevant dtypes. Excel display formatting is distinct from cell storage, and formulas are not evaluated by every reader.',
 'What does columns=["value"] request from read_parquet?',['Only the named column in the returned table.','Only rows whose text equals value.','A conversion of all identifiers into floats.'],0,'Projection selects fields, whereas a row filter is a separate operation.'),
'data-tools-sql':profile(
 'A SQL query defines both which records participate and what one output row means. Grouped summaries collapse observations; windows attach summaries to individual rows.',
 'WHERE filters before grouping; HAVING filters group results. COUNT(*) counts rows, COUNT(minutes) counts observed durations, and AVG excludes NULL durations. Window partitions preserve input rows while calculating within-group values. ORDER BY and tie-breakers make presentation and rankings deterministic.',
 'A has three rows, two observed durations totaling seventy-five, and mean 37.5. B has three observed durations totaling 105 and mean 35. Overall observed mean is 180/5=36, so s2,s4,s6 exceed it. Running totals within A are 30,75,75; its missing third duration contributes no new observed value. B totals are 60,60,105.',
 'Select cohorts with three rows but fewer than three observations. Hint 1: compare COUNT(*) and COUNT(minutes). Hint 2: group before using HAVING. Worked solution: `HAVING COUNT(*)>=3 AND COUNT(minutes)<3` retains A only, with one missing duration. Separately predict a right-table filter after a LEFT JOIN: requiring a nonmissing mentor in WHERE removes the unmatched B rows.',
 'minutes=NULL is not a missingness predicate; use IS NULL. WHERE conditions on the right table can remove left-join unmatched rows. A CTE improves naming but does not promise caching or faster execution. These queries execute locally in SQLite, not in a browser engine.',
 'What does the six-row AVG(minutes) OVER(PARTITION BY cohort) return per session?',['Its cohort’s observed-duration mean without collapsing sessions.','One output row per cohort.','A zero for every NULL input.'],0,'The window computes within partitions and attaches the result to each session; grouped AVG would instead reduce rows.')
}

MATH={
'data-tools-statsmodels':[
 (r'X_i=(1,x_i),\quad\beta=(b,w)^T','The design row contains an intercept feature one and observed feature x_i; beta holds intercept b and slope w.'),
 (r'\widehat y_i=X_i\beta=b+wx_i','Matrix multiplication supplies the affine prediction.'),
 (r'\widehat y(4)=1+2(4)=9','Insert the synthetic fitted parameters and requested feature value.'),
 (r'\mathrm{df}_{\mathrm{resid}}=n-\mathrm{rank}(X)=4-2=2','Residual degrees of freedom subtract the number of independent design columns from observations; this is not a generalization score.')],
'data-tools-sympy':[
 (r'f(x)=x^3+2x','Define the symbolic function before differentiating.'),
 (r'f\prime(x)=3x^2+2','Apply the power rule and derivative of the linear term separately.'),
 (r'f\prime(2)=3(2^2)+2=14','Substitute after obtaining the general derivative.'),
 (r'g(x)=(2x+1)^2,\quad u(x)=2x+1','For the independent chain-rule exercise, name the inner function u.'),
 (r'g\prime(x)=2u(x)\,u\prime(x)=2(2x+1)\cdot2=4(2x+1)','Multiply the outer derivative by the inner derivative; at x=1 this gives twelve.')],
'data-tools-sql':[
 (r'N_A=3,\quad n_A=2,\quad S_A=30+45=75','Let N count all rows, n count observed durations and S sum those durations within cohort A.'),
 (r'\bar x_A=S_A/n_A=75/2=37.5','The group mean uses observed count, not all rows.'),
 (r'\bar x_B=(60+0+45)/3=35','Zero is an observed value and stays in both sum and count.'),
 (r'\bar x=(75+105)/(2+3)=36','The overall mean combines observed sums and counts; averaging group means equally would weight groups differently.')]
}

if __name__=='__main__':
    for lid,activity in PROFILES.items():
        if lid in MATH: activity['derivation']=MATH[lid]
        augment(lid,activity,stage='data-acquisition-10')
