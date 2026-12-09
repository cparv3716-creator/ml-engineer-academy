"""Seven probability, inference and information-theory lessons."""
from author_math_linear import add, RECORDS
from math_ml_publication import publish

START = len(RECORDS)
REF = [('OpenStax Introductory Statistics 2e', 'https://openstax.org/details/books/introductory-statistics-2e')]


def stat(slug, **r):
    r['references'] = REF
    add(slug, **r)


stat('expected-value-and-variance',
intro=r'Expectation summarizes a probability-weighted average; variance measures squared spread around that average. Neither quantity describes every feature of a distribution, but both are central to loss, uncertainty and sampling theory.',
objective=r'derive variance identities and distinguish population variance from sample estimators',
why=r'A model can have the right average and still make highly variable errors. Separating center from spread explains squared error and the uncertainty of averages.',
application=r'A sensor specification needs both systematic offset and random variation. Likewise, a prediction loss often combines squared bias with variance rather than describing only mean error.',
intuition=r'Expectation is the balance point of a probability distribution. Variance weights distant outcomes more heavily because it squares their distance from the balance point.',
theory=r'Linearity of expectation does not require independence. Variance of a sum includes covariance; independence is sufficient for zero covariance when the relevant moments exist, but zero covariance is weaker than independence. For iid samples with unknown mean, the sample variance dividing by n minus one is unbiased for population variance. A descriptive empirical variance dividing by n answers a different question.',
formula=r'$\mu=E[X]=\sum_xxp(x)$ and $\operatorname{Var}(X)=E[(X-\mu)^2]=E[X^2]-\mu^2$. Also $\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)$ and $s^2=(n-1)^{-1}\sum_i(x_i-\bar x)^2$.',
symbols=r'$X$ is a random variable, x an outcome, p its probability mass, E expectation, $\mu$ the population mean, a,b constants, n sample count, $x_i$ observations, $\bar x$ sample mean and $s^2$ the unbiased sample-variance estimator.',
derive=r'Expand $(X-\mu)^2=X^2-2\mu X+\mu^2$ and take expectations. Since $E[X]=\mu$, the last two terms combine to $-\mu^2$. For sample bias, use $\sum_i(X_i-\bar X)^2=\sum_i(X_i-\mu)^2-n(\bar X-\mu)^2$. Under iid sampling, the first expectation is $n\sigma^2$ and the second is $n\operatorname{Var}(\bar X)=\sigma^2$, leaving $(n-1)\sigma^2$. Dividing by n minus one corrects this bias.',
numeric=r'For values 0 and 2 with equal probabilities, mean is 1, second moment is 2 and variance is $2-1=1$. For observed sample $(1,2,3)$, mean is 2 and squared deviations sum to 2. Empirical variance is $2/3$; unbiased sample variance is $2/(3-1)=1$.',
code='''import numpy as np
x, p = np.array([0., 2.]), np.array([.5, .5])
mu = np.sum(x*p)
variance = np.sum((x-mu)**2*p)
assert mu == 1. and variance == 1.
np.testing.assert_allclose(variance, np.sum(x*x*p)-mu*mu)
sample = np.array([1., 2., 3.])
assert np.sum((sample-sample.mean())**2)/(len(sample)-1) == 1.
np.testing.assert_allclose(np.var(sample), 2/3)''',
library='''import numpy as np
from sklearn.datasets import load_iris
X = load_iris().data
sample_variance = np.var(X, axis=0, ddof=1)
np.testing.assert_allclose(sample_variance, np.diag(np.cov(X, rowvar=False)))
np.testing.assert_allclose(np.var(10*X, axis=0), 100*np.var(X, axis=0))''',
visual=r'Draw probability masses on a number line with the mean marked between them. Draw squared-distance rectangles below each outcome to show why a far observation contributes disproportionately.',
practice=r'State whether variability describes a finite dataset or estimates a population parameter. Document the denominator and measurement units: variance is in squared units, standard deviation in the original units. Use centered or stable online algorithms for large-offset data.',
assumptions=r'Finite expectation and second moment are required for finite variance. The unbiased-sample derivation assumes iid observations with finite variance; it does not justify inference for arbitrary dependent rows.',
advantages=r'Moments summarize additive effects and connect directly to squared loss. A centered two-pass variance calculation costs $O(n)$ and avoids some cancellation in subtracting large raw moments.',
limitations=r'Heavy-tailed distributions can have undefined moments. Variance is sensitive to outliers, and two very different distributions can share the same mean and variance.',
mistakes=r'Do not assume expectation requires independent terms. Do not equate zero covariance with independence. NumPy defaults to population-style empirical variance unless `ddof` is specified.',
comparison=r'Median and interquartile range are more resistant to extremes; mean and variance align naturally with squared-error models. The choice follows the estimand and contamination assumptions.',
exercise=r'Scale the two-point variable by 3 and add 7. Answer: mean becomes 10 and variance 9. Verify that adding 7 alone does not alter variance.',
math=r'For independent variables with variances 2 and 5, compute variance of twice the first plus the second. Answer: $4(2)+5=13$. If dependent, add four times their covariance.',
quiz=('Does expectation linearity require independence?', 'Yes', 'No', 'B', 'It follows from linearity of sums or integrals when expectations exist.'),
project='Report Iris feature means, empirical variances and unbiased variance estimates, with units and denominators. Discuss why these descriptive data do not automatically form a random sample of all flowers.',
interview=r'Why n minus one? Answer: estimating the mean consumes one linear degree of freedom. Why prefer centered variance? Answer: subtracting two large nearly equal raw moments can lose precision.',
summary=r'Expectation locates the center; variance measures squared spread. State moment assumptions, dependence and the purpose of the chosen estimator.')

