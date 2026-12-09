from records import lesson,write
REF=[('Pandas user guide','https://pandas.pydata.org/docs/user_guide/index.html')]
units=[]
def add(name,**kw):units.append(lesson('data-tools-'+name,reference=REF,**kw))

add('csv-excel-json-and-sql-integration',intro='Reading a file is a schema decision, not merely a function call. Preserve identifiers, parse missing values deliberately and compare the same records across CSV, JSON, Excel and SQL.',intuition='A reader translates serialized bytes or text into typed columns. Its defaults are guesses unless you specify the contract.',theory='read_csv supports explicit dtypes and missing-value markers. Numeric-looking identifiers such as 001 are often strings: automatic numeric inference loses leading zeros. Choose delimiter, encoding and date parsing based on the source specification. JSON records organize rows differently from column-oriented JSON; read_json needs the intended orient. Excel requires an appropriate optional engine and may represent cells according to spreadsheet types and formatting, so displayed leading zeros are not necessarily stored text. read_sql_query executes a query against a connection and can bind values through params. Parameterization protects values, not arbitrary table identifiers. After loading, check column names, row counts, unique keys, missingness and ranges before combining sources. CSV and JSON do not guarantee identical type preservation; round-trip tests should compare the fields your contract requires. Do not load a whole large export merely because a small fixture fits memory; chunking and database pushdown can be more appropriate.',code='''import pandas as pd
from io import StringIO
source = StringIO("""id,minutes
001,30
002,
""")
frame = pd.read_csv(source, dtype={"id":"string", "minutes":"Float64"})
assert frame["id"].tolist() == ["001", "002"]
assert frame["minutes"].isna().tolist() == [False, True]
assert frame.columns.tolist() == ["id", "minutes"]''',library='''import pandas as pd, sqlite3
from io import StringIO, BytesIO
from contextlib import closing
data = pd.DataFrame({"id":["001","002"], "value":[3,5]})
records = data.to_json(orient="records")
loaded = pd.read_json(StringIO(records), orient="records", dtype={"id":"string"})
assert loaded["id"].tolist() == ["001","002"]
buffer = BytesIO()
data.to_excel(buffer, index=False, engine="openpyxl")
buffer.seek(0)
excel = pd.read_excel(buffer, dtype={"id":"string"}, engine="openpyxl")
assert excel["id"].tolist() == ["001","002"]
with closing(sqlite3.connect(":memory:")) as db:
    data.to_sql("measurements", db, index=False)
    subset = pd.read_sql_query("SELECT id,value FROM measurements WHERE value > ? ORDER BY id", db, params=(3,))
assert subset["id"].tolist() == ["002"]''',result='CSV and Excel retain 001 as text, CSV retains a missing duration, and the parameterized SQL query returns only ID 002. Excel requires the openpyxl dependency.',reasoning='Two source rows become two loaded rows. Filtering values greater than 3 retains one row, with value 5. ID 001 is a three-character label, not the integer 1.',exercise='Validate an export’s unique identifier before accepting it.',solution='Reject repeated IDs after reading with a string dtype rather than silently dropping records.',solution_code='''import pandas as pd
from io import StringIO
data = pd.read_csv(StringIO("""id,value
001,3
001,4
"""), dtype={"id":"string"})
assert data["id"].duplicated().tolist() == [False, True]
assert not data["id"].is_unique''',quiz='How should a zero-padded identifier usually be read? A: infer a numeric quantity; B: explicitly preserve it as text.',explanation='Identifiers label entities. Arithmetic interpretation can remove information such as leading zeros.',mistakes='Do not assume displayed spreadsheet formatting is stored text. Avoid interpolated SQL values, unspecified JSON orientation and accepting inferred columns without a schema audit.',application='Create a reproducible ingestion report comparing the same small export across formats.',limits='The Excel example uses openpyxl and does not cover formulas, macros or every workbook feature. Untrusted files require separate security and resource controls.',compare='CSV is simple and loosely typed; JSON supports nested structures; Excel carries workbook semantics; SQL supports filtering near storage. Choose based on the actual data contract.',numpy='Pandas readers produce typed columns; convert selected validated numeric columns with to_numpy only after preserving identifiers and missingness policies.')

