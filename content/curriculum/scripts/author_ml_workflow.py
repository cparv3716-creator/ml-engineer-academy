"""Six task, estimation and evaluation foundations."""
from author_ml_paradigms import ml
from author_math_linear import RECORDS
from math_ml_publication import publish

START = len(RECORDS)

ml('regression-classification-and-clustering',
intro=r'Regression predicts a numerical quantity, classification predicts a defined category or its probability, and clustering organizes unlabeled observations by a structural criterion. Numeric storage alone does not identify the task.',
objective=r'derive constant baselines for regression and classification and distinguish them from clustering',
why=r'A model can optimize a perfectly implemented objective for the wrong task. Correct task framing precedes selecting an estimator or reporting a metric.',
application=r'Iris measurements can support regression of a length, classification of species, or unlabeled geometry exploration. The same feature table supports different questions with different evidence requirements.',
intuition=r'Regression asks how much, classification asks which defined category, and clustering asks which observations look similar under a chosen representation. A class code of 2 is a name, not twice class 1.',
theory=r'Regression targets usually have meaningful numerical distances. Classification categories can be nominal, ordinal or multilabel; encoding them as integers does not create Euclidean distances. Clusters have arbitrary identifiers and need not match categories. Probabilistic classification and thresholded decisions are separate steps. A numeric target such as a postal code can still be categorical.',
formula=r'Regression squared risk for constant c is $n^{-1}\sum_i(y_i-c)^2$. Classification constant-label error is $1-n_c/n$, minimized by a modal class. A probability baseline is $q_c=n_c/n$. Clustering instead minimizes a label-free criterion such as $\sum_i\lVert x_i-\mu_{z_i}\rVert^2$.',
symbols=r'$y_i$ is target i, c either a numerical constant or a class index as indicated, $n_c$ count in class c, n total rows, $q_c$ a class probability, $x_i$ an input, $\mu_j$ a cluster center and $z_i$ its cluster assignment.',
derive=r'For regression, differentiating mean squared loss gives twice c minus twice the target mean, so the mean is optimal. For constant classification, the number correct equals the chosen class count; maximizing it selects a modal class. For probability log loss, constrain probabilities to sum to one with a Lagrange multiplier. Differentiating negative class-count times log probability gives $-n_c/q_c+\lambda=0$. Summing the resulting probabilities shows lambda equals n, giving empirical class frequencies.',
numeric=r'Numerical targets $(1,2,6)$ have squared-loss baseline 3. Categorical labels $(0,0,1,2)$ have modal baseline 0, classification error one half, and prior probabilities $(0.5,0.25,0.25)$. Taking their mean code, 0.75, is not a valid named category and depends on arbitrary encoding.',
code='''import numpy as np
y_num = np.array([1., 2., 6.])
assert y_num.mean() == 3.
y_cat = np.array([0, 0, 1, 2])
counts = np.bincount(y_cat, minlength=3)
prior = counts/counts.sum()
np.testing.assert_allclose(prior, [.5, .25, .25])
assert counts.argmax() == 0
assert np.mean(y_cat != counts.argmax()) == .5''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.dummy import DummyRegressor, DummyClassifier
X, y = load_iris(return_X_y=True)
reg = DummyRegressor(strategy='mean').fit(X[:, :3], X[:, 3])
np.testing.assert_allclose(reg.predict(X[:2, :3]), X[:, 3].mean())
clf = DummyClassifier(strategy='prior').fit(X, y)
np.testing.assert_allclose(clf.predict_proba(X[:2]), np.full((2, 3), 1/3))''',
output=r'The examples validate different constant estimators for different targets. These fitted training baselines do not establish performance on an independent population. No clustering quality claim is inferred from species annotations.',
visual=r'Draw three outputs beside one feature table: a number line for regression, labeled bins for classification, and unlabeled spatial groups for clustering. Keep class IDs and cluster IDs visibly separate.',
practice=r'Write target semantics and decision costs before encoding values. Select metrics that reflect the task, then compare against a baseline fitted on training data only. If thresholds or classes change, the evaluation question changes too.',
assumptions=r'The regression derivation uses finite squared targets. Class-prior estimates require observed categories and do not guarantee deployment prevalence. Clustering assumes the chosen geometric criterion is useful.',
advantages=r'Task-specific baselines expose whether a complex model adds value. Counting labels or computing a mean costs $O(n)$ and gives a strong diagnostic before expensive fitting.',
limitations=r'Broad task labels hide important differences such as ordinal targets, multilabel outputs and censored times. Numeric error can be meaningless for nominal codes.',
mistakes=r'Do not regress nominal class IDs just because they are integers. Do not interpret cluster numbering as class numbering. Do not equate accurate labels with calibrated probabilities.',
comparison=r'Classification with a probability output permits cost-sensitive decisions; hard classification hides confidence. Regression intervals and classification probabilities describe uncertainty in different target spaces.',
exercise=r'Relabel categories by swapping codes 0 and 2. Answer: the modal category identity remains the same after mapping back, but the arithmetic mean code changes; this exposes why numeric-code regression is inappropriate.',
math=r'For class counts $(6,3,1)$, find the constant accuracy and prior vector. Answer: choose the first class, accuracy 0.6 and priors $(0.6,0.3,0.1)$.',
quiz=('Does an integer-valued target necessarily define regression?', 'Yes', 'No', 'B', 'Integers may be arbitrary names for categories rather than quantities with numerical distance.'),
project='Specify three distinct Iris studies: predict one measurement, predict species, explore unlabeled groups. Give each its own objective, baseline and evaluation plan without treating them as interchangeable benchmarks.',
interview=r'When is ordinal prediction different from nominal classification? Answer: an order exists but category gaps need not be equal. Why are cluster IDs arbitrary? Answer: permuting cluster names does not alter the partition.',
summary=r'Target meaning defines the task; storage dtype does not. Derive an appropriate baseline and use metrics aligned with the intended decision.')