stat('sampling-and-central-limit-theorem',
intro=r'Sampling turns a population model into a distribution of statistics. The central limit theorem describes the standardized mean across repeated samples, not the shape of the original observations.',
objective=r'derive the standard error of an iid mean and test a reproducible sampling simulation',
why=r'One observed mean does not reveal how much it would vary across repeated samples. Sampling theory quantifies that variability and motivates uncertainty intervals.',
application=r'Repeated batches of independent measurements average away some random noise. The gain depends on dependence and variance, so simply collecting more correlated records may help much less.',
intuition=r'Individual observations can be skewed, yet means of sufficiently large independent samples often look more symmetric. Averaging reduces random fluctuation; it does not remove selection bias.',
theory=r'Under iid sampling with finite mean and nonzero finite variance, the standardized sample mean converges in distribution to a standard normal. The law of large numbers is different: it concerns convergence of the mean toward its expectation. There is no universal sample count at which every distribution becomes approximately normal; skewness, tails and dependence matter.',
formula=r'$\bar X=n^{-1}\sum_iX_i$, $E[\bar X]=\mu$, $\operatorname{Var}(\bar X)=\sigma^2/n$, and $\sqrt n(\bar X-\mu)/\sigma\Rightarrow N(0,1)$. The standard error is $\sigma/\sqrt n$.',
symbols=r'$X_i$ are iid observations, n sample count, $\mu$ population mean, $\sigma^2$ population variance, $\bar X$ sample mean, and the arrow denotes convergence in distribution. N denotes the normal family; standard error is standard deviation of a sampling distribution.',
derive=r'Linearity gives expected mean equal to the population mean. Expand variance of the sum into the sum of variances plus pairwise covariance terms. Independence makes all covariance terms zero, leaving $n\sigma^2$. Division by $n^2$ yields variance $\sigma^2/n$. Standardizing by its square root gives a variable with mean zero and variance one; the theorem adds the substantive statement that its distribution tends toward normality.',
numeric=r'If individual standard deviation is 12 and sample count is 36, standard error is $12/6=2$. At 144 independent observations it is $12/12=1$. Quadrupling sample count halves standard error; it does not make individual measurements less variable.',
code='''import numpy as np
rng = np.random.default_rng(42)
means = rng.exponential(scale=1., size=(4000, 40)).mean(axis=1)
assert abs(means.mean()-1.) < .03
assert abs(means.std(ddof=1)-1/np.sqrt(40)) < .02
sigma = 12.
assert sigma/np.sqrt(36) == 2.
assert sigma/np.sqrt(144) == 1.''',
library='''import numpy as np
from scipy.stats import sem
from sklearn.datasets import load_iris
x = load_iris().data[:, 0]
np.testing.assert_allclose(sem(x), np.std(x, ddof=1)/np.sqrt(len(x)))
# This identity is computational; representativeness is not established.
assert len(x) == 150''',
visual=r'Draw three panels: skewed individual values, means of small batches, and means of larger batches. Label different horizontal scales so narrowing does not masquerade as a change in the population distribution.',
practice=r'Identify the sampling unit before counting n. Repeated rows from one person are not necessarily independent people. For finite-population sampling without replacement, clustered data or time series, the simple iid standard-error formula needs adjustment.',
assumptions=r'The classical iid CLT here assumes finite nonzero variance. Cauchy observations violate that assumption. A reproducible seed makes an example repeatable, not a theorem or an unbiased sampling design.',
advantages=r'The theorem supports approximate inference without exact knowledge of the observation distribution. Computing a mean is $O(n)$; simulating R independent samples of size n costs $O(Rn)$.',
limitations=r'Convergence can be slow for heavy tails. Dependence changes effective information. Normal-looking sample means do not repair biased sampling or data leakage.',
mistakes=r'The CLT does not say raw data become normal as more rows are collected. Do not substitute a rule such as n equals 30 for a distributional argument.',
comparison=r'The law of large numbers describes concentration; the CLT describes a standardized limiting shape. Bootstrap methods estimate sampling variation by resampling an empirical distribution under their own assumptions.',
exercise=r'Repeat the exponential experiment with batch sizes 10 and 160. Answer: theoretical standard errors are approximately 0.316 and 0.079; compare simulated values with reasonable Monte Carlo tolerance.',
math=r'To reduce iid standard error by a factor of three, how must n change? Answer: multiply n by nine because error decreases as the inverse square root.',
quiz=('What becomes approximately normal in this CLT?', 'The standardized sample mean', 'Every individual observation', 'A', 'The theorem concerns the repeated-sample distribution of a statistic.'),
project='Resample the empirical Iris sepal-length distribution with a fixed seed at several sample sizes. Compare simulated mean spread to the iid empirical prediction, explicitly calling it an empirical-population experiment rather than biological inference.',
interview=r'Why can more biased data fail to fix an estimate? Answer: averaging reduces variance around the sampled population mean, not the gap to the desired population mean.',
summary=r'Specify sampling units and independence, separate LLN from CLT, and distinguish standard error of a mean from spread of observations.')

