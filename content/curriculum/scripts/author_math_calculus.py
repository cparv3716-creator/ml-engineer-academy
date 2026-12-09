"""Seven geometry, calculus and probability foundations."""
from author_math_linear import add, RECORDS
from math_ml_publication import publish

START = len(RECORDS)

add('vector-spaces',
intro=r'A vector space is a set closed under addition and scalar multiplication with consistent algebraic rules. A basis supplies independent coordinates for that set; the same vector can have different coordinates in different bases.',
objective=r'test subspace closure, find basis coordinates and interpret a null space',
why=r'Feature redundancy and linear-model identifiability depend on spans and independent directions, not simply on how many columns a table contains.',
application=r'If two sensor features measure the same underlying quantity at different scales, their observed columns span only one direction. A model may predict uniquely while its coefficient vector is not uniquely identifiable.',
intuition=r'Two nonparallel arrows generate a plane by stretching and adding them. A third arrow already in that plane adds another coordinate description, not a new dimension.',
theory=r'The span of a collection is the set of all finite linear combinations. A basis both spans the space and is linearly independent; every vector in the space has unique coordinates in a basis. A subspace must include zero and be closed under both operations. An affine plane displaced from the origin is not a subspace. The column space is the set of reachable outputs of a matrix; its null space contains inputs mapped to zero. Rank-nullity accounts for all input directions.',
formula=r'$\operatorname{span}(v_1,\ldots,v_k)=\{\sum_{j=1}^k a_jv_j:a_j\in\mathbb R\}$. For $A\in\mathbb R^{m\times d}$, $\operatorname{rank}(A)+\operatorname{nullity}(A)=d$. Basis coordinates solve $Bc=x$.',
symbols=r'$v_j$ are generating vectors, $a_j$ scalar coefficients, $k$ the number of generators, $A$ a linear map with d input and m output coordinates, $B$ the matrix of basis columns, $c$ coordinates, and $x$ the represented vector. Nullity is null-space dimension.',
derive=r'Suppose a basis matrix B has independent columns. If two coordinate vectors c and q represent the same x, then $Bc=Bq$. Subtract to obtain $B(c-q)=0$. Independence forces $c-q=0$, proving coordinate uniqueness. If B instead has a nonzero null vector z, then $B(c+tz)=Bc$ for every scalar t, producing infinitely many representations. This is the source of nonunique coefficients in a rank-deficient linear model.',
numeric=r'Let the basis columns be $(1,1)$ and $(1,-1)$, and represent $x=(4,2)$. The coordinate equations are $c_1+c_2=4$ and $c_1-c_2=2$. Adding gives $2c_1=6$, hence $c_1=3$ and $c_2=1$. The coordinate pair $(3,1)$ is different from the original vector coordinates $(4,2)$.',
code='''import numpy as np
B = np.array([[1., 1.], [1., -1.]])
x = np.array([4., 2.])
c = np.array([(x[0]+x[1])/2, (x[0]-x[1])/2])
np.testing.assert_allclose(c, [3., 1.])
np.testing.assert_allclose(B @ c, x)
A = np.array([[1., 2., 3.], [2., 4., 6.]])
assert np.linalg.matrix_rank(A) == 1
np.testing.assert_allclose(A @ [-2., 1., 0.], [0., 0.])''',
library='''import numpy as np
from scipy.linalg import null_space
from sklearn.datasets import load_iris
X = load_iris().data
A = np.column_stack([X, X[:, 0]])
N = null_space(A)
assert N.shape == (5, 1)
np.testing.assert_allclose(A @ N, 0., atol=1e-12)''',
visual=r'Draw the two basis arrows as tilted axes. Reach $(4,2)$ by moving three steps along the first and one along the second. Then draw a line not through zero: it is an affine set, and adding two of its points generally leaves the line.',
practice=r'When coefficients are unstable, inspect the feature column span before interpreting individual weights. A basis change preserves represented vectors but changes their coordinate values. Always state which basis gives a numerical coefficient its meaning.',
assumptions=r'The examples use finite-dimensional real vector spaces. Basis columns must be independent for uniqueness. Numerical null spaces depend on a floating-point singular-value threshold.',
advantages=r'Basis reasoning reduces redundant descriptions and explains identifiability. Applying a dense basis costs $O(md)$; finding numerical bases with SVD costs roughly $O(md\min(m,d))$.',
limitations=r'Real measurements may be approximately rather than exactly dependent. A mathematical subspace does not by itself encode probability, units or causal meaning.',
mistakes=r'Including zero is necessary but not sufficient to prove a subspace. A basis need not be orthogonal, and different bases do not change the underlying vector.',
comparison=r'An orthonormal basis makes coordinate recovery a transpose product; a general basis requires solving a system. An affine coordinate chart includes an origin shift as well as basis directions.',
exercise=r'Use `solve` to recover coordinates in the displayed basis. Answer: `(3,1)`; verify by reconstructing x. Replace the second basis vector with twice the first and explain why unique recovery fails.',
math=r'Is the set of points satisfying $x+y=1$ a vector subspace? Answer: no; it excludes zero. The set $x+y=0$ is a subspace because both addition and scalar multiplication preserve the homogeneous equation.',
quiz=('Can a redundant set of vectors span a space?', 'Yes, spanning does not imply independence', 'No, every spanning set is a basis', 'A', 'A basis needs both properties; adding a duplicate preserves span but destroys independence.'),
project='Append an exact duplicate to Iris, compute a null-space vector and construct two distinct coefficient vectors with identical predictions. Report prediction agreement and explain why coefficient interpretation is not unique.',
interview=r'What does rank-nullity count? Answer: independent reachable directions plus independent invisible input directions equals the input dimension. Why does an intercept create an affine map? Answer: translation shifts the output without preserving zero.',
summary=r'Span describes reachability, independence guarantees unique coordinates, and null spaces explain redundant parameterizations.')

