"""Reviewed algebra and linear-algebra publication, seven lessons."""
from math_ml_publication import publish

REF = [('NumPy linear algebra reference', 'https://numpy.org/doc/stable/reference/routines.linalg.html')]
RECORDS = []


def add(slug, **r):
    r['id'] = r.pop('_track', 'mathematics') + '-' + slug
    r.setdefault('references', REF)
    r.setdefault('numpy', 'The scratch example uses explicit NumPy arrays and independently specified expected values. Keep the dimensions visible: vectorization changes how operations are expressed, not their mathematical meaning. Use float arrays for division; integer storage can silently discard fractional updates.')
    r.setdefault('library_text', 'The following second check applies the concept to the bundled, measured Iris flower dataset. It downloads nothing. Rows are flowers and the four columns are measurements in centimeters. The calculation is descriptive, not an estimate of deployment performance.')
    r.setdefault('output', 'Both blocks are assertion-based and print nothing on success. The first checks the worked mathematics; the second checks an invariant on measured data. Passing these finite tests does not prove a formula for every possible input, so retain the derivation and assumptions as part of the argument.')
    r.setdefault('practice', 'Before using this operation in a model, record the meaning and units of each axis, and distinguish a mathematical identity from a statistical assumption. Test a small example by hand, then compare with a trusted routine. Report residuals or reconstruction error rather than relying on a visually plausible result.')
    RECORDS.append(r)


add('basic-algebra-and-functions',
intro=r'A model is a function with adjustable parameters. Algebra tells us which transformations preserve an equation and which functions can be composed. This lesson separates inputs, outputs and parameters before optimization is introduced.',
objective=r'solve an affine equation, compose two functions and check their domains',
why=r'An unexplained model formula is difficult to debug. Rearranging an equation lets us solve for an unknown while retaining the same set of admissible solutions.',
application=r'A sensor measures length in one unit while a model expects another. An affine conversion changes both scale and origin; reversing it requires a nonzero scale.',
intuition=r'Imagine a function as a machine with a permitted input set. Composition connects machines in sequence. Solving an equation runs a reversible machine backward; squaring or dividing by an unknown can lose reversibility.',
theory=r'A function assigns exactly one output to each permitted input. Its domain is the input set, its codomain is the declared output set, and its range is the subset actually reached. An affine map is a linear scaling plus a translation. It is invertible over the real line exactly when its slope is nonzero. A function can be many-to-one: squaring loses the sign, so its inverse needs a restricted domain. Equality-preserving operations apply to both sides and must be defined. Dividing by zero is never a valid algebraic step.',
formula=r'For real inputs, $f(x)=ax+b$ and $g(u)=u^2$. Composition gives $(g\circ f)(x)=(ax+b)^2$. If $a\ne0$, then $f^{-1}(y)=(y-b)/a$.',
symbols=r'$x$ is an input, $y$ an output, $u$ the intermediate value, $a$ the slope and $b$ the intercept. The circle denotes composition; the superscript inverse denotes a reverse map, not a reciprocal.',
derive=r'1. Begin with $y=ax+b$. Subtract $b$ from both sides: $y-b=ax$.\n2. If $a\ne0$, divide both sides by $a$: $x=(y-b)/a$.\n3. Substitute this expression back into the original map: $a(y-b)/a+b=y$, proving reversal.\n4. For composition, first compute $u=ax+b$, then apply $g$: $u^2=a^2x^2+2abx+b^2$. The order matters: $f(g(x))=ax^2+b$ is generally different.'.replace('\\n','\n'),
numeric=r'Let $a=2$, $b=3$, and require $f(x)=11$. Subtraction gives $8=2x$, so $x=4$. Then $g(f(4))=11^2=121$, whereas $f(g(4))=2(16)+3=35$. For $a=0$, an output of 3 has infinitely many inputs and any other output has none.',
code='''import numpy as np
def affine(x, a, b):
    return a * np.asarray(x, dtype=float) + b
x = np.array([-2., 0., 4.])
y = affine(x, 2., 3.)
np.testing.assert_allclose(y, [-1., 3., 11.])
np.testing.assert_allclose((y - 3.) / 2., x)
assert affine(4., 2., 3.) ** 2 == 121.
assert affine(4. ** 2, 2., 3.) == 35.''',
library='''import numpy as np
from sklearn.datasets import load_iris
X = load_iris().data
millimeters = 10 * X
np.testing.assert_allclose(millimeters / 10, X)
assert X.shape == (150, 4)''',
visual=r'Draw an input-output plane. The graph of $2x+3$ crosses the vertical axis at 3 and rises two units per horizontal unit. Reflect it across the line $y=x$ to visualize the inverse. Sketch both compositions: one shifts before squaring, the other afterward.',
assumptions=r'Inputs and coefficients are real and finite. The inverse construction assumes nonzero slope. A physical unit conversion must use a valid calibration model and domain.',
advantages=r'Algebra yields exact symbolic relationships and exposes parameter roles before any numerical search. Evaluating an affine map over $n$ inputs takes $O(n)$ arithmetic operations.',
limitations=r'A correct rearrangement cannot make a poorly calibrated model accurate. Division by a very small slope amplifies measurement error, even when an inverse exists mathematically.',
mistakes=r'Do not treat $f^{-1}$ as $1/f$. Do not cancel terms across addition. Solving $x^2=4$ requires both signs unless the domain already excludes one.',
comparison=r'A lookup table stores observed pairs; an affine function interpolates according to a structural assumption. A nonlinear function can describe curvature but may not admit a global inverse.',
exercise=r'Implement an inverse with an explicit error for zero slope. Answer: check the slope before division, return `(y-b)/a` otherwise, and test a round trip at negative, zero and positive inputs. Test the zero-slope rejection separately.',
math=r'Solve $3x-5=10$. Answer: add 5 to obtain $3x=15$, then divide by 3 to obtain $x=5$. A substitution gives $15-5=10$.',
quiz=('Does composition generally commute?', 'Yes, function order is irrelevant', 'No, order can change the result', 'B', 'The worked example gives 121 in one order and 35 in the other.'),
project='Use one Iris feature as a physical measurement. Convert centimeters to millimeters and back, explain the units at each stage, and verify maximum round-trip error. Do not describe a change of units as new predictive information.',
interview=r'When is an affine map invertible? Answer: over the real line it is invertible when its slope is nonzero; a constant function is many-to-one. Why do dimensions matter? Answer: adding an intercept requires compatible output units.',
summary=r'Track domains, apply the same defined operation to both sides, distinguish composition from multiplication, and verify inverse formulas by substitution.')

