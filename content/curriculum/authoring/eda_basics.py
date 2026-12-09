from records import lesson,write
REF=[('Pandas exploratory operations','https://pandas.pydata.org/docs/user_guide/basics.html'),('NIST exploratory data analysis handbook','https://www.itl.nist.gov/div898/handbook/eda/eda.htm')]
units=[]
def add(name,**kw):units.append(lesson('eda-'+name,reference=REF,**kw))

add('data-types-and-dataset-understanding',intro='Before plotting, determine what a row represents, where it came from and which columns are measurements, identifiers, categories or timestamps. Storage dtype alone cannot answer those questions.',intuition='A dataset is a collection of observations under a recording process, not merely a rectangle of numbers.',theory='Define the unit of observation first: one session, one person and one daily summary are different units. A numeric-looking ID is a label, while a numeric measurement needs units and an admissible range. Nominal categories have no meaningful order; ordinal categories have an order but not necessarily equal spacing. Repeated entity IDs may be legitimate longitudinal observations rather than duplicate events. A timestamp can represent event time, ingestion time or an update; document which. Record provenance, sampling window, inclusion rules and the difference between the target and information available at prediction time. Inspect shape, dtypes, representative values, unique counts and key multiplicity together. Automated profiling can flag unusual patterns but cannot infer what a field means reliably. A concise data dictionary should list meaning, units, missing codes, allowed categories and expected availability for every important field.',code='''import pandas as pd
data = pd.DataFrame({"session":["s1","s2","s3"],"learner":["001","001","002"],"minutes":[10,20,15]})
assert data.shape == (3,3)
assert data["session"].is_unique
assert data["learner"].nunique() == 2
assert data["learner"].duplicated().sum() == 1
assert data["minutes"].sum() == 45''',library='''import pandas as pd
frame = pd.DataFrame({"level":pd.Categorical(["low","high","medium"], categories=["low","medium","high"], ordered=True)})
assert frame.sort_values("level")["level"].tolist() == ["low","medium","high"]
assert frame["level"].cat.ordered''',result='The fixture has three sessions from two learners. A repeated learner ID does not violate unique session identity. The declared ordinal category sorts low, medium, high.',reasoning='Three sessions and two distinct learners imply 1.5 sessions per observed learner on average. Dividing total 45 minutes by sessions gives 15; dividing by learners gives 22.5, a different question.',exercise='Write a schema check that distinguishes a unique event key from a repeatable entity key.',solution='Assert uniqueness only for the event identifier and report entity multiplicity separately.',solution_code='''import pandas as pd
frame = pd.DataFrame({"event":["e1","e2"],"entity":["u1","u1"]})
assert frame["event"].is_unique
assert frame.groupby("entity").size().to_dict() == {"u1":2}''',quiz='Does an integer dtype prove that a column is a meaningful numerical measurement? A: yes; B: no.',explanation='A column can encode an ID or category even when stored as integers. Domain meaning defines valid operations.',mistakes='Do not average arbitrary IDs, confuse event and entity counts or assume source timestamps indicate prediction-time availability.',application='Create a data dictionary and observation-unit audit before reporting a model-ready table.',limits='A small profile cannot prove representativeness or truthful source semantics. Domain review and provenance are necessary.',compare='Schema validation checks declared rules; exploratory understanding asks whether those rules describe the right observations.')