add('filtering-sorting-loc-and-iloc',intro='Pandas selection can mean label-based selection, position-based selection or Boolean filtering. Distinguish these explicitly before relying on index values that happen to resemble row numbers.',intuition='loc asks for named addresses; iloc asks for positions in the current ordering.',theory='loc selects labels and includes both endpoints of a label slice when applicable; iloc uses integer positions and half-open slicing. Boolean masks select matching rows; combine vector conditions with parenthesized & and | rather than Python and/or. Series masks align by index labels, which can be helpful or surprising after reordering. sort_values changes ordering according to column values; sort_index orders labels. Use stable sorting when ties must retain input order, or add explicit tie-break columns for a total order. A sort does not reset the index automatically. Use a single loc assignment to update selected cells; chained assignment is ambiguous and particularly unsuitable under pandas Copy-on-Write behavior. Filtering creates an analytical subset, not proof that excluded records were invalid. Preserve event IDs so subsequent joins and labels remain aligned.',code='''import pandas as pd
data = pd.DataFrame({"score":[70,90,80],"minutes":[10,40,20]}, index=[10,20,30])
assert data.loc[20,"score"] == 90
assert data.iloc[1,0] == 90
subset = data.loc[(data["score"] >= 80) & (data["minutes"] < 30)]
assert subset.index.tolist() == [30]
assert data.loc[10:20].index.tolist() == [10,20]
assert data.iloc[0:1].index.tolist() == [10]''',library='''import pandas as pd
data = pd.DataFrame({"id":["b","a","c"],"score":[80,80,70]})
ordered = data.sort_values(["score","id"], ascending=[False,True])
assert ordered["id"].tolist() == ["a","b","c"]
data.loc[data["score"] < 80, "score"] = 75
assert data["score"].tolist() == [80,80,75]''',result='Label 20 and position 1 both happen to select score 90 in this fixture. The combined filter retains label 30; the explicit tie-break order is a,b,c.',reasoning='Three input rows contain two scores at least 80, but only one of those also has minutes below 30. Conjunction therefore retains one row, not two.',exercise='Return the two highest scoring event IDs with deterministic ties.',solution='Sort descending by score and ascending by ID, then take positional head rows.',solution_code='''import pandas as pd
data = pd.DataFrame({"id":["z","a","b"],"score":[8,9,9]})
top = data.sort_values(["score","id"], ascending=[False,True]).iloc[:2]
assert top["id"].tolist() == ["a","b"]''',quiz='Does iloc[1] mean the row whose label equals 1? A: yes; B: no.',explanation='It selects the second positional row regardless of the current index labels.',mistakes='Avoid unparenthesized vector conditions, chained assignment and sorting features separately from labels. Do not infer label semantics from a default RangeIndex.',application='Select eligible records while retaining stable identifiers for an auditable analysis.',limits='A filter may introduce selection bias. Missing Boolean conditions need a deliberate policy, and label slices depend on index properties.',compare='loc expresses label contracts; iloc expresses positional contracts. query is convenient for expressions but does not remove the need to understand dtype and missingness.',numpy='NumPy selections are positional. Pandas alignment by labels is an additional semantic layer; converting too early can discard the very identifiers needed for safe selection.')

