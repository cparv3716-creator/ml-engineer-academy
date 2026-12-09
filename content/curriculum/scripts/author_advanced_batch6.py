"""Authored forecasting and recommendation foundations."""
from advanced_authoring import author, optional_example

def run():
    author('specialized','autocorrelation-and-differencing',
      title='Autocorrelation and differencing: diagnose dependence without leakage',
      intro='Autocorrelation measures association between a series and lagged versions of itself. Differencing transforms level observations into changes. They are connected diagnostic tools, but a correlation pattern does not prove causality and differencing is not an automatic improvement.',
      objective='calculate a stated sample ACF convention, implement ordinary and seasonal differences and invert a forecast transformation.',
      why='Forecasts can exploit dependence across time, while unstable levels can violate a model\'s assumptions. Lag diagnostics reveal repeating relationships; differencing can remove particular trend or seasonal structures before fitting.',
      use='Daily demand may correlate with yesterday and the same weekday last week. A sudden business shift can also create apparent correlation, so inspect time plots and domain changes before interpreting an ACF chart.',
      intuition='Slide a copy of the series along time and compare aligned values. Differencing instead asks how much the series changed since a chosen previous observation, converting levels into increments.',
      theory='Sample ACF definitions differ in denominator adjustments. This lesson centers by the full sample mean and divides lagged cross-products by the total centered sum of squares. Constant series have zero denominator and need explicit handling. Differencing once removes a deterministic linear trend from noiseless data but changes noise dependence; differencing independent noise creates a moving-average structure. Seasonal differencing subtracts a lagged seasonal value, not the seasonal average. Over-differencing can add unnecessary instability. Forecasts made on differences must be reconstructed using only available anchor levels and recursively predicted increments.',
      math=r'$\hat\rho(k)=\sum_{t=k}^{T-1}(y_t-\bar y)(y_{t-k}-\bar y)/\sum_{t=0}^{T-1}(y_t-\bar y)^2$. Ordinary difference is $\Delta y_t=y_t-y_{t-1}$; seasonal difference at period s is $y_t-y_{t-s}$.',
      symbols=r'T is sample count, k a nonnegative lag, y observations and y-bar their full sample mean. Rho-hat is the chosen sample autocorrelation. Delta denotes first difference; s is a positive seasonal lag measured in observation steps, not calendar days unless frequency is daily.',
      derive='Center observations, multiply the aligned lagged pairs and normalize by total centered energy. For first differences, subtract each prior level. To invert a sequence of forecast increments, begin with the last observed level and cumulatively add each predicted increment. Seasonal inversion uses the appropriate past or recursively forecast seasonal anchor.',
      numeric='For [1,2,3,4], mean=2.5 and centered sum of squares=5. Lag-one cross-products sum to 1.25, so the stated ACF is 0.25. First differences are [1,1,1]. Starting from last level four, forecast increments [1,2] reconstruct levels [5,7].',
      code='''y=[1.,2.,3.,4.]; mean=sum(y)/len(y); centered=[v-mean for v in y]
acf=sum(centered[t]*centered[t-1] for t in range(1,len(y)))/sum(v*v for v in centered)
assert acf==.25
diff=[y[t]-y[t-1] for t in range(1,len(y))]
assert diff==[1.,1.,1.]
level=4.; forecast=[]
for change in [1.,2.]: level+=change; forecast.append(level)
assert forecast==[5.,7.]''',
      numpy='''import numpy as np
y=np.array([10.,12.,11.,13.,12.,14.])
np.testing.assert_allclose(y[2:]-y[:-2],[1.,1.,1.,1.])
np.testing.assert_allclose(np.diff([1.,2.,3.,4.]),[1.,1.,1.])
np.testing.assert_allclose(4+np.cumsum([1.,2.]),[5.,7.])''',
      framework='Pandas diff expresses lag choice explicitly. NaNs at the beginning represent missing historical anchors and must not be backfilled using future values.\n\n```python\nimport pandas as pd\ns=pd.Series([10.,12.,11.,13.])\nd=s.diff(2)\nassert d.isna().tolist()==[True,True,False,False]\nassert d.dropna().tolist()==[1.,1.]\n```',
      output='The hand ACF agrees with its explicitly chosen denominator; it is not expected to equal a Pearson correlation computed only on shortened lag pairs. Differences and reconstruction check time alignment.',
      visual='levels -> lag diagnostics -> chosen difference -> fitted forecast changes -> anchor + cumulative reconstruction',
      practical='Plot levels and transformed values, assess residual dependence and compare undifferenced baselines. Fit transformation choices on training history and evaluate reconstructed forecasts on the original scale.',
      assumptions='Observations are equally spaced and correctly ordered. The ACF example has nonzero sample variation. Seasonal period is meaningful and sufficiently observed.',
      advantages='Lag diagnostics and differencing are inexpensive and transparent. Exact reconstruction tests catch common offset and anchor mistakes.',
      limits='Short-series ACF is noisy; structural breaks and trends can distort interpretation. Differencing can amplify measurement noise and remove useful level information.',
      mistakes='Using future anchors, confusing seasonal lag with a mean, treating significant correlation as causation and repeatedly differencing until a chart looks flat are unreliable practices.',
      compare='Detrending estimates and removes a deterministic component; differencing subtracts observed lagged levels. Both alter assumptions and require separate validation.',
      exercise='Difference [3,6,9,12] twice. Answer: first differences [3,3,3], then [0,0]. This noiseless arithmetic does not establish that twice differencing real data is appropriate.',
      problem='Why is ACF undefined for a constant series under this formula? Answer: every centered value is zero, so the denominator is zero; return a documented special value or reject the request.',
      quiz='Is the stated full-mean ACF always identical to Pearson correlation on two shortened lag arrays? A: yes; B: no. Answer B. Centering and normalization conventions differ.',
      project='Build a lag-diagnostic notebook with trend, seasonal and independent synthetic processes. Deliver denominator conventions, difference/inversion tests and rolling-origin forecasts compared on original units.',
      interview='Why can over-differencing hurt? Answer: it can create unnecessary dependence and noisy forecasts. Why invert before evaluation? Answer: business error is usually measured on the original target scale.',
      summary='State ACF conventions, align lag operations and reconstruct forecasts from valid anchors. Differencing changes the process and must earn its place through evaluation.',
      refs=[('Forecasting differencing','https://otexts.com/fpp3/stationarity.html'),('Pandas diff','https://pandas.pydata.org/docs/reference/api/pandas.Series.diff.html')])

    author('specialized','lag-features',
      title='Lag features: supervised forecasting with availability-safe rows',
      intro='Lag features turn historical observations into inputs for a supervised forecast. The central requirement is information availability: every feature must have been knowable at the forecast origin. Valid-looking table shapes do not establish this property.',
      objective='construct lag and rolling features without target leakage and distinguish one-step from recursive multi-step prediction.',
      why='Standard regressors expect fixed feature rows. Lag engineering supplies those rows from ordered history, allowing linear models or tree ensembles to learn temporal relationships.',
      use='A daily sales forecast may use yesterday\'s sales and the previous week\'s mean. The current day\'s final sales cannot appear in the row used to predict that same quantity.',
      intuition='Stand at the forecast date and cover everything that had not arrived yet. Build the feature row using only the visible history. Repeat that exercise for each historical training row.',
      theory='A lag-one feature at target time t is the observation at t-1. Rolling aggregates must be shifted before the target row is scored; a centered or unshifted rolling window can include the target or future data. Exogenous variables need availability timestamps: a weather forecast issued yesterday differs from tomorrow\'s realized weather. For multiple series, shift within entity groups and prevent one entity\'s tail from becoming another\'s history. Multi-step strategies include recursive prediction, separate direct horizon models and multioutput models. Recursive features must use predicted values once observed history ends, increasing error propagation.',
      math=r'For horizon h from origin t, target is $y_{t+h}$ and permitted features include $y_t,y_{t-1},\ldots$. A trailing mean available at t is $m_t=w^{-1}\sum_{j=0}^{w-1}y_{t-j}$. When indexing rows by one-step target date u, shift the window to end at u-1.',
      symbols=r't is the forecast origin, h a positive horizon, u target date, w rolling width and m a historical mean. y denotes observations known by the stated origin. Release delays can make even recent dated observations unavailable.',
      derive='Choose whether the table index represents origin or target date. For a target-date one-step table, shift the target series by one to obtain latest-known history. Apply a trailing window to that shifted series. Drop incomplete historical rows or use an explicit missing-history policy. Split by time before fitting transformations and evaluate using the same information schedule as deployment.',
      numeric='For levels [10,20,30,40], the row predicting 40 can use lag one 30 and a two-observation trailing mean of (20+30)/2=25. An unshifted mean of (30+40)/2=35 leaks the target.',
      code='''y=[10.,20.,30.,40.]; target_index=3
lag1=y[target_index-1]
rolling=sum(y[target_index-2:target_index])/2
assert lag1==30. and rolling==25.
leaked=sum(y[target_index-1:target_index+1])/2
assert leaked==35. and leaked!=rolling''',
      numpy='''import numpy as np
y=np.array([10.,20.,30.,40.])
X=np.column_stack([y[1:-1],y[:-2]])
target=y[2:]
np.testing.assert_array_equal(X,[[20.,10.],[30.,20.]])
np.testing.assert_array_equal(target,[30.,40.])
assert X.shape[0]==target.shape[0]''',
      framework='Pandas shift before rolling expresses the availability boundary. For multiple entities use group-local transformations rather than a global shift.\n\n```python\nimport pandas as pd\ns=pd.Series([10.,20.,30.,40.])\nlag=s.shift(1); mean=lag.rolling(2).mean()\nassert lag.iloc[3]==30. and mean.iloc[3]==25.\nassert mean.iloc[:2].isna().all()\n```',
      output='The values distinguish a correct historical mean from a target-contaminated one. Matrix alignment verifies row construction, not the predictive value of those features.',
      visual='ordered entity history -> availability shift -> lag / rolling inputs -> time split -> horizon-specific target',
      practical='Store origin, target timestamp, entity and feature-availability metadata. Test a row by perturbing future values: its features must remain unchanged.',
      assumptions='Data are correctly ordered within entity and observation release times are known. Window width and horizon match the deployment task.',
      advantages='Lag tables reuse efficient supervised estimators and allow interpretable historical features. Availability tests can be written independently of model choice.',
      limits='Recursive forecasts accumulate error; long windows lose recent responsiveness; limited history creates missing features. Irregular timestamps need explicit resampling or elapsed-time treatment.',
      mistakes='Using centered windows, shifting across entities, training with realized future covariates and evaluating only one-step forecasts for a multi-step deployment produce optimistic results.',
      compare='ARIMA models encode lag relationships parametrically. Lag-feature regressors allow nonlinear feature interactions but require careful construction and horizon protocols.',
      exercise='Perturb the value 40 to 400 while keeping the row predicting that value. Answer: its lag one and prior-two mean remain 30 and 25. Add this as a leakage invariant.',
      problem='At origin t, is y_(t+2) a valid input for predicting y_(t+1)? Answer: no unless it is separately known in advance under a defensible data contract, which ordinary future realized targets are not.',
      quiz='Should a historical rolling target mean usually include the current target when rows are indexed by target date? A: yes; B: no. Answer B. Shift to the last available observation first.',
      project='Create a multi-entity synthetic demand lag table with release times. Deliver group-local shifts, future-perturbation tests, rolling-origin splits and recursive versus direct horizon evaluation.',
      interview='Why distinguish origin and target dates? Answer: feature availability is defined at origin. Why group shifts? Answer: entities do not share one continuous observation history.',
      summary='Lag features are an information contract. Define origin, horizon and release times, then test that future changes cannot alter historical inputs.',
      refs=[('Scikit-learn lagged forecasting example','https://scikit-learn.org/stable/auto_examples/applications/plot_time_series_lagged_features.html'),('Pandas shift','https://pandas.pydata.org/docs/reference/api/pandas.Series.shift.html')])

    author('specialized','arima-and-sarima',
      title='ARIMA and SARIMA: autoregression, innovations and seasonal operators',
      intro='ARIMA models relate transformed observations to earlier transformed values and earlier forecast innovations. SARIMA adds seasonal lag structure. Understanding the operators clarifies model orders and prevents confusing moving-average innovations with a rolling mean of observed data.',
      objective='interpret p,d,q and seasonal orders, calculate an AR forecast and specify a leakage-safe fitting protocol.',
      why='Some series can be modeled with a compact linear dependence structure after appropriate differencing. Seasonal operators describe repeating lag relationships without manually adding every seasonal feature.',
      use='A regularly sampled demand series with stable residual structure may support an ARIMA baseline. Business changes, intermittent demand or unavailable future covariates can limit that baseline and require alternative modeling.',
      intuition='First transform levels into a more stable signal. Predict it from past transformed values and past surprises. Seasonal terms repeat the same idea at a chosen periodic lag.',
      theory='AR order p counts autoregressive lags; d counts ordinary differencing; MA order q counts lagged innovations in the specified representation. Innovations are one-step prediction errors under the model, not a moving mean of raw observations. Seasonal P,D,Q use lag multiples of period s. Stationarity and invertibility constrain parameter roots; differencing order is not chosen solely by minimizing in-sample loss. Fit candidate models on training history, inspect residual diagnostics and evaluate rolling-origin forecasts. Deterministic trend treatment changes after differencing and differs across APIs. Confidence or prediction intervals rely on fitted model assumptions and need empirical coverage checks.',
      math=r'Using backshift $By_t=y_{t-1}$, a simplified ARIMA equation is $\phi(B)(1-B)^dy_t=\theta(B)\epsilon_t$, omitting deterministic terms. SARIMA adds $\Phi(B^s)(1-B^s)^D$ on the left and $\Theta(B^s)$ on the innovation side.',
      symbols=r'B shifts one time step, y is the series, d,D ordinary/seasonal difference orders and s seasonal period. Phi/lowercase phi are seasonal/nonseasonal autoregressive polynomials; Theta/lowercase theta are moving-average polynomials. Epsilon is a zero-mean innovation under the model assumptions.',
      derive=r'For AR(1), write $y_t=c+ay_{t-1}+\epsilon_t$. Taking the conditional expectation with zero-mean future innovation gives one-step forecast $c+ay_t$. Substitute that forecast recursively for later horizons. When stationary with |a| below one, solve $\mu=c+a\mu$ to obtain long-run mean $c/(1-a)$.',
      numeric='For AR(1) with c=2, a=0.5 and last observation ten, one-step forecast is seven and two-step forecast 5.5. The stationary mean is four. An ordinary difference of [10,12,15] is [2,3], not a fitted ARIMA model by itself.',
      code='''c=2.; a=.5; last=10.
one=c+a*last; two=c+a*one
assert one==7. and two==5.5
assert c/(1-a)==4.
assert [12-10,15-12]==[2,3]''',
      numpy='''import numpy as np
level=10.; forecasts=[]
for _ in range(10):
    level=2+.5*level; forecasts.append(level)
assert abs(forecasts[-1]-4)<.01
seasonal=np.array([10.,20.,11.,21.,12.,22.])
np.testing.assert_allclose(seasonal[2:]-seasonal[:-2],[1.,1.,1.,1.])''',
      framework=optional_example('Statsmodels exposes ordinary and seasonal orders in one ARIMA interface. This small synthetic fit demonstrates API use, not order selection or a claimed forecast benchmark.','''import numpy as np
from statsmodels.tsa.arima.model import ARIMA
rng=np.random.default_rng(5); y=np.zeros(100)
for t in range(1,len(y)): y[t]=.5*y[t-1]+rng.normal(scale=.2)
fit=ARIMA(y[:80],order=(1,0,0),trend='n').fit()
forecast=fit.forecast(steps=3)
assert forecast.shape==(3,) and np.isfinite(forecast).all()'''),
      output='The recursive AR example approaches its long-run mean. The seasonal difference removes the constructed alternating levels. The optional fit must be evaluated on its held-out tail before any accuracy conclusion.',
      visual='ordered levels -> ordinary / seasonal differences -> AR + innovation dynamics -> forecast -> invert transforms',
      practical='Compare naive and seasonal-naive baselines. Bound search orders using available history and domain knowledge, inspect convergence warnings and report interval coverage at each horizon.',
      assumptions='The transformed process satisfies an adequate linear dependence and innovation model. Seasonal period and sampling frequency are known. Future innovations have conditional mean zero.',
      advantages='Compact models provide interpretable lag structure and model-based forecast intervals. Established implementations support diagnostics and likelihood-based fitting.',
      limits='Nonlinear regime changes, irregular data and short seasonal history can violate assumptions. Large order searches can overfit validation choices.',
      mistakes='Calling an observed rolling average an MA(q) innovation model, fitting on the test horizon, ignoring convergence warnings and treating stationary mean formulas as valid at a=1 are incorrect.',
      compare='Exponential smoothing models level/trend/seasonal components differently. Lag-feature regressors can express nonlinear effects but need the same availability-safe evaluation.',
      exercise='Set a=1 in the AR recurrence. Answer: the stationary mean formula no longer exists through division by 1-a. The process needs a different interpretation and assumptions.',
      problem='What does seasonal differencing at period twelve compute? Answer: y_t-y_(t-12). It is not subtraction of the mean of the prior twelve observations.',
      quiz='Does MA(q) in ARIMA mean a q-observation rolling average of y? A: yes; B: no. Answer B. It models lagged innovations under the specified stochastic representation.',
      project='Build an optional Statsmodels forecasting baseline on a documented regular series. Deliver train-only order selection, residual diagnostics, rolling-origin errors, naive comparisons and interval coverage. Keep all reported results tied to an executed run.',
      interview='Why inspect residual autocorrelation? Answer: remaining predictable structure can indicate model misspecification. Why distinguish prediction intervals from point errors? Answer: uncertainty quality needs separate evaluation.',
      summary='ARIMA combines differencing with autoregressive and innovation dynamics; SARIMA adds seasonal operators. Operators, assumptions and chronological evaluation define its meaning.',
      refs=[('Statsmodels ARIMA','https://www.statsmodels.org/stable/generated/statsmodels.tsa.arima.model.ARIMA.html'),('Forecasting ARIMA','https://otexts.com/fpp3/arima.html')])

    author('specialized','forecasting-and-evaluation',
      title='Forecast evaluation: rolling origins, horizons and honest baselines',
      intro='A forecast is made at an origin using only information available then. Evaluation must reproduce that situation at relevant horizons. Random row splits and one aggregate score can conceal leakage, horizon degradation or unstable performance.',
      objective='construct rolling-origin evaluation, compute horizon errors and compare naive forecasts under an explicit protocol.',
      why='Forecast deployment repeatedly predicts the future from changing history. A single random holdout cannot represent the chronology or repeated updates of that process.',
      use='An inventory system may need one-day and seven-day forecasts with different cost consequences. A model that performs well tomorrow can still be poor at the ordering horizon that matters.',
      intuition='Move a historical clock forward, stop at each origin, train or update as planned and predict the next requested steps. Score those predictions only after revealing the future observations.',
      theory='An expanding window retains all earlier history; a sliding window limits training to recent history. Refit cadence must match the intended service or be reported as an experimental difference. Naive forecasts repeat the latest observation; seasonal-naive forecasts repeat the matching previous seasonal position. Evaluate errors by horizon, entity and time regime. Overlapping forecast windows produce dependent errors, so naive independent standard errors may be misleading. MAPE is undefined at zero targets and unstable near zero; MAE and RMSE use target units, while scaled metrics require a training-only denominator. Prediction intervals need coverage and width evaluation, not just point accuracy.',
      math=r'$e_{t,h}=y_{t+h}-\hat y_{t+h\mid t}$. For N scored origin-horizon pairs, $MAE=N^{-1}\sum|e|$ and $RMSE=\sqrt{N^{-1}\sum e^2}$. Empirical interval coverage is the fraction with $l_{t,h}\leq y_{t+h}\leq u_{t,h}$.',
      symbols=r't is forecast origin, h positive horizon, y observed future value and y-hat a prediction made using origin-t information. e is forecast error, N the number of scored pairs, and l,u lower/upper interval bounds. Count pairs and aggregation weights explicitly.',
      derive='List evaluation origins, available training timestamps and horizons before fitting. At each origin create the permitted training data, fit or update according to policy and save forecasts. Join predictions to later realized values by entity, origin and horizon. Compute per-horizon errors first, then a documented weighted aggregate and baseline comparison.',
      numeric='For true future values [12,14] and predictions [10,10], errors are [2,4], MAE=3 and RMSE=sqrt(10), about 3.1623. A [9,13] interval covers the first target but not the second, giving 50% coverage on this tiny illustration.',
      code='''import math
y=[12.,14.]; pred=[10.,10.]; e=[a-b for a,b in zip(y,pred)]
assert sum(abs(v) for v in e)/len(e)==3.
assert abs(math.sqrt(sum(v*v for v in e)/len(e))-math.sqrt(10))<1e-12
coverage=sum(9<=v<=13 for v in y)/len(y)
assert coverage==.5''',
      numpy='''import numpy as np
y=np.arange(10.,18.); origins=[3,4,5]; horizon=2
errors=[]
for t in origins:
    available=y[:t+1]; forecast=np.repeat(available[-1],horizon)
    errors.append(y[t+1:t+1+horizon]-forecast)
E=np.array(errors)
np.testing.assert_allclose(E,[[1.,2.]]*3)
np.testing.assert_allclose(np.abs(E).mean(axis=0),[1.,2.])''',
      framework='TimeSeriesSplit creates chronological training/validation index blocks. Its gap can enforce a separation policy, but the caller still defines horizons, release delays and retraining cadence.\n\n```python\nimport numpy as np\nfrom sklearn.model_selection import TimeSeriesSplit\nfor train,test in TimeSeriesSplit(n_splits=3,test_size=2,gap=1).split(np.arange(12)):\n    assert train.max()+1<test.min()\n    assert len(test)==2\n```',
      output='The naive synthetic ramp errors increase with horizon exactly as expected. Interval coverage on two cases illustrates counting only; it is far too small to establish calibrated uncertainty.',
      visual='origin -> available history -> fit/update -> horizon forecasts -> later observations -> paired baseline errors',
      practical='Persist origin/horizon keys, compare the same cases for every model and audit data release times. Report failures, missing forecasts and business-weighted errors rather than silently dropping difficult origins.',
      assumptions='Targets eventually become observable and predictions are stored before that reveal. Time steps and update policies are well-defined.',
      advantages='Rolling origins reproduce repeated deployment decisions and reveal horizon-specific degradation. Simple baselines make added complexity accountable.',
      limits='Historical regimes may not cover future changes. Overlapping errors are dependent and intervals may be misspecified.',
      mistakes='Selecting models on final test windows, using realized future covariates, mixing horizons in an unexplained mean and reporting MAPE with zero targets distort conclusions.',
      compare='A static holdout is simpler but samples fewer origins. Rolling and sliding evaluations trade computation and recency; their protocols should match the intended decision.',
      exercise='Compute MAE separately for horizons one and two in the synthetic ramp. Answer: one and two respectively. Their equal-weight average is 1.5, but a business policy may weight horizons differently.',
      problem='Why can two overlapping forecast windows have dependent errors? Answer: they share training history and often the same realized target dates, violating independent-observation assumptions.',
      quiz='Does a chronological index split alone define the whole forecasting evaluation protocol? A: yes; B: no. Answer B. Horizon, availability, fitting cadence and aggregation still need specification.',
      project='Create a complete rolling-origin naive/seasonal-naive benchmark on a documented synthetic series. Deliver saved predictions, per-horizon metrics, interval diagnostics and an optional fitted-model comparison with real executed results.',
      interview='Why report a naive baseline? Answer: it tests whether model complexity adds value. Why store forecasts at origin? Answer: it prevents later information from contaminating reconstructed predictions.',
      summary='Forecast evaluation is a time-indexed experiment. Preserve availability, origin and horizon, compare identical cases and measure uncertainty separately.',
      refs=[('Forecasting accuracy','https://otexts.com/fpp3/accuracy.html'),('Scikit-learn TimeSeriesSplit','https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html')])

    recommendation_lessons()