add('exponents-and-logarithms',
intro=r'Exponents express repeated multiplicative change. Logarithms reverse positive exponentials and turn products into sums, which is why likelihoods and information measures use them.',
objective=r'derive logarithm identities and compute a stable log-sum-exp',
why=r'Multiplying many small probabilities can underflow to zero. Adding their logarithms preserves the location of a likelihood maximum while avoiding many of those numerical failures.',
application=r'A probabilistic classifier combines many feature likelihoods. A log-domain calculation can represent relative evidence that would disappear in a direct product.',
intuition=r'A logarithm asks how many multiplicative steps produce a positive number. It is not a logarithm of a sum of steps: products and sums obey different identities.',
theory=r'For positive base other than one, the exponential is one-to-one and has a logarithmic inverse. Natural logarithms use base $e$. Strict monotonicity means maximizing a positive likelihood and maximizing its log give the same maximizers. It does not mean their gradients are identical. Log-domain arithmetic still requires handling zeros, infinities and invalid domains deliberately.',
formula=r'$e^{u+v}=e^ue^v$, $\log(ab)=\log a+\log b$, and $\log(a^r)=r\log a$ for $a,b>0$. A stable identity is $\log\sum_i e^{z_i}=m+\log\sum_i e^{z_i-m}$, where $m=\max_i z_i$.',
symbols=r'$a,b$ are positive numbers, $u,v,r$ real exponents, $e$ the natural base, $z_i$ the ith log-weight, $i$ an index and $m$ their maximum. The logarithm here is natural.',
derive=r'1. Write $a=e^u$ and $b=e^v$. Then $ab=e^{u+v}$, so applying the inverse log gives $\log(ab)=u+v$.\n2. Factor $e^m$ out of a sum of exponentials: $\sum_i e^{z_i}=e^m\sum_i e^{z_i-m}$.\n3. Take the logarithm of the product to obtain the stable formula. Every shifted exponent is nonpositive, so its exponential cannot overflow.\n4. For normalized log-weights subtract this log-sum-exp from each $z_i$; exponentiating then sums to one.'.replace('\\n','\n'),
numeric=r'With $z=(1000,1000)$, direct exponentiation overflows ordinary floating point. Shift by $m=1000$: the inner sum is $e^0+e^0=2$, so the log-sum-exp is $1000+\log2$, approximately 1000.6931. Each normalized probability is $1/2$.',
code='''import numpy as np
def stable_lse(z):
    z = np.asarray(z, dtype=float)
    m = z.max()
    return m + np.log(np.exp(z-m).sum())
z = np.array([1000., 1000.])
np.testing.assert_allclose(stable_lse(z), 1000. + np.log(2.))
np.testing.assert_allclose(np.exp(z-stable_lse(z)), [.5, .5])
np.testing.assert_allclose(np.log(2.*3.), np.log(2.)+np.log(3.))''',
library='''import numpy as np
from scipy.special import logsumexp
from sklearn.datasets import load_iris
z = -load_iris().data[:, 0]
p = np.exp(z - logsumexp(z))
np.testing.assert_allclose(p.sum(), 1.)
assert np.all(p > 0)''',
visual=r'Sketch the exponential through $(0,1)$ and its log inverse through $(1,0)$. For log-sum-exp, draw two tall equal bars and shift both downward by their maximum; their relative heights remain unchanged.',
assumptions=r'The scratch function accepts a nonempty vector of finite log-weights. The product identities require positive arguments. The real logarithm is undefined for negative inputs; zero has a limiting log of negative infinity.',
advantages=r'Log products cost $O(n)$ and avoid direct multiplication underflow. The shift identity preserves the exact real-valued result while reducing exponential overflow.',
limitations=r'The scratch version intentionally omits all-negative-infinity and empty-array handling. Use a tested library for those cases. Very small relative weights can still underflow after normalization.',
mistakes=r'$\log(a+b)$ is not $\log a+\log b$. Do not compare log losses computed with different logarithm bases without converting units. Do not exponentiate huge values before applying the shift.',
comparison=r'Products work for short, well-scaled calculations; log sums are preferable for many probabilities. `log1p` is preferable to a naive log of one plus a very small increment.',
exercise=r'Check translation equivariance: add 17 to every log-weight. Answer: the log-sum-exp increases by 17, while normalized probabilities stay unchanged. Verify both properties numerically.',
math=r'Compute $\log_2(8\cdot4)$. Answer: $8\cdot4=32=2^5$, so the result is 5; the product rule gives $3+2=5$.',
quiz=('What does subtracting the same constant from every log-weight do?', 'It changes normalized probabilities', 'It preserves normalized probabilities', 'B', 'The common exponential factor cancels in numerator and denominator.'),
project='Assign illustrative positive weights to Iris rows using negative sepal length as a log-weight. Normalize stably and audit the sum. Explain explicitly that these arbitrary weights are not class probabilities or a trained biological model.',
interview=r'Why can a monotone transform preserve an optimum but change optimization dynamics? Answer: ordering is preserved, but the chain rule rescales derivatives. What is the base of cross entropy? Answer: it determines information units, commonly natural-log nats.',
summary=r'Logarithms reverse positive exponentials, turn products into sums and support stable normalization. Separate exact identities from floating-point behavior.')

