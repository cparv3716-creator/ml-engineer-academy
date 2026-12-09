from records import lesson,write
REF=[('NIST exploratory data analysis','https://www.itl.nist.gov/div898/handbook/eda/eda.htm')]
units=[]
def add(name,**kw):units.append(lesson('eda-'+name,reference=kw.pop('reference',REF),**kw))

add('multivariate-analysis',intro='Multivariate exploration examines several variables jointly to find confounding, redundancy and subgroup structure that pairwise summaries can conceal.',intuition='A third variable can explain why two-variable patterns look different inside groups than they do after pooling.',theory='Start with a question and a small set of variables whose units and availability are understood. Stratify a numeric relationship by plausible grouping variables and compare subgroup sample sizes. An aggregate trend may reverse within strata when group membership and predictor values differ; this is a warning against simple causal interpretation, not a rule that every stratified estimate is causal. A correlation matrix summarizes only pairwise associations and may omit interactions, nonlinear relationships and missing-data selection effects. Highly dependent feature columns create rank deficiency and unstable coefficients in some models. Check constant columns, near duplicates and deterministic derived relationships before interpreting importance. Pair plots grow quadratically with the number of variables and can become unreadable; select meaningful views rather than plotting everything. Preserve prediction-time boundaries and avoid using outcomes or future-derived fields as exploratory predictors for a deployment claim.',code='''import pandas as pd
data = pd.DataFrame({"group":["A","A","B","B"],"x":[1.,2.,3.,4.],"y":[101.,102.,3.,4.]})
assert data["x"].corr(data["y"]) < 0
within = data.groupby("group")[["x","y"]].corr()
assert within.loc[("A","x"),"y"] > 0.99
assert within.loc[("B","x"),"y"] > 0.99''',library='''import numpy as np
x = np.array([[1.,2.,3.],[2.,4.,6.],[3.,6.,9.]])
assert np.linalg.matrix_rank(x) == 1
assert np.all(x[:,1] == 2*x[:,0])
assert np.all(x[:,2] == 3*x[:,0])''',result='The pooled x/y correlation is negative while each constructed group has a positive relationship. Three numeric feature columns contain only one independent direction.',reasoning='Within group A, increasing x from 1 to 2 increases y from 101 to 102. Moving from A to B changes the baseline by 100, so pooled differences are dominated by group composition.',exercise='Compare subgroup means with group counts rather than interpreting a pooled number alone.',solution='Report both mean and size per group and preserve the grouping variable in the analysis.',solution_code='''import pandas as pd
frame = pd.DataFrame({"g":["A","A","B"],"value":[2.,4.,100.]})
summary = frame.groupby("g")["value"].agg(["size","mean"])
assert summary.loc["A","size"] == 2 and summary.loc["B","size"] == 1
assert summary.loc["A","mean"] == 3''',quiz='Does a pairwise correlation matrix reveal every possible interaction? A: yes; B: no.',explanation='Pairwise summaries cannot encode all joint nonlinear or conditional relationships.',mistakes='Do not equate subgroup adjustment with causal identification, hide sparse strata or interpret redundant feature columns as independent information.',application='Write a multivariate audit with one pooled comparison, one stratified comparison and a redundancy check.',limits='Stratification can create very small cells, and exploratory comparisons invite multiple-testing and selection concerns. No causal effect is estimated here.',compare='Pairwise summaries provide a starting view; stratification examines conditional patterns; fitted models introduce further assumptions and require separate validation.')

