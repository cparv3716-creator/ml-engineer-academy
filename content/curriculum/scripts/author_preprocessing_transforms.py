"""Six transformation and pipeline lessons completing preprocessing."""
from author_preprocessing_missing import prep
from author_math_linear import RECORDS
from math_ml_publication import publish

START = len(RECORDS)

prep('standardization-normalization-and-robust-scaling',
intro='Scaling changes the geometry seen by an estimator. Standardization centers and rescales columns; normalization often rescales each row; robust scaling uses resistant column summaries. These operations are not interchangeable.',
objective='derive standardized variance and contrast feature scaling with row normalization',
why='Distance, penalties and gradient steps respond to numerical units. A feature measured in millimeters can dominate the same feature measured in meters unless the representation is chosen deliberately.',
application='Iris length measurements share units but have different spreads. Scaling can still change nearest-neighbor geometry and coefficient-penalty meaning. A row direction may be useful for shape comparison while losing overall size.',
intuition='Column scaling changes the ruler for each feature. Row normalization moves every nonzero observation onto a unit sphere and deliberately discards its magnitude.',
theory='StandardScaler uses training column means and population-style standard deviations. RobustScaler uses medians and a quantile range. Min-max scaling maps training extrema to a chosen interval but does not guarantee unseen values remain inside it. L2 normalization divides rows by their own norm. Zero-variance columns and zero-length rows require defined behavior.',
formula=r'$z_{ij}=(x_{ij}-\mu_j)/s_j$, with $s_j^2=n^{-1}\sum_i(x_{ij}-\mu_j)^2$. Robust scaling uses $(x_{ij}-Q_{2j})/(Q_{3j}-Q_{1j})$. Row normalization is $u_i=x_i/\lVert x_i\rVert_2$ for nonzero rows.',
symbols=r'$x_{ij}$ is row i feature j, n training count, $\mu_j$ mean, $s_j$ standard deviation, $Q_{2j}$ median, $Q_{1j},Q_{3j}$ quartiles and $u_i$ a normalized row. All column statistics are fitted on training rows only.',
derive='Summing centered training values gives zero because n copies of the mean equal the original sum. Dividing squared centered values by $s^2$ makes their empirical mean square one when s is positive. This proves zero mean and unit population-style variance on fitted data, not on arbitrary future batches. For row normalization, the squared norm becomes the sum of squared coordinates divided by the original squared norm, which is one.',
numeric=r'For column $(1,3)$, mean is 2 and population standard deviation is 1, so standardized values are $(-1,1)$. For row $(3,4)$, Euclidean norm is 5 and normalized row is $(0.6,0.8)$. These are different axes and different invariants.',
code='''import numpy as np
X = np.array([[1., 10.], [3., 14.]])
mean, scale = X.mean(axis=0), X.std(axis=0, ddof=0)
Z = (X-mean)/scale
np.testing.assert_allclose(Z, [[-1., -1.], [1., 1.]])
np.testing.assert_allclose(Z.mean(axis=0), 0.)
np.testing.assert_allclose(Z.var(axis=0), 1.)
row = np.array([3., 4.])
np.testing.assert_allclose(row/np.sqrt(row@row), [.6, .8])''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler, Normalizer, RobustScaler
X = load_iris().data
scaler = StandardScaler().fit(X[:100])
np.testing.assert_allclose(scaler.transform(X[:100]).var(axis=0), 1.)
np.testing.assert_allclose(np.linalg.norm(Normalizer().transform(X), axis=1), 1.)
robust = RobustScaler().fit(X[:100])
np.testing.assert_allclose(robust.center_, np.median(X[:100], axis=0))''',
visual='Draw a stretched point cloud before and after column scaling. Separately project arrows from the origin to a unit circle to show row normalization; points with different magnitude but the same direction collapse together.',
assumptions='Feature scales must be positive for manual division. Normalization requires nonzero rows. A robust summary reduces sensitivity but does not diagnose bad data or guarantee a normal distribution.',
advantages=r'Scaling can improve conditioning and align distance contributions. Fitting dense column statistics and transforming data cost $O(nd)$, with $O(d)$ fitted statistics.',
limitations='Scaling can remove meaningful magnitude or amplify near-constant noise. Robust scaling does not remove outliers. A sparse matrix can become dense if centered carelessly.',
mistakes='Do not fit a fresh scaler on test rows. Do not equate normalization with standardization. Do not claim standardized data are Gaussian; only two empirical moments were adjusted.',
comparison='Tree threshold models are often less sensitive to monotone feature scaling than distance or penalty-based models. Penalties on coefficients change meaning when feature scales change.',
exercise='Transform a new value 5 using the fitted column mean 2 and scale 1. Answer: standardized value is 3; it need not lie within the training range or have a standard-normal probability interpretation.',
math='Normalize $(0,0)$ by the displayed formula. Answer: it is undefined because the denominator is zero; define an explicit zero-row policy rather than dividing blindly.',
quiz=('Does standardization make every distribution normal?', 'Yes', 'No', 'B', 'Center and scale do not remove skewness, multimodality or heavy tails.'),
project='Compare raw, column-standardized, robust-scaled and row-normalized Iris geometries. State which information each removes and fit statistics within development training folds before evaluating any classifier.',
interview='Why can scaling affect ridge? Answer: the same coefficient penalty corresponds to different functional changes under different feature units. Why avoid centering sparse inputs? Answer: zeros become nonzero and storage may explode.',
summary='Choose the scaling axis and invariant deliberately. Fit rulers on training data and distinguish numerical conditioning from distributional assumptions.')

