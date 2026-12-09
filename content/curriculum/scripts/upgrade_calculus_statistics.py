"""Eleven inspected published calculus/statistics lessons; preserve exact conventions."""
from upgrade_pilot import augment
from upgrade_python_foundations import profile

PROFILES={
'mathematics-partial-derivatives-and-chain-rule':profile(
 'A partial derivative asks how loss changes when one control moves while the others stay fixed. The chain rule traces that change through intermediate computations.',
 'Compute prediction, then signed error, then its square. Differentiate the square with respect to prediction before multiplying by each local parameter sensitivity. This lesson uses full squared error; the backprop reference uses half squared error, so their gradients differ by a factor of two for otherwise identical inputs.',
 'At x=2,w=1,b=1,y=5, prediction is three, error minus two, loss four. Loss sensitivity to prediction is minus four. Multiplying by prediction sensitivity x=2 gives weight gradient minus eight; multiplying by bias sensitivity one gives minus four.',
 'Change only y to one. Hint 1: prediction stays three. Hint 2: recompute the signed error before differentiating. Worked solution: error two, loss four, gradients [8,4]. A loss can stay the same while the gradient reverses direction. Compare analytical derivatives with central differences only after deriving them.',
 'Do not update one parameter before computing the other’s gradient: both belong at the same old parameter point. For a shared variable appearing on multiple graph paths, add path contributions.',
 'Why do targets five and one give equal loss but opposite gradients here?',['The errors are minus two and plus two; squaring removes sign but differentiation retains it.','The bias changes automatically.','Finite differences choose signs randomly.'],0,'Loss magnitude alone cannot tell which parameter direction reduces the signed prediction error.'),
'mathematics-gradients-jacobians-and-hessians':profile(
 'A gradient lists first-order changes for one output, a Jacobian lists them for several outputs, and a Hessian describes how a scalar function’s slopes themselves change.',
 'Keep shapes visible: a scalar objective with d inputs has a length-d gradient and a d-by-d Hessian. A vector function with m outputs has an m-by-d Jacobian under this row-output convention. The quadratic Taylor formula is exact for the demonstrated quadratic; higher-order terms matter for general functions.',
 'For L=x*x+x*y+2*y*y at (1,2), value is eleven and gradient [4,9]. Moving x by 0.1 contributes 0.4 from slope plus 0.01 from curvature, yielding 11.41. Moving y by 0.1 instead contributes 0.9 plus 0.02, yielding 11.92.',
 'Use perturbation [0.1,0.1]. Hint 1: dot gradient with both changes. Hint 2: include the mixed curvature term. Worked solution: linear change 1.3; quadratic change 0.01+0.01+0.02=0.04; total 12.34. Direct substitution at (1.1,2.1) gives 1.21+2.31+8.82=12.34.',
 'A positive-semidefinite Hessian at one stationary point alone may not settle higher-order behavior. Distinguish a Jacobian’s output/input convention and never transpose it solely until shapes happen to fit.',
 'Which quantity accounts for the extra 0.01 beyond linear prediction for [0.1,0]?',['The Hessian quadratic term.','A second independent dataset.','A changed target label.'],0,'Half delta.T@H@delta equals 0.01 for this perturbation and curvature.'),
'mathematics-optimization':profile(
 'Gradient descent repeatedly walks against the local slope. The step size controls how far to walk; a correct downhill direction can still overshoot.',
 'For a positive-curvature scalar quadratic, subtracting the minimizer exposes an exact error recurrence. Its multiplier determines convergence, oscillation or divergence. Newton’s full step divides by curvature here and solves the quadratic in one step; this special case is not a general global guarantee.',
 'With curvature two, minimizer three, starting point zero and step 0.25, the error halves each time. Parameters are 1.5,2.25,2.625; losses are 2.25,0.5625,0.140625 after updates. Step 1.1 gives multiplier -1.2: sign alternates and magnitude grows.',
 'Predict steps with eta=0.5 and eta=1. Hint 1: compute 1-2*eta. Hint 2: multiply the current error. Worked solution: eta=0.5 has multiplier zero and reaches three in one step. Eta=1 has multiplier minus one, oscillating from zero to six and back without converging.',
 'A near-zero update can mean a tiny learning rate rather than stationarity. Boundary optima need not have zero unconstrained gradients. Do not transfer this quadratic’s special learning rate to an unrelated objective.',
 'Why does eta=1 fail to converge for this curvature-two quadratic?',['The error multiplier is minus one, preserving magnitude.','The derivative does not exist.','All positive learning rates diverge.'],0,'Errors alternate signs without shrinking; convergence requires strict multiplier magnitude below one.'),
'mathematics-random-variables-and-probability-distributions':profile(
 'A random variable assigns a number to each outcome. Discrete probability lives on individual values; continuous probability is area over intervals, not density height alone.',
 'Two independent Bernoulli trials produce four ordered outcomes. Grouping the two different one-success orders explains the factor of two in the binomial mass. For a uniform density, normalize height by interval width so total area equals one.',
 'At p=0.3, failure/failure has 0.7*0.7=0.49; success/failure and failure/success each have 0.21, totaling 0.42; two successes have 0.09. A uniform density over [0,0.5] has height two but only 0.5 probability over [0,0.25].',
 'Set p=0.5 and enumerate the four orders. Hint 1: every ordered pair has probability 0.25 under independence. Hint 2: combine only outcomes with the same success count. Worked solution: masses [0.25,0.5,0.25], summing to one. If trials are dependent, multiplying marginal probabilities is unjustified.',
 'A density above one is legal; an interval probability above one is not. A histogram suggesting a shape does not prove a distribution family. State independence when multiplying trial probabilities.',
 'Why is exactly one success twice p*(1-p)?',['Two disjoint ordered outcomes each have that probability.','A density must always exceed one.','The two trials are the same event.'],0,'Success/failure and failure/success are different outcomes; their probabilities add.'),
'mathematics-expected-value-and-variance':profile(
 'Expectation is a probability-weighted center. Variance measures squared spread around that center, so shifting every value changes the center but not the spread.',
 'Expanding the squared centered variable yields E[X squared] minus the square of E[X]. Sample variance uses a fitted sample mean; its n-1 correction is an unbiasedness statement under iid finite-variance sampling, whereas division by n describes the observed sample’s empirical spread.',
 'For equally likely zero and two, mean one, squared deviations [1,1], variance one. The sample [1,2,3] has mean two and squared-deviation sum two. Divide by three for empirical variance 2/3, or by two for sample estimator one. Transforming the two-point variable to 3*X+7 gives values [7,13], mean ten and variance nine.',
 'Add seven without scaling. Hint 1: recompute the mean. Hint 2: subtract the shifted mean from shifted observations. Worked solution: values [7,9], mean eight, centered deviations [-1,1], variance one. For a single observed sample, n-1 variance is undefined; do not report zero as an unbiased estimate.',
 'Linearity of expectation does not require independence. Adding variances does require accounting for covariance; uncorrelated is weaker than independent. Specify the denominator before comparing library outputs.',
 'Why does multiplying X by three multiply variance by nine?',['Centered deviations scale by three and are squared.','The probability total becomes three.','The mean always stays fixed.'],0,'Variance is an expectation of squared deviations; additive shifts cancel and multiplicative factors are squared.'),
'mathematics-sampling-and-central-limit-theorem':profile(
 'Individual measurements can remain skewed while averages across independent samples become more concentrated and approximately normal. The theorem concerns a distribution of averages.',
 'Linearity gives the mean of a sample mean. Independence removes cross-covariances when computing its variance. Standardizing sets center and scale, but the CLT additionally establishes limiting shape under its assumptions. The simulation is illustrative finite evidence, not a proof.',
 'Individual standard deviation twelve gives standard error two for n=36 and one for n=144. The simulation uses four thousand independent groups, each containing forty exponential draws, and averages along the forty-observation axis. It compares variability of those four thousand means with 1/sqrt(40).',
 'Predict errors at group sizes ten and 160. Hint 1: this exponential fixture has standard deviation one. Hint 2: divide by square root of group size. Worked solution: approximately 0.31623 and 0.07906. Simulated values vary; use justified Monte Carlo tolerances instead of demanding exact agreement.',
 'There is no universal n=30 rule. Correlated rows, infinite variance or biased sampling can invalidate the stated reasoning. Quadrupling observations halves mean uncertainty under the iid variance calculation, not individual spread.',
 'What does increasing sample count from 36 to 144 change in the sigma=12 example?',['Standard error falls from two to one; individual sigma stays twelve.','Individual sigma falls to one.','Dependence disappears automatically.'],0,'The sigma/sqrt(n) reduction concerns the sampling mean under the assumptions, not a change to the source distribution.'),
'mathematics-hypothesis-testing-and-p-values':profile(
 'A p-value compares the observed statistic with what the specified null model predicts. It does not assign a probability to the null hypothesis itself.',
 'The t statistic divides the observed mean-minus-null difference by an estimated standard error. Under iid normal sampling the reference t distribution accounts for estimating variance. A two-sided test adds both tails beyond the observed absolute statistic. Prespecification and valid sampling matter for its error-rate interpretation.',
 'For [1,2,3,4,5], mean three and squared deviations sum ten. Sample variance 2.5 gives standard error sqrt(0.5), approximately 0.7071. Against null mean two, t=1/sqrt(0.5)=sqrt(2), with four degrees of freedom. The code’s two-sided p exceeds 0.05, so this design does not reject at that threshold.',
 'Change only the null mean to three. Hint 1: retain the sample standard error. Hint 2: the numerator becomes zero. Worked solution: t=0 and the symmetric two-sided p-value is one. This does not prove exact equality or equivalence; those claims require their own design and margins.',
 'Do not interpret p as probability the null is true, non-rejection as proof of no effect, or significance as a large practical effect. Repeated hypothesis selection after viewing results changes the nominal error guarantee.',
 'What does p>0.05 establish for this prespecified test?',['It does not reject at the 0.05 threshold.','The null is certainly true.','The effect is practically zero.'],0,'The decision is conditional on the test and its assumptions; it supplies neither certainty nor an equivalence conclusion.'),
'mathematics-confidence-intervals':profile(
 'A confidence procedure is a repeatable net: across valid repeated samples it covers the fixed population parameter at its nominal frequency. One reported interval is one realized net.',
 'The t pivot combines the random sample mean and estimated standard error. Rearranging its central probability event isolates the unknown mean between random endpoints. After observing data, frequentist coverage refers to the procedure, not a posterior probability attached to the fixed parameter.',
 'With n=25, mean ten and sample standard deviation two, standard error is 0.4. The 24-degree t critical value is about 2.0639, giving margin 0.8256 and endpoints about [9.1744,10.8256]. Increasing confidence with the data fixed widens this interval.',
 'Compare 95% and 99% intervals. Hint 1: keep 0.4 unchanged. Hint 2: replace t.ppf(0.975,24) with t.ppf(0.995,24). Worked solution: the new critical value is larger, so the lower endpoint decreases and the upper endpoint increases. Do not claim a new-observation prediction interval has the same width as a mean interval.',
 'A narrow interval can still be invalid under biased sampling or dependence. Repeating many separate nominal intervals does not automatically provide the same simultaneous coverage.',
 'Why does raising confidence with fixed observations widen the interval?',['The reference distribution’s central region requires a larger critical multiplier.','The sample mean must change.','More confidence eliminates sample variation.'],0,'The same estimated standard error is multiplied by a larger quantile to cover more reference probability.'),
'mathematics-maximum-likelihood-estimation':profile(
 'Likelihood asks which parameter best explains the observations already seen. The observations are fixed in this comparison; the parameter varies.',
 'Independence turns the joint Bernoulli likelihood into a product. Taking logs converts it into a weighted sum of log p and log(1-p). Interior calculus finds a candidate; curvature and boundary checks establish whether that candidate is a maximum. Continuous likelihood values are densities, not event probabilities.',
 'Three successes and one failure yield p_hat=3/4. At 0.75 the ordered sample likelihood is 0.75 cubed times 0.25=0.10546875; at 0.5 it is 0.0625. This ordered-data likelihood does not include the binomial count’s combinatorial factor, which would not change the maximizing p.',
 'Analyze five failures. Hint 1: the likelihood is (1-p)**5. Hint 2: it decreases over [0,1]. Worked solution: its maximum occurs at p=0, on the boundary. The provided interior log expression needs a deliberate zero-times-log-zero convention or support-aware branch; naively evaluating 0*np.log(0) can produce NaN.',
 'A finite-sample MLE is not certainty about the population parameter or necessarily unbiased. Do not use an interior derivative formula at excluded boundary points without checking the likelihood itself.',
 'Why is p_hat=0.75 a candidate for the four-observation interior maximum?',['It sets k-n*p to zero with k=3,n=4.','The observed labels all equal 0.75.','Likelihood must equal one at a maximum.'],0,'The derivative equation reduces to the observed success fraction, and negative second derivative establishes the interior maximum.'),
'mathematics-entropy-and-cross-entropy':profile(
 'Entropy is uncertainty under a distribution’s own probabilities. Cross entropy asks how costly it is to code or predict outcomes using a possibly mistaken probability assignment.',
 'True probabilities weight how often outcomes occur; predicted probabilities go inside the logarithm. Natural logs yield nats and base-two logs yield bits. A one-hot label’s loss is the negative log of its assigned probability. Support matters: assigning zero probability to a possible outcome incurs infinite loss.',
 'For a fair binary source, each outcome contributes -0.5*log(0.5), totaling log two, about 0.6931 nats. Predicting [0.9,0.1] instead gives about 1.2040 nats. Its common negative outcome is assigned too little probability; overconfidence increases expected loss.',
 'Convert the fair entropy to bits. Hint 1: log base conversion divides natural log by log two. Hint 2: simplify the ratio. Worked solution: log(2)/log(2)=one bit. Then compare a single observed outcome predicted with probability 0.01 versus 0.5: losses are about 4.6052 versus 0.6931 nats.',
 'Do not compare losses computed with different log bases without conversion. Cross entropy uses the true-distribution weighting, not predicted probabilities as weights on their own logs. Numerical clipping changes the original objective and must be stated.',
 'Why does the [0.9,0.1] forecast lose more on the fair source than [0.5,0.5]?',['It assigns too little probability to an outcome occurring half the time.','Its probabilities fail to sum to one.','Entropy is negative for every binary distribution.'],0,'Both outcomes are equally frequent, so unjustified asymmetry worsens their average negative log probability.'),
'mathematics-kl-divergence-and-mutual-information':profile(
 'KL compares one distribution with another while keeping a direction. Mutual information compares a joint distribution with the product of its marginals, measuring dependence.',
 'In KL(p||q), p weights the log ratio p/q. It is nonnegative but not symmetric. A positive p with zero q contributes infinite divergence. Zero-p contributions use a limiting zero convention. Mutual information uses the same construction with joint probabilities as p and independent marginals as q.',
 'For p=[0.5,0.5], q=[0.75,0.25], KL is half log(4/3), about 0.14384 nats. Identical fair binary variables have joint mass 0.5 on each diagonal cell. Marginal products are 0.25 everywhere; each positive ratio is two, giving mutual information log two. Independent fair variables instead have joint 0.25 in every cell and information zero.',
 'Reverse p and q. Hint 1: change both the outer weights and the ratio. Hint 2: do not merely negate the old answer. Worked solution: 0.75*log(1.5)+0.25*log(0.5), about 0.13081 nats. Both directions are nonnegative but unequal. The joint example masks zero joint cells; zero predicted mass on positive support must still be detected separately.',
 'Do not call KL a metric or infer independence from zero linear correlation. An estimated mutual information depends on finite-data bias and discretization/estimator choices.',
 'What would q_i=0 with p_i>0 mean for KL(p||q)?',['An infinite penalty under the exact definition.','A zero contribution to discard.','A symmetric distance of minus one.'],0,'The reference assigns zero probability to a genuinely possible event; the log ratio diverges positively.')
}

