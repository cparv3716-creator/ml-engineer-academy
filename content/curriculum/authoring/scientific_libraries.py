from records import lesson,write
units=[]
def add(name,**kw):units.append(lesson('data-tools-'+name,reference=kw.pop('reference'),**kw))

add('matplotlib',intro='Matplotlib builds figures from axes and plotted artists. Learn to label a truthful comparison, save it reproducibly and close figures in batch jobs.',intuition='The Figure is the canvas; an Axes is one coordinate system; lines and markers are objects drawn inside it.',theory='Use fig, ax = plt.subplots() for an explicit object-oriented plotting workflow. ax.plot connects points in supplied order, so sort an actual time coordinate before drawing a time-series line. ax.scatter displays paired observations without asserting a connecting trajectory. Titles, units and legend labels should explain what an observation represents. Axis limits can conceal variation or exaggerate it; a truncated bar-chart baseline especially changes perceived magnitudes. Histograms summarize counts in intervals and are sensitive to chosen bins. savefig writes a format selected by the extension or explicit format argument. The Agg backend renders without a GUI and is suitable for trusted automated examples. Close figures after saving to avoid accumulating objects in long jobs. A saved image is not a data table; provide the source values and explain aggregation/missingness alongside it.',code='''import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from io import BytesIO
fig, ax = plt.subplots()
line, = ax.plot([1,2,3], [2,4,3], marker="o", label="synthetic score")
ax.set(xlabel="Experiment number", ylabel="Score (points)", title="Teaching fixture")
ax.legend()
assert list(line.get_ydata()) == [2,4,3]
buffer = BytesIO(); fig.savefig(buffer, format="png")
assert buffer.getvalue().startswith(b"\\x89PNG")
plt.close(fig)''',library='''import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 2)
axes[0].scatter([1,2,3], [2,4,3])
counts, edges, patches = axes[1].hist([1,1,2,3], bins=[0.5,1.5,2.5,3.5])
assert counts.tolist() == [2.,1.,1.]
assert len(axes) == 2
plt.close(fig)''',result='The plotted line contains the original y-values. A real PNG is encoded in memory; histogram counts are [2,1,1]. No interactive display is required.',reasoning='Four observations fall into three bins: two ones, one two and one three. Bin counts sum to four; changing bin boundaries can change individual counts.',exercise='Plot a labelled error comparison using unconnected points.',solution='Use scatter for paired observations and verify axis labels as part of the figure contract.',solution_code='''import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
ax.scatter([1,2], [0.2,0.4]); ax.set_ylabel("Absolute error")
assert ax.get_ylabel() == "Absolute error"
assert len(ax.collections) == 1
plt.close(fig)''',quiz='Does a line plot sort x-coordinates automatically? A: yes; B: no.',explanation='plot connects the supplied sequence, so unsorted coordinates can create a misleading trajectory.',mistakes='Do not omit units, connect unordered categories as a trajectory or leave thousands of figures open. A chart’s attractive styling does not validate its data.',application='Create a labelled, reproducible figure for a small synthetic experiment report.',limits='PNG output is static and lacks hover information. Font availability and rendering can vary; test plotted data and semantics rather than exact image bytes.',compare='Matplotlib offers detailed artist control; Seaborn supplies statistical plot conventions; Plotly adds browser interaction. Choose according to the reporting task.',reference=[('Matplotlib quick start','https://matplotlib.org/stable/users/explain/quick_start.html')])