stat('hypothesis-testing-and-p-values',
intro=r'A hypothesis test calibrates how unusual a statistic would be under a specified null model. A p-value is a tail probability under that model, not the probability that the null hypothesis is true.',
objective=r'derive a two-sided one-sample t test and interpret its decision limits',
why=r'Observed differences arise from sampling variation as well as genuine effects. A calibrated reference model provides a controlled decision rule, provided its assumptions and selection process are respected.',
application=r'A measurement process may be compared with a known calibration mean. Testing whether a difference is detectable must be accompanied by an effect estimate and uncertainty interval.',
intuition=r'Ask how often the null model would produce a result at least as incompatible with it as the observed result. This reverses the common but invalid question about the probability of the null given the data.',
theory=r'A significance threshold controls long-run Type I error for a prespecified valid test. Power is the probability of rejecting under a specified alternative. A non-rejection does not demonstrate equivalence; equivalence needs its own margins and design. Multiple testing, optional stopping and selecting hypotheses after inspecting results can invalidate nominal error guarantees.',
formula=r'$t=(\bar x-\mu_0)/(s/\sqrt n)$, with $\nu=n-1$ degrees of freedom under iid normal sampling. The two-sided p-value is $2P(T_\nu\ge |t|)$. Reject when the prespecified p-value is at most $\alpha$.',
symbols=r'$\bar x$ is observed mean, $\mu_0$ the null mean, s sample standard deviation, n sample count, t the observed statistic, $T_\nu$ a reference t variable, $\nu$ degrees of freedom and $\alpha$ the Type I error threshold.',
derive=r'Under normal sampling, $Z=\sqrt n(\bar X-\mu_0)/\sigma$ is standard normal and $(n-1)S^2/\sigma^2$ is independent chi-square with n minus one degrees of freedom. Dividing Z by the square root of that chi-square divided by its degrees of freedom yields a t variable. For a symmetric reference distribution, extremeness on either side combines two equal tails at the observed absolute statistic. This construction explains the denominator and why estimated variance adds tail uncertainty.',
numeric=r'For sample $(1,2,3,4,5)$ and null mean 2, mean is 3 and squared deviations sum to 10. Sample variance is $10/4=2.5$, standard error is the square root of 0.5, and t is the square root of 2, approximately 1.414. The two-sided p-value from the t distribution is above 0.05, so this small sample does not reject at that level.',
code='''import numpy as np
from scipy.stats import t as student_t
x = np.array([1., 2., 3., 4., 5.])
se = np.sqrt(np.sum((x-x.mean())**2)/(len(x)-1)/len(x))
statistic = (x.mean()-2.)/se
p = 2*student_t.sf(abs(statistic), df=len(x)-1)
np.testing.assert_allclose(statistic, np.sqrt(2))
assert .05 < p < 1.''',
library='''import numpy as np
from scipy.stats import ttest_1samp
from sklearn.datasets import load_iris
x = load_iris().data[:50, 0]
r = ttest_1samp(x, popmean=5.)
manual = (x.mean()-5.)/(x.std(ddof=1)/np.sqrt(len(x)))
np.testing.assert_allclose(r.statistic, manual)
assert 0 <= r.pvalue <= 1''',
visual=r'Draw the symmetric t curve, mark the observed positive and negative statistic, and shade both outward tails. The shaded area is the p-value; the whole curve is conditioned on the null model.',
practice=r'Prespecify the null, alternative direction, statistic and decision rule. Report effect size and interval, not only a thresholded p-value. The Iris calculation demonstrates mechanics; it does not establish a random biological sampling design.',
assumptions=r'The exact one-sample reference assumes independent normal observations with unknown positive variance. Approximate robustness depends on sample size, tail behavior and outliers.',
advantages=r'A prespecified calibrated test makes long-run false-positive behavior explicit. Computing this statistic is $O(n)$; the reference-tail evaluation is a library numerical calculation.',
limitations=r'Small p-values can accompany negligible effects in huge samples. Low power can hide important effects. Data-dependent selection requires additional adjustment or a separate confirmatory dataset.',
mistakes=r'Do not call p the probability that results occurred by chance. Do not interpret a p-value above 0.05 as proof of no effect. Do not switch to a one-sided test after seeing the sign.',
comparison=r'Confidence intervals emphasize plausible parameter values under repeated-sampling coverage. Bayesian posterior probabilities answer a different conditional question and require prior and likelihood assumptions.',
exercise=r'Change the null mean in the worked sample to 3. Answer: numerator becomes zero, t becomes zero and the symmetric two-sided p-value is one.',
math=r'What is a Type I error? Answer: rejecting a true null under the stated repeated-sampling procedure. A threshold of 0.05 is a procedure-level rate, not a 5 percent posterior chance that this rejection is wrong.',
quiz=('A non-significant test proves exact equality?', 'Yes', 'No', 'B', 'Failure to reject can reflect low information; equality or practical equivalence needs a different claim and design.'),
project='Simulate repeated normal samples under a fixed null with a seeded generator. Estimate the rejection fraction, report Monte Carlo uncertainty, and avoid selecting the most favorable simulation run.',
interview=r'How do p-value and effect size differ? Answer: effect size measures magnitude; p reflects magnitude relative to sampling noise under a null. What invalidates naive repeated peeking? Answer: the stopping rule changes the distribution of the selected statistic.',
summary=r'A p-value is conditional on a null model. State assumptions and selection, report magnitude, and separate non-rejection from equivalence.')