def recommendation_lessons():
    author('specialized','content-based-filtering',
      title='Content-based recommendation: item features and user profiles',
      intro='Content-based recommendation ranks items using their attributes and a representation of a user\'s preferences. It can work without other users\' histories, but depends strongly on what the item features encode and what interactions are treated as positive evidence.',
      objective='build a weighted preference profile, rank unseen items by cosine similarity and explain cold-start and overspecialization limits.',
      why='Collaborative interaction data may be sparse or unavailable for new items. Item metadata provides another source of recommendation evidence and makes some ranking reasons easier to inspect.',
      use='A course platform can recommend lessons sharing topics with courses a learner found useful. Completion, browsing and explicit ratings have different meanings; a click may indicate curiosity rather than satisfaction.',
      intuition='Describe items with the same vocabulary of attributes, then summarize the features of items the user prefers. Recommend eligible unseen items aligned with that summary while considering diversity and practical constraints.',
      theory='Represent item text or attributes in a fixed feature space fitted on appropriate training/catalog data. A profile can be a weighted sum of interacted item vectors; normalize when cosine is the intended similarity. Separate positive preferences from exposure and negative feedback. Exclude already-consumed or unavailable items according to the product policy. Cold-start items can be represented from metadata, but a new user still needs onboarding, context or a fallback. Similarity-only ranking can overspecialize and repeatedly show near-duplicates. Evaluate ranking, coverage, diversity and user utility separately rather than calling a high cosine score a click probability.',
      math=r'$p_u=\sum_{i\in H_u}a_{ui}v_i/\sum_{i\in H_u}a_{ui}$ for nonnegative weights with a positive sum. Rank eligible items j by $s(u,j)=p_u^Tv_j/(\|p_u\|\|v_j\|)$ for nonzero vectors.',
      symbols=r'u identifies a user, H_u their selected interaction history, a_ui an interaction weight, v_i an item vector and p_u the profile. j denotes a candidate. Weight definitions are modeling choices; unavailable or consumed items belong in an explicit eligibility filter.',
      derive='Choose which interactions represent preference and assign their weights. Sum feature vectors multiplied by those weights and divide by total weight. Normalize the profile and candidate vectors for cosine scoring. Filter eligibility before returning ranked IDs. A zero-history or zero-profile user requires a defined fallback instead of division by zero.',
      numeric='If a user likes feature vectors [1,0] and [0,1] equally, the mean profile is [0.5,0.5]. Candidate [1,1] has cosine one, while [1,0] has cosine about 0.7071. The ranking expresses attribute alignment, not a measured probability of satisfaction.',
      code='''import math
liked=[[1.,0.],[0.,1.]]
p=[sum(v[j] for v in liked)/len(liked) for j in range(2)]
def cosine(a,b): return sum(x*y for x,y in zip(a,b))/(math.sqrt(sum(x*x for x in a))*math.sqrt(sum(y*y for y in b)))
assert p==[.5,.5]
assert abs(cosine(p,[1.,1.])-1.)<1e-12
assert cosine(p,[1.,1.])>cosine(p,[1.,0.])''',
      numpy='''import numpy as np
V=np.array([[1.,0.],[0.,1.],[1.,1.]])
profile=V[:2].mean(axis=0); U=V/np.linalg.norm(V,axis=1,keepdims=True)
scores=U@(profile/np.linalg.norm(profile))
seen={0,1}; eligible=[i for i in range(len(V)) if i not in seen]
assert eligible==[2] and abs(scores[2]-1)<1e-12''',
      framework='Scikit-learn cosine_similarity supplies the same normalized comparison and supports sparse item features. A real text feature pipeline must be persisted with its vocabulary.\n\n```python\nfrom sklearn.metrics.pairwise import cosine_similarity\nimport numpy as np\ns=cosine_similarity([[.5,.5]],[[1.,1.],[1.,0.]])[0]\nnp.testing.assert_allclose(s,[1.,1/np.sqrt(2)])\n```',
      output='The checks verify profile construction, candidate filtering and cosine order. The supplied feature vectors are synthetic and provide no evidence about a real learner\'s preferences.',
      visual='item metadata -> common feature space\nuser history -> weighted profile -> eligible item similarity -> diversified ranking',
      practical='Version item features, interaction semantics and fallback policies. Track catalog coverage and repeated recommendations, and inspect whether metadata quality differs across item groups.',
      assumptions='Available features capture useful preference distinctions. Weights are nonnegative in this averaging formulation and enough history exists for a nonzero profile.',
      advantages='New items can be represented from metadata, user explanations can reference attributes and other-user histories are not strictly required.',
      limits='New-user cold start remains. Missing metadata, narrow history and unmodeled context can produce repetitive or irrelevant suggestions.',
      mistakes='Treating clicks as unquestioned positive labels, recommending already-consumed items unintentionally, dividing by a zero profile and calling similarity a probability misstate the model.',
      compare='Collaborative filtering learns from user-item interactions across users. Content-based methods use item attributes; hybrids combine signals but need explicit evaluation and fallback behavior.',
      exercise='Weight the first liked vector three times the second. Answer: the profile becomes [0.75,0.25], shifting cosine preference toward the first attribute. Verify the same interaction is not accidentally counted twice.',
      problem='Can metadata solve new-user cold start by itself? Answer: not generally. It represents candidates, but user preference still needs history, onboarding or contextual information.',
      quiz='Does cosine one imply a 100% chance the user likes an item? A: yes; B: no. Answer B. It means identical vector direction under the chosen representation, not calibrated behavioral probability.',
      project='Build a course recommender over an authored item catalog with topic vectors and synthetic histories. Deliver profile calculations, seen-item filtering, cold-start fallbacks, diversity diagnostics and a clear distinction between toy checks and real recommendation quality.',
      interview='Why can content recommendation overspecialize? Answer: similar past features dominate the profile. How handle missing metadata? Answer: define fallback and coverage reporting rather than silently assigning misleading vectors.',
      summary='Content recommendation combines explicit item attributes with an evidence-based user profile. Similarity, eligibility and utility are distinct concepts.',
      refs=[('Scikit-learn cosine similarity','https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html'),('Recommender Systems Handbook publisher','https://link.springer.com/book/10.1007/978-1-0716-2197-4')])

    author('specialized','collaborative-filtering-and-user-item-matrices',
      title='Collaborative filtering: observed interactions are not a complete matrix',
      intro='Collaborative filtering recommends using interaction patterns across users and items. The user-item matrix is usually mostly unobserved. Distinguishing missing feedback from explicit dislike is essential for both modeling and evaluation.',
      objective='construct an observed-entry mask, compute a masked rating loss and distinguish explicit ratings from implicit exposure-biased interactions.',
      why='Users with related histories can reveal useful item relationships even when item metadata is limited. Collaborative methods exploit those patterns, but only through the evidence actually observed.',
      use='A media platform sees plays, skips and ratings. A missing play can mean the user never saw the item, not that they disliked it; exposure and ranking policies shape the data collected.',
      intuition='A partially filled preference table contains clues, not zeros everywhere else. Compare compatible observed evidence and learn shared structure, while acknowledging that the platform chose which items users had a chance to encounter.',
      theory='Explicit feedback provides ratings with a known scale, though user rating habits differ. Implicit feedback records actions with uncertain preference strength and strong exposure bias. An observation mask marks known entries. Neighborhood methods compare users or items on suitable overlapping evidence, often with centering or shrinkage for small overlaps. Matrix factorization learns latent vectors rather than raw neighbor tables. Temporal splits should ensure training interactions predate evaluation interactions; random interaction splits can leak future preference patterns. Cold-start users/items lack collaborative evidence and need metadata or popularity/context fallbacks.',
      math=r'For explicit ratings, a masked objective is $L=|\Omega|^{-1}\sum_{(u,i)\in\Omega}(R_{ui}-\hat R_{ui})^2$. Omega contains observed ratings only. A simple baseline is $\hat R_{ui}=\mu+b_u+b_i$.',
      symbols=r'R_ui is user u\'s observed rating of item i, R-hat its prediction, Omega the observed user-item pairs and mu a training mean. b_u and b_i are user and item offsets. Zero in a storage placeholder is not necessarily an observed zero rating.',
      derive='Store ratings and observation status separately. Select observed residuals, square them and average over their count. For a baseline, estimate a global level and regularized user/item deviations from training observations. A prediction for an unobserved pair may be evaluated only when a legitimate later label or protocol becomes available.',
      numeric='If observed ratings are five and one while predictions are four and two, masked MSE is (1+1)/2=1. An unobserved placeholder with predicted value three must not add nine to that explicit-rating loss.',
      code='''ratings=[5.,1.,0.]; predicted=[4.,2.,3.]; observed=[True,True,False]
residuals=[r-p for r,p,m in zip(ratings,predicted,observed) if m]
assert residuals==[1.,-1.]
assert sum(v*v for v in residuals)/len(residuals)==1.''',
      numpy='''import numpy as np
R=np.array([[5.,0.],[1.,0.]])
M=np.array([[True,False],[True,False]])
P=np.array([[4.,3.],[2.,7.]])
assert np.mean((R[M]-P[M])**2)==1.
assert R[M].mean()==3.
P[~M]=1000
assert np.mean((R[M]-P[M])**2)==1.''',
      framework='Pandas pivot can construct a user-item table while preserving missing entries as NaN. Duplicate events need an explicit aggregation policy before pivoting.\n\n```python\nimport pandas as pd\nevents=pd.DataFrame({"user":["u1","u2"],"item":["i1","i1"],"rating":[5.,1.]})\nR=events.pivot(index="user",columns="item",values="rating").reindex(columns=["i1","i2"])\nassert R["i2"].isna().all()\nassert R["i1"].mean()==3.\n```',
      output='Changing predictions at missing entries leaves the explicit observed loss unchanged. This is correct for that objective, while implicit-feedback objectives use different confidence and negative-sampling definitions.',
      visual='timestamped events -> rating / interaction semantics -> observed matrix + mask -> collaborative model -> eligible ranking',
      practical='Track exposure where possible, timestamp all events and deduplicate carefully. Evaluate users/items with different history lengths and provide a documented cold-start path.',
      assumptions='The rating objective applies only to observed explicit feedback. Missingness is not assumed random simply because a matrix representation is convenient.',
      advantages='Collaborative structure can discover relationships absent from metadata and share statistical information across users and items.',
      limits='Sparse histories, cold start and exposure bias constrain learning. Offline rating error may not reflect the usefulness of a recommendation list.',
      mistakes='Replacing every missing rating with zero as ground truth, mixing future interactions into training, ignoring duplicate event semantics and scoring only active users can distort performance.',
      compare='Content methods use item attributes; collaborative methods use shared interaction patterns. Explicit rating regression and implicit ranking are different learning problems.',
      exercise='Add a third observed rating of three predicted as one. Answer: total squared error becomes six over three observed entries, so MSE is two. The denominator is observed count, not matrix size.',
      problem='Does no click prove dislike? Answer: no. The user may not have been exposed to the item, and behavior can reflect position, availability or other constraints.',
      quiz='Should an unobserved placeholder automatically count as an explicit zero rating? A: yes; B: no. Answer B. Storage representation and feedback semantics must be separated.',
      project='Create a synthetic timestamped interaction log with exposure records. Deliver explicit/implicit data definitions, pivot and mask tests, temporal evaluation and cold-start slices. Avoid claiming measured user benefit from fabricated behavior.',
      interview='Why preserve an observation mask? Answer: missing and observed zero values have different meanings. Why evaluate over time? Answer: deployed recommendations only know earlier interactions.',
      summary='Collaborative data are sparse observations shaped by exposure. Define feedback semantics, masks and temporal boundaries before fitting a model.',
      refs=[('Pandas pivot','https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.pivot.html'),('Implicit-feedback factorization paper','https://ieeexplore.ieee.org/document/4781121')])

    author('specialized','similarity',
      title='Similarity for recommendation: geometry, centering and sparse overlap',
      intro='A similarity score defines which representations are considered close. Cosine, Euclidean distance and correlation emphasize different properties. Sparse user histories introduce an additional question: which coordinates were actually observed by both users?',
      objective='compare cosine and Euclidean rankings, center observed ratings correctly and reject undefined zero-norm comparisons.',
      why='A nearest-neighbor recommender is only as meaningful as its representation and metric. Magnitude, direction, rating offsets and missing entries can produce very different neighbor lists.',
      use='Two users may give systematically different rating levels while agreeing on item ordering. Correlation after centering can capture shared variation, whereas raw dot products may mostly reflect rating magnitude.',
      intuition='Euclidean distance compares locations, cosine compares directions and correlation compares centered directions. Before measuring, decide whether absolute level, scale or relative preferences should count.',
      theory='Cosine requires nonzero vectors; Euclidean distance is sensitive to feature scale. For unit-normalized vectors, squared Euclidean distance equals two minus twice cosine, giving equivalent rankings. Pearson correlation centers each compared vector, with undefined behavior for zero variation. Sparse user similarity should define a co-observed coordinate set and minimum overlap; filling missing ratings with zero can manufacture similarity or dissimilarity. Shrinkage can reduce confidence in high similarity based on very few overlaps. A numerical similarity is not causal preference agreement or a calibrated probability.',
      math=r'$\cos(a,b)=a^Tb/(\|a\|\|b\|)$ and $d(a,b)=\sqrt{\sum_j(a_j-b_j)^2}$. For unit vectors, $d^2=2-2\cos(a,b)$. Correlation applies cosine to centered vectors when both have nonzero variation.',
      symbols=r'a,b are comparable feature vectors and j a shared coordinate. The norm is Euclidean length. Centered a subtracts its chosen mean; for sparse ratings specify whether that mean uses co-observed or all observed values. d is distance, with smaller meaning closer.',
      derive='Expand squared distance into a dot product: a-dot-a plus b-dot-b minus twice a-dot-b. Unit norms make the first two terms sum to two. For correlation, subtract means before the same normalized dot product. Select valid shared observations first so missing values do not define artificial coordinates.',
      numeric='Vectors [1,0] and [10,0] have cosine one but Euclidean distance nine. Vectors [1,2,3] and [3,4,5] have perfect centered correlation despite different rating levels. These examples show why metric choice is part of the model.',
      code='''import math
a=[1.,0.]; b=[10.,0.]
dot=sum(x*y for x,y in zip(a,b)); norm=lambda v:math.sqrt(sum(x*x for x in v))
assert dot/(norm(a)*norm(b))==1.
assert math.sqrt(sum((x-y)**2 for x,y in zip(a,b)))==9.
center=lambda v:[x-sum(v)/len(v) for x in v]
assert center([1.,2.,3.])==center([3.,4.,5.])''',
      numpy='''import numpy as np
a=np.array([1.,2.]); b=np.array([2.,1.]); a/=np.linalg.norm(a); b/=np.linalg.norm(b)
np.testing.assert_allclose(np.sum((a-b)**2),2-2*a@b)
R=np.array([[5.,np.nan,1.],[4.,2.,np.nan]])
shared=np.isfinite(R[0])&np.isfinite(R[1])
assert shared.sum()==1 # Too little evidence for a useful correlation.
assert not np.any(np.isnan(a))''',
      framework='Scikit-learn exposes metric-specific pairwise routines. Its zero-vector cosine convention must not be confused with the mathematical nonzero-vector definition.\n\n```python\nfrom sklearn.metrics.pairwise import cosine_similarity,euclidean_distances\nassert cosine_similarity([[1.,0.]],[[10.,0.]])[0,0]==1.\nassert euclidean_distances([[1.,0.]],[[10.,0.]])[0,0]==9.\n```',
      output='The metrics agree on proportional direction but disagree on absolute separation. A single co-observed rating is flagged as insufficient for a meaningful centered correlation instead of producing an impressive neighbor score.',
      visual='representation + observed overlap -> scaling / centering policy -> metric -> minimum-evidence / eligibility filter',
      practical='State metric units and orientation, normalize consistently and test zero vectors and tiny overlaps. Evaluate neighbor usefulness on held-out interactions rather than accepting a visually appealing similarity table.',
      assumptions='Coordinates have compatible meanings and the chosen scaling policy is appropriate. Centered comparisons require enough variable shared observations.',
      advantages='Simple metrics are interpretable and efficient. Normalized geometry provides exact identities useful for implementation tests.',
      limits='High similarity can reflect limited evidence or irrelevant features. Sparse overlap and selection bias can make neighbor estimates unstable.',
      mistakes='Sorting distances descending, mixing normalized and unnormalized vectors, treating NaNs as dislikes and reporting correlation from one shared rating produce invalid neighbors.',
      compare='Learned latent similarity can adapt representations, but still needs evaluation and cold-start policies. Handchosen metrics are transparent baselines rather than guaranteed preference models.',
      exercise='Compare [1,0] with [-1,0]. Answer: cosine is -1 and Euclidean distance is two for unit vectors, satisfying the squared-distance identity.',
      problem='If unit-vector cosine is 0.8, what is squared Euclidean distance? Answer: 2-1.6=0.4. Distance itself is sqrt(0.4).',
      quiz='Does correlation remain well-defined when every co-observed rating is constant? A: yes; B: no. Answer B. Centered norm is zero and the denominator vanishes.',
      project='Build a recommendation-neighbor metric comparison with synthetic users, explicit missing masks and controlled offsets. Deliver zero/constant cases, overlap thresholds, normalized-distance identity tests and downstream ranking evaluation design.',
      interview='When prefer cosine? Answer: when direction matters more than magnitude under the representation. Why overlap shrinkage? Answer: a high estimate based on little evidence should carry less confidence.',
      summary='Similarity encodes invariances. Choose geometry and observed coordinates deliberately, handle undefined cases and validate neighbors on the actual task.',
      refs=[('Scikit-learn pairwise metrics','https://scikit-learn.org/stable/modules/metrics.html'),('SciPy Pearson correlation','https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.pearsonr.html')])


if __name__=='__main__': run()