prep('log-box-cox-and-yeo-johnson-transformations',
intro='Power transformations change spacing along a feature axis. Logs compress multiplicative scale; Box-Cox and Yeo-Johnson choose a power parameter to adapt shape under explicit domain rules.',
objective='derive the log limit of Box-Cox and distinguish domain-safe power families',
why='A few large values can dominate squared distances and linear fits. Transforming a measurement can make multiplicative changes easier to model, but changes interpretation and does not guarantee predictive improvement.',
application='Positive concentration or size measurements often vary multiplicatively. A ratio of two corresponds to the same log difference regardless of starting scale. Zero and negative values require a different family or a justified measurement model.',
intuition='On a log ruler, equal ratios occupy equal distances. A power parameter adjusts the ruler continuously; it does not repair invalid units or make every phenomenon Gaussian.',
theory='Box-Cox requires strictly positive values and uses a logarithm at zero power. Yeo-Johnson defines separate positive and negative branches, allowing real-valued inputs. Libraries may additionally standardize the transformed values. Estimated powers are fitted state and belong inside validation folds. Transforming a target introduces an inverse-transform problem; a back-transformed conditional mean is not generally the original-scale conditional mean.',
formula=r'Box-Cox is $B_\lambda(x)=(x^\lambda-1)/\lambda$ for $\lambda\ne0$ and $\log x$ at zero. Yeo-Johnson for $x\ge0$ uses $((x+1)^\lambda-1)/\lambda$, with $\log(1+x)$ at zero. For $x<0$ it is $-((1-x)^{2-\lambda}-1)/(2-\lambda)$, with $-\log(1-x)$ at $\lambda=2$.',
symbols=r'$x$ is a scalar observation, $\lambda$ a fitted or specified power, B a transformation family and log the natural logarithm. Branch exceptions use continuous limits, not division by zero.',
derive=r'Write $x^\lambda=\exp(\lambda\log x)$. Near zero power, exponential expansion gives $1+\lambda\log x+O(\lambda^2)$. Subtract one and divide by lambda, leaving log x plus a vanishing term. This justifies the zero-power Box-Cox branch. Yeo-Johnson applies a shifted positive-base construction on either side of zero so the domain extends to all real x; substituting lambda one gives x on both branches.',
numeric=r'For positive values $(1,2,4)$, Box-Cox at power one gives $(0,1,3)$, while power zero gives $(0,\log2,2\log2)$. At power one, Yeo-Johnson returns the original value for both -2 and 2. Different branches must agree with these sanity checks.',
code='''import numpy as np
def box_cox(x, power):
    x = np.asarray(x, dtype=float)
    if np.any(x <= 0):
        raise ValueError('Box-Cox requires positive values')
    return np.log(x) if power == 0 else np.expm1(power*np.log(x))/power
x = np.array([1., 2., 4.])
np.testing.assert_allclose(box_cox(x, 1.), [0., 1., 3.])
np.testing.assert_allclose(box_cox(x, 0.), [0., np.log(2), 2*np.log(2)])
np.testing.assert_allclose(box_cox(x, 1e-7), np.log(x), atol=1e-6)''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.preprocessing import PowerTransformer
X = load_iris().data
for method in ['box-cox', 'yeo-johnson']:
    transformer = PowerTransformer(method=method).fit(X[:100])
    transformed = transformer.transform(X[100:])
    np.testing.assert_allclose(transformer.inverse_transform(transformed), X[100:], atol=1e-8)
    assert transformer.lambdas_.shape == (4,)''',
visual='Plot raw and log positions of 1, 2, 4 and 8 on number lines: raw gaps grow, log gaps are equal. Add a shape plot before and after transformation, explicitly treating normality as something to inspect rather than assume.',
assumptions='Box-Cox inputs must be positive; arbitrary shifting changes the transformation and interpretation. A fitted likelihood-based power choice makes distributional assumptions that need not match downstream prediction goals.',
advantages=r'A one-dimensional invertible monotone transform preserves order while changing spacing. Applying a fixed transform costs $O(nd)$; fitting powers adds numerical optimization work.',
limitations='Inverses can amplify extrapolation errors. Normal-looking marginals do not imply linear relationships or independent Gaussian residuals. Domain violations can occur on future rows.',
mistakes='Do not add an undocumented constant solely to pass a positivity check. Do not assume log of an average equals average log. Do not confuse a transformed-target point estimate with an unbiased original-scale mean.',
comparison='Robust scaling changes center and spread without changing relative nonlinear spacing; quantile transforms reshape an empirical distribution; power transforms supply smooth parameterized monotone families.',
exercise='Show that the log difference from 2 to 4 equals that from 4 to 8. Answer: both differences are log 2, corresponding to the same multiplicative factor.',
math='For Yeo-Johnson at lambda one, evaluate the negative branch at x equal to -2. Answer: minus the quantity $(3^1-1)$, or -2, so the identity sanity check holds.',
quiz=('Can the standard real Box-Cox transform accept zero directly?', 'Yes', 'No', 'B', 'Its specified domain is strictly positive; choose a justified alternative rather than divide or log zero.'),
project='Fit power transformations on training Iris measurements, verify held-out inverse round trips and inspect marginal skewness. Evaluate any predictive benefit in a separate pipeline comparison, not by choosing the prettiest histogram.',
interview='Why does the log appear as a limit? Answer: exponential expansion makes the numerator first-order proportional to power. Why can inverse-transforming a mean be biased? Answer: nonlinear transformations do not commute with expectation.',
summary='State the domain, derive branch limits, fit powers within training boundaries and preserve the distinction between shape transformation and predictive evidence.')