add('summation-notation',
intro=r'Summation notation compresses repeated addition without hiding which observations or features are combined. Reading the indices correctly prevents many loss and gradient implementation errors.',
objective=r'expand finite sums and translate weighted means and squared losses into NumPy',
why=r'A training loss can contain millions of terms. Indices identify the repetition pattern and normalization without writing every term separately.',
application=r'An empirical loss averages errors over observations. Sample weighting changes the target population; omitting its denominator changes the scale used by an optimizer.',
intuition=r'The summation sign instructs you to evaluate one expression for each index value, then add the results. Nested sums are two loops; their limits tell you the shape of those loops.',
theory=r'Finite sums are linear: constants distribute and sums of sums can be rearranged. A weighted average divides by the total weight, not necessarily the number of observations. Nonnegative weights express a mixture; negative weights have other algebraic uses but need not produce a value within the input range. An index inside a sum is a bound variable; renaming it consistently does not change the result.',
formula=r'$\bar x=n^{-1}\sum_{i=1}^n x_i$, $\bar x_w=(\sum_i w_ix_i)/(\sum_i w_i)$, and $L=n^{-1}\sum_{i=1}^n(y_i-\hat y_i)^2$. Linearity gives $\sum_i(ax_i+b)=a\sum_i x_i+nb$.',
symbols=r'$n$ is the observation count; $i$ selects one observation; $x_i$ is its value; $w_i$ its weight; bars indicate means. $y_i$ is a target, the hatted value a prediction, $L$ the mean squared loss, and $a,b$ constants.',
derive=r'Expand $\sum_{i=1}^3(ax_i+b)$ into $(ax_1+b)+(ax_2+b)+(ax_3+b)$. Collect the three scaled values and the three copies of the intercept to obtain $a(x_1+x_2+x_3)+3b$. The same grouping proves the formula for any finite $n$. For a weighted mean, define normalized weights $p_i=w_i/\sum_jw_j$. Their sum is one; substituting into $\sum_ip_ix_i$ produces the ratio formula.',
numeric=r'For $x=(2,4,8)$ and weights $(1,2,1)$, the numerator is $2+8+8=18$ and the denominator is 4, so the weighted mean is 4.5. The unweighted mean is $14/3$. For errors $(1,-2,0)$, squared errors are $(1,4,0)$, giving loss $5/3$, not the square of the mean error.',
code='''import numpy as np
x = np.array([2., 4., 8.])
w = np.array([1., 2., 1.])
numerator = 0.
for i in range(len(x)):
    numerator += w[i] * x[i]
assert numerator == 18.
assert numerator / w.sum() == 4.5
np.testing.assert_allclose(np.mean(np.array([1., -2., 0.])**2), 5/3)
np.testing.assert_allclose(np.sum(3*x+2), 3*np.sum(x)+len(x)*2)''',
library='''import numpy as np
from sklearn.datasets import load_iris
X = load_iris().data
means = np.sum(X, axis=0) / X.shape[0]
np.testing.assert_allclose(means, np.mean(X, axis=0))
assert means.shape == (4,)''',
visual=r'Make a table with columns index, value, weight and product. Its final row contains sums. To visualize a feature-wise mean of a data matrix, place arrows down columns; a row-wise sum instead combines physically different features.',
assumptions=r'The sums here are finite, and a weighted mean requires positive total weight. Infinite-series rearrangements need convergence conditions that finite sums do not.',
advantages=r'Compact notation reveals repeated structure and supports vectorized $O(n)$ reductions. A weighted mean can be computed in one pass using two accumulators.',
limitations=r'Floating-point addition is not exactly associative. Rearranging a long sum can change its rounding error. Weighted means can be unstable when positive and negative weights nearly cancel.',
mistakes=r'Do not divide a weighted sum by the number of rows unless weights sum to that count. Do not reuse one index for both independent dimensions. Distinguish the square of a sum from a sum of squares.',
comparison=r'A loop exposes each term; a vectorized reduction is concise. Neither expression validates the statistical meaning of the chosen weights or the reduction axis.',
exercise=r'Multiply all weights by 7 and recompute the weighted mean. Answer: numerator and denominator both multiply by 7, so 4.5 is unchanged. Assert this invariance.',
math=r'For predictions $(2,4)$ and targets $(1,6)$, derive mean squared error. Answer: errors are $(-1,2)$, squares $(1,4)$, sum 5 and mean 2.5.',
quiz=('Is a mean of squared errors the square of a mean error?', 'Always', 'Generally no', 'B', 'Errors of opposite signs cancel before squaring but do not cancel after squaring.'),
project='Compute the four Iris feature means in a loop and with a column-wise reduction. Document units and axes, and explain why summing all four measurements for each flower is a different quantity.',
interview=r'What changes if a loss uses a sum instead of a mean? Answer: the minimizer can stay the same, but gradient scale changes with sample count, and an unadjusted regularization coefficient changes relative penalty strength.',
summary=r'Expand indices into a small table, check the denominator, and separate averaging, squaring and weighting operations before vectorizing.')

