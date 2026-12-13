"""Ten inspected lessons connecting reliable Python with array/data contracts."""
from upgrade_pilot import augment
from upgrade_python_foundations import profile

PROFILES={
'python-logging':profile(
 'Logs are a filtered event stream, not the return value of a function. A logger creates records and a handler decides where the accepted records go.',
 'The example sets both a destination and a severity policy explicitly. Disabling propagation prevents a second destination on an ancestor logger from duplicating the message. StringIO makes the observable output deterministic; it is a test sink rather than a production logging service.',
 'At level INFO, the DEBUG message hidden is excluded. The INFO call supplies rows=%s and argument three; the formatter produces INFO:rows=3 followed by a newline. Removing and closing the handler releases this example’s configured destination.',
 'Predict the output after changing the level to WARNING. Hint 1: compare event severities. Hint 2: INFO is below WARNING. Worked solution: neither existing event reaches the stream, so it stays empty. Add logger.warning("rows=%s",3) and expect WARNING:rows=3 plus newline with the same formatter.',
 'If every call installs another handler, messages can appear repeatedly. Configure once at the application boundary and remove temporary test handlers. Do not log whole private datasets to investigate a row-count mismatch.',
 'With logger threshold WARNING, which event survives?',['debug','info','warning'],2,'A WARNING record meets the threshold; DEBUG and INFO are below it. Handler thresholds may impose additional filtering.'),
'python-debugging':profile(
 'Debugging is a sequence of small falsifiable predictions. A plausible answer on an easy input can hide a systematic mistake.',
 'The buggy and repaired means differ at the division operator. Integer floor division changes the mathematical operation; the type or variable name cannot repair it. A deliberately nonintegral expected answer exposes the bug, while [2,4] alone would let both implementations return the same value.',
 'For [1,2], sum is three and count two. Floor division gives one; ordinary division gives 1.5. For width two and three values, legal window starts are zero and one; excluding one loses the final [2,3] window.',
 'Choose a minimal input that exposes the mean bug. Hint 1: an integer mean hides it. Hint 2: use two values whose sum is odd. Worked solution: [0,1] must yield 0.5, while the buggy version gives zero. Keep this regression case plus an empty-input error check after repairing the operator.',
 'A traceback identifies where an error surfaced, which may be later than the state corruption. Avoid “fixes” that catch every exception and emit a plausible default. A retained minimal case records the intended behavior.',
 'Which input best distinguishes floor division from the intended mean?',['[2,4]','[1,2]','[3,3]'],1,'Only [1,2] has a nonintegral mean among these fixtures, so truncation becomes observable.'),
'python-unit-testing':profile(
 'A test is a small independent contract, not a second invocation that repeats the same assumption. Tiny hand-computable inputs make a trustworthy oracle possible.',
 'Arrange data, invoke the operation, and compare with a separately specified result. The median-of-three example sorts values and chooses index one. A duplicate-value case exercises a different ordering pattern, and the invalid-length case checks failure behavior rather than numerical correctness.',
 'Sorting [9,1,4] gives [1,4,9], so index one is four. Sorting [2,2,8] keeps two at index one. The normalization fixtures expect HIGH with whitespace to become high; applying that operation again leaves high unchanged.',
 'Add boundary and permutation checks for median3. Hint 1: the middle value of [1,9,4] remains four. Hint 2: the length rule is separate. Worked solution: assert four for every permutation of [1,4,9], assert two for [2,2,8], and require ValueError for both [] and [1,2,3,4]. A high line-coverage score alone cannot supply these expectations.',
 'Do not compute the expected answer by calling the function under test. A floating-point tolerance must reflect the calculation and scale; an enormous tolerance can turn a wrong model into a passing test.',
 'What does a passing invalid-length test establish?',['The function rejects that particular forbidden shape.','Every numerical result is correct.','All possible inputs were tested.'],0,'A test provides evidence for its explicit case; ordinary values, boundaries and other contracts need separate assertions.'),
'python-advanced-python-descriptors-and-concurrency':profile(
 'A descriptor is a reusable attribute gate installed on a class. A future is a receipt for scheduled work whose success or failure is learned when retrieving its result.',
 'Positive records its assigned attribute name during class creation. Instance access reads the stored backing field; class access returns the descriptor itself. Validation precedes mutation. In the independent executor example, submission and result retrieval are separate: a task can fail even though scheduling succeeded.',
 'Installing batch_size chooses storage name _batch_size. Assigning eight passes validation and writes it. Assigning zero raises before the write, so the later read still gives eight. The inverse task computes 1/0 in its worker; future.result propagates ZeroDivisionError to the caller.',
 'Test two independent Config objects. Hint 1: the descriptor is shared but storage is on each instance. Hint 2: assign different values. Worked solution: first.batch_size=4 and second.batch_size=8 remain four and eight respectively. Rejecting zero for first must not alter either stored value. Then test future.result rather than only successful submit.',
 'Do not conclude that input-ordered executor.map results imply input-ordered completion. Protect shared mutations and distinguish overlapping I/O waits from CPU parallelism; the lesson’s GIL statement is specifically about conventional CPython 3.12.',
 'Where does the demonstrated descriptor store each configuration’s value?',['In each instance under its backing attribute.','In one global shared scalar.','Inside the future executor.'],0,'The shared descriptor uses setattr(instance, storage, value), preserving per-instance state.'),
'data-tools-reshaping-indexing-and-slicing':profile(
 'Sketch a grid and highlight the selected cells before thinking about copying. Two windows can look identical while only one still shares the original storage.',
 'Basic slices often describe the same buffer through new shape/stride metadata. Integer-array selection gathers into a separate result. A scalar integer index removes an axis; a one-element slice retains it. Legal element counts are necessary for reshape but do not establish correct observation/feature meaning.',
 'The original rows are 0..3, 4..7, 8..11. Cell [1,2] is six. The view of columns one and two has shape (3,2). Assigning view[0,0]=99 changes original [0,1]. Selecting rows [0,2] by an integer list copies those rows. Selecting columns with [1] retains shape (3,1).',
 'Compare a[:,1] and a[:,1:2]. Hint 1: count retained axes. Hint 2: the first is integer indexing on the column axis. Worked solution: shapes (3,) and (3,1). Use a[-2:].copy() when edits must not change the original; assert both the untouched original values and shares_memory=False.',
 'Do not use shape equality as evidence of storage independence. A reshape may copy depending on layout; inspect shares_memory when aliasing matters. Copy intentionally at the boundary that requires independence.',
 'After view=a[:,1:3], why does editing view change a in this example?',['The basic slice shares storage.','Every NumPy operation mutates all arrays.','A new Python variable always copies data.'],0,'The demonstrated slice is a view. Advanced indexing and explicit copy have different ownership behavior.'),
'data-tools-broadcasting-and-vectorization':profile(
 'Broadcasting stretches compatible axes conceptually, but cannot know which entries represent the same observation. A perfectly legal operation can calculate the wrong comparisons.',
 'Compare shapes from the right; equal lengths or a length-one axis can align. Subtracting (3,1) from (3,) creates (3,3), pairing each prediction with every target. A matched residual vector requires matching one-dimensional shapes or matching column shapes before subtraction.',
 'Targets [1,2,3] minus prediction rows [1],[2],[4] produce rows [0,1,2],[-1,0,1],[-3,-2,-1]. Squared row sums are five, two and fourteen; total twenty-one over nine cells gives 7/3. Matched residuals [0,0,-1] instead give 1/3.',
 'Center each row of a (4,3) matrix. Hint 1: row means reduce axis one. Hint 2: retain the length-one column axis. Worked solution: subtract x.mean(axis=1,keepdims=True), whose shape is (4,1). Assert row means near zero; a legal output shape alone is insufficient to verify intended alignment.',
 'An unexpected residual matrix can silently change your loss. Assert target and prediction shapes before computing it. np.vectorize is not a promise of a compiled high-performance numeric kernel.',
 'What shape does (3,) minus (3,1) produce?',['(3,)','(3,1)','(3,3)'],2,'Right alignment treats the vector as (1,3), so singleton axes expand into the full cross-comparison table.'),
'data-tools-aggregation-and-matrix-operations':profile(
 'A reduction collapses an axis; a matrix product combines each observation with a shared weight vector. Draw which cells contribute to each output.',
 'For shape (n,p), reducing axis zero leaves p feature summaries. Multiplication by a length-p weight vector contracts the feature axis and produces n predictions. Elementwise multiplication preserves individual cell products instead of summing across contracted features.',
 'For rows [1,2] and [3,4], column sums are [4,6], row sums [3,7]. Weights [2,-1] give first prediction 1*2+2*(-1)=0 and second 3*2+4*(-1)=2. Squaring cells gives [[1,4],[9,16]], a different operation and shape.',
 'Add bias three to the existing matrix-vector result. Hint 1: compute x@w first. Hint 2: add the scalar to each prediction. Worked solution: [3,5]. Verify with two explicit dot products; do not replace @ with * and then assume a two-dimensional result represents one prediction per row.',
 'On a square matrix, wrong-axis computations may still be legal. Include a nonsquare fixture. Specify ddof when variance interpretation matters and choose an explicit missing-value policy.',
 'For a (5,2) feature matrix and a length-two weight vector, what is the prediction shape?',['(5,)','(2,)','(5,2)'],0,'Each row contracts its two features with the same two weights, leaving one scalar per observation.'),
'data-tools-random-operations-and-linear-algebra':profile(
 'A seeded generator is a reproducible stream with a cursor, not a constant that returns the same draw forever. A linear solve asks which unknown values satisfy all equations together.',
 'Two generators initialized alike and given the same call history reproduce corresponding draws in the relevant implementation. Each call advances its generator. solve targets a square system; residual and conditioning checks answer different questions about numerical reliability.',
 'The diagonal equations are 2*x1=6 and 4*x2=8, yielding [3,2]. Substituting gives [6,8], so the residual is zero. The singular example’s second equation doubles its first: infinitely many solutions satisfy x1+2*x2=3, so no unique vector can be selected by a nonsingular solve.',
 'Construct another solution to the singular example. Hint 1: choose x2 freely. Hint 2: solve x1=3-2*x2. Worked solution: [3,0] and [1,1] both satisfy the two equations. A fabricated zero vector satisfies neither. Explain why a small residual alone cannot establish uniqueness.',
 'Do not reseed inside every sampling iteration; it can repeat the same sequence prefix. A linear solve can be sensitive without raising, so absence of an exception is not a conditioning guarantee.',
 'What distinguishes the two separate generators with seed 42 from two calls on one generator?',['Separate generators begin at matching states; calls on one advance its state.','A seed prevents every state update.','All different seeds must produce disjoint outputs.'],0,'Reproduction requires matching initial state and call history, not simply the presence of a seed.'),
'data-tools-performance-comparisons':profile(
 'A benchmark compares clearly defined workloads. Timing a prepared array operation against a loop plus input conversion answers a different question from timing both end-to-end.',
 'Verify equivalent results before timing. Setup, allocation and repeated execution contribute different costs. timeit.repeat reports several elapsed totals; divide by its number argument to estimate a per-call time. Results depend on environment, sizes and dtypes, so retain measured values rather than a universal speed claim.',
 'For [1,2,3], squares are [1,4,9] and their sum fourteen in both implementations. The timing exercise runs five calls per repetition and two repetitions: each returned elapsed value covers five calls, not one. The assertions check nonnegative durations, not a guaranteed winner.',
 'If five calls take a hypothetical 0.002 seconds, estimate the mean per call. Hint 1: divide total elapsed by five. Hint 2: convert seconds to milliseconds only afterward. Worked solution: 0.0004 seconds or 0.4 milliseconds. This is a calculation example, not a measured performance result. Benchmark conversion-inclusive and kernel-only workloads separately.',
 'Do not assert that NumPy must win on every input. Small sizes, conversion overhead and temporary allocations change the comparison. nbytes measures array data, not every Python object or process allocation.',
 'When number=5, what does one timeit.repeat result represent?',['Elapsed time for five calls.','Exactly one call’s duration.','A guaranteed production latency.'],0,'The number argument sets repetitions within each measured interval; divide by it for an estimated per-call value.'),
'data-tools-csv-excel-json-and-sql-integration':profile(
 'Loading data translates a storage representation into a contract. A zero-padded ID is a label whose spelling matters, while a duration is a quantity with a missing-value policy.',
 'Explicit string dtype preserves identifier text during parsing. Nullable Float64 distinguishes an absent duration from zero. JSON orientation controls record structure, Excel uses an engine, and SQL parameters bind values separately from query syntax. Round trips must verify the fields the application depends on.',
 'The CSV fixture has IDs 001 and 002 and durations thirty and missing. The independent format-round-trip fixture has values three and five. Its SQL predicate value>3 excludes the first record and keeps ID 002. The two fixtures are intentionally independent; do not attach the SQL values to the CSV durations.',
 'Change the SQL threshold to five and then two. Hint 1: the predicate is strictly greater than. Hint 2: test each of the two values separately. Worked solution: threshold five returns no rows; threshold two returns both IDs in ordered form. Preserve string IDs and verify duplicate-key rejection before combining exports.',
 'A numeric inference that turns 001 into one loses label information. Do not interpolate query values into SQL text or assume that a formatted spreadsheet cell stores its displayed string. File loading success is not schema validation.',
 'Which record satisfies value>3 in the round-trip fixture?',['Only ID 001 with value three.','Only ID 002 with value five.','Both records.'],1,'The comparison is strict: three is excluded and five is included; the ORDER BY makes result ordering explicit.')
}

