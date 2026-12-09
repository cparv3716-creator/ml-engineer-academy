from records import lesson,write
REF=[('NumPy user guide','https://numpy.org/doc/stable/user/basics.html')]
units=[]
def add(name,**kw):units.append(lesson('data-tools-'+name,reference=REF,**kw))

add('reshaping-indexing-and-slicing',intro='An array’s shape states how coordinates map to stored values. Learn to select rows and features, reshape without changing element count, and recognize when a selection shares memory with its source.',intuition='Indexing selects coordinates; slicing describes a regular region; reshaping relabels a compatible sequence of elements into a new grid.',theory='A two-dimensional array uses row and column coordinates: a[row, column]. A slice start:stop:step excludes stop; omitted endpoints depend on the step direction. Basic slicing generally produces a view of the original data. Integer-array and Boolean advanced indexing produce copies, so mutation can behave differently. reshape requires the same element count; a single -1 asks NumPy to infer one dimension. A reshape may copy when the requested layout cannot be represented with the existing strides. Transpose swaps axes, not the logical meaning of a feature. Use shares_memory to test overlap rather than assuming every reshape is free. An integer index removes an axis; a one-element slice retains it. This distinction matters when a model expects a matrix with one feature rather than a one-dimensional vector. Explicit copy is appropriate when an independent result must survive later mutation.',code='''import numpy as np
a = np.arange(12).reshape(3, 4)
assert a.shape == (3, 4) and a[1, 2] == 6
view = a[:, 1:3]
assert np.shares_memory(a, view)
view[0, 0] = 99
assert a[0, 1] == 99
selected = a[[0, 2]]
assert not np.shares_memory(a, selected)
assert a[:, [1]].shape == (3, 1)''',library='''import numpy as np
a = np.arange(6)
b = np.reshape(a, (2, -1))
assert b.tolist() == [[0, 1, 2], [3, 4, 5]]
assert b.T.shape == (3, 2)
try: a.reshape(4, 2)
except ValueError: pass
else: raise AssertionError("incompatible shape accepted")''',result='The view changes the original value to 99. Advanced row selection has separate storage. Six elements reshape into 2 by 3, but not 4 by 2.',reasoning='A 3-by-4 matrix contains 12 elements. Selecting columns 1:3 retains two columns, producing shape (3,2). A (2,-1) reshape of six elements infers 6/2=3.',exercise='Select the final two rows without mutating the original when editing the result.',solution='Take the slice and immediately copy it when independence is part of the contract.',solution_code='''import numpy as np
a = np.arange(12).reshape(4, 3)
b = a[-2:].copy()
b[:] = -1
assert a[-1].tolist() == [9, 10, 11]
assert b.shape == (2, 3) and not np.shares_memory(a, b)''',quiz='Which normally shares storage? A: integer-array indexing; B: a basic slice.',explanation='Basic slices can represent an offset/stride view. Advanced indexing constructs a selected array.',mistakes='Do not assume selecting one column always preserves a two-dimensional shape. Avoid modifying a view when the raw input must remain unchanged. Preserve feature order when flattening or transposing.',application='Select and arrange a feature matrix while preserving the relationship between rows and observations.',limits='Object arrays and unusual strides require care. View semantics concern memory, not whether a statistical transformation is valid.',compare='Python list slices copy the list container; NumPy basic slices generally share array storage. Use explicit copies when the contract needs independent data.',numpy='Both blocks are NumPy implementations; the first exposes indexing semantics directly, and the second uses reshape and transpose with independent expected shapes.')