add('data-quality',intro='Data quality means fitness for an intended use under explicit rules. Measure completeness, validity, uniqueness and consistency separately rather than reporting one unexplained quality score.',intuition='A quality rule is a testable promise about a field, a row or a relationship between tables.',theory='Completeness concerns required values; validity concerns allowed types/ranges; uniqueness concerns declared keys; consistency concerns compatible fields or sources. A value can be present and invalid, or duplicated but otherwise valid. Define tolerances and denominators before calculating a rate. Event dates should precede ingestion or decision dates only when the domain contract actually requires it. Referential integrity checks whether foreign keys have matching allowed records. Preserve rejected rows with reasons so an analyst can distinguish systematic errors from occasional noise. Correcting a value without provenance can hide a source problem. Separate blocking rules from advisory warnings, and version the policy with the report. Quality checks cannot establish that a dataset fairly represents a population or that labels are correct merely because they fit the permitted range.',code='''import pandas as pd
data = pd.DataFrame({"id":["a","b","b","d"],"minutes":[10,-2,None,30]})
missing = data["minutes"].isna()
invalid = data["minutes"].notna() & (data["minutes"] < 0)
duplicates = data["id"].duplicated(keep=False)
assert missing.sum() == 1 and invalid.sum() == 1
assert duplicates.sum() == 2
assert (~missing & ~invalid & ~duplicates).sum() == 2''',library='''import pandas as pd
events = pd.DataFrame({"id":["e1","e2"],"cohort":["A","X"]})
known = pd.Series(["A","B"])
unmatched = ~events["cohort"].isin(known)
assert events.loc[unmatched,"id"].tolist() == ["e2"]
report = {"rows":len(events),"unmatched_cohorts":int(unmatched.sum())}
assert report == {"rows":2,"unmatched_cohorts":1}''',result='One duration is missing, one is negative, two rows participate in a duplicate key group, and only two rows pass all three blocking rules.',reasoning='A missingness count of 1 among 4 rows gives 25%. Duplicate participation of 2/4 gives 50%, while duplicate excess count is only 1/4; name the metric explicitly.',exercise='Keep rejection reasons instead of returning only a cleaned frame.',solution='Attach independently calculated flags and inspect the rejected identifiers.',solution_code='''import pandas as pd
frame = pd.DataFrame({"id":["a","b"],"value":[1,-1]})
frame["invalid_range"] = frame["value"] < 0
assert frame.loc[frame["invalid_range"],"id"].tolist() == ["b"]
assert frame.loc[~frame["invalid_range"],"id"].tolist() == ["a"]''',quiz='Are completeness and validity the same measure? A: yes; B: no.',explanation='A nonmissing negative duration is complete but violates a nonnegative-duration contract.',mistakes='Do not combine overlapping flags by summing them as distinct bad rows. Avoid unexplained quality scores and silent source corrections.',application='Build a rule-level quality report with counts, denominators and rejected-row reasons.',limits='Rules encode assumptions and can wrongly reject valid rare cases. Review new violations with domain owners before automatic deletion.',compare='Validation is deterministic under a declared contract; anomaly detection identifies unusual values and is not automatically a validity judgment.')

add('missing-data',intro='Missingness is part of the data-generating and recording process. Describe its pattern before choosing deletion, imputation or further collection.',intuition='An empty measurement tells you that a recording event is incomplete, but not why the measurement is absent.',theory='MCAR means missingness is independent of observed and unobserved values under the stated model. MAR allows dependence on observed information, while MNAR includes dependence on unobserved missing values after conditioning on observed data. Observed tables alone generally cannot prove MAR or rule out MNAR. Compare missingness rates by time, source and relevant groups to find operational patterns, while avoiding causal conclusions from those patterns. Complete-case analysis changes the analyzed sample and can bias estimates. Simple imputation changes distributions and can understate uncertainty; a missingness indicator can retain recording information but may encode unstable source behavior. For predictive evaluation, estimate imputation parameters from training data only. Explain whether a missing value means not applicable, not measured, failed ingestion or unknown. These meanings may require different representations instead of one shared NaN.',code='''import pandas as pd
data = pd.DataFrame({"source":["A","A","B","B"],"value":[1.,None,2.,3.]})
data["missing"] = data["value"].isna()
rates = data.groupby("source")["missing"].mean()
assert rates.to_dict() == {"A":0.5,"B":0.0}
assert data["missing"].mean() == 0.25''',library='''import numpy as np
from sklearn.impute import SimpleImputer
train = np.array([[1.],[3.],[np.nan]])
test = np.array([[100.],[np.nan]])
imputer = SimpleImputer(strategy="median").fit(train)
assert imputer.statistics_.tolist() == [2.]
assert imputer.transform(test).tolist() == [[100.],[2.]]''',result='Source A has 50% missingness and B has none in this fixture. This difference does not establish a missingness mechanism. Training-only median imputation fills the held-out gap with 2.',reasoning='One missing value among four rows is 25%; within A it is one of two, or 50%. A group denominator and the overall denominator answer different questions.',exercise='Report the change in sample size under complete-case analysis.',solution='Count rows before and after dropping only the analysis-required columns.',solution_code='''import pandas as pd
data = pd.DataFrame({"x":[1,None,3],"optional_note":[None,None,"ok"]})
complete = data.dropna(subset=["x"])
assert len(data) == 3 and len(complete) == 2
assert complete["optional_note"].isna().sum() == 1''',quiz='Can a source-wise missingness table alone prove that data are MAR? A: yes; B: no.',explanation='Missingness mechanisms involve assumptions about unobserved values, which the table cannot fully identify.',mistakes='Do not equate missing with zero, drop every row missing an optional field, or impute before separating training and evaluation data.',application='Write a missing-data audit with group rates, semantic missing codes and a sensitivity note for two plausible handling policies.',limits='The synthetic examples illustrate mechanics only. Missingness assumptions require domain knowledge and sensitivity analysis; no imputation method automatically removes bias.',compare='Deletion, simple imputation, model-based imputation and further collection involve different assumptions and costs.')