prep('binning',
intro='Binning replaces a numerical value with an interval identifier. It can express coarse nonlinear effects or domain thresholds, but discards within-bin information and introduces boundary choices.',
objective='derive interval assignment and compare equal-width with quantile bins',
why='Some relationships depend on ranges rather than exact differences. A transparent discretization can approximate such effects, but should not be selected using held-out outcomes.',
application='A flower length can be assigned to coarse ranges for a teaching classifier. Any clinically or operationally meaningful threshold would require external justification; data quantiles are not automatically meaningful cutoffs.',
intuition='Replace a ruler with labeled buckets. Values in the same bucket become indistinguishable even if they are near opposite ends; values on opposite sides of one boundary can become different despite being almost equal.',
theory='Equal-width bins divide a numerical range evenly; quantile bins aim for balanced training counts but can collapse when many values tie. Fixed domain bins are specified independently of the fitted sample. Ordinal bin codes impose an order, while one-hot bins permit separate interval effects. Missing, extreme and exactly-on-edge values need explicit conventions.',
formula=r'With ordered internal edges $b_1<\cdots<b_{K-1}$, define $z(x)=\sum_{j=1}^{K-1}\mathbf1[x\ge b_j]$. Equal-width edges use $b_j=a+j(c-a)/K$ between fitted extrema a and c.',
symbols=r'$x$ is the numerical value, K requested bin count, $b_j$ internal boundary j, z an ordinal bin index, and a,c training minimum and maximum. The greater-or-equal convention assigns an exact edge value to the higher bin.',
derive='Each crossed internal boundary increments the bin index once. Below all boundaries the count is zero; above all boundaries it is K minus one. This produces left-closed intervals under the stated edge rule. Equal-width boundaries come from dividing the training span into K identical increments. Quantile boundaries instead solve for cumulative probability levels, which need not yield distinct numeric edges with tied observations.',
numeric=r'Using internal edges 2 and 4, values $(1,2,3,4,5)$ map to $(0,1,1,2,2)$. In particular 2 enters the second bin and 4 the third. Equal-width binning of range 0 through 6 into three bins yields exactly these edges.',
code='''import numpy as np
edges = np.array([2., 4.])
x = np.array([1., 2., 3., 4., 5.])
codes = np.array([np.sum(value >= edges) for value in x])
np.testing.assert_array_equal(codes, [0, 1, 1, 2, 2])
np.testing.assert_array_equal(codes, np.searchsorted(edges, x, side='right'))
one_hot = np.eye(3)[codes]
np.testing.assert_allclose(one_hot.sum(axis=1), 1.)''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.preprocessing import KBinsDiscretizer
X = load_iris().data
binner = KBinsDiscretizer(n_bins=3, encode='ordinal', strategy='uniform').fit(X[:100])
Z = binner.transform(X[100:])
assert Z.shape == (50, 4)
assert np.all((Z >= 0) & (Z <= 2))
assert all(np.all(np.diff(edges) > 0) for edges in binner.bin_edges_)''',
visual='Mark interval edges on a number line and color each bucket. Put two close points on opposite sides of an edge and two far points inside one wide bin to reveal the induced geometry.',
assumptions='The scratch assignment assumes ordered distinct boundaries and nonmissing inputs. Bin-fitting algorithms must specify behavior for constants, ties and future out-of-range observations.',
advantages=r'Bins can represent coarse nonlinear effects and produce interpretable ranges. Binary-search assignment costs $O(\log K)$ per value; dense one-hot output costs $O(nK)$ space.',
limitations='Within-bin information is irreversibly lost. Hard edges create discontinuities. Quantile balancing depends on the training distribution and can change under drift.',
mistakes='Do not use test quantiles to fit edges. Do not silently change edge inclusion rules between implementations. Do not assume K requested bins always yields K distinct intervals.',
comparison='Splines provide smoother nonlinear basis functions; trees learn threshold splits using targets; fixed bins are simpler but require manually or empirically selected boundaries.',
exercise='Assign values exactly 2 and 4 using a lower-bin edge convention instead. Answer: they move to codes 0 and 1. Document why results differ rather than calling one implementation wrong.',
math='Divide training span 2 to 14 into four equal-width bins. Answer: width is 3 and internal edges are 5, 8 and 11.',
quiz=('Does binning preserve all numeric information?', 'Yes', 'No', 'B', 'Every pair inside the same interval shares a code regardless of its original separation.'),
project='Compare fixed-width and training-quantile Iris bins, including repeated values and extreme held-out inputs. Record actual edge arrays and output dimensions, then evaluate any prediction effect inside cross-validation.',
interview='Why can quantile bins collapse? Answer: several quantile levels may correspond to the same repeated value. How does one-hot binning differ from numeric codes? Answer: it permits independent interval coefficients rather than a linear effect of code.',
summary='Binning is a lossy representation with explicit boundary semantics. Fit edges on training data and evaluate the induced geometry, not only count balance.')