add('scalars-vectors-matrices-and-tensors',
intro=r'Array shape is part of a mathematical specification. Scalars, vectors, matrices and higher-order tensors organize quantities; confusing their axes can turn a per-row error into a pairwise error matrix.',
objective=r'identify array order and shape and prove when a broadcast is valid',
why=r'Learning systems process examples, features, time steps and channels simultaneously. Named axes keep these distinct and prevent silent arithmetic with an unintended meaning.',
application=r'The Iris dataset has 150 examples and four measurements. A neural network can add batch and sequence axes, but the numerical container alone does not tell us what each axis means.',
intuition=r'A scalar is one number, a vector a line of numbers, and a matrix a table. A tensor can be a collection of tables. Axis labels are the legend that makes the container meaningful.',
theory=r'In array programming, order is the number of axes; shape lists their lengths. This array meaning of tensor does not by itself specify transformation laws from differential geometry. A NumPy vector of shape `(n,)` is neither a row matrix nor a column matrix. Broadcasting aligns trailing dimensions and requires equal lengths or a length of one. It can be legal computationally and wrong semantically.',
formula=r'$X\in\mathbb R^{n\times d}$ has elements $X_{ij}$. A feature mean has shape $d$, and centering is $Z_{ij}=X_{ij}-\mu_j$, with $\mu_j=n^{-1}\sum_iX_{ij}$. An order-three array has elements $T_{ijk}$.',
symbols=r'$X$ is a data matrix; $n$ counts rows and $d$ features. Indices $i,j,k$ select axes. $\mathbb R$ denotes real values, $\mu_j$ the mean of feature $j$, and $Z$ the centered matrix.',
derive=r'Start with two rows $(1,10)$ and $(3,14)$. Compute each column mean: $(1+3)/2=2$ and $(10+14)/2=12$. Subtract the same two-component mean from every row to obtain $(-1,-2)$ and $(1,2)$. Each centered column sums to zero because subtracting its mean once per row subtracts exactly its original column sum. A mean vector of shape `(2,)` aligns with the feature axis of `(2,2)`.',
numeric=r'Predictions of shape `(3,1)` subtracted from targets of shape `(3,)` broadcast to `(3,3)`. The result contains all nine pairwise differences, not three paired residuals. Reshaping both to `(3,)` produces exactly three errors.',
code='''import numpy as np
X = np.array([[1., 10.], [3., 14.]])
Z = X - X.mean(axis=0)
np.testing.assert_allclose(Z, [[-1., -2.], [1., 2.]])
np.testing.assert_allclose(Z.sum(axis=0), [0., 0.])
p = np.array([[1.], [2.], [3.]])
y = np.array([1., 2., 3.])
assert (p-y).shape == (3, 3)
assert (p.ravel()-y).shape == (3,)''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
X = load_iris().data
Z = StandardScaler(with_std=False).fit_transform(X)
np.testing.assert_allclose(Z.mean(axis=0), np.zeros(4), atol=1e-12)
assert Z.shape == X.shape''',
visual=r'Draw a rectangle with rows labeled flower and columns labeled measurement. Put the four means below the columns. For an image batch, draw nested boxes labeled sample, height, width and channel; do not infer their order from shape alone.',
assumptions=r'Each row describes the same feature schema. The descriptive centering example uses all rows; a predictive pipeline must fit its means only on training rows.',
advantages=r'Explicit shapes make vectorized operations and memory estimates auditable. Centering a dense $n$ by $d$ matrix takes $O(nd)$ work and storing it requires $O(nd)$ space.',
limitations=r'Shapes alone cannot distinguish meters from seconds or train data from test data. Broadcasting may create enormous intermediate arrays despite an economical-looking expression.',
mistakes=r'Tensor order is not matrix rank. A vector with four entries is not an order-four tensor. Avoid blind `squeeze` calls that remove a meaningful batch axis.',
comparison=r'Lists are flexible containers; homogeneous NumPy arrays support typed numeric operations. A labeled table adds column names but still requires explicit row and feature semantics.',
exercise=r'Center a matrix using `keepdims=True`. Answer: the mean has shape `(1,d)`, broadcasts across rows, and yields the same result as a length-d mean. Test with one row and with multiple rows.',
math=r'How many float64 entries and bytes are in shape `(10,20,3)`? Answer: $10\cdot20\cdot3=600$ entries and $600\cdot8=4800$ data bytes, excluding object overhead.',
quiz=('Does a legal broadcast prove the calculation is the intended one?', 'Yes', 'No', 'B', 'The paired-residual example broadcasts legally into an unintended pairwise matrix.'),
project='Build an Iris axis audit: shape, dtype, feature names, column means and memory bytes. Add a deliberate residual broadcasting bug and a test that detects it before any metric is computed.',
interview=r'What is the distinction between tensor order and matrix rank? Answer: order counts axes; rank of a matrix counts independent columns or rows. Why keep a singleton axis? Answer: to preserve a known axis role during broadcasting.',
summary=r'Specify shapes and axis meanings together. Validate paired operations before reducing them; a fast vectorized mistake is still a mistake.')