add('eigenvalues-and-eigenvectors',
intro=r'Some directions remain on the same line under a square linear map. Eigenvectors identify these directions, and eigenvalues describe the corresponding signed stretch.',
objective=r'derive eigenpairs for a symmetric matrix and verify their residuals',
why=r'Covariance analysis and local quadratic optimization become simpler when expressed along independent stretching directions. Eigenvalues describe variance and curvature in those settings.',
application=r'A covariance matrix maps feature-space directions to their covariance-weighted versions. Its orthogonal eigenvectors identify principal variance axes; its eigenvalues are nonnegative variances along those axes.',
intuition=r'Most arrows rotate or shear under a matrix. An eigenvector may reverse or stretch, but does not leave its line. Its scale is arbitrary: doubling an eigenvector does not change its eigenvalue.',
theory=r'An eigenvector must be nonzero. Real nonsymmetric matrices can have complex eigenpairs and may not have a complete eigenvector basis. Real symmetric matrices have real eigenvalues and an orthonormal eigenbasis. Repeated eigenvalues can make individual eigenvectors nonunique even though their invariant subspace is well defined. Signs of normalized eigenvectors are arbitrary.',
formula=r'$Av=\lambda v$ with $v\ne0$. Eigenvalues satisfy $\det(A-\lambda I)=0$. For symmetric A, $A=Q\Lambda Q^T$, with $Q^TQ=I$. The Rayleigh quotient is $R(v)=v^TAv/(v^Tv)$.',
symbols=r'$A$ is a square matrix, $v$ an eigenvector, $\lambda$ its eigenvalue, $I$ the identity, $Q$ an orthonormal eigenvector matrix, and $\Lambda$ a diagonal matrix of eigenvalues. $R$ is a scalar function of a nonzero vector.',
derive=r'Rearrange $Av=\lambda v$ to $(A-\lambda I)v=0$. A nonzero solution exists only if the shifted matrix is singular, giving the determinant equation. For $A=\begin{bmatrix}2&1\\1&2\end{bmatrix}$, this determinant is $(2-\lambda)^2-1=\lambda^2-4\lambda+3$. Factoring gives $(\lambda-1)(\lambda-3)=0$. At eigenvalue 3, the first row equation is $-v_1+v_2=0$, hence direction $(1,1)$; at 1 the direction is $(1,-1)$.',
numeric=r'The vector $(1,1)$ maps to $(3,3)$ and stretches by 3. The vector $(1,-1)$ maps to $(1,-1)$ and stretches by 1. After dividing both by the square root of 2, they form an orthonormal basis. A vector $(2,0)$ decomposes into equal components along these axes, which stretch unequally.',
code='''import numpy as np
A = np.array([[2., 1.], [1., 2.]])
Q = np.array([[1., 1.], [-1., 1.]]) / np.sqrt(2.)
values = np.array([1., 3.])
np.testing.assert_allclose(A @ Q, Q * values)
np.testing.assert_allclose(Q.T @ Q, np.eye(2), atol=1e-15)
np.testing.assert_allclose((Q * values) @ Q.T, A)
v = np.array([1., 1.])
assert (v @ A @ v) / (v @ v) == 3.''',
library='''import numpy as np
from sklearn.datasets import load_iris
X = load_iris().data
C = np.cov(X, rowvar=False)
values, Q = np.linalg.eigh(C)
assert np.all(values >= -1e-12)
np.testing.assert_allclose(C @ Q, Q * values, atol=1e-12)
np.testing.assert_allclose(values.sum(), np.trace(C))''',
visual=r'Plot the unit circle and its image under the symmetric matrix: an ellipse. Its principal axes align with the eigenvectors, with stretch factors 3 and 1. Negative eigenvalues would reverse a direction, not create a negative geometric length.',
assumptions=r'The orthonormal decomposition claim requires a real symmetric matrix. Covariance estimates require finite second moments as population quantities; sample matrices can be computed regardless of that modeling claim.',
advantages=r'Eigen coordinates diagonalize symmetric quadratic forms and simplify directional curvature. Dense symmetric eigendecomposition is generally $O(d^3)$ time and $O(d^2)$ storage.',
limitations=r'Eigenvectors are sensitive near repeated eigenvalues. For nonsymmetric matrices, eigenbases may be incomplete or ill-conditioned, and eigenvalues alone do not characterize every behavior.',
mistakes=r'Never accept the zero vector as an eigenvector. `eigh` commonly returns eigenvalues in ascending order; sort deliberately when selecting largest variance directions. Compare residuals or subspaces, not arbitrary vector signs.',
comparison=r'SVD handles rectangular matrices and measures nonnegative stretches. Eigendecomposition describes invariant directions of square maps; for symmetric positive semidefinite matrices these perspectives align closely.',
exercise=r'Check both eigenpair residuals and reconstruction. Answer: each residual should be near zero, and the reconstructed matrix should match A; either eigenvector may have its sign reversed without invalidating the result.',
math=r'Find eigenvalues of a diagonal matrix with diagonal $(2,-1)$. Answer: 2 and -1, with coordinate-axis eigenvectors. The second direction reverses, while the first doubles.',
quiz=('Does a repeated eigenvalue always specify a unique normalized eigenvector?', 'Yes', 'No', 'B', 'Any orthonormal basis of its eigenspace may be valid.'),
project='Compute Iris covariance eigenpairs, reconstruct the covariance matrix and report normalized eigenpair residuals. Interpret variance directions without interpreting them as causal effects.',
interview=r'Why use `eigh` for covariance? Answer: covariance is symmetric, allowing a real orthonormal solver. Why not compare signed eigenvectors directly? Answer: sign is mathematically arbitrary.',
summary=r'Eigenvectors preserve direction under a map; eigenvalues quantify signed stretch. Symmetry gives an orthonormal decomposition and makes covariance geometry interpretable.')