add('missing-values-and-duplicates',intro='Missing values and repeated rows require separate policies. A valid zero is not missing, and two equal measurements are not necessarily the same event.',intuition='Missingness asks what was not observed; duplication asks whether two records represent one observation or two.',theory='isna identifies supported missing sentinels, while equality against NaN is unsuitable because NaN is not equal to itself. Nullable pandas dtypes preserve missing integer or Boolean values without forcing every field into an ordinary float representation. dropna selects records according to a chosen subset; fillna substitutes values and changes the data interpretation. For modeling, fit an imputation rule on training data only and apply that saved rule to validation/test data. duplicated(subset=keys) tests the declared event identity, while duplicated() compares all columns. keep=False marks every member of a duplicate group; default keep=first retains one unmarked occurrence. Do not arbitrarily keep the first contradictory record without a timestamp, source-priority or adjudication rule. Always report the original count, missing count, duplicate count and retained count, and preserve raw data so a policy can be reviewed later.',code='''import pandas as pd
data = pd.DataFrame({"id":["a","b","b","c"],"minutes":[0.,None,None,20.]})
assert data["minutes"].isna().sum() == 2
assert data.duplicated().sum() == 1
clean = data.drop_duplicates().dropna(subset=["minutes"])
assert clean["id"].tolist() == ["a","c"]
assert clean["minutes"].tolist() == [0.,20.]''',library='''import pandas as pd
train = pd.Series([2.,4.,None], dtype="Float64")
test = pd.Series([100.,None], dtype="Float64")
training_median = train.median()
filled = test.fillna(training_median)
assert training_median == 3 and filled.tolist() == [100.,3.]
ids = pd.Series(["a","a","b"])
assert ids.duplicated(keep=False).tolist() == [True,True,False]''',result='Cleaning removes one repeated row and missing-duration records while preserving zero. The held-out missing value is filled with training median 3, not a median recomputed from test data.',reasoning='Four rows contain one duplicate copy. Deduplication leaves three rows; dropping the one remaining missing-duration event leaves two, including the observed zero.',exercise='Detect conflicting values under an event ID instead of dropping them silently.',solution='Group by the key and count distinct observed values; a count above one needs an explicit conflict policy.',solution_code='''import pandas as pd
data = pd.DataFrame({"id":["a","a","b"],"value":[2,3,4]})
conflicts = data.groupby("id")["value"].nunique()
assert conflicts[conflicts > 1].index.tolist() == ["a"]''',quiz='Should an observed zero normally be counted as missing? A: yes; B: no.',explanation='Zero is a value. Missingness depends on the source contract, not Python truthiness.',mistakes='Do not use if value to test missingness, fit imputation on the full dataset, or confuse repeated measurements with duplicate events.',application='Write a transparent cleaning policy with counts and a retained raw-data reference.',limits='Observed missingness patterns do not establish why values are absent. Dropping records or imputing can bias an analysis.',compare='Drop, impute, retain an indicator or obtain corrected data depending on the question. Deduplication and missing-value handling solve different problems.',numpy='NumPy offers isnan for appropriate numeric arrays; pandas handles nullable and mixed columns. Choose the missingness operation that matches the dtype.')

add('groupby-apply-and-transform',intro='Grouped operations can return one row per group or one value per original row. Choose aggregation, transform or apply according to the required output contract.',intuition='Aggregation compresses each basket into a summary; transform attaches a group-derived value back to every item in that basket.',theory='groupby splits rows by keys, applies an operation and combines results. agg produces group-level summaries with explicit column names; transform returns values aligned to the original grouped rows. apply supports more general functions but can introduce complex indexes, version-sensitive grouping details and greater overhead. Prefer built-in reductions and transform when they express the operation. count excludes missing values while size counts rows. Missing group keys are excluded by default unless dropna=False is chosen; categorical observed behavior should be specified when category combinations matter. Group ordering does not substitute for order within each group. A group mean computed on all data can leak future or held-out information when used as a model feature; establish the split/time boundary first. Verify the output row count and index alignment rather than assuming every grouped result can be assigned directly to the original frame.',code='''import pandas as pd
data = pd.DataFrame({"group":["A","A","B"],"value":[2.,4.,10.]})
summary = data.groupby("group")["value"].agg(["size","mean"])
assert summary.loc["A","size"] == 2 and summary.loc["A","mean"] == 3
means = data.groupby("group")["value"].transform("mean")
assert means.tolist() == [3.,3.,10.]
assert means.index.equals(data.index)
assert (data["value"]-means).tolist() == [-1.,1.,0.]''',library='''import pandas as pd
data = pd.DataFrame({"g":["A","A","B"],"x":[1.,3.,8.]})
spread = data.groupby("g")["x"].apply(lambda s: s.max()-s.min())
assert spread.to_dict() == {"A":2.,"B":0.}
named = data.groupby("g").agg(rows=("x","size"), maximum=("x","max"))
assert named.columns.tolist() == ["rows","maximum"]''',result='Aggregation returns two group rows; transform returns three aligned values. Group A deviations sum to zero, and the custom spread is 2 for A and 0 for B.',reasoning='For A values 2 and 4, the group mean is 3 and deviations are -1 and +1. B contains one value, so its within-group centered value is zero.',exercise='Compute each row’s share of its group total for positive values.',solution='Use transform(sum) to retain alignment, then divide each original value by its matching group total.',solution_code='''import pandas as pd
data = pd.DataFrame({"g":["A","A","B"],"x":[1.,3.,2.]})
totals = data.groupby("g")["x"].transform("sum")
shares = data["x"]/totals
assert shares.tolist() == [0.25,0.75,1.]
assert shares.groupby(data["g"]).sum().tolist() == [1.,1.]''',quiz='Which normally preserves one result per input row? A: agg; B: transform.',explanation='transform broadcasts or returns aligned group-derived results, whereas aggregation changes the unit of output to groups.',mistakes='Do not assign a group-indexed mean series to row-indexed data without aligning deliberately. Avoid using apply for a simple built-in sum or mean.',application='Produce cohort summaries and row-level deviations with explicit units of analysis.',limits='Small groups have unstable estimates, and dividing by zero group totals requires a policy. Group summaries do not establish causal differences.',compare='agg gives compact summaries, transform returns row-aligned features, and apply handles unusual result shapes at the cost of complexity.',numpy='Array reductions summarize positional axes; groupby summarizes key-defined sets of rows. These grouping structures should not be conflated.')