add('seaborn',intro='Seaborn maps named columns to visual encodings and provides statistical plotting conventions. Learn to identify when a plot shows raw rows and when it computes an estimate.',intuition='A tidy table supplies observations, while x, y and hue describe how variables appear in the plot.',theory='Long-form data usually has one observation per row and a variable per column. scatterplot displays paired rows; hue separates groups visually. histplot summarizes counts or densities and depends on bins and normalization. barplot typically estimates a group statistic and may add uncertainty intervals; it is not automatically a raw-count display. Specify estimator and errorbar when their defaults would obscure your question. countplot counts observations by category, not unique people unless the input has already been reduced to one row per person. Many Seaborn functions use Matplotlib axes and return an Axes; figure-level functions return a different object with its own layout. Repeated measurements can violate independent-observation assumptions for displayed intervals. Use a simple known fixture to inspect the actual marks, and disclose the unit of analysis rather than treating an automatically generated interval as causal evidence.',code='''import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
data = pd.DataFrame({"group":["A","A","B"],"score":[2.,4.,8.]})
fig, ax = plt.subplots()
sns.barplot(data=data, x="group", y="score", estimator="mean", errorbar=None, ax=ax)
assert [bar.get_height() for bar in ax.patches] == [3.,8.]
ax.set_ylabel("Mean synthetic score")
plt.close(fig)''',library='''import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
data = pd.DataFrame({"x":[1,2,3],"y":[2,5,4]})
fig, ax = plt.subplots()
sns.scatterplot(data=data, x="x", y="y", ax=ax)
assert ax.collections[0].get_offsets().shape == (3,2)
plt.close(fig)''',result='The bar heights are group means 3 and 8, not row counts 2 and 1. The scatter contains three coordinate pairs.',reasoning='Group A values 2 and 4 average to 3. Its count is 2. Confusing these summaries changes the interpretation despite using the same source rows.',exercise='Draw category counts and verify they sum to the number of rows.',solution='Use countplot rather than a mean-estimating barplot when the question is frequency.',solution_code='''import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
fig, ax = plt.subplots()
sns.countplot(x=["A","A","B"], order=["A","B"], ax=ax)
assert [p.get_height() for p in ax.patches] == [2,1]
plt.close(fig)''',quiz='Does a default mean barplot necessarily show category counts? A: yes; B: no.',explanation='A plotted estimate and a frequency are different statistics; select and label the intended one.',mistakes='Do not present repeated sessions as independent people. Avoid unexplained uncertainty bands, inconsistent category orders and color-only distinctions.',application='Produce an exploratory comparison with both raw observations and a clearly labelled summary.',limits='Automatically calculated intervals depend on sampling assumptions and estimator choices. Small groups can make a polished chart especially misleading.',compare='Use raw scatter/strip plots to expose individual observations and summaries to answer an explicit aggregation question.',reference=[('Seaborn statistical visualization','https://seaborn.pydata.org/tutorial.html')])

add('plotly',intro='Plotly figures describe interactive charts as structured data and layout. Build inspectable scatter and line figures and understand what is required to share them outside a notebook.',intuition='A figure is a collection of traces plus instructions for labels, axes, legends and browser interaction.',theory='Plotly Express maps columns to traces with concise syntax; graph_objects gives explicit trace and layout control. A trace represents a series of points, and separate color groups often become separate traces. line charts connect supplied order, so sorting remains the author’s responsibility. Hover data can expose sensitive columns even when they are not drawn on an axis; review exported figure JSON before sharing. to_html can include the JavaScript runtime inline for a self-contained HTML document or reference an external runtime for a smaller document. These are different offline and deployment tradeoffs. Static image export needs an additional rendering dependency and is not demonstrated here. A Python figure object does not automatically display inside every code runner; inspect JSON or explicitly export HTML in a supported environment. Interaction does not remove sampling bias or make an overloaded plot readable.',code='''import plotly.express as px
import pandas as pd
data = pd.DataFrame({"x":[1,2,3],"y":[2,4,3],"group":["A","A","B"]})
fig = px.scatter(data, x="x", y="y", color="group", title="Synthetic observations")
assert len(fig.data) == 2
assert sum(len(trace.x) for trace in fig.data) == 3
assert fig.layout.title.text == "Synthetic observations"''',library='''import plotly.graph_objects as go
fig = go.Figure(go.Scatter(x=[1,2,3], y=[2,4,3], mode="lines+markers", name="fixture"))
fig.update_layout(xaxis_title="Step", yaxis_title="Score")
assert list(fig.data[0].y) == [2,4,3]
html = fig.to_html(full_html=True, include_plotlyjs=True)
assert "<html>" in html and "Plotly.newPlot" in html
assert fig.layout.xaxis.title.text == "Step"''',result='The grouped scatter has two traces covering three observations. The second block produces real self-contained HTML text in memory, without claiming a live hosted visualization.',reasoning='Three rows split into groups of two and one, so the figure has two traces but three total points. Trace count and observation count are different quantities.',exercise='Build a line whose x order is chronological even when input rows are not.',solution='Sort the data before creating the connected trace.',solution_code='''import plotly.graph_objects as go
points = sorted([(3,7),(1,2),(2,4)])
fig = go.Figure(go.Scatter(x=[p[0] for p in points], y=[p[1] for p in points], mode="lines"))
assert list(fig.data[0].x) == [1,2,3]
assert list(fig.data[0].y) == [2,4,7]''',quiz='Does converting a figure to HTML automatically host it on a public website? A: yes; B: no.',explanation='Serialization creates content. Hosting, access control and distribution are separate operations.',mistakes='Review hover/exported data for sensitive fields. Avoid claiming every notebook runner supports rich Plotly output or that HTML export is deployment.',application='Prepare an inspectable chart artifact with clear labels and a documented sharing policy.',limits='Self-contained HTML can be large; interactive rendering needs a browser. Large point sets and static image export have separate performance/dependency requirements.',compare='Use Plotly for interaction, Matplotlib for controlled static output and a table when exact values matter more than visual patterns.',reference=[('Plotly Python fundamentals','https://plotly.com/python/creating-and-updating-figures/')])