add('dot-products-and-matrix-multiplication',
intro=r'A linear predictor combines feature values with weights through a dot product. Matrix multiplication applies many such combinations at once and composes linear maps.',
objective=r'derive a matrix product entry and interpret dot products geometrically',
why=r'Without a precise contraction rule, a batch of linear predictions can silently combine observations instead of features. Dot products also connect coordinates to lengths, angles and projections.',
application=r'A regression model with four Iris measurements forms a weighted sum for each flower. A matrix of model weights can produce several outputs per row in the same operation.',
intuition=r'A dot product measures aligned components: coordinates pointing in the same direction contribute positively and opposing coordinates negatively. Matrix multiplication repeatedly matches rows with columns.',
theory=r'The Euclidean inner product induces a norm and angle for nonzero vectors. Orthogonality means zero inner product. Matrix multiplication is associative where dimensions agree, but generally not commutative. Elementwise multiplication preserves coordinate positions and is a different operation. A dot product depends on the feature scale, so geometric similarity requires a deliberate representation.',
formula=r'$x^Tw=\sum_{j=1}^d x_jw_j=\lVert x\rVert\lVert w\rVert\cos\theta$. If $A\in\mathbb R^{n\times d}$ and $B\in\mathbb R^{d\times k}$, then $C=AB$ has $C_{ir}=\sum_{j=1}^dA_{ij}B_{jr}$.',
symbols=r'$x,w$ are length-d vectors, $T$ denotes transpose, norms are Euclidean lengths, and $\theta$ is their angle when both are nonzero. $A,B,C$ are matrices; $i,j,r$ index rows, the contracted dimension and output columns; $k$ is output count.',
derive=r'For one input row, each output coordinate is a weighted sum of its features. Write the rth weight vector as column r of B, multiply feature j by its corresponding weight, and sum over j. Repeating over rows i gives the matrix rule. For a projection of x onto nonzero w, choose scalar a minimizing the squared norm of $x-aw$. Differentiation gives $-2w^Tx+2aw^Tw=0$, hence $a=(w^Tx)/(w^Tw)$.',
numeric=r'For $x=(1,2)$ and $w=(3,4)$, the dot product is $3+8=11$. For $A=\begin{bmatrix}1&2\\3&4\end{bmatrix}$ and $B=\begin{bmatrix}2&0\\1&2\end{bmatrix}$, the first row is $(1\cdot2+2\cdot1,1\cdot0+2\cdot2)=(4,4)$; the second is $(10,8)$.',
code='''import numpy as np
A = np.array([[1., 2.], [3., 4.]])
B = np.array([[2., 0.], [1., 2.]])
C = np.zeros((2, 2))
for i in range(2):
    for r in range(2):
        for j in range(2):
            C[i, r] += A[i, j] * B[j, r]
np.testing.assert_allclose(C, [[4., 4.], [10., 8.]])
np.testing.assert_allclose(C, A @ B)
x, w = np.array([1., 2.]), np.array([3., 4.])
assert x @ w == 11.''',
library='''import numpy as np
from sklearn.datasets import load_iris
X = load_iris().data
w = np.array([1., 0., -1., 0.])
score = X @ w
np.testing.assert_allclose(score, X[:, 0] - X[:, 2])
assert score.shape == (150,)''',
visual=r'Draw two arrows from the origin. Drop a perpendicular from x to the line through w; the projection coefficient describes where that foot lies. For multiplication, highlight one row of A and one column of B to locate one output cell.',
assumptions=r'The dot-product angle formula requires nonzero vectors. Inner dimensions must agree for multiplication. Physical weighted sums require compatible terms and meaningful coefficients.',
advantages=r'Batch products expose parallel computation. The basic dense multiplication algorithm costs $O(ndk)$ arithmetic and its output takes $O(nk)$ space; optimized libraries improve constants and exploit hardware.',
limitations=r'Large products consume memory and floating-point error accumulates. A high dot product can reflect vector magnitude rather than directional similarity.',
mistakes=r'Use `@` for two-dimensional matrix products and `*` for elementwise multiplication. Do not cancel matrix factors as if scalar multiplication commuted. Orthogonality is not statistical independence.',
comparison=r'Cosine similarity divides a dot product by both norms and loses magnitude information. Euclidean distance also depends on lengths. Choose according to the meaning of the features, not a universal preference.',
exercise=r'Implement a projection and check orthogonality of the residual. Answer: use `a=(w@x)/(w@w)` and assert `w@(x-a*w)` is approximately zero. Reject the zero reference vector.',
math=r'Project $(2,3)$ onto $(1,0)$. Answer: the coefficient is 2, the projection is $(2,0)$ and the residual is $(0,3)$; their inner product is zero.',
quiz=('Can two nonzero orthogonal vectors have a nonzero dot product?', 'Yes', 'No in the Euclidean inner product', 'B', 'Orthogonality is defined by a zero inner product.'),
project='Build interpretable weighted Iris scores with explicit units and weight meaning. Compare row loops with a matrix product and test equality. These hand-chosen scores are not a trained classifier.',
interview=r'Why is AB usually different from BA? Answer: the operations compose in opposite orders and may not even have matching dimensions. What does a transpose do to a product? Answer: it reverses factor order as well as transposing each factor.',
summary=r'A matrix product contracts a shared feature axis. Geometry explains its direction and projection meaning; dimensions explain whether the operation is defined.')

