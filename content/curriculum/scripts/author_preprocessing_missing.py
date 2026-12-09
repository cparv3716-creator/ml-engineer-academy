"""Six preprocessing units: missingness, imputation, anomalies and encoding."""
from author_math_linear import add, RECORDS
from math_ml_publication import publish

START = len(RECORDS)


def prep(slug, **r):
    r['_track'] = 'preprocessing'
    r.setdefault('references', [('Scikit-learn preprocessing', 'https://scikit-learn.org/stable/modules/preprocessing.html'), ('Scikit-learn imputation', 'https://scikit-learn.org/stable/modules/impute.html')])
    r.setdefault('numpy', 'The scratch block makes fitted statistics and transformation rules explicit. It uses copies instead of silently overwriting the raw input. Check missing masks, feature order and output dimensions before fitting a downstream model; a numerically finite array can still contain leaked or semantically invalid features.')
    r.setdefault('library_text', 'The second block uses measured Iris features. Any missing values or category bins introduced here are explicitly constructed teaching transformations, not claims about defects in the original dataset. Fit transformations only on the training side of a predictive evaluation.')
    r.setdefault('output', 'Assertions check the worked arithmetic and transformation invariants without printing an invented score. Successful execution validates these examples, not the suitability of the preprocessing policy for every population or downstream estimator.')
    r.setdefault('practice', 'Keep raw records, a fit-time provenance log and a versioned feature schema. Put data-dependent preprocessing inside each cross-validation training fold. At prediction time apply the frozen transformation; do not refit using the current batch merely because it has the expected columns.')
    RECORDS.append(dict(r, id='preprocessing-'+slug))


prep('mcar-mar-and-mnar',
intro='Missingness is a data-generating process, not just a blank-cell format. MCAR, MAR and MNAR describe what information can explain whether a value is absent.',
objective='state missingness assumptions using conditional probabilities and demonstrate selection bias',
why='Dropping incomplete rows or imputing them changes the effective population. A missingness mechanism explains when those changes may bias estimation and what additional information might help.',
application='A sensor may fail randomly, fail more often in a recorded environment, or fail when its unrecorded value is extreme. These produce different inference problems despite identical blank-cell syntax.',
intuition='Ask why a value went missing. Random coin flips differ from an observed-group rule, which differs again from hiding the largest unknown values.',
theory='MCAR makes the missingness pattern independent of complete data. MAR allows dependence on observed values but, conditional on those, not the unseen values. MNAR retains dependence on unseen values. These are assumptions about a complete-data process, not labels an imputer can reliably infer from the observed table alone. Associations with observed variables can challenge MCAR; they do not generally prove MAR rather than MNAR.',
formula=r'Let M encode missingness. MCAR: $P(M\mid X_{obs},X_{mis})=P(M)$. MAR: $P(M\mid X_{obs},X_{mis})=P(M\mid X_{obs})$. Selection changes a mean to $E[X\mid M=0]$, which need not equal $E[X]$.',
symbols=r'$X_{obs}$ and $X_{mis}$ are observed and missing components, M a missingness pattern, zero here meaning observed for the scalar example, P probability and E expectation. Conditional statements concern the full underlying data process.',
derive=r'Suppose X is binary with equal probability of zero and one. Observe every zero and hide every one. The population mean is one half, but conditioning on observation makes the probability of one zero, so the observed mean becomes zero. No statistic computed only from the visible zeros can identify the hidden distribution without assumptions or additional information. This demonstrates why a missingness audit cannot be reduced to filling cells.',
numeric='Complete teaching values are $(0,0,1,1)$. Hiding the last two yields observed mean zero instead of complete mean 0.5. If each row were independently hidden by the same coin regardless of value, complete-case means would not have this systematic selection mechanism, although finite-sample noise remains.',
code='''import numpy as np
x = np.array([0., 0., 1., 1.])
missing = x == 1
observed = x[~missing]
assert x.mean() == .5 and observed.mean() == 0.
display = x.copy()
display[missing] = np.nan
assert np.isnan(display).sum() == 2
assert np.nanmean(display) == 0.''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.impute import MissingIndicator
X = load_iris().data.copy()
X[::5, 0] = np.nan
mask = MissingIndicator(features='all').fit_transform(X)
np.testing.assert_array_equal(mask, np.isnan(X))
assert mask[:, 0].sum() == 30''',
visual='Draw arrows from observed covariates and hidden values into the missingness indicator. Remove both arrows for MCAR, keep only the observed arrow for MAR, and retain the hidden-value arrow for MNAR.',
assumptions='Mechanism classifications depend on what is recorded and conditioned on. Ignorable likelihood inference under MAR also needs suitable parameter-distinctness conditions; MAR alone does not make every simple imputation valid.',
advantages=r'Explicit mechanisms clarify sensitivity analysis and data-collection improvements. Computing missingness indicators costs $O(nd)$ for n rows and d features.',
limitations='Observed data alone generally cannot identify an MNAR mechanism. Small missing fractions can still cause large bias if absence is selective.',
mistakes='MAR does not mean values are absent uniformly at random. A significant association with observed variables does not establish MNAR. Do not claim an imputer diagnoses the mechanism.',
comparison='Missingness modeling addresses why data are absent; imputation supplies values under a policy. Pattern indicators can aid prediction but do not recover unobserved truth or remove selection bias automatically.',
exercise='Hide every zero instead of every one in the toy data. Answer: the observed mean becomes 1 while the complete mean stays 0.5. This reverses the bias direction.',
math='If observing probability is 1 for X zero and one half for X one, find the mean among observed rows under equal population classes. Answer: observed mass is $0.5+0.25=0.75$, so the conditional mean is $0.25/0.75=1/3$.',
quiz=('Can an observed-data missingness test generally prove MAR against MNAR?', 'Yes', 'No', 'B', 'The alternatives can imply indistinguishable observed distributions without additional assumptions.'),
project='Create explicitly documented value-independent and value-dependent masking experiments on Iris. Compare descriptive observed means and missingness rates, while stating that the simulated known mechanism is not a diagnosis of real missing data.',
interview='Why does MAR depend on recorded covariates? Answer: a mechanism may be explainable after conditioning on variables that were previously unavailable. Does imputation remove uncertainty? Answer: a filled cell still represents an uncertain missing value.',
summary='Missingness assumptions concern the data-generating process. Diagnose observable patterns, state limits of identification and evaluate sensitivity to plausible unseen mechanisms.')