add('scipy',intro='SciPy provides tested scientific algorithms above NumPy arrays. Learn to use a scalar root solver and numerical integration with explicit domains, tolerances and result checks.',intuition='A solver searches for a value satisfying a condition; an integrator approximates accumulated area while estimating numerical error.',theory='scipy.optimize.brentq finds a root of a continuous scalar function within a bracket whose endpoints have opposite signs. A solver cannot make a discontinuous function continuous or guarantee a root when the assumptions fail. Tolerances control numerical termination, not uncertainty in the measured inputs. scipy.integrate.quad computes an adaptive quadrature estimate and an error estimate under its algorithmic assumptions; the error estimate is not a statistical confidence interval. scipy.stats supplies distribution calculations and tests, but distribution choice and independence assumptions remain the analyst’s responsibility. Always compare with an analytically solvable fixture before applying a numerical routine to a difficult function. Avoid using successful termination as the only correctness criterion: inspect residuals, units and sensitivity to the domain or tolerance.',code='''from scipy.optimize import brentq
import math
root = brentq(lambda x: x*x-2, 0, 2)
assert math.isclose(root, math.sqrt(2), rel_tol=1e-10)
assert abs(root*root-2) < 1e-10
try: brentq(lambda x: x*x+1, -1, 1)
except ValueError: pass
else: raise AssertionError("invalid real root bracket accepted")''',library='''from scipy.integrate import quad
from scipy.stats import norm
area, numerical_error = quad(lambda x: x*x, 0, 1)
assert abs(area-1/3) < 1e-10 and numerical_error >= 0
assert abs(norm.cdf(0)-0.5) < 1e-12''',result='The root approximates square root of 2, the integral of x squared from 0 to 1 approximates one third, and a standard normal CDF at zero is 0.5.',reasoning='For f(x)=x*x-2, f(0)=-2 and f(2)=2 bracket the positive root. The antiderivative x cubed divided by 3 gives area 1/3 between 0 and 1.',exercise='Solve x cubed equals 8 with a valid bracket and check the residual.',solution='Use a bracket enclosing 2 and verify the defining equation after solving.',solution_code='''from scipy.optimize import brentq
value = brentq(lambda x: x**3-8, 0, 3)
assert abs(value-2) < 1e-10 and abs(value**3-8) < 1e-9''',quiz='Is quad’s numerical error estimate a confidence interval for a population parameter? A: yes; B: no.',explanation='It concerns numerical approximation under the integrator’s assumptions, not sampling uncertainty.',mistakes='Do not ignore a solver’s domain requirements, report all displayed digits as meaningful, or apply statistical routines without their sampling assumptions.',application='Verify a scientific calculation against a closed-form result before using it in a feature-engineering pipeline.',limits='Numerical estimates can fail near discontinuities, singularities or ill-conditioned problems. Mathematical approximation and measurement uncertainty are different.',compare='Use symbolic algebra for exact forms where available and numerical routines for values under explicit approximation assumptions.',reference=[('SciPy optimize brentq','https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.brentq.html'),('SciPy integrate quad','https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.quad.html')])