add('svd',
intro=r'Singular value decomposition separates a rectangular linear map into orthogonal input directions, nonnegative stretches and orthogonal output directions. It supports stable least squares and low-rank approximation.',
objective=r'derive singular directions through the Gram matrix and quantify truncation error',
why=r'A data matrix is usually rectangular, so square-matrix eigenanalysis is not directly applicable. SVD provides a geometry that also handles rank deficiency.',
application=r'A compressed feature matrix retains dominant variation while discarding smaller directions. Whether discarded directions contain useful label information is a separate supervised question.',
intuition=r'Rotate input axes, stretch along perpendicular directions, then rotate into output axes. A zero stretch erases an input direction. Truncation deliberately erases some smaller stretches.',
theory=r'Every real matrix has an SVD. In reduced form, orthogonal factor columns and nonnegative sorted singular values reconstruct the original matrix. The best rank-k approximation in Frobenius norm keeps the k largest singular values; ties can make the optimum nonunique. Squaring the matrix into a Gram matrix squares its condition number, so the derivation does not imply that computing SVD through the Gram matrix is numerically preferable.',
formula=r'$A=U\Sigma V^T$, $A^TA=V\Sigma^2V^T$, and $A_k=\sum_{j=1}^k s_ju_jv_j^T$. The optimal squared Frobenius error is $\lVert A-A_k\rVert_F^2=\sum_{j>k}s_j^2$.',
symbols=r'$A$ has n rows and d columns, $U$ contains left singular vectors $u_j$, $V$ right singular vectors $v_j$, $\Sigma$ nonnegative singular values $s_j$ on its diagonal, k is retained rank, and the Frobenius norm squares and sums every matrix entry.',
derive=r'For a unit eigenvector $v_j$ of $A^TA$ with positive eigenvalue $s_j^2$, define $u_j=Av_j/s_j$. Then $u_i^Tu_j=v_i^TA^TAv_j/(s_is_j)$ is zero for orthogonal eigenvectors and one for matching indices. Thus $Av_j=s_ju_j$. Summing these independent directional actions yields the decomposition. Because rank-one components are orthogonal in Frobenius inner product, discarding component j contributes exactly $s_j^2$ error; retaining the largest stretches minimizes the sum of discarded squared contributions.',
numeric=r'For a three-by-two matrix with diagonal entries 3 and 1 and a zero third row, singular values are 3 and 1. Its squared Frobenius norm is $9+1=10$. Rank-one truncation retains the first direction and discards squared error 1, retaining 90 percent of squared matrix energy. This is not automatically 90 percent predictive accuracy.',
code='''import numpy as np
A = np.array([[3., 0.], [0., 1.], [0., 0.]])
u1, v1 = np.array([1., 0., 0.]), np.array([1., 0.])
A1 = 3 * np.outer(u1, v1)
assert np.sum((A-A1)**2) == 1.
U, s, Vt = np.linalg.svd(A, full_matrices=False)
np.testing.assert_allclose(s, [3., 1.])
np.testing.assert_allclose((U*s) @ Vt, A)
np.testing.assert_allclose(np.sum(A*A), np.sum(s*s))''',
library='''import numpy as np
from sklearn.datasets import load_iris
X = load_iris().data
Z = X-X.mean(axis=0)
U, s, Vt = np.linalg.svd(Z, full_matrices=False)
Z2 = (U[:, :2]*s[:2]) @ Vt[:2]
np.testing.assert_allclose(np.sum((Z-Z2)**2), np.sum(s[2:]**2))
np.testing.assert_allclose((U*s) @ Vt, Z, atol=1e-12)''',
visual=r'Sketch the input unit circle, stretch it into an ellipse, then orient its axes in output space. For data compression, draw singular-value bars and mark the retained cutoff; shade the discarded squared-energy tail.',
assumptions=r'The approximation theorem concerns the unweighted Frobenius or spectral norm. Centering changes the problem and is required for ordinary covariance PCA; plain SVD does not center automatically.',
advantages=r'SVD exposes rank, null directions, stable least-squares structure and optimal norm-based compression. A dense reduced SVD costs roughly $O(nd\min(n,d))$; truncated iterative methods can be cheaper when k is small.',
limitations=r'Full decompositions can be costly; randomized methods introduce approximation choices. Large singular values may represent nuisance scale rather than meaningful signal. Sign and tied-subspace ambiguity remain.',
mistakes=r'NumPy returns V transpose, not V. Do not square singular values twice when computing explained variance. Do not confuse reconstruction energy with explained class labels.',
comparison=r'PCA applies a related decomposition to centered data and optionally standardized features. Eigendecomposition needs a square map; SVD handles rectangular and singular data directly.',
exercise=r'Reconstruct the example at ranks zero, one and two. Answer: squared errors are 10, 1 and 0. Verify that error never increases as rank increases.',
math=r'If singular values are $(4,3,0)$, what is rank-one squared Frobenius error? Answer: $3^2+0^2=9$; total squared energy is 25, so the retained fraction is $16/25$.',
quiz=('Does rank truncation maximize label prediction accuracy?', 'Always', 'No, it optimizes a reconstruction criterion', 'B', 'The singular directions are selected without consulting labels.'),
project='Center Iris, compare rank-one through rank-four reconstructions and verify the tail-energy identity. Report the units and centering choice, and keep compression quality distinct from classification quality.',
interview=r'Why avoid normal equations for a poorly conditioned least-squares problem? Answer: forming the Gram matrix squares the singular-value ratio. What is a pseudoinverse? Answer: reciprocal positive singular stretches with an explicit small-value policy.',
summary=r'SVD factorizes rectangular geometry. Keep dominant singular components for norm-optimal compression, and state the scaling, centering and error criterion.')