add('pivot-tables-and-datetime-operations',intro='Pivot tables reshape grouped summaries, while datetime operations create meaningful calendar keys. Both require explicit policies for duplicate combinations, time zones and unobserved cells.',intuition='A pivot lays group keys on a grid. Datetime parsing first places observations on a consistent time axis before that grid is summarized.',theory='pivot expects unique index/column combinations and raises on duplicates; pivot_table aggregates repeated combinations through aggfunc. State the aggregation explicitly rather than relying on a mean default that may not match the question. A missing cell can mean no observations, not a measured zero; fill_value changes presentation and sometimes meaning. to_datetime can coerce invalid values to NaT, which must be counted rather than silently ignored. utc=True gives a consistent absolute time basis; tz_convert changes display zone without changing the represented instant. Localizing naive local times differs from converting aware timestamps and needs ambiguous/nonexistent-time policies near daylight-saving transitions. Use floor or calendar accessors to derive the intended reporting period, then group. Resampling needs a datetime-like index or an on column. State whether a day means a UTC interval or a local calendar day.',code='''import pandas as pd
data = pd.DataFrame({"cohort":["A","A","B"],"day":["Mon","Mon","Tue"],"minutes":[10,20,40]})
table = data.pivot_table(index="cohort", columns="day", values="minutes", aggfunc="sum")
assert table.loc["A","Mon"] == 30
assert pd.isna(table.loc["A","Tue"])
try: data.pivot(index="cohort", columns="day", values="minutes")
except ValueError: pass
else: raise AssertionError("duplicate pivot keys accepted")''',library='''import pandas as pd
times = pd.to_datetime(pd.Series(["2026-01-01T23:30:00Z","bad"]), utc=True, errors="coerce")
assert times.isna().tolist() == [False,True]
local = times.dt.tz_convert("Asia/Kolkata")
assert local.iloc[0].day == 2 and times.iloc[0].day == 1
data = pd.DataFrame({"time":pd.to_datetime(["2026-01-01","2026-01-01","2026-01-02"]),"x":[1,2,4]})
daily = data.resample("D", on="time")["x"].sum()
assert daily.tolist() == [3,4]''',result='The duplicate Monday records sum to 30. The unobserved A/Tuesday cell stays missing. One instant belongs to January 1 in UTC and January 2 in Kolkata.',reasoning='10+20=30 for the observed A/Monday combination. At UTC 23:30, adding 5 hours 30 minutes produces local 05:00 the next day, changing the calendar grouping but not the instant.',exercise='Count invalid timestamp strings before grouping valid rows by day.',solution='Parse with coercion, count NaT and group only after reporting the rejected records.',solution_code='''import pandas as pd
frame = pd.DataFrame({"raw":["2026-01-01","bad","2026-01-01"],"x":[2,99,3]})
frame["time"] = pd.to_datetime(frame["raw"], errors="coerce")
assert frame["time"].isna().sum() == 1
assert frame.dropna(subset=["time"]).groupby("time")["x"].sum().tolist() == [5]''',quiz='Does a missing pivot cell necessarily mean a measured zero? A: yes; B: no.',explanation='It may represent an unobserved key combination. Zero filling requires an interpretation, not just a display preference.',mistakes='Do not ignore duplicate pivot keys, mix naive and aware timestamps, or silently discard failed date parses. Specify the reporting timezone.',application='Create a daily cohort activity table with explicit aggregation and timestamp-quality counts.',limits='Datetime parsing cannot infer every ambiguous source format safely. Timezone rules and business calendars need domain context.',compare='pivot reshapes unique pairs, pivot_table aggregates duplicates, groupby returns a long summary, and resample groups time intervals.',numpy='Datetime and label semantics are richer than raw numeric arrays. Preserve timezone-aware pandas data until the required numerical representation is explicitly defined.')