add('skewness-and-kurtosis',intro='Skewness and kurtosis summarize standardized distribution moments. Learn their conventions and sensitivity before using them as automatic labels for real-world distributions.',intuition='Skewness reflects asymmetry; kurtosis reflects a fourth-moment property sensitive to extreme deviations, not simply the height of one visible peak.',theory='The central moment m_k is the average of (x-mean) raised to power k. The uncorrected standardized third moment is m3 divided by m2 to the power 3/2. Pearson kurtosis is m4 divided by m2 squared; excess kurtosis subtracts 3 so a theoretical normal distribution has zero excess. SciPy offers bias corrections and a fisher flag selecting excess versus Pearson convention. State these options when comparing outputs across libraries. Sample estimates are unstable for small samples and can be dominated by one observation. A constant variable has zero second moment, so standardized moments are undefined. A right-skewed variable can be valid and important; it does not automatically require deletion or a logarithm. Moment estimates do not prove that a distribution belongs to a named family. Pair them with quantiles, sample size and a plotted distribution.',code='''import numpy as np
x = np.array([1.,2.,3.,4.,5.])
centered = x-x.mean()
m2 = np.mean(centered**2); m3 = np.mean(centered**3); m4 = np.mean(centered**4)
assert m2 == 2 and m3 == 0
assert abs(m4/(m2*m2)-1.7) < 1e-12
assert abs((m4/(m2*m2)-3)-(-1.3)) < 1e-12''',library='''from scipy.stats import skew, kurtosis
assert abs(skew([1,2,3,4,5], bias=True)) < 1e-12
assert abs(kurtosis([1,2,3,4,5], fisher=True, bias=True)+1.3) < 1e-12
assert skew([0,0,0,0,10], bias=True) > 0''',result='The symmetric five-point fixture has skewness 0, Pearson kurtosis 1.7 and excess kurtosis -1.3 under the uncorrected moment convention.',reasoning='Centered values -2,-1,0,1,2 have squared mean 2 and fourth-power mean 6.8. Thus Pearson kurtosis is 6.8/4=1.7, and excess is 1.7-3=-1.3.',exercise='Guard a constant sample before dividing by its second moment.',solution='Check variance and return an explicit undefined result rather than dividing by zero.',solution_code='''import numpy as np
def moment_skew(values):
    x = np.asarray(values,dtype=float)
    centered = x-x.mean(); m2 = np.mean(centered**2)
    if m2 == 0: return None
    return float(np.mean(centered**3)/m2**1.5)
assert moment_skew([2,2,2]) is None
assert moment_skew([1,2,3]) == 0''',quiz='Is excess kurtosis identical to Pearson kurtosis? A: yes; B: no.',explanation='Excess kurtosis subtracts 3; comparing values without the convention can create an apparent disagreement.',mistakes='Do not describe kurtosis only as peak height, mix bias conventions or infer a distribution family from a tiny sample moment.',application='Add a convention-labelled moment summary beside robust quantiles for an exploratory report.',limits='Higher moments can be unstable or nonexistent for some populations. These exact finite-fixture values do not establish population moments.',compare='Quantiles describe ordered positions more robustly; standardized moments describe particular algebraic features and are highly sensitive to extremes.',math=r'For central moments $m_k=n^{-1}\sum_i(x_i-\bar{x})^k$, skewness is $m_3/m_2^{3/2}$ and excess kurtosis is $m_4/m_2^2-3$ when $m_2>0$.',symbols=r'$n$ is the observed sample size, $x_i$ one value, $\bar{x}$ its sample mean and $m_k$ the uncorrected kth central moment. These are explicitly uncorrected descriptive formulas, not unbiased finite-sample estimators.',reference=REF+[('SciPy kurtosis conventions','https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.kurtosis.html')])