add('outliers-and-distribution-analysis',intro='An outlier is unusual under a chosen reference, not automatically erroneous. Use distribution summaries and robust rules to investigate rare observations before changing them.',intuition='A fence points to records worth examining; it is not a command to delete every record beyond it.',theory='The interquartile range is Q3-Q1. A conventional boxplot fence flags values below Q1-1.5*IQR or above Q3+1.5*IQR. Quantile definitions differ, especially in small samples, so report the library/method used. Z-scores rely on a mean and standard deviation that can themselves be distorted by extreme values. Median and median absolute deviation offer robust alternatives, but zero spread requires explicit handling. Skewed positive quantities can naturally contain large observations; consider a domain-appropriate scale such as a justified log transformation. Separate impossible values, data-entry errors and valid rare cases. Investigate units, recording source and time before applying clipping or winsorization. If thresholds become a model preprocessing step, fit their reference distribution on training data only and document how future extremes are handled.',code='''import numpy as np
x = np.array([1.,2.,3.,4.,100.])
q1, q3 = np.quantile(x, [0.25,0.75])
iqr = q3-q1
flag = (x < q1-1.5*iqr) | (x > q3+1.5*iqr)
assert (q1,q3,iqr) == (2.,4.,2.)
assert x[flag].tolist() == [100.]
assert x.mean() == 22 and np.median(x) == 3''',library='''import numpy as np
from scipy.stats import median_abs_deviation
x = np.array([1.,2.,3.,4.,100.])
assert median_abs_deviation(x, scale=1) == 1
constant = np.ones(4)
assert median_abs_deviation(constant, scale=1) == 0
assert np.isfinite(np.log1p(x)).all()''',result='The IQR fence flags 100, but the example does not delete it. Mean 22 and median 3 reveal sensitivity to the extreme value; the raw MAD is 1.',reasoning='Q1=2 and Q3=4 give IQR=2 and an upper fence of 7. Value 100 lies above 7. Its inclusion raises the mean to 22 while the middle observed value remains 3.',exercise='Implement a non-destructive flag column rather than removing rare values.',solution='Retain the raw measurement and attach the declared rule’s Boolean decision.',solution_code='''import pandas as pd
frame = pd.DataFrame({"value":[1,2,3,4,100]})
frame["review"] = frame["value"] > 7
assert len(frame) == 5 and frame["review"].sum() == 1
assert frame["value"].max() == 100''',quiz='Does being beyond an IQR fence prove a recording error? A: yes; B: no.',explanation='The rule marks unusual values under a convention; validity needs source and domain evidence.',mistakes='Avoid deleting all extremes, using z-scores with zero spread or fitting clipping thresholds on held-out data.',application='Produce an outlier review table with raw values, rule definitions and a reasoned retain/correct/reject decision.',limits='Small-sample quantiles are unstable, and heavy-tailed populations may naturally produce many flagged observations.',compare='Domain constraints test impossibility; robust fences flag relative rarity; anomaly models learn more complex patterns but still require interpretation.')