add('aggregation-and-matrix-operations',intro='Reductions summarize an axis, while matrix multiplication combines aligned dimensions. Learn to distinguish feature means, row sums, elementwise products and linear-model predictions.',intuition='A reduction collapses coordinates. Matrix multiplication takes a dot product between each row on the left and each column on the right.',theory='For a matrix shaped (rows, features), axis=0 reduces across rows and leaves one value per feature; axis=1 reduces across features and leaves one value per row. keepdims=True retains length-one reduced axes, helping later broadcasting. sum and mean are reductions; a*b multiplies corresponding elements after broadcasting; a@b performs matrix multiplication with contracted inner dimensions. A feature matrix X of shape (n,p) multiplied by a weight vector of length p yields n predictions. np.dot has additional dimensional conventions; use @ for an explicit matrix-multiplication intent. Variance denominators matter: ddof=0 computes the population-style mean squared deviation, while ddof=1 uses one fewer degree of freedom for the sample estimator. Integer sums can overflow finite-width dtypes, and missing values require a deliberate nan-aware or masking policy. Assert shapes and compare to a hand calculation before optimizing.',code='''import numpy as np
x = np.array([[1., 2.], [3., 4.]])
assert x.sum(axis=0).tolist() == [4., 6.]
assert x.sum(axis=1).tolist() == [3., 7.]
assert x.mean(axis=0, keepdims=True).shape == (1, 2)
w = np.array([2., -1.])
assert (x @ w).tolist() == [0., 2.]
assert (x*x).tolist() == [[1., 4.], [9., 16.]]''',library='''import numpy as np
x = np.array([1., 3.])
assert np.var(x, ddof=0) == 1
assert np.var(x, ddof=1) == 2
a = np.array([[1, 2], [3, 4]])
assert np.matmul(a, np.eye(2)).tolist() == a.tolist()''',result='Column sums are [4,6], row sums [3,7], and weighted predictions [0,2]. The same two observations have variance 1 with ddof=0 and 2 with ddof=1.',reasoning='For row [3,4] and weights [2,-1], the dot product is 3*2+4*(-1)=2. For values 1 and 3, squared deviations sum to 2; dividing by 2 gives 1, while dividing by 1 gives 2.',exercise='Center each feature without changing the original matrix and verify zero column means.',solution='Compute column means with keepdims and subtract them through broadcasting.',solution_code='''import numpy as np
x = np.array([[1., 5.], [3., 9.]])
centered = x-x.mean(axis=0, keepdims=True)
np.testing.assert_allclose(centered.mean(axis=0), [0., 0.])
assert x.tolist() == [[1., 5.], [3., 9.]]''',quiz='Which computes weighted linear predictions? A: X*w; B: X@w.',explanation='@ contracts the feature dimension. Elementwise multiplication retains one contribution per feature unless a subsequent sum is requested.',mistakes='Do not reverse axis meaning. Avoid confusing elementwise multiplication with a dot product, or comparing variances without checking ddof.',application='Compute transparent feature summaries and linear predictions from a small matrix.',limits='A correct matrix product does not prove that feature order matches training. Floating-point reductions can depend on accumulation order.',compare='Loops make scalar contributions explicit; vector reductions are concise for arrays. Retain a small loop oracle when reviewing a complicated contraction.',numpy='NumPy reductions and matmul are the focus. Shape assertions make both axis elimination and contracted dimensions visible.')

add('random-operations-and-linear-algebra',intro='Random generators support reproducible experiments; linear algebra solves relationships between arrays. Learn to control generator state and solve systems without forming an explicit inverse.',intuition='A seeded generator is a reproducible stream of draws. A solver finds an unknown vector whose matrix product matches the known right-hand side.',theory='np.random.default_rng(seed) creates an independent Generator. Recreating a generator with the same seed reproduces its sequence within the relevant implementation; repeated calls on one generator advance its state. Do not re-seed inside every sampling iteration. Reproducibility also depends on versions, call order and algorithms, not only one seed. Generator.choice can sample without replacement when replace=False, subject to population size. For a square nonsingular system A x = b, np.linalg.solve computes a solution more directly than inv(A)@b. A singular matrix raises an error; an ill-conditioned matrix may produce a sensitive solution without raising. Use a residual check A@x-b and inspect conditioning where appropriate. Least squares handles rectangular systems but answers a different optimization problem. Numerical linear algebra uses tolerances, because exact equality is generally inappropriate after floating-point operations.',code='''import numpy as np
a = np.random.default_rng(42)
b = np.random.default_rng(42)
assert a.integers(0, 100, size=5).tolist() == b.integers(0, 100, size=5).tolist()
sample = np.random.default_rng(7).choice(10, size=4, replace=False)
assert len(set(sample.tolist())) == 4
matrix = np.array([[2., 0.], [0., 4.]])
rhs = np.array([6., 8.])
solution = np.linalg.solve(matrix, rhs)
np.testing.assert_allclose(solution, [3., 2.])''',library='''import numpy as np
a = np.array([[1., 1.], [1., 2.], [1., 3.]])
b = np.array([3., 5., 7.])
coefficients, residuals, rank, singular_values = np.linalg.lstsq(a, b, rcond=None)
np.testing.assert_allclose(coefficients, [1., 2.], atol=1e-12)
np.testing.assert_allclose(a@coefficients, b, atol=1e-12)
assert rank == 2''',result='Equal-seeded independent generators agree on their first draws. The diagonal system solves to [3,2], and the overdetermined straight-line example has intercept 1 and slope 2.',reasoning='The diagonal equations 2*x=6 and 4*y=8 give x=3, y=2. Predictions 1+2*t at t=1,2,3 are 3,5,7, so the least-squares residual can be zero.',exercise='Detect a singular system and report that it lacks a unique solution.',solution='Catch the specific linear algebra error and avoid replacing it with a fabricated zero vector.',solution_code='''import numpy as np
a = np.array([[1., 2.], [2., 4.]])
try: np.linalg.solve(a, [3., 6.])
except np.linalg.LinAlgError: pass
else: raise AssertionError("singular system accepted as unique")''',quiz='Which is preferred for a square nonsingular system? A: explicitly invert A first; B: call solve(A,b).',explanation='A solve targets the required result without constructing an unnecessary inverse.',mistakes='Do not reset the seed for every draw, assume a seed guarantees identical results across every version, or treat a tiny residual as proof of an insensitive solution.',application='Build reproducible synthetic fixtures and solve small coefficient systems with residual checks.',limits='Random fixtures are synthetic evidence, not real dataset findings. Near-singular systems require conditioning analysis and potentially a different model.',compare='solve addresses a square system; lstsq minimizes residuals for a more general design matrix. Sampling with replacement and without replacement answer different questions.',numpy='Generator, solve and lstsq are tested directly. Assertions concern reproducibility and algebraic invariants, not a hard-coded random sequence tied to an implementation.')