add('statsmodels',intro='Statsmodels supports statistical model estimation and inference. Fit an ordinary least-squares line while distinguishing fitted coefficients, residuals and assumptions required for inferential claims.',intuition='The design matrix describes the model you chose; fitting finds coefficients that minimize its squared residuals.',theory='sm.OLS(y, X) does not automatically add an intercept to a supplied numeric design matrix. add_constant creates the intercept column when appropriate. fit returns a results object with parameters, residuals, predictions and inferential summaries. A perfect fit on three constructed points is an algebra check, not evidence of generalization. Classical standard errors rely on assumptions about the error process; correlated errors, heteroskedasticity and model misspecification can invalidate simple inference. Robust covariance options address particular covariance assumptions rather than making every causal interpretation valid. Formula APIs provide named model specifications, but categorical encoding and missing-row handling still need review. Verify response/design alignment and model rank before interpreting coefficient signs. Distinguish confidence intervals for conditional means from prediction intervals for new observations; they quantify different uncertainty.',code='''import numpy as np, statsmodels.api as sm
x = np.array([1.,2.,3.,4.])
y = 1+2*x
design = sm.add_constant(x)
result = sm.OLS(y, design).fit()
np.testing.assert_allclose(result.params, [1.,2.], atol=1e-12)
np.testing.assert_allclose(result.resid, np.zeros(4), atol=1e-12)
assert design.shape == (4,2)''',library='''import numpy as np, statsmodels.api as sm
design = sm.add_constant(np.array([0.,1.,2.,3.]))
fit = sm.OLS(np.array([1.,3.,5.,7.]), design).fit()
prediction = fit.predict(np.array([[1.,4.]]))
np.testing.assert_allclose(prediction, [9.], atol=1e-12)
assert fit.df_resid == 2''',result='The fitted intercept is approximately 1 and slope approximately 2. Four observations and two fitted parameters leave two residual degrees of freedom.',reasoning='At x=4 the line 1+2*x gives 9. With n=4 observations and a full-rank p=2 design, residual degrees of freedom are n-p=2.',exercise='Fit a no-intercept model only when its intended relationship passes through zero.',solution='Supply one feature column without add_constant and verify a constructed proportional relationship.',solution_code='''import numpy as np, statsmodels.api as sm
x = np.array([[1.],[2.],[3.]])
fit = sm.OLS(np.array([3.,6.,9.]), x).fit()
np.testing.assert_allclose(fit.params, [3.], atol=1e-12)''',quiz='Does OLS automatically add an intercept to every numeric X? A: yes; B: no.',explanation='The numeric design API uses the columns supplied; add a constant deliberately when the model needs one.',mistakes='Avoid treating a fitted association as causal, forgetting an intercept, or interpreting a perfect toy fit as an external evaluation.',application='Write an OLS specification and coefficient audit with explicit design columns and assumptions.',limits='This lesson validates algebraic behavior, not statistical inference on real data. Tiny noiseless examples do not support meaningful significance claims.',compare='Statsmodels emphasizes statistical results; scikit-learn emphasizes estimator/pipeline workflows. Both require an appropriate evaluation design.',reference=[('Statsmodels OLS','https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.OLS.html')])

add('sympy',intro='SymPy manipulates symbolic expressions exactly. Learn to distinguish exact rational construction, simplification under assumptions and numerical approximation.',intuition='A symbol is an unevaluated mathematical placeholder, while a floating-point number already contains a numerical approximation.',theory='Create symbolic variables with symbols and state assumptions such as positivity when justified. Rational(1,3) constructs an exact fraction; Python 1/3 evaluates to a float before SymPy receives it. diff differentiates an expression, integrate finds a symbolic integral when possible, and subs substitutes values. simplify seeks a simpler equivalent expression but is not a universal normal-form or theorem-proving guarantee. Identities involving square roots, logarithms and powers depend on domains: sqrt(x*x) is not x for every real x. Positive-symbol assumptions can justify that simplification. evalf approximates a symbolic result numerically, and lambdify can create a numerical callable for array evaluation. Do not accept arbitrary untrusted expressions for parsing as if symbolic tools were a security sandbox. Verify a derived formula by substitution and numerical comparison at ordinary and boundary points.',code='''import sympy as sp
x = sp.symbols("x")
expression = x**3+2*x
derivative = sp.diff(expression, x)
assert derivative == 3*x**2+2
assert derivative.subs(x, 2) == 14
assert sp.Rational(1,3)*3 == 1
assert sp.integrate(x**2, (x,0,1)) == sp.Rational(1,3)''',library='''import sympy as sp
import numpy as np
x = sp.symbols("x", positive=True)
assert sp.sqrt(x*x) == x
function = sp.lambdify(x, x**2+1, "numpy")
np.testing.assert_allclose(function(np.array([1.,2.])), [2.,5.])''',result='The derivative is 3*x squared plus 2 and equals 14 at x=2. The exact integral is Rational(1,3), and the numerical callable returns [2,5].',reasoning='Differentiate x cubed to obtain 3*x squared, then differentiate 2*x to obtain 2. At x=2, 3*4+2=14.',exercise='Verify the chain-rule derivative of (2*x+1) squared.',solution='Differentiate symbolically and compare with the independently derived 4*(2*x+1).',solution_code='''import sympy as sp
x = sp.symbols("x")
actual = sp.diff((2*x+1)**2, x)
assert sp.simplify(actual-4*(2*x+1)) == 0
assert actual.subs(x, 1) == 12''',quiz='Which preserves an exact one-third? A: Python 1/3 evaluated first; B: Rational(1,3).',explanation='Rational constructs an exact symbolic ratio instead of starting from a binary floating-point approximation.',mistakes='Do not simplify away domain conditions, confuse symbols with strings or treat arbitrary expression parsing as safe input handling.',application='Derive and independently check a small loss-function gradient before implementing numerical code.',limits='Symbolic integration may remain unevaluated, and complex expressions can become expensive. Exact algebra does not establish that the model describes real observations.',compare='SymPy supplies exact symbolic reasoning; NumPy and SciPy supply numerical evaluation. Use each where its representation fits.',reference=[('SymPy tutorial','https://docs.sympy.org/latest/tutorials/intro-tutorial/index.html')])