stat('confidence-intervals',
intro=r'A confidence interval is produced by a procedure whose intervals cover a fixed parameter at a stated long-run rate. Its interpretation depends on both the construction and the sampling assumptions.',
objective=r'invert a t pivot into an interval and distinguish coverage from posterior probability',
why=r'A point estimate hides sampling variation. An interval expresses the precision supported by a study without collapsing the result into a significance label.',
application=r'A model-monitoring report should attach uncertainty to an estimated mean error. A narrow interval for a biased evaluation sample still fails to describe the intended deployment population.',
intuition=r'Imagine repeating the whole data-collection procedure many times and drawing an interval each time. A 95 percent procedure aims for 95 percent of those intervals to cross the fixed true parameter.',
theory=r'For iid normal observations with unknown variance, a t interval for the mean has exact nominal coverage. Confidence level is not the probability, after observing this interval, that its fixed parameter lies inside under frequentist semantics. A prediction interval for a new observation includes additional individual variability and is usually wider. Simultaneous coverage of many parameters requires a multiple-comparison procedure.',
formula=r'$[\bar x-t_{1-\alpha/2,n-1}s/\sqrt n,\;\bar x+t_{1-\alpha/2,n-1}s/\sqrt n]$. Here $P(-c\le(\bar X-\mu)/(S/\sqrt n)\le c)=1-\alpha$ with the appropriate t quantile c.',
symbols=r'$\mu$ is the fixed population mean, $\bar x$ observed mean, s sample standard deviation, n count, $\alpha$ noncoverage probability, and $t_{q,\nu}$ the q quantile of a t distribution with $\nu$ degrees of freedom. Uppercase quantities vary across samples.',
derive=r'Start with the central probability statement for the t pivot. Multiply both inequalities by the positive standard error. Rearrange the left and right inequalities to isolate the unknown mean between the observed mean minus and plus the critical margin. Because each algebraic step preserves the event, the resulting random interval has the same coverage probability. Substituting observed statistics gives the reported endpoints; it does not turn the parameter into a random variable.',
numeric=r'Suppose n is 25, observed mean is 10 and sample standard deviation is 2. Standard error is $2/5=0.4$. The 95 percent t critical value for 24 degrees of freedom is approximately 2.064, so margin is approximately 0.826 and endpoints approximately 9.174 and 10.826. The code computes the actual library quantile rather than relying on rounded arithmetic.',
code='''import numpy as np
from scipy.stats import t
n, mean, s = 25, 10., 2.
se = s/np.sqrt(n)
critical = t.ppf(.975, n-1)
interval = np.array([mean-critical*se, mean+critical*se])
assert se == .4
np.testing.assert_allclose(interval.mean(), 10.)
assert 9.17 < interval[0] < 9.18
assert 10.82 < interval[1] < 10.83''',
library='''import numpy as np
from scipy.stats import t, sem
from sklearn.datasets import load_iris
x = load_iris().data[:50, 0]
lo, hi = t.interval(.95, df=len(x)-1, loc=x.mean(), scale=sem(x))
assert lo < x.mean() < hi
np.testing.assert_allclose(hi-x.mean(), x.mean()-lo)''',
visual=r'Draw many horizontal intervals at different vertical positions and a vertical line at the true mean. Highlight the few intervals missing that line. Do not move the true-mean line with each sample.',
practice=r'Report the estimand, confidence level and interval construction together. Diagnose dependence and sample selection. A t interval over pooled mixed species is not automatically an uncertainty statement for one homogeneous population.',
assumptions=r'Exact coverage requires iid normal sampling and a positive sample variance. Approximate intervals outside that setting need justification; finite-sample coverage is not guaranteed by an attractive plot.',
advantages=r'Intervals communicate effect magnitude and uncertainty on the same scale. Computing a mean interval is $O(n)$ plus one reference quantile evaluation.',
limitations=r'Coverage is a property across repetitions, not a guarantee for the observed interval. Systematic bias and unmodeled selection are not included in the usual margin.',
mistakes=r'Do not label a confidence interval a prediction interval. Do not interpret overlapping 95 percent intervals as a universal test of equality. Do not silently treat individual repeated measurements as independent subjects.',
comparison=r'Bootstrap intervals use empirical resampling and have their own coverage conditions; Bayesian credible intervals summarize a posterior and depend on a prior. Similar numerical endpoints do not make interpretations identical.',
exercise=r'Increase confidence from 95 to 99 percent while keeping the data fixed. Answer: the t critical value increases and the interval widens; check with `ppf(.995,24)`.',
math=r'If individual variance stays fixed and n grows fourfold, what happens to the standard-error component? Answer: it halves. A t critical value also changes slightly as degrees of freedom increase.',
quiz=('Does higher confidence usually narrow the same-data interval?', 'Yes', 'No, it widens it', 'B', 'Covering more of the pivot distribution requires a larger critical margin.'),
project='Generate repeated normal samples with a fixed seed and audit nominal interval coverage. Report the fraction and Monte Carlo variation; include a dependent-data counterexample to show why sampling design matters.',
interview=r'Why is a prediction interval wider? Answer: it includes a new observationâ€™s residual variation as well as uncertainty about the mean. Does 95 percent confidence mean 95 percent of observations lie inside? Answer: no, the target is a parameter.',
summary=r'Build an interval from a calibrated pivot, state coverage assumptions, and distinguish uncertainty about a mean from variation in future observations.')