prep('mean-median-and-mode-imputation',
intro='Simple imputation replaces an absent value with a fitted summary. Mean, median and mode correspond to different loss criteria and preserve different aspects of the observed distribution.',
objective='derive optimal constant imputations and test training-only transformations',
why='Many estimators require finite inputs. A transparent baseline imputer is useful, but deterministic filling changes variance and dependence and must not be mistaken for observing the missing values.',
application='A missing length can be filled with a training median while a missing category can use a training mode. The choice should respect feature semantics and the downstream model, not just remove an exception.',
intuition='Replace an unknown with a representative value chosen from observed training rows. The representative is a guess under a loss function, not a recovery of the unseen measurement.',
theory='The mean minimizes observed squared deviations; any median minimizes absolute deviations; a mode minimizes zero-one error for a constant category prediction. Missing indicators can preserve information about absence. All-missing columns have no observed mean or median and need an explicit keep/drop/fallback policy. Fitting on all data leaks evaluation information even when targets are unused.',
formula=r'$c_{MSE}=\arg\min_c\sum_i(x_i-c)^2=\bar x$. Absolute-loss minimizers are medians. A mode maximizes category count. For observed fraction r, mean-filled empirical variance can shrink to r times the observed empirical variance when centered at the fitted observed mean.',
symbols=r'$x_i$ are observed values only, c a candidate fill, $\bar x$ observed mean, MSE squared-loss criterion and r observed count divided by total count. The variance statement uses division by total count and treats every filled value as equal to the observed mean.',
derive=r'Differentiate squared deviations to obtain twice the observed count times c minus twice the observed sum. Zero gives the mean. For absolute deviations, the slope between observations is the number below c minus the number above; it changes sign at a median. For a categorical constant, correct predictions equal its count, so a maximum-count mode minimizes errors. Mean-filled residuals are all zero, so they add no squared deviations while increasing the variance denominator.',
numeric='Observed values $(1,2,9)$ have mean 4 and median 2. Mean squared-deviation sum is $9+4+25=38$; at median 2 it is $1+0+49=50$. Absolute-deviation sums are 10 at mean 4 and 8 at median 2. Adding one mean-filled row changes empirical variance from $38/3$ to $38/4$.',
code='''import numpy as np
train = np.array([1., 2., 9., np.nan])
observed = train[~np.isnan(train)]
mean, median = observed.mean(), np.median(observed)
assert mean == 4. and median == 2.
filled = np.where(np.isnan(train), mean, train)
np.testing.assert_allclose(filled, [1., 2., 9., 4.])
assert np.sum((observed-mean)**2) == 38.
np.testing.assert_allclose(np.var(filled), 38/4)''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.impute import SimpleImputer
X = load_iris().data
train = X[:100].copy()
train[::7, 0] = np.nan
imputer = SimpleImputer(strategy='median', add_indicator=True).fit(train)
np.testing.assert_allclose(imputer.statistics_, np.nanmedian(train, axis=0))
out = imputer.transform(X[100:])
assert out.shape == (50, 5) and np.isfinite(out).all()''',
visual='Plot observed points and show fill values stacked at the mean or median. Mark the artificial spike and contrast it with the original spread; an imputed histogram is not an untouched measurement distribution.',
assumptions='The baseline requires observed training support for its statistic. Inference after single imputation does not automatically preserve uncertainty or unbiasedness under MAR or MNAR.',
advantages=r'Simple imputers are fast, explainable and strong baselines. Mean/mode aggregation is linear in observations; median selection can be linear on average while sorting is $O(n\log n)$.',
limitations='Univariate fills ignore feature relationships and alter correlations. Mean is sensitive to extremes; mode can erase rare categories. A single fill understates missing-value uncertainty.',
mistakes='Do not fit a separate median on the test batch. Do not use class-specific fill statistics when the class is unavailable at inference. Specify tie-breaking for modes and treatment of empty columns.',
comparison='KNN uses nearby observed patterns; iterative imputation models conditional relationships. Added complexity is justified by honest predictive validation or inference requirements, not by looking more realistic.',
exercise='Fill the missing row with median 2 and compare absolute deviations on observed rows. Answer: the observed absolute sum is 8; the missing row is a guess and cannot be counted as evidence of zero error.',
math='What happens to mean-fill variance when half the final rows are fills? Answer: under the stated denominator convention, it is half the observed-data empirical variance.',
quiz=('Are imputed cells additional observed evidence?', 'Yes', 'No', 'B', 'The fill reuses fitted information and does not supply a newly measured value.'),
project='Compare training-only mean and median pipelines on an explicitly masked Iris task. Report mask generation, retained dimensions and missing indicators; keep original test measurements only for an honest reconstruction audit.',
interview='Why is median robust? Answer: its location depends on ordering rather than extreme magnitudes. Why add an indicator? Answer: absence can carry predictive information but may also encode unstable collection practices.',
summary='Simple fills optimize different constant-prediction losses. Fit on training data, specify edge cases and do not confuse a completed array with complete information.')