ml('features-labels-parameters-and-hyperparameters',
intro=r'Features are information supplied for prediction, labels define desired outputs, parameters are learned during fitting, and hyperparameters configure the fitting procedure or model family. Their roles depend on the level of optimization being discussed.',
objective=r'separate data roles from fitted quantities and derive a one-feature least-squares parameter',
why=r'Confusing these categories leads to leakage, invalid tuning and poorly reproducible models. Every data-dependent choice belongs somewhere in the training and evaluation process.',
application=r'A ridge model learns coefficients and possibly an intercept, while a regularization strength is selected through validation. A scaler learns means and scales as fitted state even though it is not the final predictor.',
intuition=r'Features and labels are the examples; parameters are what fitting writes into the model; hyperparameters describe the fitting recipe. Validation can choose the recipe but is then part of development.',
theory=r'A parameter is not necessarily a user-facing setting. Preprocessing statistics, selected vocabulary and learned components are also fitted quantities. Hyperparameters may themselves be optimized by a search algorithm, but remain outside the inner estimator’s fitting objective. Test data must not configure either level. A label becomes leakage if copied into a feature unavailable at prediction time.',
formula=r'For no-intercept regression, $\hat w=\arg\min_w\sum_i(y_i-wx_i)^2=\sum_ix_iy_i/\sum_ix_i^2$ when the denominator is positive. Ridge adds $\alpha w^2$, giving denominator $\sum_ix_i^2+\alpha$.',
symbols=r'$x_i$ is a scalar feature, $y_i$ a target, w a fitted coefficient, n the number of pairs, the hat an estimated value and $\alpha$ a nonnegative regularization hyperparameter. The formula intentionally excludes an intercept.',
derive=r'Expand the objective into $\sum_i y_i^2-2w\sum_i x_iy_i+w^2\sum_i x_i^2$. Differentiating gives $-2\sum_i x_iy_i+2w\sum_i x_i^2$. Set it to zero and divide by the positive feature-square sum. Adding the ridge penalty adds $2\alpha w$ to the derivative, increasing the denominator. The data fit w; an external validation procedure chooses alpha. Including an intercept changes the equations and centering treatment.',
numeric=r'For features $(1,2)$ and labels $(2,4)$, the numerator is $2+8=10$ and denominator is $1+4=5$, so w is 2. With ridge alpha 5, w becomes 1. The labels and features have not changed; the training objective has.',
code='''import numpy as np
x, y = np.array([1., 2.]), np.array([2., 4.])
numerator, denominator = x@y, x@x
assert numerator == 10. and denominator == 5.
w = numerator/denominator
ridge_w = numerator/(denominator+5.)
assert w == 2. and ridge_w == 1.
np.testing.assert_allclose(w*x, y)''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
X = load_iris().data
model = make_pipeline(StandardScaler(), Ridge(alpha=2.)).fit(X[:, :3], X[:, 3])
assert model[-1].alpha == 2.
assert model[-1].coef_.shape == (3,)
np.testing.assert_allclose(model[0].mean_, X[:, :3].mean(axis=0))''',
output=r'The scratch parameters follow exact arithmetic. The library exposes alpha as configured state and coefficients and scaler means as fitted state. This example fits descriptively and does not perform or claim hyperparameter selection.',
visual=r'Draw an inner loop fitting parameters from training data and an outer loop selecting hyperparameters from validation scores. Keep the final test box outside both loops.',
practice=r'Store feature names/order, transformation state, estimator parameters and hyperparameters with the artifact. Record units and which values are available when predictions are made. Treat preprocessing as part of the fitted model.',
assumptions=r'The scratch fit has a nonzero scalar feature-square sum and no intercept. Features and targets are paired correctly; the real pipeline’s statistical validity still depends on its data collection.',
advantages=r'Clear role separation makes experiments reproducible and catches target leakage. The scalar coefficient requires $O(n)$ work; general fitting complexity depends on estimator and feature count.',
limitations=r'The parameter/hyperparameter distinction is relative to a procedure, not an immutable property of a number. Automated model selection can overfit validation data just as coefficients can overfit training data.',
mistakes=r'Do not assume preprocessing statistics are harmless constants. Do not repeatedly tune using final test scores. Do not allow target availability after the prediction time to redefine a valid feature.',
comparison=r'Model parameters are estimated within a fit; hyperparameters configure that fit. Metadata such as a feature’s unit is neither a learned coefficient nor a tuning setting, but is equally essential for correct use.',
exercise=r'Add a zero-valued feature vector to the scratch solver. Answer: without ridge, the denominator is zero and the slope is unidentifiable; reject or specify a convention. With positive alpha, the unique penalized slope is zero.',
math=r'Compute the ridge coefficient for the worked data at alpha 1. Answer: $10/(5+1)=5/3$. Larger alpha shrinks magnitude under this objective convention.',
quiz=('Are fitted scaler means learned state?', 'Yes', 'No, only final-model coefficients are learned', 'A', 'They depend on training rows and must be frozen for evaluation and inference.'),
project='Audit an Iris pipeline artifact by listing raw feature schema, fitted scaler arrays, model coefficients and configured alpha. Specify how each item is reproduced without using held-out targets.',
interview=r'Can a hyperparameter be learned? Answer: an outer procedure can select it, but that selection consumes validation information. Why preserve feature order? Answer: a correct coefficient vector applied to permuted columns produces wrong predictions.',
summary=r'Track examples, fitted state and fitting configuration separately. All data-dependent choices must respect the evaluation boundary.')