add('scikit-learn',intro='Scikit-learn estimators expose consistent fit and predict/transform interfaces. Use a pipeline to learn preprocessing on training data and apply the same learned transformation later.',intuition='fit learns state from training rows; transform or predict uses that state on new rows without relearning it.',theory='An estimator’s constructor sets configuration; fit learns attributes conventionally ending with an underscore. Transformers provide transform, and predictors provide predict. fit_transform combines learning and transformation on training data but should not be used to relearn scaling on a validation set. Pipeline composes preprocessing and an estimator, reducing opportunities for inconsistent transformations. Split data according to the evaluation question before fitting any learned preprocessing. A random split is inappropriate when time ordering or entity overlap violates the desired deployment scenario. score methods vary by estimator; name and compute the intended metric explicitly. A fixed random_state helps reproduce randomized procedures but cannot make a poor evaluation design valid. Check input feature order and schema at prediction time. The tiny linear fixture below establishes API behavior, not model quality or the best algorithm for a task.',code='''import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
x = np.array([[-3.],[-1.],[1.],[3.]])
y = 1+2*x[:,0]
model = make_pipeline(StandardScaler(), LinearRegression())
model.fit(x, y)
np.testing.assert_allclose(model.predict([[0.],[4.]]), [1.,9.], atol=1e-12)
assert model.named_steps["standardscaler"].mean_.tolist() == [0.]''',library='''import numpy as np
from sklearn.preprocessing import StandardScaler
train = np.array([[0.],[2.]])
heldout = np.array([[100.]])
scaler = StandardScaler().fit(train)
assert scaler.mean_.tolist() == [1.]
assert scaler.transform(heldout).tolist() == [[99.]]
assert scaler.mean_.tolist() == [1.]''',result='The pipeline predicts approximately 1 and 9. The scaler keeps training mean 1 while transforming held-out value 100 to 99; held-out data never changes its fitted mean.',reasoning='Training values 0 and 2 have mean 1 and population-style standard deviation 1, so transformed 100 is (100-1)/1=99.',exercise='Measure mean absolute error with an explicitly named metric.',solution='Compare fixed predictions with known targets using the same unit as the target.',solution_code='''from sklearn.metrics import mean_absolute_error
assert mean_absolute_error([2.,4.], [1.,6.]) == 1.5''',quiz='Should validation preprocessing normally call fit_transform on validation rows? A: yes; B: no.',explanation='Use the preprocessing state learned on training data; relearning changes the evaluation procedure and can leak information.',mistakes='Do not fit preprocessing before splitting, conflate score with every desired metric or assume fixed seeds prevent leakage.',application='Build an auditable baseline pipeline with a separate evaluation fixture and explicit metric.',limits='The examples do not validate generalization or a production schema. Version compatibility and serialized model trust require separate care.',compare='A pipeline keeps learned transformations coupled to the estimator; manual steps offer flexibility but require stricter state management.',reference=[('Scikit-learn common pitfalls','https://scikit-learn.org/stable/common_pitfalls.html')])

if __name__=='__main__':write(units)