prep('knn-and-iterative-imputation',
intro='Multivariate imputation uses observed relationships between features. KNN borrows values from similar rows; iterative imputation repeatedly predicts each incomplete feature from the others.',
objective='derive missing-aware distance and compute a neighbor-based fill',
why='A single column summary ignores useful observed covariates. Conditional methods can exploit them, provided the similarity or prediction model is appropriate.',
application='Two flower measurements may help predict a third missing measurement. Scaling, overlap and training-only fitting determine whether apparent neighbors are meaningful.',
intuition='KNN asks which measured examples look similar where comparisons are possible. Iterative imputation asks what each feature’s conditional predictor says given the current estimates of the others.',
theory='Missing-aware Euclidean distance rescales the squared difference over shared observed coordinates by total feature count divided by shared count. KNN then averages donor values for the feature being filled, with optional distance weights. Iterative methods initialize fills, fit conditional models for each feature using observed target entries, update missing entries and repeat. A deterministic completed table is not multiple imputation or an automatic uncertainty interval.',
formula=r'$d(x,z)=\sqrt{(D/m)\sum_{j\in O}(x_j-z_j)^2}$ for shared observed set O of size m. A uniform-neighbor fill is $\hat x_k=K^{-1}\sum_{i\in N_K}x_{ik}$ among eligible donors.',
symbols=r'$D$ is feature count, m number of shared observed coordinates, O their index set, x and z rows, k the missing feature, K chosen neighbor count and $N_K$ its donor set. No-overlap comparisons require an explicit undefined-distance fallback.',
derive=r'If each observed coordinate is treated as an exchangeable representative of the full coordinate set, the shared squared-distance sum estimates an m-out-of-D portion of the full distance. Multiplying by D/m restores that scale. This is a modeling convention, not recovered unknown distances. Given a fixed donor set, minimizing squared error to donor values gives their arithmetic mean, deriving the uniform fill. Iterative regression instead estimates a conditional map, so its result depends on model family and stopping policy.',
numeric='Query $(2,missing)$ and donors $(1,10),(3,30)$ share one of two coordinates. Both distances are the square root of 2. With two uniform neighbors, the second-coordinate fill is $(10+30)/2=20$. Choosing one neighbor introduces a tie policy and can give a different answer.',
code='''import numpy as np
donors = np.array([[1., 10.], [3., 30.]])
query = np.array([2., np.nan])
distance = []
for row in donors:
    shared = np.isfinite(row) & np.isfinite(query)
    distance.append(np.sqrt(len(query)/shared.sum()*np.sum((row[shared]-query[shared])**2)))
np.testing.assert_allclose(distance, np.sqrt([2., 2.]))
assert donors[:, 1].mean() == 20.''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.impute import KNNImputer
from sklearn.experimental import enable_iterative_imputer
from sklearn.impute import IterativeImputer
X = load_iris().data[:100].copy()
X[::9, 1] = np.nan
for imputer in [KNNImputer(n_neighbors=3), IterativeImputer(random_state=7, max_iter=20)]:
    completed = imputer.fit_transform(X)
    assert completed.shape == X.shape and np.isfinite(completed).all()
    np.testing.assert_allclose(completed[~np.isnan(X)], X[~np.isnan(X)])''',
visual='Draw two features with a query projected onto its one visible axis. Highlight eligible donors and the values they lend in the missing dimension. For iterative filling, draw a loop through conditional feature models.',
assumptions='Similarity requires compatible scales and useful observed overlap. Conditional regression requires a suitable relationship model. A missingness mechanism and inferential uncertainty still need separate consideration.',
advantages=r'Multivariate relationships can improve on constant fills. A brute-force KNN query against n rows costs $O(nd)$; imputing many rows can approach quadratic work in sample count.',
limitations='Distances degrade in high dimensions and can be incomparable with little overlap. Iterative models can be expensive or unstable. Sparse observed data cannot identify arbitrary missing structure.',
mistakes='Do not calculate distances on unscaled heterogeneous units without justification. Do not include downstream labels as imputation inputs unless they are truly available at prediction time. Do not equate iteration with uncertainty propagation.',
comparison='Simple imputation is cheaper and easier to audit; KNN is local and instance-based; iterative imputation learns conditional feature maps. Compare them inside complete predictive pipelines.',
exercise='Change donor values in the second coordinate to 10 and 50. Answer: distances stay unchanged because that coordinate is missing in the query, while the two-neighbor fill becomes 30.',
math='With D equal to 4 and two shared squared differences equal to 1 and 4, compute distance. Answer: square root of $(4/2)(1+4)$, or square root of 10.',
quiz=('Does a deterministic iterative fill produce multiple-imputation uncertainty?', 'Yes', 'No', 'B', 'Multiple imputation requires repeated appropriately stochastic completed datasets and a valid pooling procedure.'),
project='Mask a known Iris feature under a fixed mechanism, compare KNN and iterative reconstructions using withheld original values, and separately evaluate downstream predictions. Record scaling and no-overlap behavior.',
interview='Why can shared-coordinate distance mislead? Answer: different pairs may be compared on different weakly representative features. What does K control? Answer: locality versus averaging; larger K smooths more and can borrow from less similar cases.',
summary='Multivariate fills exploit relationships under explicit similarity or model assumptions. Preserve observed entries and validate both reconstruction and downstream effects.')