add('correlation-and-covariance',intro='Covariance measures joint variation in product units, while correlation standardizes that variation. Distinguish magnitude, scale, sample denominator and association from causation.',intuition='Covariance asks whether deviations from two means tend to share a sign; correlation divides out the marginal scales.',theory='Sample covariance sums paired centered products and divides by n-1 for the usual sample estimator. Population-style covariance divides by n. Pearson correlation divides covariance by the product of corresponding standard deviations, producing a dimensionless value between -1 and 1 when defined. Positive rescaling changes covariance but leaves correlation unchanged; negative rescaling reverses its sign. A constant column has zero spread and undefined correlation. Pearson correlation captures linear association, so a nonlinear deterministic relationship can have a small coefficient. Pairwise-complete correlations can use different rows for different matrix entries; report missingness and counts. Spearman correlation uses ranks and describes monotonic association, with tie handling relevant to interpretation. Neither coefficient proves causation or protects against selection bias, common causes or repeated-entity dependence.',code='''import numpy as np
x = np.array([1.,2.,3.]); y = np.array([2.,4.,6.])
covariance = np.sum((x-x.mean())*(y-y.mean()))/(len(x)-1)
assert covariance == 2
assert np.cov(x,y,ddof=1)[0,1] == 2
assert abs(np.corrcoef(x,y)[0,1]-1) < 1e-12
assert np.cov(x,10*y,ddof=1)[0,1] == 20''',library='''import pandas as pd
frame = pd.DataFrame({"x":[1.,2.,3.],"y":[2.,4.,6.],"constant":[5.,5.,5.]})
assert frame["x"].corr(frame["y"], method="spearman") > 0.99
assert pd.isna(frame["x"].corr(frame["constant"]))''',result='Sample covariance is 2 and Pearson correlation is approximately 1. Multiplying y by 10 changes covariance to 20 without changing the positive linear relationship.',reasoning='Centered x values are -1,0,1 and centered y values -2,0,2. Products sum to 4; dividing by n-1=2 gives covariance 2.',exercise='Show a deterministic nonlinear relationship with zero Pearson correlation.',solution='Use a symmetric x fixture and y=x squared; positive and negative centered contributions cancel.',solution_code='''import numpy as np
x = np.array([-2.,-1.,0.,1.,2.]); y = x*x
assert abs(np.corrcoef(x,y)[0,1]) < 1e-12
assert y.tolist() == [4.,1.,0.,1.,4.]''',quiz='Does zero Pearson correlation prove independence? A: yes; B: no.',explanation='A nonlinear relationship such as y=x squared can be deterministic while its symmetric linear covariance is zero.',mistakes='Do not interpret undefined as zero, mix covariance denominators or conclude that a correlation identifies a causal mechanism.',application='Produce a paired-variable audit with units, observed-pair count, a scatterplot and a labelled coefficient.',limits='Correlation is sensitive to influential points and sampling. Pairwise deletion and clustered observations complicate interpretation.',compare='Covariance retains scale information; Pearson standardizes linear association; Spearman compares ranks and monotonic patterns.',math=r'Sample covariance is $s_{xy}=\sum_i(x_i-\bar{x})(y_i-\bar{y})/(n-1)$ and $r=s_{xy}/(s_xs_y)$ for positive marginal standard deviations.',symbols=r'$x_i,y_i$ are paired observations; $n$ is their shared observed-pair count; bars denote sample means; $s_x,s_y$ are sample standard deviations using the same denominator; $r$ is Pearson correlation.')

add('visualization',intro='An exploratory chart should make an analytical question and its denominator visible. Choose encodings that preserve the data’s meaning and provide the underlying values for review.',intuition='A chart is a set of choices about which differences a reader can see easily, not a neutral decoration.',theory='Use a histogram or ECDF for a numeric distribution, scatter for numeric pairs, and bars for categorical counts or explicitly labelled estimates. Position on a common axis supports precise comparisons; color and area are harder to judge numerically. Start count bars at zero unless there is a clearly justified and prominently disclosed alternative. Report bins, transformations, excluded records and missing values. Show raw observations or counts when a smooth estimate could hide a tiny sample. Use accessible labels and avoid relying on red/green alone. A correlation heatmap should disclose missing/undefined entries and avoid treating a symmetric matrix’s duplicated cells as extra evidence. Maintain a consistent scale when comparing panels. Exploratory selection can favor visually striking patterns; record the question and avoid presenting discovered patterns as prespecified confirmatory findings.',code='''import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
values = [1,1,2,3]
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(values,bins=[0.5,1.5,2.5,3.5])
ax.set(xlabel="Observed value",ylabel="Number of records")
assert counts.sum() == len(values)
assert ax.get_ylabel() == "Number of records"
plt.close(fig)''',library='''import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
bars = ax.bar(["A","B"],[2,1])
ax.set_ylim(bottom=0); ax.set_ylabel("Event count")
assert [bar.get_height() for bar in bars] == [2,1]
assert ax.get_ylim()[0] == 0
plt.close(fig)''',result='Histogram counts account for all four observed records, and the count-bar axis explicitly begins at zero. The checks concern semantics rather than pixel-identical rendering.',reasoning='The histogram counts 2,1,1 sum to 4. Relative frequencies are 0.5,0.25,0.25 when all four observations are included.',exercise='Supply a tabular count alternative alongside the plotted data.',solution='Compute the same counts independently and assert that the chart’s source totals match the table.',solution_code='''from collections import Counter
values = ["A","A","B"]
table = Counter(values)
assert dict(table) == {"A":2,"B":1}
assert sum(table.values()) == len(values)''',quiz='Can changing histogram bins alter the apparent shape without changing the data? A: no; B: yes.',explanation='Bins control how observations are grouped visually. Compare sensible choices and report the specification.',mistakes='Avoid truncated count bars, unlabeled log scales, color-only group distinctions and graphs that conceal exclusions or small group counts.',application='Create a two-chart exploratory note with units, denominators and machine-readable source summaries.',limits='Visual interpretation is subjective and can be driven by design choices. A chart does not prove causal or population-level claims.',compare='Tables support exact lookup, charts reveal patterns, and narrative explains assumptions. Use all three when each adds needed information.')