add('performance-comparisons',intro='A performance comparison is an experiment with a correctness condition, a workload and a timing method. Learn to compare loops and vectorized code without presenting invented speedup numbers.',intuition='First establish that both racers finish the same task; then time repeated runs under comparable conditions.',theory='Timing includes more than arithmetic: imports, array construction, allocation, interpreter overhead and cache behavior can change the result. Decide whether setup belongs to the workload before measuring. timeit repeats a callable and reports elapsed seconds; use several independent repetitions and inspect their variation. A minimum often approximates an uncontended lower bound, while a median summarizes typical sampled runs; neither is a universal guarantee. For small arrays, call and conversion overhead can dominate. A vectorized operation can create several temporary arrays and consume more memory even when it reduces Python-loop overhead. np.vectorize is convenience wrapping and is not equivalent to a compiled numeric kernel. Measure representative shapes and dtypes, verify results with an independent small input, and report environment/version information alongside observed numbers. Never assert that the vectorized method must be faster on every machine.',code='''import numpy as np
def python_sum_squares(values): return sum(x*x for x in values)
def array_sum_squares(values): return float(np.sum(values*values))
small = [1., 2., 3.]
assert python_sum_squares(small) == 14
assert array_sum_squares(np.array(small)) == 14
values = list(range(1000))
array = np.asarray(values, dtype=np.float64)
assert python_sum_squares(values) == array_sum_squares(array)''',library='''import timeit, statistics
import numpy as np
values = np.arange(1000, dtype=np.float64)
timings = timeit.repeat(lambda: float(np.sum(values*values)), repeat=3, number=10)
assert len(timings) == 3 and all(t >= 0 for t in timings)
median_seconds_per_call = statistics.median(timings)/10
assert median_seconds_per_call >= 0
assert values.nbytes == 8000''',result='Both implementations return 14 on [1,2,3]. The timing block computes an actual local median but deliberately asserts no speedup. A 1000-element float64 array contains 8000 data bytes.',reasoning='If a repetition times 10 calls in 0.02 seconds, the average for that repetition is 0.002 seconds per call. This is an illustrative calculation, not the observed timing of the supplied code.',exercise='Exclude input construction from a kernel-only timing, while retaining a separate correctness oracle.',solution='Construct the array first, pass only the operation to timeit and compare its scalar result with a hand calculation.',solution_code='''import numpy as np, timeit
x = np.array([1., 2., 3.])
def operation(): return float(np.sum(x*x))
assert operation() == 14
observed = timeit.repeat(operation, repeat=2, number=5)
assert len(observed) == 2 and min(observed) >= 0''',quiz='Does np.vectorize by itself guarantee a compiled fast numeric loop? A: yes; B: no.',explanation='It is primarily an interface convenience; benchmark the actual workload rather than relying on its name.',mistakes='Do not compare a prebuilt array kernel with a loop that also reads a file. Avoid exact timing assertions, one-shot conclusions and memory estimates that omit temporary arrays.',application='Produce a reproducible benchmark note for a feature calculation, including correctness, workload and measured variability.',limits='These tiny timings are not production throughput estimates. Scheduling noise, hardware, libraries and data layout can reverse a result.',compare='Vectorized arrays, compiled kernels and Python loops have different overhead and memory costs. A clear loop can be the correct choice for small or irregular work.',numpy='Array multiplication and reduction are compared with a pure-Python reference. nbytes measures array data, not Python container overhead or every temporary allocation.')

if __name__=='__main__':write(units)