prep('z-score-and-iqr-outlier-handling',
intro='Outlier rules identify unusual observations relative to a reference distribution. They do not decide whether an unusual measurement is wrong, important or a distinct valid subgroup.',
objective='derive z-score and IQR fences and demonstrate masking by an extreme value',
why='A rare error can distort an estimate, but deleting valid rare cases can also damage a model. Separate detection, investigation and treatment.',
application='A flower length far from the training range may be a unit error, a measurement fault or a legitimate unfamiliar case. The operational response should depend on that distinction.',
intuition='A z-score measures distance in standard deviations; IQR fences compare against the central half of the data. If the extreme point itself moves the reference center and scale, it can partly hide its own extremeness.',
theory='Z-score rules depend on mean and standard deviation, which are sensitive to outliers. IQR fences use quartiles and are more resistant but not distribution-free truth detectors. Winsorization clips values; trimming removes observations. Neither is neutral: both alter the target population or measurement representation. Fit thresholds on training data and specify handling of zero scale.',
formula=r'$z_i=(x_i-\mu)/s$. IQR is $Q_3-Q_1$, with fences $Q_1-c\,IQR$ and $Q_3+c\,IQR$, often c equal to 1.5. These conventional cutoffs are configurable policies, not universal error probabilities.',
symbols=r'$x_i$ is an observed value, $\mu$ reference mean, s reference standard deviation, $Q_1,Q_3$ lower and upper quartiles, IQR their gap and c a chosen fence multiplier.',
derive=r'Standardization subtracts location and divides by a positive scale, expressing deviation in reference-standard-deviation units. IQR fences extend a multiple of the central spread beyond each quartile. For $(1,2,3,4,100)$ using linear sample quantiles, the quartiles are 2 and 4, giving IQR 2 and fences -1 and 7. The extreme value barely changes those quartiles but greatly enlarges the mean and standard deviation.',
numeric='The five-value mean is 22. Squared deviations sum to 7610, so population-style variance is 1522 and standard deviation about 39.013. The z-score of 100 is only about 1.999, below a three-standard-deviation cutoff; the IQR rule flags it. Different rules answer different reference questions.',
code='''import numpy as np
x = np.array([1., 2., 3., 4., 100.])
z = (x-x.mean())/x.std(ddof=0)
assert np.max(np.abs(z)) < 3.
q1, q3 = np.quantile(x, [.25, .75])
lo, hi = q1-1.5*(q3-q1), q3+1.5*(q3-q1)
np.testing.assert_allclose([q1, q3, lo, hi], [2., 4., -1., 7.])
np.testing.assert_array_equal((x<lo)|(x>hi), [False, False, False, False, True])''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.preprocessing import RobustScaler
X = load_iris().data
scaler = RobustScaler().fit(X[:100])
np.testing.assert_allclose(scaler.center_, np.median(X[:100], axis=0))
out = scaler.transform(X[100:])
assert out.shape == (50, 4) and np.isfinite(out).all()''',
visual='Draw a boxplot with quartiles and fences, then annotate every flagged point as investigate rather than delete. On a second panel show how adding one extreme observation moves mean and standard deviation.',
assumptions='The numerical quartiles use NumPy’s default linear convention. Z-score interpretation depends on the reference population and distribution; a three-sigma rule is not a general false-positive guarantee.',
advantages=r'Both rules are simple and inspectable. Mean/scale computation is $O(n)$; exact quartiles can use selection or sorting. Robust summaries resist some contamination.',
limitations='Skewed valid distributions can produce many flags. Multivariate anomalies can have ordinary univariate values. Zero IQR requires special treatment, not automatic division or blanket deletion.',
mistakes='Do not call every flagged record erroneous. Do not delete test cases to improve evaluation scores. Do not use a reference estimated from a different unit convention.',
comparison='Robust losses reduce influence during fitting; transformations change scale; multivariate anomaly detectors consider joint structure. Data-quality correction requires provenance, not only a statistical cutoff.',
exercise='Winsorize the worked values at the displayed fences. Answer: 100 becomes 7 and the others stay unchanged; the new mean is 3.4. Document that the measurement was changed.',
math='If both quartiles are 5, what is IQR? Answer: zero. Fences coincide at 5; this alone does not prove all other values are invalid.',
quiz=('Does an IQR flag prove a measurement error?', 'Yes', 'No', 'B', 'The rule detects unusual position relative to a chosen reference, not provenance or physical validity.'),
project='Audit Iris feature flags by species and units before considering any treatment. Compare descriptive summaries under no treatment, clipping and robust scaling, without deleting evaluation rows based on their error contribution.',
interview='What is masking? Answer: unusual observations distort reference statistics enough to hide themselves or one another. Why separate a scaler from an outlier remover? Answer: scaling changes representation while removal changes the sample.',
summary='Define reference and cutoff, investigate flags, preserve provenance and evaluate treatment as a modeling choice rather than a cosmetic cleanup.')