add('partial-derivatives-and-chain-rule',
references=[('OpenStax Calculus volume 3', 'https://openstax.org/details/books/calculus-volume-3')],
intro=r'A partial derivative changes one input while holding the others fixed. The chain rule combines local sensitivities through composed functions, which is the mathematical foundation of backpropagation.',
objective=r'derive partial derivatives and propagate them through a two-stage calculation',
why=r'A model has many parameters, so one scalar derivative is insufficient. Compositions require tracking which intermediate values depend on which parameters.',
application=r'A linear regression prediction feeds a squared loss. The derivative of loss with respect to a weight combines the sensitivity of loss to prediction and prediction to weight.',
intuition=r'Hold all but one control knob still and measure the local effect of the remaining knob. If that knob acts through multiple paths, add the sensitivity contributed by each path.',
theory=r'A partial derivative is a one-dimensional derivative of a slice. Existence of all partial derivatives at a point does not alone imply total differentiability. Under differentiability, a small perturbation has a linear approximation. In a computational graph, products follow one path and sums combine multiple paths. Constants relative to one differentiation variable can still be variables elsewhere.',
formula=r'If $u=wx+b$ and $L=(u-y)^2$, then $\partial L/\partial w=2(u-y)x$ and $\partial L/\partial b=2(u-y)$. In general $dL/dt=\sum_j(\partial L/\partial u_j)(du_j/dt)$.',
symbols=r'$x$ is a feature, $w$ its weight, $b$ an intercept, $y$ a fixed target, $u$ the prediction, $L$ squared loss, and t an upstream variable. The partial symbol holds other independent inputs fixed; j indexes intermediate paths.',
derive=r'First differentiate the outer square: sensitivity to u is $2(u-y)$. Then differentiate the prediction: sensitivity to w is x and sensitivity to b is 1. Multiply along each path to obtain the displayed formulas. If a shared parameter appears twice, both paths contribute: for $u=t^2+t$, the inner derivative is $2t+1$, not merely one of those terms. Central finite differences provide an independent numerical check away from nonsmooth points.',
numeric=r'Take $x=2$, $w=1$, $b=1$ and $y=5$. Prediction is 3, error is -2, and loss is 4. The weight partial is $2(-2)(2)=-8$; the intercept partial is $2(-2)=-4$. A small positive weight change decreases loss locally; a large change can still overshoot.',
code='''import numpy as np
x, w, b, y = 2., 1., 1., 5.
def loss(w, b):
    return (w*x+b-y)**2
error = w*x+b-y
analytic = np.array([2*error*x, 2*error])
h = 1e-5
numeric = np.array([(loss(w+h,b)-loss(w-h,b))/(2*h),
                    (loss(w,b+h)-loss(w,b-h))/(2*h)])
np.testing.assert_allclose(analytic, [-8., -4.])
np.testing.assert_allclose(numeric, analytic, atol=1e-8)''',
library='''import numpy as np
from sklearn.datasets import load_iris
from scipy.optimize import check_grad
X = load_iris().data[:10, :1]
y = load_iris().data[:10, 1]
def f(p):
    return np.mean((X[:, 0]*p[0]+p[1]-y)**2)
def grad(p):
    e = X[:, 0]*p[0]+p[1]-y
    return np.array([2*np.mean(e*X[:, 0]), 2*np.mean(e)])
assert check_grad(f, grad, np.array([.2, .3])) < 1e-5''',
visual=r'Draw the graph `weight → prediction → loss` with local rates on each arrow. Add a second arrow from the intercept into prediction. For a shared parameter, draw both outgoing paths and sum their products at the end.',
assumptions=r'The stated chain rule assumes differentiability of each relevant map. Features and targets are treated as fixed when differentiating with respect to parameters.',
advantages=r'Local derivatives compose efficiently and explain exact parameter sensitivity. This linear-model gradient costs $O(nd)$ for n rows and d features, matching the order of its prediction work.',
limitations=r'Gradients are local and do not guarantee globally safe steps. Nonsmooth points need conventions or subgradient reasoning; finite differences near a kink can be misleading.',
mistakes=r'Do not forget the feature factor x when differentiating a weight. Do not confuse total and partial derivatives when intermediate variables depend on the same input. Never reuse a stale prediction after parameters change.',
comparison=r'Symbolic differentiation manipulates expressions, finite differences perturb values, and automatic differentiation follows executed operations. They can check one another but have different numerical and computational tradeoffs.',
exercise=r'Change the target to 1 and recompute both partials. Answer: error becomes 2, so weight and intercept partials become 8 and 4. Verify with central differences.',
math=r'For $f(x,y)=x^2y+y^3$, derive both partials. Answer: with y fixed, $f_x=2xy$; with x fixed, $f_y=x^2+3y^2$. At $(2,1)$ these are 4 and 7.',
quiz=('A parameter reaches a loss along two paths. What happens to their derivative contributions?', 'Add the path contributions', 'Keep only the larger path contribution', 'A', 'The total differential is linear, so all dependency paths contribute.'),
project='Fit a two-parameter descriptive relationship between two Iris measurements. Implement and check the analytic mean-loss gradient at several fixed parameter vectors before invoking an optimizer. This is a gradient audit, not a held-out performance study.',
interview=r'Does every partial existing imply differentiability? Answer: no, additional regularity is needed. Why do gradients add for shared weights? Answer: each use creates another dependency path to the same scalar objective.',
summary=r'Hold independent variables fixed for partials, multiply local rates through a path and add contributions across paths.')