MATH={
'mathematics-partial-derivatives-and-chain-rule':[
 (r'u=wx+b,\quad e=u-y,\quad L=e^2','x is fixed input, w weight, b bias, y target, u prediction, e signed error and L full squared loss.'),
 (r'\partial L/\partial u=2(u-y)','Differentiate the outer square with respect to its prediction argument.'),
 (r'\partial u/\partial w=x,\quad\partial u/\partial b=1','Hold the other parameter fixed on each local derivative.'),
 (r'\partial L/\partial w=2(u-y)x=2(-2)(2)=-8','Multiply along the weight-to-prediction-to-loss path.'),
 (r'\partial L/\partial b=2(u-y)=-4','The bias path has local sensitivity one; both derivatives use the same old parameters.')],
'mathematics-gradients-jacobians-and-hessians':[
 (r'L(x,y)=x^2+xy+2y^2','Here x and y are two input coordinates, not a feature and target; L is a scalar quadratic.'),
 (r'\nabla L=(2x+y,x+4y)^T','Differentiate once with respect to each coordinate to collect the gradient.'),
 (r'H=\begin{bmatrix}2&1\\1&4\end{bmatrix}','Differentiate the gradient entries to obtain the Hessian H.'),
 (r'L(v+\delta)=L(v)+(\nabla L(v))^T\delta+\tfrac12\delta^TH\delta','v denotes the current coordinate vector and delta a perturbation; this expansion is exact for the quadratic.'),
 (r'L((1,2)^T+(0.1,0)^T)=11+0.4+0.01=11.41','Insert the point and perturbation to separate first-order and curvature changes.')],
'mathematics-optimization':[
 (r'J(w)=\tfrac a2(w-c)^2,\quad a>0','w is the parameter, c the unique minimizer, a positive curvature and J the loss.'),
 (r'J\prime(w)=a(w-c)','Differentiate the half-scaled square.'),
 (r'w_{t+1}=w_t-\eta a(w_t-c)','eta is a positive learning rate and t the update index.'),
 (r'e_{t+1}=(1-\eta a)e_t,\quad e_t=w_t-c','Subtract c and factor the error to expose its exact multiplier.'),
 (r'|1-\eta a|<1\Longleftrightarrow0<\eta<2/a','Strictly shrinking error magnitudes give convergence for this scalar quadratic.')],
'mathematics-random-variables-and-probability-distributions':[
 (r'P(K=0)=(1-p)^2=0.49','K counts successes in two independent Bernoulli trials, each with success probability p=0.3.'),
 (r'P(K=1)=p(1-p)+(1-p)p=0.42','Add the two disjoint ordered one-success outcomes.'),
 (r'P(K=2)=p^2=0.09','Independence multiplies the two success probabilities.'),
 (r'0.49+0.42+0.09=1','All possible success counts exhaust the outcome space.'),
 (r'P(0\le X\le0.25)=\int_0^{0.25}2\,dx=0.5','In the independent uniform example X lies in [0,0.5]; probability is density area, not height.')],
'mathematics-expected-value-and-variance':[
 (r'\mu=E[X],\quad\operatorname{Var}(X)=E[(X-\mu)^2]','mu is the population mean; variance is expected squared deviation for a finite-second-moment variable X.'),
 (r'E[(X-\mu)^2]=E[X^2]-2\mu E[X]+\mu^2','Expand the square and use linearity of expectation.'),
 (r'\operatorname{Var}(X)=E[X^2]-\mu^2','Substitute E[X]=mu to combine the final terms.'),
 (r'E[X]=1,\quad E[X^2]=2,\quad\operatorname{Var}(X)=2-1=1','Evaluate the equal-probability variable taking zero and two.'),
 (r'\operatorname{Var}(3X+7)=E[(3(X-\mu))^2]=9\operatorname{Var}(X)=9','The shift cancels from centered deviations; scaling is squared.')],
'mathematics-sampling-and-central-limit-theorem':[
 (r'\bar X=n^{-1}\sum_{i=1}^nX_i,\quad E[\bar X]=\mu','X_i are iid observations with finite mean mu and variance sigma squared; n is sample count.'),
 (r'\operatorname{Var}(\bar X)=n^{-2}\sum_i\operatorname{Var}(X_i)','Independence removes cross-covariances in the sum.'),
 (r'\operatorname{Var}(\bar X)=n^{-2}n\sigma^2=\sigma^2/n','Each observation has the same finite variance sigma squared.'),
 (r'\mathrm{SE}=\sigma/\sqrt n=12/\sqrt{36}=2','Standard error is the square root of the mean’s sampling variance.'),
 (r'12/\sqrt{144}=1','Quadrupling n halves standard error under the same assumptions.')],
'mathematics-hypothesis-testing-and-p-values':[
 (r'\bar x=3,\quad\sum_i(x_i-\bar x)^2=10','For observed sample x=(1,2,3,4,5), compute its mean and squared deviations.'),
 (r's^2=10/(5-1)=2.5','s squared estimates population variance with n-1 degrees of freedom.'),
 (r'\mathrm{SE}=s/\sqrt5=\sqrt{0.5}','Convert sample spread into an estimated standard error of the mean.'),
 (r't=(\bar x-\mu_0)/\mathrm{SE}=(3-2)/\sqrt{0.5}=\sqrt2','mu_0 is the null mean two; t is the observed standardized difference.'),
 (r'p=2P(T_4\ge|t|)','T_4 is a t-distributed reference variable with four degrees of freedom under iid normal sampling; symmetry combines two tails.')],
'mathematics-confidence-intervals':[
 (r'P(-c\le(\bar X-\mu)/(S/\sqrt n)\le c)=1-\alpha','Under iid normal sampling, c is the upper 1-alpha/2 t quantile with n-1 degrees of freedom, S sample standard deviation and mu the fixed mean.'),
 (r'P(\bar X-cS/\sqrt n\le\mu\le\bar X+cS/\sqrt n)=1-\alpha','Multiply by positive standard error and rearrange the same event to isolate mu.'),
 (r'\widehat{\mathrm{SE}}=2/\sqrt{25}=0.4','Insert the observed standard deviation and count.'),
 (r'c\approx2.0639,\quad c\widehat{\mathrm{SE}}\approx0.8256','For alpha=0.05 and 24 degrees of freedom, calculate the margin.'),
 (r'[10-0.8256,10+0.8256]\approx[9.1744,10.8256]','Apply the margin to the observed mean ten, giving the realized interval.')],
'mathematics-maximum-likelihood-estimation':[
 (r'\ell(p)=k\log p+(n-k)\log(1-p)','n is independent Bernoulli observation count, k successes, p success probability and ell the log likelihood; first assume p is strictly between zero and one.'),
 (r'\ell\prime(p)=k/p-(n-k)/(1-p)','Differentiate both logarithms, retaining the negative inner derivative of 1-p.'),
 (r'k(1-p)-(n-k)p=0\Longrightarrow k-np=0','Set the derivative to zero and multiply by the positive interior denominator p(1-p).'),
 (r'\widehat p=k/n=3/4=0.75','Solve the stationary equation for the observed nondegenerate sample.'),
 (r'\ell^{\prime\prime}(p)=-k/p^2-(n-k)/(1-p)^2<0','Negative curvature proves the interior maximum; all-success or all-failure samples need separate boundary reasoning.')],
'mathematics-entropy-and-cross-entropy':[
 (r'H(p)=-\sum_ip_i\log p_i','p_i are true outcome probabilities; H is entropy in nats when log is natural.'),
 (r'H(p)=-2(0.5\log0.5)=\log2\approx0.693147','Evaluate the fair binary source.'),
 (r'H(p,q)=-\sum_ip_i\log q_i','q_i are forecast probabilities with positive mass on true support; only the log argument changes.'),
 (r'H(p,q)=-0.5\log0.9-0.5\log0.1\approx1.203973','Compute cross entropy for the asymmetric forecast on the fair source.'),
 (r'H_{\mathrm{bits}}(p)=H(p)/\log2=1','Convert nats to bits using the change-of-base identity.')],
'mathematics-kl-divergence-and-mutual-information':[
 (r'D_{\mathrm{KL}}(p\Vert q)=\sum_{i:p_i>0}p_i\log(p_i/q_i)','p and q are normalized discrete distributions; assume q_i>0 wherever p_i>0 for a finite result.'),
 (r'D_{\mathrm{KL}}(p\Vert q)=\tfrac12\log(2/3)+\tfrac12\log2=\tfrac12\log(4/3)','Insert p=(0.5,0.5), q=(0.75,0.25), then combine logarithms.'),
 (r'I(X;Y)=\sum_{x,y:p_{xy}>0}p_{xy}\log\frac{p_{xy}}{p_xp_y}','Mutual information compares joint probabilities p_xy with the product of their marginals p_x and p_y.'),
 (r'I(X;Y)=2(0.5\log(0.5/0.25))=\log2','For identical fair binary variables, only the two diagonal cells have positive mass.')]
}

if __name__=='__main__':
    for lid,activity in PROFILES.items():
        activity['derivation']=MATH[lid]
        augment(lid,activity,stage='calculus-statistics-11')