ml('training-validation-and-testing',
intro=r'Training estimates model state, validation guides development choices, and testing evaluates the frozen procedure. These roles describe information flow, not merely three filenames.',
objective=r'derive why frozen-model test loss estimates risk and why selection on test loss invalidates that role',
why=r'A model optimized on the same outcomes used to report its success can exploit accidental patterns. Separate evaluation supplies information not already consumed by fitting and selection.',
application=r'A model may learn coefficients on training flowers, choose regularization on validation flowers and report one final score on untouched test flowers. Repeated observations from one entity require group-aware separation.',
intuition=r'Training is practice, validation is rehearsal used to change the method, and testing is the final unseen assessment. Looking at answers before the assessment changes what is being measured.',
theory=r'Conditional on a frozen model, iid relevant test losses average to its population risk in expectation. Once test outcomes choose among candidates, the chosen result is an optimistically selected statistic. Stratification helps class balance but does not address entity dependence, time leakage or population mismatch. Fit preprocessing and resampling only inside the training side of each split.',
formula=r'$\hat R_{test}(f)=m^{-1}\sum_{i=1}^m\ell(f(x_i),y_i)$ and $E[\hat R_{test}(f)\mid f]=R(f)$ under independence. Selection obeys $E[\min_j\hat R_j]\le\min_jE[\hat R_j]$, exposing optimism from choosing the best observed score.',
symbols=r'$f$ is a frozen predictor, m test count, $\ell$ loss, R population risk, j candidate index and hats finite-data estimates. The conditional expectation fixes the model and averages over new test samples.',
derive=r'For a fixed f, each independent test example has expected loss R(f). Linearity of expectation gives the same expectation for their mean. For selection, the minimum realized estimate is no larger than any candidate’s estimate. Taking expectations preserves each inequality, giving the displayed bound. Strict optimism can arise when noisy estimates fluctuate differently across candidates. The solution is to evaluate the selected procedure on information not used to select it.',
numeric=r'Train values $(0,2)$ have mean 1. A test value 100 must be transformed using mean 1, giving 99 if only centering. Fitting a mean on all three values gives 34 and changes the training transformation as well: held-out information has entered the model.',
code='''import numpy as np
rng = np.random.default_rng(7)
indices = rng.permutation(20)
train, validation, test = indices[:12], indices[12:16], indices[16:]
assert len(set(train)&set(validation)) == 0
assert len(set(train)&set(test)) == 0
assert len(set(validation)&set(test)) == 0
assert set(np.concatenate([train, validation, test])) == set(range(20))
assert np.mean([0., 2.]) == 1.
assert np.mean([0., 2., 100.]) == 34.''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
X, y = load_iris(return_X_y=True)
train, test = train_test_split(np.arange(len(X)), test_size=.2, stratify=y, random_state=7)
scaler = StandardScaler().fit(X[train])
np.testing.assert_allclose(scaler.mean_, X[train].mean(axis=0))
assert set(train).isdisjoint(test)
assert scaler.transform(X[test]).shape == (30, 4)''',
output=r'The scratch partition checks disjointness and full coverage. The library fits preprocessing on training rows only and transforms test rows afterward. It does not report an invented model score or tune on test outcomes.',
visual=r'Draw three boxes with arrows from training into fitted state, validation into model choice, and frozen state into test scoring. A red backward arrow from test scores to tuning depicts contamination.',
practice=r'Choose random, group or chronological separation according to deployment. Keep a split manifest and data version. After extensive iteration, obtain a fresh external evaluation rather than repeatedly treating a familiar test set as unseen.',
assumptions=r'The risk identity assumes test rows are independent of fitting and representative of the target distribution. It says nothing about a shifted or biased evaluation sample.',
advantages=r'Information separation makes reported quality interpretable. A random permutation and split require $O(n)$ work; the main cost is reserving limited labeled data for evaluation.',
limitations=r'Small test sets give noisy estimates. Stratification cannot fix distribution shift. Multiple public leaderboard submissions can indirectly overfit a nominal test set.',
mistakes=r'Do not split after computing whole-dataset statistics. Do not put future observations before past training data in a forecasting study. Do not treat duplicate records across splits as independent examples.',
comparison=r'Cross-validation reuses development rows through several train-validation splits. Nested cross-validation adds an outer assessment for the complete selection procedure. Neither licenses peeking at a final test set.',
exercise=r'Add entity IDs with two rows per person and check a row-random split. Answer: some people may occur on both sides; use a group split and assert disjoint entity sets instead.',
math=r'Two candidate risk estimates are 0.2 and 0.4 on one draw and reversed on another. What is the mean selected minimum? Answer: 0.2, while each candidate’s mean is 0.3; selection alone created 0.1 apparent improvement.',
quiz=('May test labels choose a preprocessing method while the same test score remains an untouched estimate?', 'Yes', 'No', 'B', 'That choice makes the test part of model development.'),
project='Create an Iris split ledger with indices, seed, class counts and transformation fit provenance. Add tests for row disjointness and a separate example demonstrating group leakage.',
interview=r'Why can validation be overfit? Answer: repeated choices adapt to its noise. What does a final test estimate? Answer: performance of the frozen data-processing and selection outcome under the evaluation sampling assumptions.',
summary=r'Define roles through information flow. Freeze the whole pipeline before testing and match split structure to deployment.')