stat('maximum-likelihood-estimation',
intro=r'Maximum likelihood chooses parameters that make the observed data most plausible under a specified probability model. Likelihood is a function of parameters with data fixed, not a posterior distribution.',
objective=r'derive the Bernoulli MLE and connect it to Gaussian least squares',
why=r'A probability model alone does not say which parameter values to use. Likelihood turns observed outcomes into an estimation objective with explicit assumptions.',
application=r'A classifier estimates conditional class probabilities; a Gaussian observation model leads to squared-error fitting. Both can be derived as likelihood problems rather than introduced as arbitrary loss choices.',
intuition=r'Freeze the observed data and compare candidate models by the probability mass or density they assign to those same observations. Higher likelihood wins within the chosen family, not among every possible description of reality.',
theory=r'For independent observations, joint likelihood is the product of observation terms. Taking a log preserves maximizers and converts products to sums. Continuous likelihood uses densities, so its numerical value depends on measurement units and is not an event probability. MLE need not be unbiased in finite samples; identifiability, existence and optimization are separate issues.',
formula=r'$\ell(p)=k\log p+(n-k)\log(1-p)$ for Bernoulli observations with k successes. Its interior maximum is $\hat p=k/n$. Gaussian log likelihood with fixed variance is a constant minus $\sum_i(y_i-f_\theta(x_i))^2/(2\sigma^2)$.',
symbols=r'$p$ is Bernoulli success probability, n the observation count, k successes, $\ell$ log likelihood, $\hat p$ its maximizing estimate, $\theta$ model parameters, $f_\theta$ a predictor and $\sigma^2$ positive Gaussian noise variance.',
derive=r'Differentiate the Bernoulli log likelihood: $\ell\prime(p)=k/p-(n-k)/(1-p)$. Set this to zero and multiply by $p(1-p)$ to get $k(1-p)-(n-k)p=0$, which simplifies to $k-np=0$. The second derivative is $-k/p^2-(n-k)/(1-p)^2$, negative in the nondegenerate interior. Thus the stationary point is the unique interior maximum. All-zero or all-one samples instead maximize at a boundary. For Gaussian errors, inserting the density and taking logs leaves a negative scaled residual sum of squares, so maximizing likelihood minimizes that sum.',
numeric=r'For observations $(1,0,1,1)$, n is 4 and k is 3, so the MLE is 0.75. Its likelihood is $0.75^3(0.25)=0.10546875$. At p equal to 0.5 the likelihood is $0.5^4=0.0625$. A finite-sample estimate of 0.75 is not certainty about the true population parameter.',
code='''import numpy as np
y = np.array([1., 0., 1., 1.])
p = y.sum()/len(y)
assert p == .75
def log_likelihood(q):
    return y.sum()*np.log(q)+(len(y)-y.sum())*np.log1p(-q)
np.testing.assert_allclose(np.exp(log_likelihood(p)), .10546875)
assert log_likelihood(p) > log_likelihood(.5)
assert abs(y.sum()/p-(len(y)-y.sum())/(1-p)) < 1e-12''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.linear_model import LinearRegression
X = load_iris().data[:, :1]
y = load_iris().data[:, 1]
model = LinearRegression().fit(X, y)
design = np.column_stack([np.ones(len(X)), X])
coef = np.linalg.lstsq(design, y, rcond=None)[0]
np.testing.assert_allclose(model.predict(X), design@coef)''',
visual=r'Plot Bernoulli log likelihood over probabilities strictly between zero and one. Mark the unique peak at 0.75. Show the boundary case of all successes separately instead of hiding log singularities by arbitrary clipping.',
practice=r'State the observation model before selecting the loss. Audit whether independence and constant noise variance are plausible. Train-set likelihood is not held-out quality; model flexibility can raise training likelihood without improving predictions.',
assumptions=r'The Bernoulli derivation assumes independent trials with common p. The least-squares likelihood connection assumes conditionally independent Gaussian errors with a common positive variance.',
advantages=r'Likelihood supplies a systematic route to estimators and losses. The Bernoulli sufficient statistics require $O(n)$ work and constant additional storage.',
limitations=r'Misspecified models can produce precise but misleading estimates. Degenerate data can push estimates to boundaries. Some likelihoods are nonconcave or unbounded.',
mistakes=r'Do not confuse likelihood of parameters given fixed data with probability of parameters. Do not omit boundary analysis. A log transform preserves maximizers, not the scale of gradients.',
comparison=r'MAP adds a log-prior term and can correspond to regularization; Bayesian inference retains a parameter distribution. Method of moments matches selected moments rather than maximizing a full likelihood.',
exercise=r'Derive the estimate for five failures and no successes. Answer: maximum occurs at p equal to zero; the interior derivative equation is not applicable at that boundary. Use limiting log-likelihood conventions carefully.',
math=r'For a normal mean with known variance, differentiate the squared residual sum. Answer: derivative of negative log likelihood is proportional to $n\mu-\sum_i x_i$, so the MLE is the sample mean.',
quiz=('Is likelihood a posterior probability distribution over parameters?', 'Yes', 'No', 'B', 'A posterior additionally requires a prior and normalization over parameters.'),
project='Fit an Iris measurement regression and derive its Gaussian likelihood interpretation. Compare least-squares predictions to the library, then document why this descriptive fit does not establish Gaussian noise or future-data performance.',
interview=r'Why minimize negative log likelihood? Answer: it converts maximization to minimization and stabilizes products. Is MLE always unbiased? Answer: no; for example Gaussian variance MLE divides by n and has finite-sample bias.',
summary=r'Freeze data, state a probability family, derive the log likelihood, check interior and boundary solutions, and assess generalization independently.')