add('transpose-and-inverse',
intro=r'Transpose exchanges row and column roles. An inverse reverses a square linear transformation when information has not been lost. In numerical work, solving a system is usually preferable to constructing the inverse explicitly.',
objective=r'derive a two-by-two inverse and verify linear-system residuals',
why=r'Normal equations, coordinate changes and constrained calculations involve linear systems. Understanding reversibility prevents attempts to invert singular or ill-conditioned transformations.',
application=r'A calibration maps two sensor channels to two physical measurements. Recovering measurements is possible only if those channels carry independent information.',
intuition=r'Transpose turns rows into columns without undoing the map. Inversion actually undoes the transformation: applying the map and its inverse in either order returns the original vector.',
theory=r'For an invertible square matrix A, both products with its inverse equal the identity. A rectangular matrix has no two-sided inverse, though generalized inverses can solve related least-squares problems. Transpose obeys a reversed product rule. A matrix can be invertible in exact arithmetic yet amplify small perturbations severely; condition number, not determinant magnitude alone, quantifies relative sensitivity in a chosen norm.',
formula=r'$(A^T)_{ij}=A_{ji}$, $(AB)^T=B^TA^T$. For $A=\begin{bmatrix}a&b\\c&d\end{bmatrix}$ and $ad-bc\ne0$, $A^{-1}=(ad-bc)^{-1}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}$.',
symbols=r'$A,B$ are matrices, $T$ denotes transpose, $i,j$ are indices, $a,b,c,d$ are scalar entries, and the inverse superscript denotes a matrix inverse. The identity matrix I maps a vector to itself.',
derive=r'Multiply $A$ by the candidate numerator matrix. Its top-left entry is $ad-bc$, top-right is $-ab+ba=0$, bottom-left is $cd-dc=0$, and bottom-right is $da-cb$. Dividing by the common nonzero determinant gives I. If the determinant vanishes, this construction divides by zero and independent recovery fails. To solve $Ax=y$, one can instead eliminate variables using factorization, avoiding the extra inverse construction.',
numeric=r'For $A=\begin{bmatrix}2&1\\1&1\end{bmatrix}$, the determinant is $2-1=1$, so the inverse is $\begin{bmatrix}1&-1\\-1&2\end{bmatrix}$. With $y=(5,3)$, multiplication gives $x=(2,1)$; checking $Ax$ gives $(5,3)$ again.',
code='''import numpy as np
A = np.array([[2., 1.], [1., 1.]])
a, b, c, d = A.ravel()
det = a*d-b*c
assert det != 0
inverse = np.array([[d, -b], [-c, a]]) / det
np.testing.assert_allclose(A @ inverse, np.eye(2))
np.testing.assert_allclose(inverse @ np.array([5., 3.]), [2., 1.])
np.testing.assert_allclose((A @ inverse).T, inverse.T @ A.T)''',
library='''import numpy as np
from sklearn.datasets import load_iris
X = load_iris().data
A = X.T @ X + np.eye(4)
b = np.ones(4)
x = np.linalg.solve(A, b)
np.testing.assert_allclose(A @ x, b, atol=1e-10)
assert np.linalg.cond(A) >= 1.''',
visual=r'Draw a square grid stretched and sheared by A, then restored by its inverse. Contrast a singular map collapsing the grid to a line: no reverse operation can determine the missing direction.',
assumptions=r'The two-by-two formula needs a nonzero determinant. The real-data example adds a positive diagonal to a Gram matrix to make it positive definite; this is an illustrative system, not fitted model evidence.',
advantages=r'An exact inverse formula makes reversibility tangible. Dense factorization typically costs $O(d^3)$, then solving additional right-hand sides with a stored factorization costs $O(d^2)$ each.',
limitations=r'Explicit inversion can add arithmetic and roundoff compared with solving. A small residual alone does not guarantee a small forward error when the system is ill-conditioned.',
mistakes=r'Transpose is not inverse except for orthogonal matrices. Do not use elementwise reciprocals as a matrix inverse. Avoid testing a floating determinant for exact zero as a general numerical-rank policy.',
comparison=r'Use `solve` for square nonsingular systems; use `lstsq` or a pseudoinverse for least squares and rank-deficient problems, with an explicit tolerance and interpretation.',
exercise=r'Solve the worked system with `np.linalg.solve` and compare with the explicit two-by-two result. Answer: both give $(2,1)$ within floating tolerance; verify the residual, not just agreement between implementations.',
math=r'Invert the diagonal matrix with diagonal $(2,4)$. Answer: reciprocal diagonal entries are $(1/2,1/4)$, and off-diagonal entries stay zero. This special case does not justify elementwise inversion of general matrices.',
quiz=('Does transpose always undo a matrix?', 'Yes', 'Only under additional structure such as orthogonality', 'B', 'Transpose merely exchanges entries; inverse must satisfy a product identity.'),
project='Construct calibrated two-channel systems with increasingly similar columns. Report condition numbers and residuals under a fixed small measurement perturbation. Explain sensitivity without inventing performance benchmarks.',
interview=r'Why prefer solve to inverse times a vector? Answer: factorization computes the required solution without constructing all inverse columns. Can a rectangular matrix be reversed? Answer: only in one-sided or generalized senses, with additional conditions.',
summary=r'Transpose reorients; inverse reverses. Check invertibility and conditioning, prefer direct solves, and audit residuals against the original system.')