prep('feature-creation-selection-and-extraction',
intro='Feature creation constructs new quantities, selection retains a subset of existing ones, and extraction mixes inputs into new coordinates. Each changes what a model can express or observe.',
objective='distinguish the three operations with explicit matrix maps and identify supervised-selection leakage',
why='Adding, removing and combining columns are different interventions. A smaller feature count does not automatically mean less information leakage or better generalization.',
application='A ratio of flower measurements is an engineered feature; retaining only length columns is selection; projecting all measurements onto a principal axis is extraction. Each needs its own fit and interpretation policy.',
intuition='Creation writes new columns, selection chooses columns, extraction changes the coordinate system. The operations can be combined, but their effects should remain traceable.',
theory='Selection can be filter-based, wrapper-based or embedded in fitting. Supervised filters use labels and must be refit within training folds. Unsupervised variance filters can still leak distributional information if fitted globally. Extraction may preserve or discard dimensions; an invertible basis change can preserve all information while making coordinate interpretation harder.',
formula=r'Creation may map $x\mapsto(x_1,x_2,x_1x_2)$. Selection is $z=x_S$ for index subset S. Linear extraction is $z=W^Tx$. A variance filter retains j when $n^{-1}\sum_i(x_{ij}-\mu_j)^2>\tau$.',
symbols=r'$x$ is an input feature vector, $x_j$ coordinate j, S selected indices, W projection matrix, z new representation, n training count, $\mu_j$ training mean and $\tau$ a chosen variance threshold.',
derive='Selecting coordinates is multiplication by columns of the identity, so each output corresponds to one original feature. A general projection W can mix several inputs into every output. If W has fewer columns than the input dimension, it necessarily loses some input directions. Creation can expand the representation with nonlinear terms that a linear model could not previously express. None of these facts says whether lost or added directions matter for the target.',
numeric=r'For $(2,3)$, an interaction feature is 6, selecting the second coordinate gives 3, and projection onto unit direction $(1,1)$ gives $5/\sqrt2$. The three outputs have different meanings even if all are stored as numbers.',
code='''import numpy as np
x = np.array([2., 3.])
created = np.array([x[0], x[1], x[0]*x[1]])
selected = x[[1]]
extracted = x @ (np.ones(2)/np.sqrt(2))
np.testing.assert_allclose(created, [2., 3., 6.])
np.testing.assert_allclose(selected, [3.])
np.testing.assert_allclose(extracted, 5/np.sqrt(2))''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.feature_selection import VarianceThreshold
X = np.column_stack([load_iris().data, np.ones(150)])
selector = VarianceThreshold(threshold=0.).fit(X[:100])
Z = selector.transform(X[100:])
assert Z.shape == (50, 4)
np.testing.assert_array_equal(selector.get_support(), [True, True, True, True, False])''',
visual='Draw three arrows from a labeled feature table: append an interaction column, cross out unwanted columns, and rotate axes into a smaller coordinate plot. Keep original feature names attached to selection outputs.',
assumptions='Created formulas require valid domains and units. Projection losses depend on rank. A variance threshold is a descriptive rule, not proof that a retained feature predicts a label.',
advantages=r'Selection can reduce measurement cost; extraction can compress correlated inputs; creation can expose useful nonlinear relationships. Dense projection costs $O(ndk)$ for d inputs and k outputs.',
limitations='Selection can be unstable among correlated alternatives. Extraction reduces interpretability and may discard low-variance predictive directions. Creation can increase complexity and overfitting.',
mistakes='Do not select features using the full dataset before cross-validation. Do not interpret large variance as causal importance. Do not generate ratios with undefined denominators without a policy.',
comparison='PCA is unsupervised variance-based extraction; supervised selection uses a label criterion; lasso performs selection through a fitting penalty. Their objectives need not choose the same information.',
exercise='Add a constant feature to the worked vector dataset and apply a zero-variance filter. Answer: the constant is removed under the strict positive-variance rule; document that it could duplicate an intercept.',
math='Can a linear extraction from four dimensions to two have a two-sided inverse? Answer: no, rank is at most two and some input directions are lost.',
quiz=('Does selecting columns create mixed new coordinates?', 'Yes', 'No, extraction can do that', 'B', 'Selection retains original coordinates; extraction forms new combinations.'),
project='Build three Iris representations with explicit provenance: an engineered ratio, a selected subset and a projection. Compare schema, units and training-fold fitting requirements before running any model comparison.',
interview='Why can low-variance features matter? Answer: small variation can still align strongly with the target. Why nest feature selection? Answer: selecting with held-out labels adapts the representation to evaluation noise.',
summary='Name the representation operation precisely, trace its information loss or expansion and fit every data-dependent choice inside evaluation boundaries.')