prep('label-ordinal-and-one-hot-encoding',
intro='Encoding translates categories into model inputs or target codes. A valid encoding preserves intended semantics and supplies explicit policies for unseen and missing categories.',
objective='derive one-hot linear effects and distinguish target labels from ordinal feature coding',
why='Many estimators consume numbers, but category names do not automatically carry order or distance. An arbitrary integer code can introduce a false geometry.',
application='A categorical sensor type is nominal, while ordered severity levels may have an order without equal gaps. Species labels are supervised targets, not input features to copy into a species predictor.',
intuition='One-hot encoding gives each category its own switch. Ordinal coding places categories on a line. Choosing between them asserts something about what the model should infer from category relationships.',
theory='LabelEncoder is intended for target labels. OrdinalEncoder supplies feature codes and explicit category ordering. OneHotEncoder expands categories into indicator columns. With a free intercept, all category indicators create linear dependence; dropping a reference category gives identifiable unpenalized coefficients, but regularized predictions can depend on the coding. Unknown-category and missing-category policies must be tested.',
formula=r'For category c in K categories, $\phi_j(c)=\mathbf1[c=j]$. A linear predictor is $b+\sum_{j=1}^K\beta_j\phi_j(c)=b+\beta_c$. Because $\sum_j\phi_j=1$, the full indicator set plus intercept is redundant.',
symbols=r'$c$ is a category, K category count, j its index, $\phi_j$ a one-hot component, b intercept and $\beta_j$ a fitted category effect. Indicator values are zero or one, not category probabilities.',
derive=r'Exactly one indicator is active for a known single category, so every inactive coefficient contributes zero and prediction reduces to the active category effect plus intercept. Adding a constant t to every category coefficient and subtracting t from the intercept leaves predictions unchanged. This proves the redundancy. In contrast, a single ordinal code restricts adjacent category effects to the same step in a linear model, an unjustified constraint for nominal categories.',
numeric='Encode categories blue, red and green using sorted order blue, green, red. Blue becomes $(1,0,0)$ and red $(0,0,1)$. Integer codes 0 and 2 would imply red is farther from blue than green under Euclidean distance; the color names alone do not justify that relationship.',
code='''import numpy as np
values = np.array(['blue', 'red', 'green', 'blue'])
categories = np.unique(values)
one_hot = (values[:, None] == categories[None, :]).astype(float)
np.testing.assert_array_equal(one_hot.sum(axis=1), np.ones(4))
np.testing.assert_array_equal(one_hot[0], [1., 0., 0.])
np.testing.assert_array_equal(one_hot[1], [0., 0., 1.])
beta = np.array([2., 4., 8.])
np.testing.assert_allclose(one_hot@beta, [2., 8., 4., 2.])''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.preprocessing import OneHotEncoder
length = load_iris().data[:, 0]
category = np.where(length > 5.5, 'long', 'short')[:, None]
encoder = OneHotEncoder(handle_unknown='ignore', sparse_output=False).fit(category[:100])
known = encoder.transform(category[100:])
np.testing.assert_allclose(known.sum(axis=1), 1.)
np.testing.assert_allclose(encoder.transform([['unseen']]), np.zeros((1, 2)))''',
visual='Draw a category-to-column lookup table and highlight one active switch per row. Show an unseen category mapped to an all-zero row under the chosen policy, which needs a deliberate interpretation.',
assumptions='The example has one known category per observation. A true ordinal scale needs domain-supported order; equal code spacing imposes an additional quantitative assumption for many estimators.',
advantages=r'One-hot representation permits separate nominal effects and sparse storage. Dense storage is $O(nK)$; sparse indicator storage is approximately linear in observed nonzero entries.',
limitations='High cardinality creates many columns. Unknown-category zeros can be ambiguous with a dropped baseline. Encoding alone does not solve rare-category uncertainty or deployment drift.',
mistakes='Do not use species target names as model features for species prediction. Do not fit category vocabularies on test rows. Avoid arbitrary numeric codes for distance-based models without considering geometry.',
comparison='Ordinal encoding is compact when order is meaningful; one-hot avoids artificial order; target encoding is compact but supervised and requires leakage-safe fitting.',
exercise='Permute the vocabulary and reconstruct outputs after permuting coefficients consistently. Answer: predictions stay unchanged; category identity, not column position alone, defines the coefficient meaning.',
math='Why does full one-hot plus intercept lack unique coefficients? Answer: adding t to all category coefficients and subtracting t from intercept leaves every prediction unchanged.',
quiz=('Should nominal input features generally be treated as equally spaced integers?', 'Yes', 'No, not without a suitable modeling justification', 'B', 'Integer codes can impose order and distance absent from the category meaning.'),
project='Build a training-only vocabulary for an explicitly binned Iris feature. Test known, unseen and missing categories, record output column names and audit whether a reference-column policy creates ambiguity.',
interview='Why is LabelEncoder not the default feature transformer? Answer: it encodes target classes and does not provide the full feature-schema policy. Does a tree ignore all coding consequences? Answer: numeric threshold splits still use the supplied ordering.',
summary='Choose encoding by category semantics and model geometry. Freeze vocabularies and test unseen/missing behavior and coefficient interpretation.')