add('gradients-jacobians-and-hessians',
intro=r'The gradient collects first derivatives of a scalar function, the Jacobian organizes derivatives of a vector function, and the Hessian describes second-order curvature of a scalar function.',
objective=r'derive gradient, Jacobian and Hessian dimensions and verify a quadratic Taylor expansion',
why=r'A scalar loss and a vector model output have different derivative shapes. Explicit shape conventions prevent transposed or accidentally broadcast gradient calculations.',
application=r'Newton optimization uses curvature to rescale a gradient. A neural-network layer uses a Jacobian to propagate changes through a vector of activations.',
intuition=r'A gradient is the steepest local uphill direction under Euclidean distance. A Jacobian is the best local linear map between perturbations. A Hessian describes how the gradient itself changes.',
theory=r'For a differentiable scalar function, the directional derivative is the dot product of gradient and direction. Under a unit Euclidean norm constraint, Cauchy-Schwarz makes the gradient direction steepest. For a twice continuously differentiable scalar function, mixed partials agree and the Hessian is symmetric. Positive definiteness at a stationary point gives a strict local minimum; indefiniteness indicates a saddle. Positive semidefiniteness alone need not settle higher-order behavior.',
formula=r'$J_{ij}=\partial f_i/\partial x_j$, $g_j=\partial L/\partial x_j$, and $H_{ij}=\partial^2L/(\partial x_i\partial x_j)$. A local model is $L(x+\delta)=L(x)+g^T\delta+\tfrac12\delta^TH\delta+o(\lVert\delta\rVert^2)$.',
symbols=r'$f$ has m outputs and d inputs, so J has shape m-by-d. $L$ is scalar, g is a d-vector, H is d-by-d, x is the evaluation point and $\delta$ a small perturbation. The small-o term vanishes faster than squared perturbation length under the expansion assumptions.',
derive=r'Let $L(x,y)=x^2+xy+2y^2$. Differentiating once gives $g=(2x+y,x+4y)$. Differentiating those entries gives $H=\begin{bmatrix}2&1\\1&4\end{bmatrix}$. Substituting $x+\delta_x,y+\delta_y$ and expanding produces the original function, its two linear gradient terms and the quadratic form $\delta_x^2+\delta_x\delta_y+2\delta_y^2$. Thus Taylor expansion is exact here. For vector output $f=(x^2,xy)$, each output supplies one Jacobian row: $(2x,0)$ and $(y,x)$.',
numeric=r'At $(1,2)$, loss is $1+2+8=11$, gradient is $(4,9)$ and Hessian is constant. With perturbation $(0.1,0)$, linear change is 0.4 and curvature adds 0.01, yielding 11.41. Direct substitution gives $1.21+2.2+8=11.41$.',
code='''import numpy as np
def f(v):
    x, y = v
    return x*x+x*y+2*y*y
v = np.array([1., 2.])
g = np.array([4., 9.])
H = np.array([[2., 1.], [1., 4.]])
delta = np.array([.1, 0.])
np.testing.assert_allclose(f(v+delta), f(v)+g@delta+.5*delta@H@delta)
np.testing.assert_allclose(f(v+delta), 11.41)
assert np.all(np.linalg.eigvalsh(H) > 0)''',
library='''import numpy as np
from sklearn.datasets import load_iris
X = load_iris().data[:, :2]
H = 2*X.T@X/len(X)
np.testing.assert_allclose(H, H.T)
assert np.linalg.eigvalsh(H).min() >= -1e-12
v = np.array([.3, -.2])
np.testing.assert_allclose(v@H@v, 2*np.mean((X@v)**2))''',
visual=r'Draw ellipses for equal loss and place a gradient arrow perpendicular to one contour. Contrast a bowl with a saddle, whose two curvature directions have opposite signs. Label a Jacobian rectangle with outputs as rows and inputs as columns.',
assumptions=r'The symmetric-Hessian result assumes continuous mixed second partials near the point. Steepest direction is defined relative to the chosen norm. Quadratic examples need no approximation remainder.',
advantages=r'Shape-aware derivatives unify sensitivity analysis and optimization. A dense Hessian needs $O(d^2)$ storage; Hessian-vector products can avoid that allocation when implemented directly.',
limitations=r'Second derivatives can be expensive or undefined. An ill-conditioned Hessian makes Newton steps unstable. A local bowl says nothing by itself about distant regions of a nonconvex objective.',
mistakes=r'A gradient is not a Hessian diagonal. Do not call every matrix of derivatives a Hessian. Zero gradient alone does not prove optimality.',
comparison=r'First-order methods store gradients; Newton methods solve a curvature-scaled system. Quasi-Newton methods approximate curvature, while finite differences can audit small exact formulas.',
exercise=r'Use perturbation $(0,0.1)$ in the worked Taylor check. Answer: linear change is 0.9 and quadratic change is 0.02, so loss becomes 11.92. Verify by direct evaluation.',
math=r'For $L=x^2-y^2$, classify the origin. Answer: gradient is zero and Hessian has diagonal $(2,-2)$, so it is indefinite and the origin is a saddle.',
quiz=('What shape does the Jacobian of a three-output, two-input function have under this convention?', 'Three by two', 'Two by three', 'A', 'Each output contributes a row and each input a column.'),
project='Use two Iris measurements to construct a least-squares Hessian. Verify symmetry and positive semidefiniteness using both eigenvalues and quadratic forms. Relate near-zero curvature to poorly identifiable parameter combinations.',
interview=r'When is a zero gradient sufficient for a global minimum? Answer: for a differentiable convex objective. Why use Hessian-vector products? Answer: they expose curvature directions without materializing a dense d-by-d matrix.',
summary=r'State derivative shapes, connect gradients to directional change, and use Hessians to examine curvature with appropriate local assumptions.')