prep('polynomial-and-interaction-features',
intro='Polynomial features allow a linear-in-parameters estimator to express nonlinear relationships in the original inputs. Interactions model effects that depend jointly on more than one feature.',
objective='enumerate quadratic monomials and derive their parameter interpretation',
why='A straight-line effect may be inadequate even when a transparent linear fitting procedure is desirable. Basis expansion separates representation choice from coefficient estimation.',
application='One flower measurement may influence a prediction differently depending on another. An interaction term permits that dependency without claiming a causal effect.',
intuition='Give a linear model new columns such as squares and products. The model is still a weighted sum of its supplied columns, but those columns curve and interact in the original measurement space.',
theory='Polynomial regression is linear in fitted coefficients even when nonlinear in inputs. For p variables and maximum total degree d, including a constant yields a binomial-coefficient number of monomials. Interactions-only expansion excludes repeated powers but can still create many columns. Scaling and regularization matter because high powers amplify magnitude and conditioning problems.',
formula=r'$f(x)=\beta_0+\beta_1x_1+\beta_2x_2+\beta_{11}x_1^2+\beta_{12}x_1x_2+\beta_{22}x_2^2$. With p inputs, monomial count through degree d is $\binom{p+d}{d}$ including the constant.',
symbols=r'$x_1,x_2$ are inputs, $\beta$ fitted coefficients, p feature count and d maximum total degree. A subscript 12 labels the interaction coefficient, not a derivative or observation index.',
derive=r'Each quadratic monomial comes from choosing zero, one or two feature factors without order. For two inputs the list is $1,x_1,x_2,x_1^2,x_1x_2,x_2^2$, six columns. More generally, assign nonnegative exponents whose sum is at most d; introducing a slack exponent turns this into a stars-and-bars count of $\binom{p+d}{d}$. Differentiating the predictor with respect to $x_1$ gives $\beta_1+2\beta_{11}x_1+\beta_{12}x_2$, showing how the other feature changes its local effect.',
numeric=r'At input $(2,3)$, the nonconstant quadratic features are $(2,3,4,6,9)$. If only the interaction coefficient is one and every other coefficient zero, the prediction is 6. The same interaction term changes by 3 per small unit of the first input at this point.',
code='''import numpy as np
from itertools import combinations_with_replacement
x = np.array([2., 3.])
features = []
for degree in [1, 2]:
    for indices in combinations_with_replacement(range(len(x)), degree):
        features.append(np.prod(x[list(indices)]))
np.testing.assert_allclose(features, [2., 3., 4., 6., 9.])
assert len(features) == 5''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.preprocessing import PolynomialFeatures
X = load_iris().data
transformer = PolynomialFeatures(degree=2, include_bias=False).fit(X[:100])
Z = transformer.transform(X[100:])
assert Z.shape == (50, 14)
np.testing.assert_allclose(transformer.transform([[2., 3., 1., 1.]])[0, :4], [2., 3., 1., 1.])
assert transformer.powers_.shape == (14, 4)''',
visual='Draw a straight line in a feature space with coordinates x and x squared, then map its predictions back to a curved graph in the original x axis. For an interaction, draw different slopes of one feature at several fixed values of the other.',
assumptions='Inputs must have meaningful units and finite magnitudes. The chosen degree specifies a function family, not a guarantee that the real relationship is polynomial.',
advantages=r'Basis expansion reuses linear solvers and makes terms explicit. With q expanded columns, constructing dense output needs $O(nq)$ storage and at least that order of work.',
limitations='Feature count grows combinatorially. High-degree extrapolation can be extreme and matrices ill-conditioned. Correlated monomials complicate individual coefficient interpretation.',
mistakes='Do not call a model nonlinear in parameters merely because inputs are squared. Do not include duplicate intercept columns unnecessarily. Do not choose degree using a final test score.',
comparison='Splines provide piecewise smooth bases with more local control; trees learn discontinuous partitions; kernels can represent feature spaces implicitly. Global polynomial terms affect the whole input range.',
exercise='Generate interaction-only quadratic features for $(2,3)$. Answer: retain $(2,3,6)$ when excluding the constant and repeated powers. Compare with all five nonconstant quadratic terms.',
math='For p equal to 3 and d equal to 2, how many features including a constant? Answer: choose 2 from 5, giving 10; excluding the constant gives 9.',
quiz=('Is quadratic regression linear in its coefficients?', 'Yes', 'No', 'A', 'The supplied basis columns are nonlinear in inputs, but prediction remains a linear combination of coefficients.'),
project='Create a training-only polynomial Iris regression pipeline with feature names, scaling and regularization. Inspect expanded dimension and conditioning before comparing validation loss; keep extrapolation plots within clearly marked ranges.',
interview='What does an interaction coefficient mean? Answer: the local effect of one input depends on another, conditional on the rest of the basis. Why penalize polynomial coefficients? Answer: expanded correlated features can produce unstable high-variance fits.',
summary='Polynomial terms expand representation, not parameter nonlinearity. Count the columns, inspect scale and validate complexity without test leakage.')