stat('entropy-and-cross-entropy',
intro=r'Entropy measures uncertainty in a distribution; cross entropy measures expected log loss when outcomes follow one distribution and predictions use another. Their units depend on logarithm base.',
objective=r'derive binary cross entropy from likelihood and separate irreducible uncertainty from predictive mismatch',
why=r'Accuracy ignores confidence. Log loss penalizes assigning very little probability to the realized outcome and encourages distributional predictions rather than only hard labels.',
application=r'A calibrated classifier must assign useful probabilities, not simply correct top labels. Cross entropy provides an evaluation and training criterion sensitive to probability quality.',
intuition=r'A surprising event carries more information than an expected one. A predictor that repeatedly calls real events nearly impossible accumulates a large penalty.',
theory=r'For a finite distribution, entropy is expected self-information. Cross entropy uses prediction probabilities inside the logarithm but true probabilities outside as weights. It is minimized at the true distribution, with support qualifications, because its excess over entropy is KL divergence. Empirical label cross entropy averages one-hot observations; it estimates an expectation rather than proving a population distribution.',
formula=r'$H(p)=-\sum_i p_i\log p_i$, $H(p,q)=-\sum_i p_i\log q_i$. For binary target y and predicted success probability q, loss is $-y\log q-(1-y)\log(1-q)$. Terms with zero true mass contribute zero by continuity.',
symbols=r'$p_i$ is the true probability of outcome i, $q_i$ its predicted probability, H entropy or cross entropy according to its arguments, y a binary outcome and q a predicted Bernoulli parameter. Natural logarithms give nats; base-two logs give bits.',
derive=r'For one Bernoulli observation the likelihood is q raised to y times one minus q raised to one minus y. Taking a negative logarithm gives binary cross entropy. Average this expression under a Bernoulli population with success probability p to obtain $-p\log q-(1-p)\log(1-q)$. Differentiating with respect to q gives $-p/q+(1-p)/(1-q)$; zero occurs at q equal to p. The second derivative is positive in the interior, proving a minimum there.',
numeric=r'For a fair binary distribution, entropy is $-2(0.5\log0.5)=\log2$, approximately 0.6931 nats or one bit. Predicting q equal to 0.9 instead yields $-0.5\log0.9-0.5\log0.1$, approximately 1.2040 nats. The higher loss reflects overconfidence in the wrong distribution, even though both possible labels are equally common.',
code='''import numpy as np
p = np.array([.5, .5])
q = np.array([.9, .1])
entropy = -np.sum(p*np.log(p))
cross_entropy = -np.sum(p*np.log(q))
np.testing.assert_allclose(entropy, np.log(2.))
assert cross_entropy > entropy
np.testing.assert_allclose(cross_entropy, -.5*np.log(.09))
assert -np.log(.01) > -np.log(.5)''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.metrics import log_loss
y = load_iris().target
probabilities = np.full((len(y), 3), 1/3)
np.testing.assert_allclose(log_loss(y, probabilities), np.log(3.))
assert probabilities.shape == (150, 3)''',
visual=r'Draw binary entropy against p: it is zero at the endpoints and maximal at one half. Separately draw fixed-true-p cross entropy against q and mark its minimum at q equal to p.',
practice=r'Keep class-column order explicit when evaluating probability matrices. Use stable log-probability operations during training. Finite-precision clipping changes extreme losses; document evaluation-library conventions instead of treating clipping as a mathematical identity.',
assumptions=r'Probabilities must be nonnegative and normalized. Finite cross entropy requires positive predicted probability wherever the true distribution has positive mass.',
advantages=r'Log loss is sensitive to confidence and decomposes naturally over independent observations. Finite-class entropy or cross entropy costs $O(k)$ for k outcomes.',
limitations=r'Confident label errors can dominate average loss, including annotation mistakes. Entropy alone does not establish predictive usefulness: a low-entropy but wrong model can be harmful.',
mistakes=r'Do not swap true weights and predicted log arguments. Do not call entropy an impurity score independent of its log base. Cross entropy is not generally symmetric.',
comparison=r'Accuracy evaluates decisions; log loss evaluates probabilities. Brier score is another proper probability score with a different penalty shape and finite extreme penalties.',
exercise=r'Compute fair-binary entropy in bits. Answer: divide natural-log entropy by log 2, giving exactly one bit. Verify the conversion, rather than comparing values computed with different bases.',
math=r'For certain outcome distribution $(1,0)$, what is entropy? Answer: zero, using the continuous convention for zero-log-zero. Cross entropy against $(0.8,0.2)$ is negative log 0.8.',
quiz=('Which argument supplies cross-entropy weights?', 'The true distribution p', 'The predicted distribution q', 'A', 'Predicted probabilities occur inside the logarithm; the expectation is under the true distribution.'),
project='Evaluate a uniform probability baseline on all three Iris classes. Then make probability predictions deliberately overconfident for one observed label and inspect the change in log loss. Label this as a scoring demonstration, not a trained-model benchmark.',
interview=r'Why is entropy minimized by a point mass? Answer: a certain outcome carries zero expected surprise. Why can identical accuracy hide different log loss? Answer: confidence values can differ while the winning class stays the same.',
summary=r'Entropy is self-uncertainty, cross entropy is expected predictive log loss, and support, class order and logarithm units matter.')