ml('generalization-overfitting-and-underfitting',
intro=r'Generalization concerns predictions beyond the fitted observations. Underfitting reflects an inadequate learned relationship; overfitting reflects sensitivity to training-specific details that does not transfer.',
objective=r'construct predictors with equal training fit but different unseen behavior and interpret learning curves',
why=r'Training error alone cannot determine which function will work on new inputs. Model family, data, fitting and evaluation must be considered together.',
application=r'A flexible measurement regression can interpolate a small set of flowers while making implausible predictions between or beyond them. More capacity does not identify which interpolation is biologically useful.',
intuition=r'Several curves can pass through the same points. The observations constrain those locations, not every possible location. Assumptions and additional data determine how to extend the curve.',
theory=r'A large train-validation gap can indicate overfitting, but distribution shift or leakage can produce other patterns. High error on both can indicate underfitting, poor optimization, label noise or unsuitable features. Diagnose rather than treating a curve pattern as a proof. Interpolation is not universally bad; its consequences depend on the estimator and data-generating setting.',
formula=r'For training locations $-1,0,1$, let $f(x)=x^2$ and $g(x)=x^2+10x(x^2-1)$. They agree on every training location because the added factor is zero there. Generalization depends on $E[(Y-f(X))^2]$, not just the training sum.',
symbols=r'$x$ is a scalar input, f and g candidate functions, X a new random input, Y its target and E the target-distribution expectation. The constant 10 controls an added flexible component invisible at the chosen training points.',
derive=r'At each training location, one factor of $x(x-1)(x+1)$ is zero. Therefore adding any multiple of this product leaves the training predictions unchanged. At an unseen location the product need not vanish. If the true noiseless relationship is the square, the added term becomes prediction error. Squaring it gives a positive loss away from its roots. This constructive counterexample proves that equal training loss cannot identify equal out-of-sample behavior.',
numeric=r'At x equal to 0.5, f is 0.25. The extra term is $10(0.5)(-0.75)=-3.75$, so g is -3.5. Under the stated noiseless target, squared error of g is $(-3.75)^2=14.0625$, while f has zero. These are exact constructed values, not empirical performance benchmarks.',
code='''import numpy as np
def f(x):
    return np.asarray(x)**2
def g(x):
    x = np.asarray(x)
    return x*x+10*x*(x*x-1)
train = np.array([-1., 0., 1.])
np.testing.assert_allclose(f(train), g(train))
assert f(.5) == .25 and g(.5) == -3.5
assert (g(.5)-f(.5))**2 == 14.0625''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split
X = load_iris().data
tr, te = train_test_split(np.arange(len(X)), test_size=.3, random_state=7)
for degree in [1, 5]:
    model = make_pipeline(PolynomialFeatures(degree, include_bias=False), LinearRegression())
    model.fit(X[tr, :1], X[tr, 3])
    loss = np.mean((model.predict(X[te, :1])-X[te, 3])**2)
    assert np.isfinite(loss) and loss >= 0''',
output=r'The first block verifies a mathematical non-identifiability example. The second computes real held-out errors without assuming which degree wins or promising a score. Repeated use of that test split for degree selection would change its evaluation role.',
visual=r'Draw the three training points and both candidate curves between them. Mark x equal to one half, where predictions diverge. Learning-curve sketches should show both sample count and error axes, not just an unlabeled train-test gap.',
practice=r'Inspect learning curves, feature availability, optimizer convergence and data shifts together. Compare simpler baselines and obtain new data when uncertainty comes from insufficient coverage rather than only changing algorithms.',
assumptions=r'The exact example declares the noiseless target to be a square. Real-world generalization requires a sampling model, relevant evaluation data and a fixed development procedure.',
advantages=r'Constructive counterexamples clarify why independent evaluation is needed. The toy polynomial costs constant arithmetic per scalar; general polynomial feature count can grow combinatorially with feature dimension.',
limitations=r'A single split is noisy and may not represent deployment. More regularization can worsen an already biased model. Error gaps alone do not identify a unique cause.',
mistakes=r'Do not call every low training error overfitting. Do not diagnose underfitting without checking optimization and target quality. Do not repeatedly choose complexity using final test outcomes.',
comparison=r'Regularization constrains solutions; early stopping constrains optimization trajectory; more representative data constrain the function through observations. They address related but distinct causes of poor generalization.',
exercise=r'Replace coefficient 10 by a parameter a. Answer: unseen error at one half is $(-3a/8)^2$, while all training predictions remain identical for every a.',
math=r'What does the constant baseline predict for square targets $(1,0,1)$? Answer: $2/3$, with empirical squared loss $2/9$. It cannot reproduce all three targets because its family is too restrictive.',
quiz=('Do equal training errors imply equal test errors?', 'Yes', 'No', 'B', 'The constructed functions agree at training points but differ elsewhere.'),
project='Plot real training and held-out error against polynomial degree on a fixed Iris measurement task. Document this as development data, then design a fresh final evaluation rather than claiming the best observed degree is unbiased.',
interview=r'Can more data fix model bias? Answer: it may reveal the bias but a restrictive family may still fail. Why can train-validation gaps mislead? Answer: sampling mismatch and evaluation noise can change them independently of fitting sensitivity.',
summary=r'Training fit constrains observed locations. Evaluate unseen behavior under explicit assumptions and diagnose capacity, optimization and data issues separately.')