add('eda-reports',intro='An EDA report connects a question, source provenance, checked calculations and cautious conclusions. Make it reproducible enough that another learner can audit every reported number.',intuition='The report is an evidence trail from raw observations to a bounded conclusion, including what remains unknown.',theory='Begin with the decision or question, define the unit of analysis and describe provenance, time window and inclusion rules. Present schema and quality findings before statistical conclusions. Separate observed counts from assumptions and explain missing-data/duplicate policies. Use small tables and charts that directly answer the question, with units and denominators. Record transformations in code, retain raw data and identify the software environment. Include a limitations section for sampling, repeated entities, confounding and unavailable fields. End with next actions such as a source correction, sensitivity check or data collection request rather than an unsupported causal claim. A reproducible report can be generated from a script or notebook, but notebook execution order must be clean. This lesson uses the repository’s explicitly synthetic study-session CSV and makes no claim about real students.',code='''from pathlib import Path
import pandas as pd
path = Path("datasets/study_sessions.csv")
data = pd.read_csv(path, dtype={"session_id":"string","learner":"string"})
report = {"rows":len(data),"learners":data["learner"].nunique(),"missing_minutes":int(data["minutes"].isna().sum()),"total_observed_minutes":float(data["minutes"].sum())}
assert report == {"rows":6,"learners":4,"missing_minutes":1,"total_observed_minutes":180.}
assert data["session_id"].is_unique''',library='''from pathlib import Path
import pandas as pd
data = pd.read_csv(Path("datasets/study_sessions.csv"))
summary = data.groupby("cohort")["minutes"].agg(rows="size",observed="count",mean="mean")
assert summary.loc["A","rows"] == 3 and summary.loc["A","observed"] == 2
assert summary.loc["A","mean"] == 37.5 and summary.loc["B","mean"] == 35
overall = data["minutes"].mean()
assert overall == 36''',result='The real repository fixture has six synthetic sessions from four distinct learner labels, one missing duration, 180 observed minutes and observed-duration mean 36.',reasoning='Observed A durations sum to 75 across 2 observations; B sums to 105 across 3. Overall mean is (75+105)/(2+3)=36, not the unweighted average of the two group means.',exercise='Generate a denominator-labelled sentence from computed values, not hard-coded narrative numbers.',solution='Compute the known count and mean, then format both into the report sentence.',solution_code='''from pathlib import Path
import pandas as pd
data = pd.read_csv(Path("datasets/study_sessions.csv"))
observed = int(data["minutes"].count())
sentence = f"Observed mean: {data['minutes'].mean():.1f} minutes across {observed} recorded durations."
assert sentence == "Observed mean: 36.0 minutes across 5 recorded durations."''',quiz='Can these synthetic repeated-session rows establish that one cohort’s teaching caused better outcomes? A: yes; B: no.',explanation='The fixture is synthetic, sessions repeat learners, and no causal design was established.',mistakes='Do not copy numbers manually after data changes, omit denominators or call session rows independent students. Run these relative-path examples from content/curriculum.',application='Write a concise synthetic study-session EDA report with a source statement, quality audit, cohort table and limitations.',limits='The fixture is tiny and synthetic; no population or educational-outcome inference is supported. The examples generate summaries, not a deployed report service.',compare='A notebook supports interactive investigation; a clean script can produce repeatable summaries. Both need source provenance and explicit assumptions.')

if __name__=='__main__':write(units)