add('optimization',
intro=r'Optimization selects parameters to minimize a stated objective under constraints. It solves the mathematical training problem; it does not automatically solve the statistical generalization problem.',
objective=r'derive gradient-descent convergence for a quadratic and compare it with a Newton step',
why=r'Searching every real parameter value is impossible. Derivatives provide local directions, while curvature and constraints determine which updates are safe and useful.',
application=r'Least-squares fitting is an optimization problem, but a lower training objective can still correspond to a worse model on new data. Keep optimization diagnostics separate from validation decisions.',
intuition=r'Walk downhill on a bowl. A learning rate controls stride length; a stride that is too long repeatedly jumps across the valley and grows the error.',
theory=r'A convex objective has no suboptimal local minima. Strong convexity gives a unique unconstrained minimizer and quantitative convergence guarantees under suitable step sizes. Nonconvex objectives can have saddles and multiple minima. Constraints change first-order conditions: at a boundary optimum, the unconstrained gradient need not vanish. Stopping criteria measure numerical progress or approximate stationarity, not exact mathematical optimality.',
formula=r'$w_{t+1}=w_t-\eta\nabla L(w_t)$. For $L(w)=\tfrac12a(w-c)^2$ with $a>0$, error obeys $e_{t+1}=(1-\eta a)e_t$. Convergence holds when $0<\eta a<2$. Newton solves $H\Delta=-g$ and sets $w_{new}=w+\Delta$.',
symbols=r'$w_t$ is the parameter at iteration t, $\eta$ step size, L objective, a positive scalar curvature, c the minimizer, and $e_t=w_t-c$. In several dimensions g is gradient, H Hessian and $\Delta$ a parameter step.',
derive=r'Differentiate the quadratic to obtain $a(w-c)$. Subtract c from both sides of the gradient update: $w_{t+1}-c=(w_t-c)-\eta a(w_t-c)$. Factoring produces the error recurrence. Repeated substitution gives $e_t=(1-\eta a)^te_0$. Its magnitude tends to zero exactly when the multiplier magnitude is below one, giving the displayed interval. For Newton on this quadratic, divide the negative gradient by a, so the full step lands at c in one exact-arithmetic iteration.',
numeric=r'Take $a=2$, $c=3$, $w_0=0$ and step size 0.25. The error multiplier is 0.5. The first parameters are 1.5, 2.25 and 2.625; the initial loss 9 falls to 2.25, then 0.5625. At step size 1.1, the multiplier is -1.2 and errors alternate signs while growing.',
code='''import numpy as np
w = 0.
history = []
for _ in range(3):
    w -= .25 * 2*(w-3)
    history.append(w)
np.testing.assert_allclose(history, [1.5, 2.25, 2.625])
np.testing.assert_allclose((1-1.1*2), -1.2)
w0 = 0.
newton = w0 - (2*(w0-3))/2
assert newton == 3.''',
library='''import numpy as np
from scipy.optimize import minimize
from sklearn.datasets import load_iris
X = np.column_stack([np.ones(150), load_iris().data[:, 0]])
y = load_iris().data[:, 1]
def loss(w):
    return np.mean((X@w-y)**2)
def grad(w):
    return 2*X.T@(X@w-y)/len(y)
r = minimize(loss, np.zeros(2), jac=grad, method='BFGS')
assert r.success
np.testing.assert_allclose(X@r.x, X@np.linalg.lstsq(X, y, rcond=None)[0], atol=1e-5)''',
visual=r'On a parabola, mark successive parameters approaching 3. On a second sketch use the unstable step size and show widening alternating jumps. For a constrained problem, shade the feasible half-line and mark a boundary solution.',
assumptions=r'The scalar convergence derivation assumes fixed positive curvature and fixed step size. General smooth-objective guarantees need corresponding bounds on curvature; they cannot be copied unchanged to arbitrary nonconvex functions.',
advantages=r'Gradient updates are simple and often scalable. A dense linear least-squares gradient costs $O(nd)$ per iteration. Newton can converge rapidly near an appropriate solution but a dense solve costs roughly $O(d^3)$.',
limitations=r'Poor scaling slows convergence. Step-size choice is consequential, and numerical convergence does not establish out-of-sample quality. Singular or indefinite curvature can defeat an unmodified Newton step.',
mistakes=r'Do not increase iteration count to hide a divergent step size. Do not assume zero training loss is the goal. Keep solver tolerances, regularization strength and data-selection decisions distinct.',
comparison=r'Closed-form least squares avoids iterative tuning for modest dense problems; gradient methods handle large data; BFGS approximates curvature without requiring an explicit Hessian.',
exercise=r'Replace step size 0.25 with 0.5 in the quadratic. Answer: multiplier becomes zero and one gradient step lands exactly at 3. This special result uses known scalar curvature and is not a universal learning rate.',
math=r'For curvature 5, find the stable fixed-step interval. Answer: $0<5\eta<2$, so $0<\eta<0.4$. At exactly 0.4, errors alternate without shrinking.',
quiz=('Does solver success certify generalization?', 'Yes', 'No', 'B', 'It concerns numerical conditions for the stated training objective, not future-data risk.'),
project='Compare hand-written gradient descent with a library optimizer on an Iris measurement regression. Report objective and gradient norm per iteration, scaling choice and actual stopping reason. Reserve predictive claims for a separate held-out study.',
interview=r'Why does feature scaling help gradient descent? Answer: it can reduce directional curvature disparity. Can a constrained optimum have nonzero gradient? Answer: yes, feasible directions may exclude the downhill unconstrained direction.',
summary=r'Write the objective, derive its update and stability conditions, diagnose convergence, and evaluate generalization separately.')