ml('bias-variance-trade-off-and-regularization',
intro=r'The bias-variance decomposition explains expected squared prediction error across repeated training datasets. Regularization changes the fitting procedure and can trade systematic shrinkage against sensitivity to training noise.',
objective=r'derive the squared-error decomposition and a ridge shrinkage solution',
why=r'A flexible procedure may vary sharply with the training sample, while a rigid one may consistently miss the relationship. Expected error contains both effects and irreducible outcome variation.',
application=r'Correlated measurements can yield unstable regression coefficients. Ridge penalizes coefficient magnitude and can reduce variance, but may increase bias and does not always improve prediction.',
intuition=r'Imagine refitting the same method on many independently drawn datasets. Bias is the distance from the average prediction to the target mean; variance is the spread of the predictions around their own average.',
theory=r'The decomposition is pointwise at a fixed test input and averages over training-set randomness and independent test noise. It is not directly the gap between one training and test score. Regularization includes penalties, restrictions and some algorithmic choices; its effect depends on scaling and objective convention. The classical tradeoff is informative but not a universal monotone law for every modern model.',
formula=r'$E[(Y-\hat f(x))^2]=\sigma^2(x)+(E[\hat f(x)]-f^*(x))^2+\operatorname{Var}(\hat f(x))$. For scalar ridge, $\hat w=\sum_ix_iy_i/(\sum_ix_i^2+\alpha)$ under a sum-squared-loss plus $\alpha w^2$ convention.',
symbols=r'$f^*(x)=E[Y\mid X=x]$, $\sigma^2(x)$ conditional noise variance, $\hat f$ a predictor varying with training data, $\alpha$ nonnegative penalty, w a scalar coefficient and $x_i,y_i$ training observations. Bias is squared in this decomposition.',
derive=r'Write outcome as its conditional mean plus zero-mean noise. Add and subtract the average fitted prediction inside the prediction error. Expanding the square produces three squared components and cross terms. The cross terms vanish because centered fitted predictions have zero average and test noise is independent of training. For ridge, differentiate the penalized quadratic: the derivative is minus twice the feature-target product sum plus twice w times feature-square sum plus twice alpha w. Setting it to zero yields shrinkage.',
numeric=r'At one input suppose possible fitted predictions are 1 and 3 with equal probabilities, true conditional mean is 2 and noise variance is 0.5. Average prediction is 2, squared bias zero and prediction variance 1, so expected error is 1.5. If predictions become 0 and 2, their mean is 1, squared bias 1 and variance remains 1, giving expected error 2.5.',
code='''import numpy as np
pred = np.array([1., 3.])
truth, noise_variance = 2., .5
bias2 = (pred.mean()-truth)**2
variance = np.mean((pred-pred.mean())**2)
assert bias2 == 0. and variance == 1.
assert noise_variance+bias2+variance == 1.5
shifted = pred-1
assert noise_variance+(shifted.mean()-truth)**2+np.var(shifted) == 2.5
x, y = np.array([1., 2.]), np.array([2., 4.])
assert (x@y)/(x@x+5.) == 1.''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
X = load_iris().data
Z = StandardScaler().fit_transform(X[:, :3])
weak = Ridge(alpha=.01).fit(Z, X[:, 3])
strong = Ridge(alpha=10.).fit(Z, X[:, 3])
assert np.linalg.norm(strong.coef_) <= np.linalg.norm(weak.coef_)+1e-12''',
output=r'The exact decomposition uses explicitly enumerated estimator randomness. The library checks shrinkage of coefficient norm on standardized Iris inputs, not improvement in held-out accuracy. The sum-loss penalty convention is stated so alpha is interpretable.',
visual=r'Draw repeated predictions around a vertical true-mean line. Shift their center to illustrate bias and widen their spread to illustrate variance. Add irreducible noise as a separate outcome spread, not as model-parameter variability.',
practice=r'Use validation to select regularization inside the training procedure. Standardize appropriate features using training rows only. Inspect prediction stability as well as coefficient stability; correlated features can exchange coefficients without large prediction changes.',
assumptions=r'The displayed decomposition assumes finite squared moments and independent test noise conditional on the fixed input. Ridge uses an unpenalized intercept only if the implementation explicitly treats it that way.',
advantages=r'The decomposition explains sources of expected error. Scalar ridge is $O(n)$; dense multivariate ridge often needs an $O(d^3)$ factorization after constructing sufficient matrix products.',
limitations=r'The components require repeated-training or modeling assumptions and cannot usually be read off one dataset exactly. Too much shrinkage can erase useful signal; penalized coefficients depend on feature scale.',
mistakes=r'Do not identify bias with an intercept term. Do not say regularization always improves test performance. Do not compare alpha across libraries with different loss normalization without checking conventions.',
comparison=r'Ridge uses a smooth squared penalty; lasso can set coefficients exactly to zero; elastic net combines penalties. Early stopping can have a regularizing effect without the same explicit objective.',
exercise=r'Make both fitted predictions equal 1.8 in the numerical example. Answer: prediction variance becomes zero, squared bias is 0.04 and expected error is 0.54, smaller than the original example under its declared distribution.',
math=r'For a no-intercept scalar feature sum of squares 5, what fraction of the least-squares slope remains with alpha 5? Answer: $5/(5+5)=1/2$.',
quiz=('Is variance here the spread of target observations?', 'Yes', 'No, it is spread of fitted predictions over training datasets', 'B', 'Outcome noise is the separate irreducible component in the decomposition.'),
project='Repeat a fixed regression experiment over seeded training resamples, estimating mean prediction and prediction variance at selected held-out inputs. Keep the target-generation assumptions explicit; do not claim an exact real-data noise decomposition without a model.',
interview=r'Why can ridge stabilize collinear problems? Answer: the positive diagonal penalty increases small curvature directions. Can unbiased estimation still have high prediction error? Answer: yes, variance can dominate.',
summary=r'Bias, estimator variance and irreducible noise are different expectations. Derive penalty effects and select regularization with an honest development protocol.')