add('memory-optimization',intro='Memory optimization begins with a measured schema, not a universal instruction to downcast every column. Choose compact representations while preserving range, precision and missing values.',intuition='A dtype is a storage contract: fewer bytes help only if they still represent the values and operations correctly.',theory='memory_usage(deep=True) estimates pandas-managed column memory including deep object/string information where supported. It is not total process resident memory and does not include every temporary allocation. Numeric downcasting reduces item width only when values fit; signed and unsigned integers have different ranges. Nullable integers retain missing values using their extension representation. Categorical columns store codes plus a category dictionary and often help repeated low-cardinality values, but can cost more for nearly unique labels. Float32 reduces storage but changes precision and can alter comparisons or accumulated statistics. Read only required columns, filter near storage where possible and avoid repeatedly concatenating growing frames. Measure before and after using the same data. Record whether an optimization changes semantics such as category order or the representation of missingness.',code='''import pandas as pd
data = pd.DataFrame({"label":["cohort-A","cohort-B"]*1000,"count":[1,2]*1000})
before = int(data.memory_usage(deep=True).sum())
optimized = data.copy()
optimized["label"] = optimized["label"].astype("category")
optimized["count"] = pd.to_numeric(optimized["count"], downcast="integer")
after = int(optimized.memory_usage(deep=True).sum())
assert optimized["label"].astype(str).tolist() == data["label"].tolist()
assert optimized["count"].tolist() == data["count"].tolist()
assert after < before''',library='''import pandas as pd, numpy as np
values = pd.Series([1, None, 3], dtype="Int16")
assert values.isna().sum() == 1 and values.dropna().tolist() == [1,3]
x = np.array([1.00000001], dtype=np.float64)
small = x.astype(np.float32)
assert small.nbytes < x.nbytes
assert float(small[0]) != float(x[0])''',result='The repeated-label teaching frame uses less estimated memory after measured conversion and preserves its values. Float32 loses the tiny increment above 1 even though it uses fewer bytes.',reasoning='A float64 element uses 8 data bytes; float32 uses 4. Halving element storage does not mean halving process memory, and losing precision can invalidate the desired result.',exercise='Check integer bounds before selecting a signed 8-bit representation.',solution='Use the dtype’s range and reject out-of-range values rather than trusting wraparound behavior.',solution_code='''import numpy as np
values = np.array([-128, 127, 200], dtype=np.int64)
limits = np.iinfo(np.int8)
fits = (values >= limits.min) & (values <= limits.max)
assert fits.tolist() == [True,True,False]
assert values[fits].astype(np.int8).tolist() == [-128,127]''',quiz='Is categorical encoding always smaller for every string column? A: yes; B: no.',explanation='Its category dictionary has overhead and may be inefficient for high-cardinality or nearly unique values.',mistakes='Avoid downcasting without range checks, treating memory_usage as total RAM, or accepting precision changes without checking downstream behavior.',application='Produce a before/after memory audit with value-preservation checks on a representative table.',limits='The measured saving is specific to this fixture and installed versions. Peak memory and serialization costs need separate profiling.',compare='Downcasting changes representation, projection reduces columns, chunking limits working sets, and database queries can reduce transferred rows.',numpy='NumPy itemsize and nbytes explain numeric storage. Pandas extension/string/category representations add metadata and may use different storage models.')

if __name__=='__main__':write(units)