prep('scikit-learn-pipelines',
intro='A pipeline packages fitted transformations and an estimator into one learning procedure. Its main statistical value is that validation can refit every data-dependent step on the correct training rows.',
objective='derive training-only transformation flow and verify fold-specific fitted statistics',
why='Correct preprocessing code can still leak if run before a split. A pipeline makes its fit boundary explicit and supports consistent inference with frozen fitted state.',
application='An Iris classifier can impute, scale, select features and fit a predictor within each fold. Target encoding needs its own inner cross-fitting, while the outer pipeline must still exclude outer validation labels.',
intuition='Treat preprocessing as part of the model rather than a spreadsheet cleanup done once for everybody. Each validation experiment receives a fresh copy of the entire fitting recipe.',
theory='During fit, intermediate steps learn on training data and transform it before the final estimator fits. During prediction, fitted transforms apply without refitting. Cross-validation clones and fits the complete pipeline for each fold. Parameters use step-name namespaces for tuning. A pipeline cannot repair a leak already present in a raw feature or an inappropriate row split.',
formula=r'For training indices T, fit $\hat\phi_T=\operatorname{fitTransform}(X_T)$ and $\hat\theta_T=\operatorname{fit}(\hat\phi_T(X_T),y_T)$. Predict held-out V with $f_{\hat\theta_T}(\hat\phi_T(X_V))$, never a transformation fitted on V.',
symbols=r'$X_T,y_T$ are training features and targets, V validation indices, $\hat\phi_T$ fitted preprocessing map and $\hat\theta_T$ estimator state. The fitTransform notation denotes learning the transformation; its subsequent application uses the frozen fitted map.',
derive='A fitted scaler mean is the training feature sum divided by training count. Including validation rows changes that mean, so the predictor now depends on validation inputs even if labels were excluded. Nesting the scaler inside a pipeline lets the cross-validation routine pass only training rows to its fit call. The estimator then sees training-transformed rows and predictions apply the same map to validation. This argument extends to imputation, projection and supervised selection, with appropriate nested fitting for target-derived transforms.',
numeric=r'Training features $(0,2)$ have mean 1 and scale 1; labels $(0,2)$ have mean 1. A centered regression has slope 1. A test input 100 transforms to 99, and prediction is $1+99=100$. Refitting a test-batch mean of 100 would transform it to zero and incorrectly predict 1.',
code='''import numpy as np
train = np.array([0., 2.])
y = np.array([0., 2.])
mean, scale = train.mean(), train.std()
Z = (train-mean)/scale
intercept = y.mean()
w = (Z@(y-intercept))/(Z@Z)
test = np.array([100.])
prediction = intercept+w*(test-mean)/scale
np.testing.assert_allclose(prediction, [100.])
assert mean == 1. and w == 1.''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate
X, y = load_iris(return_X_y=True)
folds = list(StratifiedKFold(3, shuffle=True, random_state=7).split(X, y))
pipeline = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
result = cross_validate(pipeline, X, y, cv=folds, return_estimator=True)
for fitted, (train, valid) in zip(result['estimator'], folds):
    np.testing.assert_allclose(fitted[0].mean_, X[train].mean(axis=0))
    assert set(train).isdisjoint(valid)''',
visual='Draw three validation folds, each with its own fitted scaler and estimator. A held-out box enters only transform and predict arrows. Cross out a single globally fitted scaler feeding every fold.',
assumptions='Steps implement appropriate fit/transform contracts. The splitter must reflect time, groups and deployment. A correct pipeline cannot make unavailable-at-inference features valid.',
advantages=r'Pipelines improve reproducibility, fold isolation and consistent inference. Their cost is the sum of step costs per fit, multiplied by validation folds and tuning candidates.',
limitations='Complex step combinations need schema and sparse/dense compatibility checks. Caching can reduce repeated work but must not change fitting semantics. Transformed feature interpretation may require explicit names.',
mistakes='Do not call a transformer’s fit on held-out rows before predict. Do not perform label-based selection outside the pipeline. Do not assume a pipeline prevents entity leakage in a row-random split.',
comparison='ColumnTransformer applies different recipes to feature subsets; Pipeline composes stages sequentially; nested validation evaluates a complete hyperparameter-selection process rather than one fixed fit.',
exercise='Inspect each returned fold estimator’s scaler mean. Answer: it must equal the mean of that fold’s training indices, not the overall feature mean. The provided library check verifies this directly.',
math='Why does separate fitting on the test batch change the toy prediction to 1? Answer: its own mean becomes 100, so the standardized value becomes zero and only the learned intercept remains.',
quiz=('Can a pipeline repair a feature containing future target information?', 'Yes', 'No', 'B', 'It controls fitting boundaries but cannot redefine what information is available at prediction time.'),
project='Build a mixed-feature pipeline with imputation, encoding and a classifier. Audit fold-specific state, unknown categories and saved inference behavior. Use appropriate group or chronological splits if the simulated application requires them.',
interview='Why tune pipeline step parameters together? Answer: representations and estimators interact, and validation must evaluate the complete procedure. What does cloning accomplish? Answer: each fold starts with independent unfitted state.',
summary='Fit the entire recipe inside each training boundary. Apply frozen transforms consistently and audit both raw-feature provenance and split design.')

if __name__ == '__main__':
    publish(RECORDS[START:])