add('random-variables-and-probability-distributions',
references=[('OpenStax Introductory Statistics 2e', 'https://openstax.org/details/books/introductory-statistics-2e')],
intro=r'A random variable maps outcomes to numbers. A distribution specifies how probability is assigned to those values, through masses, densities and cumulative probabilities.',
objective=r'distinguish probability mass from density and derive a Bernoulli distribution',
why=r'Probability models must respect nonnegativity and total probability one. Confusing a density height with an event probability leads to invalid likelihood interpretations.',
application=r'A binary classifier models an outcome as Bernoulli conditional on features. A sensor-noise model may use a continuous distribution, whose interval probabilities come from integrating a density.',
intuition=r'A discrete distribution puts probability on separate points. A continuous density spreads probability over intervals: the area, not the height at one location, is the probability.',
theory=r'A probability mass function assigns nonnegative values summing to one. A density integrates to one and can exceed one in height. A cumulative distribution function gives the probability of values at most a threshold and applies to discrete, continuous and mixed distributions. Distribution families encode assumptions; measured histograms are descriptive and do not prove a chosen family.',
formula=r'For Bernoulli $X\in\{0,1\}$, $P(X=x)=p^x(1-p)^{1-x}$ with $0\le p\le1$. A CDF is $F(t)=P(X\le t)$. For a continuous density f, $P(a<X\le b)=\int_a^b f(x)\,dx=F(b)-F(a)$.',
symbols=r'$X$ is a random variable, x a possible realization, p the success probability, P event probability, t a threshold, F the cumulative distribution, f a density and a,b interval endpoints. Integrals accumulate density over a range.',
derive=r'For Bernoulli, substituting x equal to one leaves p, while substituting zero leaves one minus p. Their sum is one. For two independent Bernoulli trials, probabilities multiply: two successes have probability $p^2$, no successes $(1-p)^2$, and exactly one success has two disjoint orders, each with probability $p(1-p)$. Their probabilities sum to the square of $p+(1-p)$, which is one.',
numeric=r'With $p=0.3$, probabilities of zero, one and two successes in two independent trials are 0.49, 0.42 and 0.09. For a uniform variable on the interval from 0 to 0.5, density is 2, but probability of the first quarter-unit interval is $2(0.25)=0.5$. Density height 2 is not probability 2.',
code='''import numpy as np
p = .3
masses = np.array([(1-p)**2, 2*p*(1-p), p*p])
np.testing.assert_allclose(masses, [.49, .42, .09])
np.testing.assert_allclose(masses.sum(), 1.)
density = 1/.5
assert density == 2.
assert density*.25 == .5''',
library='''import numpy as np
from scipy.stats import binom
from sklearn.datasets import load_iris
np.testing.assert_allclose(binom.pmf([0, 1, 2], n=2, p=.3), [.49, .42, .09])
values = load_iris().data[:, 0]
grid = np.sort(values)
empirical_cdf = np.searchsorted(grid, grid, side='right') / len(grid)
assert np.all(np.diff(empirical_cdf) >= 0)
assert empirical_cdf[-1] == 1.''',
visual=r'Draw three probability bars for two-trial counts and label their heights 0.49, 0.42 and 0.09. Beside them, draw the uniform-density rectangle of width 0.5 and height 2; shade an area of 0.5.',
assumptions=r'The two-trial example requires independent trials with the same success probability. A continuous density model assigns zero probability to any single exact point, unlike a mass function.',
advantages=r'Explicit distributions support coherent uncertainty calculations and likelihoods. A discrete CDF can be built by an $O(n)$ prefix sum once masses are ordered.',
limitations=r'A wrong family can yield misleading uncertainty despite mathematically valid normalization. Continuous observations also involve measurement resolution, which is different from mathematical exactness.',
mistakes=r'Do not add probabilities for overlapping events without correcting overlap. Do not multiply probabilities without independence or conditioning. Do not read a histogram bin height as a point probability.',
comparison=r'A parametric family summarizes behavior with a few parameters; an empirical CDF describes observed frequencies without committing to a smooth density. Neither alone establishes representativeness.',
exercise=r'Set p to one half in the two-trial example. Answer: masses become $(0.25,0.5,0.25)$. Verify normalization and explain the factor of two for exactly one success.',
math=r'For a uniform variable on $(2,6)$, find density and probability of $(3,5)$. Answer: density is $1/4$ and probability is interval width 2 times $1/4$, giving $1/2$.',
quiz=('Can a continuous density exceed one?', 'Yes, its integral must be one', 'No, every density value is a probability', 'A', 'A narrow uniform interval has a high density but valid total area one.'),
project='Compute and plot the empirical CDF of Iris sepal length, handling ties correctly. Compare it descriptively to a fitted continuous CDF without claiming the fit proves a biological distribution law.',
interview=r'What is the difference between a random variable and a realization? Answer: a variable is a mapping under a probability model; a realization is an observed value. What does the CDF unify? Answer: probabilities for thresholds across distribution types.',
summary=r'Specify outcomes and assumptions, distinguish mass from density, and calculate event probabilities through sums, areas or CDF differences.')

if __name__ == '__main__':
    publish(RECORDS[START:])