add('univariate-analysis',intro='Univariate analysis studies one variable at a time to understand support, central tendency, spread and missingness. Match summaries to the variable’s meaning and measurement scale.',intuition='Describe the shape of one column before trying to explain its relationship with another.',theory='For numeric measurements, inspect count, missingness, minimum/maximum, quantiles, mean and an appropriate spread statistic. The mean is sensitive to extremes; the median describes the middle ordered value. Sample standard deviation uses a different denominator from a population-style deviation, and neither describes the full shape. A histogram depends on bin boundaries; an empirical cumulative distribution shows the fraction at or below each value without choosing bins. For nominal categories, frequencies and proportions are meaningful, while an average of arbitrary category codes is not. Specify whether missing values form a reported category and whether proportions divide by all rows or observed rows. Multimodality can suggest mixed populations or operational regimes, but a one-column pattern alone does not identify their cause. Preserve units and avoid reporting more decimal places than the input warrants.',code='''import pandas as pd
x = pd.Series([1.,2.,3.,4.,100.,None])
assert x.count() == 5 and x.isna().sum() == 1
assert x.mean() == 22 and x.median() == 3
assert x.quantile(0.25) == 2 and x.quantile(0.75) == 4
category = pd.Series(["A","A","B",None])
assert category.value_counts().to_dict() == {"A":2,"B":1}''',library='''import numpy as np
x = np.array([1.,2.,2.,4.])
ordered = np.sort(x)
fraction = np.arange(1,len(x)+1)/len(x)
assert ordered.tolist() == [1.,2.,2.,4.]
assert fraction.tolist() == [0.25,0.5,0.75,1.]
assert np.mean(x <= 2) == 0.75''',result='The numeric column has five observed values and one missing value. Seventy-five percent of the second fixture lies at or below 2.',reasoning='For category counts A=2 and B=1 with one missing row, A is 2/3 of observed categories or 2/4 of all rows. Both are valid only when the denominator is labelled.',exercise='Report category proportions using all rows, including a missing category.',solution='Request dropna=False so the denominator includes the missing observation.',solution_code='''import pandas as pd
x = pd.Series(["A","A","B",None])
proportions = x.value_counts(dropna=False, normalize=True)
assert proportions.loc["A"] == 0.5
assert proportions.sum() == 1''',quiz='Does the mean alone describe whether a distribution has two clusters? A: yes; B: no.',explanation='Different shapes can share the same mean; inspect distributions and relevant quantiles.',mistakes='Do not average nominal codes, hide missingness denominators or describe one summary as the entire distribution.',application='Write a one-variable profile with distribution, units, missingness and a justified center/spread choice.',limits='Small samples and coarse bins can conceal important structure. Descriptive summaries do not establish population representativeness.',compare='Mean/std summarize moments, median/IQR provide robust location/spread, and frequency/ECDF views expose more of the observed shape.')

add('bivariate-analysis',intro='Bivariate analysis examines two variables together. Choose numeric association, grouped summaries or contingency counts according to their scales and the question.',intuition='A relationship is a pattern in pairs of observations; preserving the pairing is essential.',theory='For two numeric variables, start with a scatterplot and inspect nonlinearity, clusters, unequal spread and influential points before summarizing correlation. For a numeric and categorical variable, compare group distributions and counts rather than only group means. For two categories, a contingency table counts combinations; row-normalized and column-normalized proportions answer different conditional questions. Pairwise missing-value removal changes the denominator and may bias the result. Repeated entities can create dependence and confounding groups can reverse an aggregate trend. Association does not establish that changing one variable causes the other to change. Explicitly define whether rows represent events or people, and avoid constructing associations after independently sorting each column. A constant variable has undefined correlation, not necessarily zero association under every interpretation.',code='''import pandas as pd
data = pd.DataFrame({"x":[1.,2.,3.],"y":[2.,4.,6.],"group":["A","A","B"]})
assert abs(data["x"].corr(data["y"])-1) < 1e-12
summary = data.groupby("group")["y"].agg(["size","mean"])
assert summary.loc["A","mean"] == 3 and summary.loc["A","size"] == 2''',library='''import pandas as pd
data = pd.DataFrame({"group":["A","A","B","B"],"passed":[True,False,True,True]})
table = pd.crosstab(data["group"], data["passed"])
assert table.loc["A",True] == 1 and table.loc["B",True] == 2
rates = pd.crosstab(data["group"], data["passed"], normalize="index")
assert rates.loc["A",True] == 0.5 and rates.loc["B",True] == 1''',result='The constructed numeric relationship has correlation 1. Group pass rates are 1/2 and 2/2, each with only two observations; these are descriptive fixture results.',reasoning='The conditional pass proportion for A divides one passing A row by two total A rows, yielding 0.5. Dividing by all passing rows would answer a different question.',exercise='Demonstrate why independent sorting destroys a pairing.',solution='Keep paired rows intact; compare a deliberately mismatched ordering with the original relation.',solution_code='''import numpy as np
x = np.array([1.,2.,3.]); y = np.array([3.,2.,1.])
assert np.corrcoef(x,y)[0,1] < -0.99
assert np.corrcoef(np.sort(x),np.sort(y))[0,1] > 0.99''',quiz='Does correlation 1 in a constructed dataset prove a causal effect? A: yes; B: no.',explanation='Correlation describes the observed pairing. Causal claims need a defensible design and assumptions beyond the coefficient.',mistakes='Do not destroy pair alignment, compare rates without denominators or ignore confounding and repeated observations.',application='Create a two-variable analysis with counts, a plot/table and a noncausal interpretation.',limits='Bivariate summaries can conceal multivariate confounding, nonlinear structure and selection effects. Tiny group rates are unstable.',compare='Scatterplots inspect numeric pairs; grouped distributions compare categories with numbers; contingency tables describe categorical pairs.')

if __name__=='__main__':write(units)