ml('ml-lifecycle-and-problem-framing',
intro=r'An ML lifecycle connects a decision problem to data, estimation, evaluation, deployment and monitoring. Problem framing determines whether a prediction is useful before any algorithm is chosen.',
objective=r'derive a cost-sensitive decision threshold and specify an auditable learning lifecycle',
why=r'Optimizing a convenient metric can improve a model while harming the actual decision. A task must identify who acts, when information is available and which errors matter.',
application=r'A screening alert trades the cost of a false alarm against the cost of a missed event. Even accurate probabilities require a decision rule and an operational response.',
intuition=r'A model produces information; a policy decides what to do with it. The cost of action changes the sensible threshold, even when the underlying probability estimate is unchanged.',
theory=r'A useful specification defines prediction time, population, target horizon, allowed features, action, error costs and constraints. Data collection and labels must match that specification. Development includes baselines, splitting, training, selection and independent evaluation. Deployment adds versioning, fallback behavior and monitoring of outcomes as labels become available. Monitoring feature drift alone does not measure predictive degradation.',
formula=r'If q is event probability, expected cost of alerting is $(1-q)C_{FP}$ and not alerting is $qC_{FN}$. Alert when $q>C_{FP}/(C_{FP}+C_{FN})$, assuming zero cost for correct decisions and positive error costs.',
symbols=r'$q=P(Y=1\mid X=x)$ is an event probability, $C_{FP}$ false-positive cost, $C_{FN}$ false-negative cost, Y binary outcome and x information available at the decision time. The threshold rule assumes those are the complete relevant costs.',
derive=r'Compare the two conditional expected costs. Alerting is preferable when false-positive cost times one minus q is less than missed-event cost times q. Expand and collect the q terms to obtain false-positive cost less than q times the sum of costs. Divide by the positive sum to obtain the threshold. This is a decision-theoretic derivation, not a fitted threshold guarantee when q is miscalibrated or capacity is constrained.',
numeric=r'If a false alert costs 1 and a missed event costs 5, threshold is $1/6$. At event probability 0.2, alert cost is 0.8 and no-alert cost is 1, so alerting has lower expected cost. A default threshold of 0.5 would choose differently and is not justified by these costs.',
code='''import numpy as np
q = np.array([.1, .2, .8])
false_positive, false_negative = 1., 5.
threshold = false_positive/(false_positive+false_negative)
alert = q > threshold
np.testing.assert_array_equal(alert, [False, True, True])
alert_cost = (1-q)*false_positive
no_alert_cost = q*false_negative
np.testing.assert_array_equal(alert, alert_cost < no_alert_cost)
np.testing.assert_allclose([alert_cost[1], no_alert_cost[1]], [.8, 1.])''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
X, y = load_iris(return_X_y=True)
tr, te = train_test_split(np.arange(len(X)), test_size=.2, random_state=7, stratify=y)
model = LogisticRegression(max_iter=1000).fit(X[tr], (y[tr]==0).astype(int))
q = model.predict_proba(X[te])[:, 1]
actions = q > 1/6
assert actions.shape == (len(te),)
assert np.all((q >= 0) & (q <= 1))''',
output=r'The toy costs are explicitly hypothetical and produce the stated actions. The library demonstrates applying that rule to real fitted probabilities, but does not certify calibration or the relevance of those hypothetical costs to flowers.',
visual=r'Draw a lifecycle loop: decision specification → data audit → development → frozen evaluation → deployment → outcome monitoring → reviewed update. Draw a separate arrow from probabilities to actions with costs written on the arrow.',
practice=r'Record a task card before training: target, timestamps, unit of analysis, evaluation population and action costs. Version the data and artifact; define rollback and review thresholds. A retraining trigger should initiate evaluation, not bypass it.',
assumptions=r'The threshold derivation assumes calibrated conditional probabilities, constant error costs, zero correct-decision costs and unconstrained independent decisions. Capacity or fairness constraints can change the optimization problem.',
advantages=r'Framing exposes metric-action mismatch before expensive training. Applying a threshold costs $O(n)$ for n predictions; the important complexity is governance and reliable information flow across the lifecycle.',
limitations=r'Costs can be uncertain or unequal across people and time. Logged outcomes can be changed by prior actions, complicating evaluation. A monitoring dashboard cannot by itself establish causal benefit.',
mistakes=r'Do not choose the target merely because a label column is available. Do not use information arriving after the decision. Do not call drift detection proof of performance loss or automatic retraining proof of recovery.',
comparison=r'Model selection chooses a predictor; policy selection chooses an action rule; a randomized impact study can evaluate consequences of using that rule. These are related but distinct evaluations.',
exercise=r'Reverse the two error costs. Answer: threshold becomes $5/6$, favoring fewer alerts. Verify the expected-cost comparison at probability 0.8.',
math=r'If both error costs are equal and correct decisions have zero cost, derive the threshold. Answer: one half. This familiar default is a special case, not a universal probability cutoff.',
quiz=('Does a lower training loss automatically imply a better operational policy?', 'Yes', 'No', 'B', 'Actions, calibration, costs, constraints and deployment population also determine usefulness.'),
project='Write a complete task card for an Iris species alert as a teaching example, marking the costs as hypothetical. Specify independent evaluation, probability calibration checks and criteria for reviewing a model update.',
interview=r'Why state prediction time? Answer: it determines valid feature availability and target horizon. Why separate drift and performance monitoring? Answer: distribution changes can be harmless, while label relationships can change without obvious input drift.',
summary=r'Frame the decision first, derive a metric and action rule from it, preserve evaluation boundaries and treat deployment as a monitored learning process.')

if __name__ == '__main__':
    publish(RECORDS[START:])