MATH={
'data-tools-broadcasting-and-vectorization':[
 (r'R_{ij}=y_j-p_i','The accidental broadcast compares every target j with prediction i; these indices do not denote matched observations.'),
 (r'\sum_{i,j}R_{ij}^2=5+2+14=21','Square every cell of the three by three residual table and add the row totals.'),
 (r'J_{\mathrm{broadcast}}=21/9=7/3','The accidental mean divides by nine comparisons.'),
 (r'J_{\mathrm{matched}}=(0^2+0^2+(-1)^2)/3=1/3','Matching each observation once produces the intended loss.')],
'data-tools-aggregation-and-matrix-operations':[
 (r'X\in\mathbb R^{n\times p},\quad w\in\mathbb R^p','Let n count observations and p count features; X stores feature values and w the feature weights.'),
 (r'\widehat y_i=\sum_{j=1}^{p}X_{ij}w_j','Multiply each feature by its weight and add within observation i.'),
 (r'\widehat y_1=1(2)+2(-1)=0','Apply the first row and the two stated weights.'),
 (r'\widehat y_2=3(2)+4(-1)=2','Repeat for the second row; the result has n entries.')],
'data-tools-random-operations-and-linear-algebra':[
 (r'2x_1=6,\quad4x_2=8','The diagonal matrix separates the two unknown coordinates.'),
 (r'x_1=6/2=3,\quad x_2=8/4=2','Divide by each nonzero diagonal coefficient.'),
 (r'r=Ax-b=(6,8)^T-(6,8)^T=(0,0)^T','Define r as the residual vector, A the coefficient matrix, x the solution and b the right-hand side. Substitute to verify consistency.')]
}

if __name__=='__main__':
    for lid,activity in PROFILES.items():
        if lid in MATH: activity['derivation']=MATH[lid]
        augment(lid,activity,stage='reliability-numpy-10')