stat('kl-divergence-and-mutual-information',
intro=r'KL divergence measures the excess log loss of one probability model relative to a reference distribution. Mutual information is KL between a joint distribution and the product of its marginals.',
objective=r'derive KL nonnegativity and compute mutual information from a contingency table',
why=r'A difference between distributions needs more structure than subtracting probabilities. KL connects distribution mismatch to likelihood, while mutual information detects dependence beyond linear covariance.',
application=r'Representation learning compares latent distributions; feature analysis asks whether observing a feature reduces uncertainty about a label. These uses require careful support and estimation choices.',
intuition=r'KL is the expected extra surprise from using q when outcomes follow p. Mutual information asks how much knowing one variable changes the predictive distribution of the other.',
theory=r'KL is nonnegative but not a metric: it is asymmetric and generally violates the triangle inequality. It can be infinite when q assigns zero mass to an outcome with positive p. Mutual information is nonnegative and zero exactly for independence under the distribution, not merely for zero empirical correlation. Estimating it from finite data introduces bias and choices such as discretization.',
formula=r'$D_{KL}(p\Vert q)=\sum_i p_i\log(p_i/q_i)=H(p,q)-H(p)$. Also $I(X;Y)=\sum_{x,y}p(x,y)\log\{p(x,y)/(p(x)p(y))\}=H(X)-H(X\mid Y)$.',
symbols=r'$p,q$ are distributions on the same outcomes, i indexes outcomes, $X,Y$ random variables, x,y their values, $p(x,y)$ joint mass and $p(x),p(y)$ marginals. I denotes mutual information and conditional H averages conditional uncertainty.',
derive=r'Apply $\log u\le u-1$ to $u=q_i/p_i$ on positive p support. Then $-\sum_ip_i\log(q_i/p_i)\ge\sum_i(p_i-q_i)\ge0$, with equality only when the distributions agree, including support. For mutual information, expand the log ratio into $\log p(x,y)-\log p(x)-\log p(y)$; summing each marginal term over the other variable gives the entropy identity. Independence makes the ratio one everywhere with positive joint mass, giving zero.',
numeric=r'For p equal to $(0.5,0.5)$ and q equal to $(0.75,0.25)$, KL is $0.5\log(2/3)+0.5\log2=0.5\log(4/3)$, approximately 0.1438 nats. For two identical fair binary variables, joint mass is 0.5 on each diagonal cell and zero off diagonal. Each positive ratio is $0.5/0.25=2$, so mutual information is log 2 nats.',
code='''import numpy as np
p, q = np.array([.5, .5]), np.array([.75, .25])
kl = np.sum(p*np.log(p/q))
np.testing.assert_allclose(kl, .5*np.log(4/3))
joint = np.array([[.5, 0.], [0., .5]])
independent = joint.sum(axis=1)[:, None] * joint.sum(axis=0)[None, :]
mask = joint > 0
mi = np.sum(joint[mask]*np.log(joint[mask]/independent[mask]))
np.testing.assert_allclose(mi, np.log(2.))''',
library='''import numpy as np
from scipy.special import rel_entr
from sklearn.datasets import load_iris
from sklearn.metrics import mutual_info_score
np.testing.assert_allclose(rel_entr([.5, .5], [.75, .25]).sum(), .5*np.log(4/3))
y = load_iris().target
np.testing.assert_allclose(mutual_info_score(y, y), np.log(3.))
assert mutual_info_score(y, y[::-1]) >= 0''',
visual=r'Draw a joint-probability grid and a second grid made by multiplying row and column marginals. Independent variables have identical grids. For perfectly linked binary variables, shade only the diagonal of the joint grid.',
practice=r'Specify the direction of KL and inspect support before computing. For feature selection, estimate dependence using training data only and validate predictive value separately. High mutual information does not establish causation or prevent leakage.',
assumptions=r'Finite discrete examples use exact probability tables. The proof needs appropriate absolute continuity for finite KL. Continuous MI uses densities and must not be confused with arbitrary histogram estimates.',
advantages=r'KL directly quantifies excess log loss; mutual information can detect nonlinear dependence. Computing an exact r-by-c contingency-table MI takes $O(rc)$ work once the table is available.',
limitations=r'Distribution estimation can dominate error. Fine discretization and small samples can inflate estimated MI. Infinite KL is mathematically meaningful but requires careful numerical representation.',
mistakes=r'Do not call KL a symmetric distance. Do not replace zero predicted probabilities with an unexplained epsilon and claim the original divergence. Do not infer causality from information dependence.',
comparison=r'Jensen-Shannon divergence symmetrizes through a mixture and is bounded for finite distributions with a chosen log base. Correlation measures linear association and can be zero despite positive MI.',
exercise=r'Swap p and q in the worked KL. Answer: compute $0.75\log1.5+0.25\log0.5$, which differs from the original value. Both are nonnegative; asymmetry is expected.',
math=r'If binary X is fair and Y is independent fair binary, calculate MI. Answer: every joint cell is one quarter, equal to its marginal product, so each log ratio is zero and MI is zero.',
quiz=('Does zero correlation guarantee zero mutual information?', 'Yes', 'No', 'B', 'Nonlinear dependence can have zero linear correlation but positive mutual information.'),
project='Discretize one Iris feature at a training-defined threshold and compute its contingency table with species. Compare manual MI to the library and explain sensitivity to discretization and sample size.',
interview=r'Why can KL be infinite? Answer: a model assigns zero probability where real outcomes occur. How is MI related to uncertainty reduction? Answer: it is the difference between marginal entropy and average conditional entropy.',
summary=r'KL is directed excess log loss; mutual information compares joint behavior with independence. Respect support and separate exact definitions from noisy estimates.')

if __name__ == '__main__':
    publish(RECORDS[START:])