prep('target-encoding',
references=[('Scikit-learn TargetEncoder', 'https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.TargetEncoder.html')],
intro='Target encoding replaces a category with a statistic of training targets for that category. Its compactness comes with a direct leakage risk: a row must not encode its own answer into its training feature.',
objective='derive a smoothed category mean and demonstrate an out-of-fold encoding invariant',
why='Very high-cardinality one-hot features can be expensive and sparse. A supervised summary can shrink rare categories toward a global prior, but only within a carefully nested fitting procedure.',
application='An input category with few observations can borrow strength from the training population mean. Entity identifiers are especially dangerous because their apparent predictive value can come entirely from memorizing labels.',
intuition='Blend a category’s average outcome with a population average, giving scarce categories less independent influence. For training rows, calculate this blend using other folds so their own targets are not included.',
theory='Smoothing trades category-specific evidence against prior strength. Out-of-fold training encodings differ from encodings used for future rows, which can use all training targets. The outer validation fold must remain excluded from both stages. Unknown categories typically fall back to a training prior. Regression, binary and multiclass targets need corresponding output semantics.',
formula=r'$e_c=(\sum_{i:C_i=c}y_i+\lambda\mu)/(n_c+\lambda)$, where $\mu$ is the training-target mean. For a training row in fold F, estimate every component from rows outside F, including the prior.',
symbols=r'$C_i$ is input category, $y_i$ target, c a category value, $n_c$ its training count, $\lambda$ nonnegative smoothing strength, $\mu$ a training prior mean and $e_c$ encoded value. F is a held-out inner fold.',
derive=r'Interpret the numerator as observed target sum plus lambda pseudo-observations at the prior mean. Divide by real plus pseudo-count. Rearranging gives category mean weighted by $n_c/(n_c+\lambda)$ plus prior weighted by $\lambda/(n_c+\lambda)$. For unseen categories n is zero, so the formula returns the prior when lambda is positive. Excluding the row’s entire inner fold prevents both its direct contribution and its indirect contribution to the prior.',
numeric='Categories $(a,a,b,b)$ with targets $(0,1,1,1)$ have prior 0.75. At smoothing strength 2, category a encodes as $(1+1.5)/4=0.625$ and b as $(2+1.5)/4=0.875$. These full-fit values are appropriate for future rows, not leakage-safe features for the same training rows.',
code='''import numpy as np
C = np.array(['a', 'a', 'b', 'b'])
y = np.array([0., 1., 1., 1.])
def encoding(category, labels, fit_indices):
    prior = labels[fit_indices].mean()
    group = fit_indices[C[fit_indices] == category]
    return (labels[group].sum()+2*prior)/(len(group)+2)
all_rows = np.arange(4)
assert encoding('a', y, all_rows) == .625
assert encoding('b', y, all_rows) == .875
outside = np.array([1, 3])
changed = y.copy()
changed[0] = 1.
assert encoding('a', y, outside) == encoding('a', changed, outside)''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.preprocessing import TargetEncoder
X, y = load_iris(return_X_y=True)
category = np.where(X[:, 0] > 5.5, 'long', 'short')[:, None]
binary = (y == 0).astype(int)
encoder = TargetEncoder(smooth=2., cv=3, random_state=7)
train_encoded = encoder.fit_transform(category, binary)
assert train_encoded.shape == (150, 1)
assert np.isfinite(train_encoded).all()
np.testing.assert_allclose(encoder.transform([['unknown']])[0, 0], binary.mean())''',
visual='Draw an outer train-validation split and inner folds inside training. For each inner held-out row, arrows may enter its encoding only from other inner folds; future validation rows receive the frozen all-training encoder.',
assumptions='Targets must be available only during fitting. The smoothing prior and category statistics must share the same allowed fitting rows. Cross-fitting needs folds appropriate for time or entity dependence.',
advantages=r'Representation can remain compact even for many categories. Building category sums/counts costs $O(n)$ for a fixed fold; cross-fitting multiplies fitting work by the number of folds.',
limitations='Target relationships can shift and rare categories remain uncertain. Inner encoding choices add complexity to validation and deployment. Numeric output can hide category-specific evidence quality.',
mistakes='Do not replace `fit_transform` with `fit` then `transform` on the same training rows when the API implements cross-fitting. Do not compute the prior from held-out targets. Do not fit before outer cross-validation.',
comparison='One-hot encoding is unsupervised and transparent but wide. Frequency encoding uses counts without labels. Target encoding is supervised and requires stronger information-boundary controls.',
exercise='Change row zero’s target and recompute its encoding from outside indices $(1,3)$. Answer: the value stays unchanged because neither category statistics nor prior includes row zero.',
math='With one observed category target equal to 1, prior 0.25 and lambda 3, compute its smoothed encoding. Answer: $(1+0.75)/(1+3)=0.4375$.',
quiz=('May the prior use a training row’s own label during its out-of-fold encoding?', 'Yes, only category sums need exclusion', 'No, the prior must also exclude that fold', 'B', 'The global prior is another path by which its label could enter its feature.'),
project='Construct high-cardinality teaching categories and compare naive and cross-fitted encodings using nested development splits. Include an explicit own-label perturbation test and keep a final evaluation outside all tuning.',
interview='Why does smoothing not eliminate leakage? Answer: a softened contribution of the row’s own target is still target information. Why are train and future transformations different? Answer: training needs cross-fit features while future rows can use all available training labels.',
summary='Target encoding is supervised estimation inside preprocessing. Smooth sparse evidence, cross-fit all target-derived components and preserve outer evaluation boundaries.')

if __name__ == '__main__':
    publish(RECORDS[START:])