add('determinants-and-rank',
intro=r'Rank measures independent directions; determinant measures signed volume scaling for square maps. Together they describe information loss, but their numerical use requires careful treatment of scale.',
objective=r'derive a two-dimensional determinant and distinguish algebraic from numerical rank',
why=r'Redundant features create nonunique coefficients and unstable systems. Rank identifies the dimension actually represented, while determinant reveals whether a square transformation collapses volume.',
application=r'Two sensor columns may be exact duplicates or nearly duplicates. A solver needs to distinguish exact redundancy from small singular values relative to measurement and floating-point precision.',
intuition=r'Transform a unit square into a parallelogram. Its signed area is the determinant. If the two edge vectors lie on one line, the area is zero and only one independent direction remains.',
theory=r'Row rank equals column rank. A square matrix is invertible exactly when its rank is full, equivalently when its determinant is nonzero. Scaling one column scales the determinant, so determinant size alone is not a unit-invariant conditioning test. Numerical rank counts singular values above a chosen tolerance; it is a decision that depends on scale and precision, not a universal statement about measured reality.',
formula=r'For $A=\begin{bmatrix}a&b\\c&d\end{bmatrix}$, $\det A=ad-bc$. If singular values are $s_1\ge\cdots\ge s_r\ge0$, numerical rank at threshold $\tau$ is $\sum_j\mathbf1[s_j>\tau]$.',
symbols=r'$a,b,c,d$ are matrix entries, det denotes determinant, $s_j$ a singular value, $j$ its index, $r$ the smaller matrix dimension, $\tau$ a numerical threshold and the indicator is one when its condition holds.',
derive=r'For first column $(a,c)$ and second $(b,d)$, signed parallelogram area is the difference of the two cross-products, $ad-cb$. Replacing the second column by a multiple of the first makes these terms equal, so area vanishes. Conversely, in two dimensions a nonzero area means neither column lies in the span of the other. General rank follows the maximum number of linearly independent columns; singular values expose which directions stretch to zero.',
numeric=r'For $A=\begin{bmatrix}1&2\\2&4\end{bmatrix}$, the second column is twice the first. The determinant is $4-4=0$, rank is 1, and the nonzero input $(-2,1)$ maps to zero. Changing the bottom-right entry to 5 gives determinant $5-4=1$ and rank 2.',
code='''import numpy as np
A = np.array([[1., 2.], [2., 4.]])
assert A[0, 0]*A[1, 1]-A[0, 1]*A[1, 0] == 0.
np.testing.assert_allclose(A @ np.array([-2., 1.]), [0., 0.])
assert np.linalg.matrix_rank(A) == 1
B = A.copy()
B[1, 1] = 5.
np.testing.assert_allclose(np.linalg.det(B), 1.)
assert np.linalg.matrix_rank(B) == 2''',
library='''import numpy as np
from sklearn.datasets import load_iris
X = load_iris().data
duplicated = np.column_stack([X, X[:, 0]])
assert np.linalg.matrix_rank(duplicated) == np.linalg.matrix_rank(X)
s = np.linalg.svd(duplicated, compute_uv=False)
assert s[-1] < 1e-10''',
visual=r'Draw the two columns as arrows and complete their parallelogram. Move one toward a multiple of the other; area approaches zero. A singular-value bar chart shows one direction vanishing even when the raw columns look different.',
assumptions=r'Algebraic rank treats exact real numbers. Measured data and floating point require a specified numerical tolerance, preferably tied to scale and intended use.',
advantages=r'Rank describes rectangular as well as square matrices. SVD-based rank is robust and interpretable. Dense SVD costs roughly $O(nd\min(n,d))$ for an n-by-d matrix.',
limitations=r'A determinant can overflow or underflow for large matrices; use log-absolute-determinant methods when appropriate. Numerical-rank results can change after scaling or changing tolerance.',
mistakes=r'A tiny determinant does not by itself prove ill-conditioning: a small scalar multiple of the identity can have a tiny determinant and condition number one. Rank does not count the number of nonzero entries.',
comparison=r'Determinants summarize square-map volume; singular values resolve directional stretching. Condition number compares the largest to smallest singular value for a full-rank system.',
exercise=r'Append a duplicate feature and verify rank does not increase. Answer: the new column lies in the old column span. Check with SVD and explain the numerical tolerance rather than asserting an exact floating zero.',
math=r'Find the rank of a three-by-three diagonal matrix with diagonal $(2,0,5)$. Answer: two columns are independent, so rank is 2; determinant is zero because one direction collapses.',
quiz=('Does a nonzero determinant imply a well-conditioned matrix?', 'Yes', 'No', 'B', 'It implies invertibility, but one singular value may still be extremely small relative to another.'),
project='Audit Iris for exact duplicates and near-duplicate engineered columns. Compare algebraic explanations, singular values and numerical-rank thresholds. Keep the original features and report which transformation introduced redundancy.',
interview=r'Can a rectangular matrix have full rank? Answer: yes, rank can equal its smaller dimension. Why avoid a determinant test for feature redundancy? Answer: rectangular data lack a determinant and singular values provide better directional diagnostics.',
summary=r'Rank counts independent directions; determinant measures signed volume for square maps. Use scale-aware singular-value diagnostics for numerical decisions.')

if __name__ == '__main__':
    publish(RECORDS)
