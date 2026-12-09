"""Authored final portfolio and interview practice units."""
from advanced_authoring import author

def run():
    author('portfolio','deep-learning-projects',
      title='Deep Learning portfolio: a complete CPU neural classifier',
      intro='A neural-network portfolio project should connect mathematical understanding with an executed training and evaluation pipeline. The provided capstone trains a small multilayer perceptron on bundled Iris data, compares a baseline and retains actual held-out results.',
      objective='reproduce a neural classifier, distinguish training evidence from architecture checks and design a controlled next experiment.',
      why='A model definition alone does not demonstrate learning. A complete project includes data provenance, fitted preprocessing, convergence handling, evaluation and a statement of what was not tested.',
      use='The small CPU classifier is an engineering laboratory before image or sequence projects. It is not a large-scale deep-learning benchmark or a claim that a neural model is always preferable to logistic regression.',
      intuition='Start with a network small enough to understand and train reliably, then inspect whether it improves the task under a fair protocol. More layers are an experimental choice, not a portfolio quality requirement.',
      theory='The complete neural_classifier.py reference loads Iris, uses a stratified 80/20 split with seed 42 and fits StandardScaler plus a sixteen-unit MLP with lbfgs, regularization alpha 0.1 and a bounded iteration count. Nonconvergence warnings become errors rather than being hidden. A majority-class baseline is evaluated on identical test rows. The report includes accuracy, macro F1, confusion matrix and probability rows; portfolio_lab.py exposes a compact deep-learning subcommand. A reported score comes from this fixed small task, not an image CNN or pretrained transfer model. CNN and transfer-learning projects require their own data and controlled executions and remain explicitly separate specifications.',
      math=r'A one-hidden-layer network with d inputs, h hidden units and C outputs has $dh+h+hC+C$ scalar parameters when both layers have biases. The supervised loss and regularization define what those parameters learn.',
      symbols=r'd is input width, h hidden width and C class count. The four terms count first weights, first biases, output weights and output biases. Activation functions do not add parameters in this simple MLP.',
      derive='Record the data and split, fit preprocessing only on training rows and initialize a bounded model configuration. Train while checking convergence, predict held-out labels/probabilities and compare the same cases with the baseline. Inspect class errors and probability normalization. For a new architecture, tune on training-only validation and preserve a fresh final test rather than choosing based on the existing report.',
      numeric='With four Iris features, sixteen hidden units and three outputs, parameter count is 4*16+16+16*3+3=131. The actual capstone run recorded macro F1 about 0.9333 on thirty held-out rows; this single-split result is not a universal performance target.',
      code='''d,h,c=4,16,3
parameters=d*h+h+h*c+c
assert parameters==131
train_rows,test_rows=120,30
assert train_rows+test_rows==150''',
      numpy='''import numpy as np
probability=np.array([[.2,.3,.5],[.8,.1,.1]])
np.testing.assert_allclose(probability.sum(axis=1),1.)
assert probability.argmax(axis=1).tolist()==[2,0]''',
      framework='Run `python projects/code/portfolio_lab.py deep-learning` for the executed CPU project, and read the complete neural_classifier.py implementation. The architectural parameter check below does not claim another fit.\n\n```python\nfrom sklearn.neural_network import MLPClassifier\nm=MLPClassifier(hidden_layer_sizes=(16,),solver="lbfgs",alpha=.1,max_iter=1000,random_state=42)\nassert m.hidden_layer_sizes==(16,) and m.max_iter==1000\n```',
      output='The parameter and probability checks are independent small contracts. The stored capstone results contain the actual trained-model metrics; random layer outputs elsewhere in the curriculum are not substituted for this training evidence.',
      visual='bundled data -> stratified split -> train-only scaler + MLP -> convergence check -> held-out report + baseline',
      practical='State optimizer, seed, iteration budget and preprocessing. Report compute and actual warnings. Preserve a simple baseline and avoid choosing many architectures on the final test set.',
      assumptions='The curated dataset and fixed split support this educational experiment. CPU execution and convergence were observed in the recorded environment.',
      advantages='The complete small project is fast to reproduce and demonstrates training, baseline comparison and honest convergence handling.',
      limits='Iris is tiny and curated. One split and a shallow MLP do not establish image, language or production robustness.',
      mistakes='Calling architecture construction training, hiding nonconvergence, presenting Iris metrics as CNN results and equating more layers with better engineering misrepresent evidence.',
      compare='Logistic regression is a useful simpler classifier; a CNN is appropriate for spatial grids; a pretrained encoder requires source weights and domain checks. Compare only under matched data and evaluation budgets.',
      exercise='Add a training-only cross-validation comparison for hidden widths eight and sixteen. Answer: keep the final thirty-row test untouched and record how the selected configuration was chosen.',
      problem='How many parameters with eight hidden units? Answer: 4*8+8+8*3+3=67, approximately half the sixteen-unit model but not necessarily half its runtime or error.',
      quiz='Does a declared PyTorch architecture with random weights demonstrate successful neural training? A: yes; B: no. Answer B. Training and evaluation need actual optimization and measured outcomes.',
      project='Deliver complete neural source, dataset description, environment, convergence evidence and baseline/test report. Extend to a licensed image dataset with an explicitly executed CNN experiment rather than relabeling this tabular task.',
      interview='Why fail on nonconvergence? Answer: avoid silently reporting an unchecked optimization run. Why probabilities and labels? Answer: calibration and decision quality are different evaluations.',
      summary='A strong neural project links training mechanics to observed results and limitations. Architecture size alone is not evidence of competence or generalization.',
      refs=[('Scikit-learn MLP','https://scikit-learn.org/stable/modules/generated/sklearn.neural_network.MLPClassifier.html'),('Scikit-learn Iris','https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html')])

    author('portfolio','time-series-projects',
      title='Time-series capstone: rolling-origin baselines with known information',
      intro='A forecasting portfolio should reproduce the information available at each prediction time. This capstone generates an explicit trend-plus-seasonal series and compares naive with seasonal-naive one-step forecasts at twenty rolling origins.',
      objective='implement a complete rolling baseline report, verify seasonal anchors and interpret synthetic forecast errors without leakage.',
      why='A complex forecaster is difficult to assess without simple honest baselines. Rolling-origin code tests chronology, target alignment and horizon accounting before adding fitted model complexity.',
      use='The synthetic series resembles a changing level with a recurring pattern, but it is not actual demand data. A real staffing or inventory project needs documented acquisition, release delays and relevant forecast horizons.',
      intuition='Stop the historical clock, predict the next observation using only visible history and reveal the answer afterward. Repeat consistently instead of allowing later values into an earlier forecast.',
      theory='The complete time_series_project function creates 48 values with level 20, slope 0.2 per step and repeating pattern [2,-1,0,-1]. Origins 24 through 43 predict horizon one. Naive repeats the origin value; seasonal-naive repeats the value four positions before the target. The report contains actual MAE for each over the same twenty cases. Because the pattern is constructed, seasonal anchoring and expected trend error can be checked exactly. Additional fitted models must use training history at each origin and define refit cadence. Overlapping windows create dependent errors, so do not attach an independent-sample confidence claim without a suitable method.',
      math=r'$y_t=20+0.2t+s_t$ with $s_{t+4}=s_t$. Seasonal-naive one-step prediction from origin t is $\hat y_{t+1\mid t}=y_{t+1-4}$. Thus the constructed seasonal-naive error is $0.2\times4=0.8$.',
      symbols=r't is an integer observation index, s_t the specified four-step pattern and y the generated level. The forecast uses an observed earlier seasonal position. The exact error follows this deterministic recipe and is not a theorem about real seasonal demand.',
      derive='Generate and record the full recipe, then choose origins and horizon before evaluating. At each origin read only allowed history and compute both baseline forecasts. Save target, prediction and error keyed by origin/horizon. Aggregate the same cases and compare the seasonal result with its hand-derived 0.8 error.',
      numeric='At any chosen origin in this recipe, the matching seasonal value has the same seasonal offset but a trend level 0.8 lower than the next target. Actual seasonal-naive MAE is 0.8000000000000002 from floating arithmetic, while naive MAE is approximately two.',
      code='''s=[2.,-1.,0.,-1.]
def y(t): return 20+.2*t+s[t%4]
origin=24; predicted=y(origin+1-4); actual=y(origin+1)
assert abs(actual-predicted-.8)<1e-12
assert origin+1-4<=origin''',
      numpy='''import numpy as np
t=np.arange(48); y=20+.2*t+np.tile([2.,-1.,0.,-1.],12)
origins=np.arange(24,44)
error=y[origins+1]-y[origins+1-4]
np.testing.assert_allclose(error,.8,atol=1e-12)
assert len(error)==20''',
      framework='Run `python projects/code/portfolio_lab.py time-series` for the complete report. Pandas can express the same seasonal historical alignment for a regular series; shifting by four is not the same as a four-row rolling average.\n\n```python\nimport pandas as pd\ns=pd.Series([1.,2.,3.,4.,5.])\nassert s.shift(4).iloc[4]==1.\nassert s.rolling(4).mean().iloc[4]==3.5\n```',
      output='The result validates exact anchor arithmetic and records measured floating values. It does not establish that seasonal-naive will beat a fitted model or generalize to a different process.',
      visual='explicit series recipe -> fixed origins -> allowed history -> naive / seasonal-naive -> saved horizon errors -> report',
      practical='Document frequency, horizon, origin range and update policy. Add a regime break as a new experiment and inspect how the same baselines degrade.',
      assumptions='The synthetic period is exactly four and observations are regular. The project intentionally uses deterministic components to permit independent numerical checks.',
      advantages='No download or fitting is required and chronology is fully inspectable. Exact synthetic expectations make leakage and indexing tests strong.',
      limits='Known periodic construction makes the task easier than real forecasting. It contains no label delay, missing dates or changing seasonal amplitude.',
      mistakes='Using target-date values in features, reporting a seasonal average as seasonal-naive, tuning on the final origins and calling the generated series real demand overstate evidence.',
      compare='ARIMA and learned lag models estimate dynamics; naive baselines require almost no training. All must use the same origins and horizon for a meaningful comparison.',
      exercise='Change slope from 0.2 to 0.5. Answer: seasonal-naive error becomes two under the unchanged four-step pattern. Rerun and record the actual result.',
      problem='What if the seasonal period is chosen incorrectly? Answer: the repeating component no longer cancels at the anchor, so error includes seasonal mismatch as well as trend.',
      quiz='Can a seasonal-naive forecast use the future observation one period after the origin? A: yes; B: no. Answer B. Its anchor must be available at prediction time.',
      project='Deliver the complete baseline runner, per-origin prediction table, actual MAE and a chronology test. Extend with a fitted model, release delays and a separate real-data protocol only after documenting provenance.',
      interview='Why save origin and horizon? Answer: they define information and scoring alignment. Why a baseline with exact synthetic error? Answer: it independently checks the evaluation pipeline.',
      summary='Forecast portfolios should prove information boundaries before modeling complexity. Exact synthetic baselines are useful checks with limited real-world claims.',
      refs=[('Forecasting accuracy','https://otexts.com/fpp3/accuracy.html'),('Pandas shift','https://pandas.pydata.org/docs/reference/api/pandas.Series.shift.html')])

    author('portfolio','production-ml-projects',
      title='Production ML capstone: trusted artifacts and repeatable prediction',
      intro='A production-oriented portfolio should demonstrate artifact integrity and prediction consistency before claiming a live service. This local capstone trains a tiny pipeline, saves it, hashes it, reloads it and verifies predictions using only its own trusted temporary artifact.',
      objective='package fitted preprocessing with a model, verify checksum/reload parity and distinguish local registry metadata from an external deployment.',
      why='A fitted estimator separated from preprocessing or schema can produce incorrect predictions after handoff. Artifact evidence makes the training-to-inference boundary inspectable.',
      use='A release process needs to know which bytes, feature schema and model version produced an output. The educational capstone establishes those local contracts; actual API, container and cloud operation require additional implementation and tests.',
      intuition='Seal the complete prediction kit, label it and reopen the same kit in a clean local step. Check its behavior rather than assuming saving a file means it remains usable.',
      theory='The complete production_project function fits StandardScaler plus LinearRegression to three synthetic rows with y=2x+1. It writes joblib state inside a temporary directory, computes SHA-256 and writes a local JSON metadata dictionary with schema and artifact name. It reloads only the file it just created and compares predictions on a fixed query. The temporary directory is removed automatically. This is a local registry-like manifest, not MLflow registration or a deployed model service. Joblib/pickle-style formats can execute code when loaded, so never apply this pattern to untrusted uploaded artifacts. A full release adds dependency versions, input validation, operational checks and compatible rollback.',
      math=r'For query inputs 1.5 and 3 under $y=2x+1$, expected predictions are four and seven. Reload parity checks $|p_i^{before}-p_i^{after}|\leq\epsilon$ for a justified tolerance, while a digest verifies exact serialized bytes.',
      symbols=r'p-before and p-after are predictions from original and reloaded fitted pipelines. Epsilon is the numerical comparison tolerance. A SHA-256 digest identifies content but does not establish who created it or whether it is safe to execute.',
      derive='Fit the full pipeline on the known training fixture. Predict the reference queries, serialize the trusted package and record checksum/schema. Read the bytes back, verify the checksum and load under the recorded environment. Compare predictions and reject mismatches. Only then consider a separate transport or container extension with its own evidence.',
      numeric='The expected outputs [4,7] are derived directly from the known affine relationship. The recorded run verifies reload equality and checksum identity; it reports no HTTP latency, Docker readiness or cloud uptime.',
      code='''query=[1.5,3.]; expected=[2*x+1 for x in query]
assert expected==[4.,7.]
manifest={'model':'toy-v1','schema':'one-finite-feature','scope':'local-only'}
assert manifest['scope']=='local-only' ''',
      numpy='''import numpy as np
before=np.array([4.,7.]); after=np.array([4.,7.])
np.testing.assert_allclose(before,after,rtol=0,atol=1e-12)
assert before.shape==after.shape''',
      framework='Run `python projects/code/portfolio_lab.py production` for the complete save/hash/reload workflow. Standard-library hashing provides byte identity without deserializing the object.\n\n```python\nimport hashlib\nblob=b"public synthetic artifact fixture"\nexpected=hashlib.sha256(blob).hexdigest()\nassert hashlib.sha256(blob).hexdigest()==expected\nassert hashlib.sha256(blob+b"changed").hexdigest()!=expected\n```',
      output='The capstone validates the local artifact boundary and cleans up temporary files. A real deployment claim would need observed service execution, authentication, resource tests and rollback, none implied by this result.',
      visual='fit full pipeline -> trusted artifact + checksum/schema -> verified reload -> equal predictions -> separate serving work',
      practical='Record environment and provenance, use immutable artifact references and keep input validation outside deserialization. Test schema mismatch and unavailable-artifact failures.',
      assumptions='The saved artifact is created by the same trusted local run and used in a compatible environment. The three-row model is a deterministic educational fixture.',
      advantages='The workflow is small, complete and offline. It demonstrates packaging and integrity without requiring external infrastructure.',
      limits='Byte identity is not authenticity or safety. Local temporary metadata does not provide a shared registry, access control or deployment availability.',
      mistakes='Loading arbitrary pickle uploads, saving only weights while losing preprocessing, calling a JSON dictionary MLflow and claiming deployment from a file write overstate readiness.',
      compare='A registry organizes model references, a serving runtime executes predictions and monitoring evaluates operation. The local manifest is a prerequisite artifact exercise, not all three systems.',
      exercise='Change the stored checksum before verification. Answer: reject the package before loading; do not continue with a warning and present predictions as trusted.',
      problem='Can identical predictions on two queries prove two artifacts are identical? Answer: no. Distinct models can agree on a small fixture; checksum equality and behavioral checks answer different questions.',
      quiz='Does a checksum prove an executable-style model artifact is safe from an untrusted source? A: yes; B: no. Answer B. Integrity relative to a known digest does not establish trusted origin or harmless behavior.',
      project='Deliver the complete local artifact runner, observed JSON report, reload tests and README. Extend with the optional standalone prediction API, then actual container/runtime tests only when those components are implemented and executed.',
      interview='Why save the pipeline? Answer: preprocessing is fitted state too. Why separate deployment evidence? Answer: packaging does not prove an endpoint starts or meets service requirements.',
      summary='A production portfolio begins with trusted reproducible artifacts and explicit scope. Preserve pipeline state, verify integrity and avoid inventing operational evidence.',
      refs=[('Scikit-learn persistence','https://scikit-learn.org/stable/model_persistence.html'),('Python hashlib','https://docs.python.org/3/library/hashlib.html')])

    career_lessons()


def career_lessons():
    author('portfolio','ml-system-design',
      title='ML system-design portfolio: a defensible prediction architecture',
      intro='A system-design portfolio explains how a prediction supports a decision under data, latency and reliability constraints. It should expose tradeoffs and failure paths rather than decorate a diagram with every available tool.',
      objective='present an end-to-end design with explicit requirements, capacity arithmetic and testable fallback/feedback contracts.',
      why='A trained model is one component of a decision system. Interviewers and reviewers need to see how the design handles data availability, serving, evaluation and operation.',
      use='Design a hypothetical course recommender with a nightly candidate index and an interactive ranker. User prerequisites, catalog availability and privacy constraints can be as important as the model score.',
      intuition='Tell the story of one request and one training update. At each boundary state what is known, who owns it, how failure is observed and what happens next.',
      theory='Begin by asking who uses the decision, when it is made and what errors cost. Define entities, targets, feature availability, freshness and scale. Propose a simple baseline before a complex model. Separate offline training/history from online candidate and ranking paths; preserve permission/eligibility filters. Specify input/output schemas, versioned artifacts, queues, caches and failure responses only where needed. Estimate capacity using stated assumptions and identify unknowns requiring measurement. Design outcome collection with exposure IDs and maturity rules because deployed policy shapes feedback. The complete local capstones provide reusable evidence for table reports, inference packaging and metrics, but do not constitute a deployed architecture. Keep estimates, simulated checks and measured results distinct in the design document.',
      math=r'For a stated mean arrival rate $\lambda$ and mean request residence W, average concurrent work is $L=\lambda W$ under stable-flow assumptions. If k recommendations are shown per request, exposure volume is approximately k times completed requests, excluding retries under a deduplication policy.',
      symbols=r'Lambda counts requests per second, W seconds per request in-system, L average concurrency and k displayed eligible items. These are design assumptions, not observed production telemetry.',
      derive='Write requirements and one concrete request example. Draw the minimum data/control paths and label schemas and artifact versions. Calculate a capacity consistency estimate, then identify load/failure tests needed. Walk through missing features, empty candidates, stale artifacts and unavailable dependencies. Specify feedback keys and a rollback/fallback path before adding optional infrastructure.',
      numeric='A hypothetical ten requests per second at 0.1-second mean residence implies average concurrency one. Showing five items per completed request implies fifty exposures per second, but only if retries do not duplicate logged exposures.',
      code='''rate=10.; residence=.1; k=5
assert rate*residence==1. and rate*k==50.
def eligible(items,completed):
    return [i for i in items if i['available'] and set(i['prerequisites'])<=completed]
items=[{'id':'a','available':True,'prerequisites':['python']},{'id':'b','available':True,'prerequisites':['calculus']}]
assert [i['id'] for i in eligible(items,{'python'})]==['a']''',
      numpy='''import numpy as np
latencies=np.array([.05,.08,.1,.1,.5])
assert latencies.max()>latencies.mean()
assert np.quantile(latencies,.95)>np.median(latencies)''',
      framework='Use Mermaid, a drawing tool or plain text to document the architecture without implying those components exist. Python dataclasses can encode the proposed request contract for local validation.\n\n```python\nfrom dataclasses import dataclass\n@dataclass(frozen=True)\nclass RecommendationRequest:\n    user_id:str\n    limit:int\n    def __post_init__(self):\n        if not self.user_id or not 1<=self.limit<=20: raise ValueError("request")\nassert RecommendationRequest("synthetic-u1",5).limit==5\n```',
      output='The eligibility fixture enforces prerequisites before ranking and the capacity values are hypothetical. The request class is a local contract, not a running recommendation API.',
      visual='requirements -> historical data/training -> versioned candidate/ranking artifacts\nrequest -> identity + eligibility -> candidates -> rank -> decision + exposure log -> mature feedback',
      practical='Create an assumptions table with evidence status, owner and validation plan. Link actual capstone tests where relevant and state which components remain conceptual.',
      assumptions='The recommender scenario is hypothetical and its workload is supplied for reasoning. Prerequisite eligibility is a hard product rule under this example.',
      advantages='A concrete walkthrough reveals missing contracts and gives reviewers a focused way to assess tradeoffs.',
      limits='A design document cannot prove capacity or reliability. Historical feedback may be biased by earlier recommendation policies.',
      mistakes='Adding every platform name, hiding unknowns, treating average concurrency as a p99 guarantee and skipping eligibility filters weaken the design.',
      compare='A model notebook evaluates a predictor; a system design specifies data and operational interactions; an implemented service needs execution evidence beyond either document.',
      exercise='Define the empty-candidate fallback. Answer: return a documented empty/reasoned result or safe baseline among eligible items, never bypass prerequisites to fill the list.',
      problem='Why can exposure logging need idempotency keys? Answer: retries may repeat a response and duplicate apparent user exposure, biasing later evaluation and training.',
      quiz='Which preprocessing policy belongs in a leakage-safe training design? A: fit on all data; B: fit on training only and persist state; C: refit separately for each test request. Answer B. Learned transformation state must respect the training boundary and remain consistent in inference.',
      project='Deliver a system-design README with requirements, architecture, schemas, capacity assumptions, fallback/rollback and feedback plan. Attach local capstone evidence and label every unimplemented component explicitly.',
      interview='What would you simplify first? Answer: remove components not justified by requirements or measured bottlenecks. What is the hardest missing evidence? Answer: identify a specific workload, label or failure assumption and how to test it.',
      summary='Strong system design is specific about decisions, contracts and uncertainty. Connect diagrams to tests and keep proposals separate from implemented behavior.',
      refs=[('Google ML engineering rules','https://developers.google.com/machine-learning/guides/rules-of-ml'),('Google SRE overload','https://sre.google/sre-book/handling-overload/')])

    author('portfolio','interview-questions',
      title='ML engineering interviews: reason, calculate and debug',
      intro='Interview preparation should develop explanations and problem-solving under constraints, not memorized slogans. This unit supplies a timed practice structure with worked answers across mathematical modeling, code behavior, evaluation and production decisions.',
      objective='solve representative ML engineering questions with explicit assumptions, calculations, counterexamples and evidence.',
      why='Knowing a formula name is different from using it correctly on a new problem. Practice should expose where reasoning breaks and guide revision through concrete feedback.',
      use='An ML engineering interview may ask you to debug a training loop, define a fraud metric and design a serving fallback in the same conversation. Explain the decision and tradeoff before naming a tool.',
      intuition='Think aloud like a careful colleague: clarify the contract, work a small example, check edge cases and state what evidence would change your answer.',
      theory='Practice four rounds: coding/contracts, mathematics/modeling, evaluation/data and systems. Coding example: why can [n,1] minus [n] produce wrong loss? Answer: broadcasting creates pairwise residuals. Mathematics: why squared loss gradient contains two? Answer: derivative of the square and averaging convention. Evaluation: why fit scaling inside cross-validation? Answer: validation information must not affect learned transforms. Deep learning: eval versus no_grad? Answer: module behavior versus graph recording. NLP: why tokenizer revision matters? Answer: IDs and segmentation must match embeddings. RAG: why citations are insufficient? Answer: source existence does not prove entailment. MLOps: why drift is not concept drift? Answer: P(X) change does not establish P(Y|X) change. Systems: why a registered artifact is not a deployed service? Answer: metadata and execution are different states.',
      math=r'For $J(w)=n^{-1}\sum_i(wx_i-y_i)^2$, $dJ/dw=(2/n)\sum_i(wx_i-y_i)x_i$. Derive the local residual and multiply by input, then average. State whether a half factor is included before comparing implementations.',
      symbols=r'w is one model weight, x_i input, y_i target, n examples and J mean squared objective. A gradient gives sensitivity, while the optimizer and learning rate determine the update.',
      derive='For each question, restate assumptions and choose a minimal example. Write the relevant equation or invariant, perform the calculation and test a counterexample. If the question concerns a system, identify requirements and failure boundaries before architecture. Review against the answer guidance and record one precise gap rather than marking the whole topic understood.',
      numeric='With x=[1,2], y=[1,2] and w=0, residuals are [-1,-2], so gradient=(2/2)*(-1-4)=-5. A descent step of 0.1 moves w to 0.5. The loss then falls from 2.5 to 0.625 on these two training points.',
      code='''x=[1.,2.]; y=[1.,2.]; w=0.
gradient=2*sum((w*a-b)*a for a,b in zip(x,y))/len(x)
assert gradient==-5.
new=w-.1*gradient
loss=lambda v:sum((v*a-b)**2 for a,b in zip(x,y))/len(x)
assert new==.5 and loss(w)==2.5 and loss(new)==.625''',
      numpy='''import numpy as np
p=np.array([[1.],[3.]]); y=np.array([1.,3.])
assert (p-y).shape==(2,2)
assert np.mean((p-y)**2)==2.
assert np.mean((p-y[:,None])**2)==0.''',
      framework='Use actual library documentation to resolve version-specific API questions, and explain the general contract independently. A mock interview can use the capstone test suite as a coding/debugging exercise, with no external grading service required.\n\n```python\nfrom sklearn.metrics import precision_score,recall_score\ny=[1,1,1,0]; p=[1,0,0,0]\nassert precision_score(y,p)==1.\nassert recall_score(y,p)==1/3\n```',
      output='The worked gradient, broadcast failure and precision/recall tradeoff provide checkable answers. They are practice evidence, not a credential or prediction of interview success.',
      visual='clarify -> small example -> derive / implement -> test edge cases -> explain tradeoff -> review precise gap',
      practical='Use a forty-five-minute mock: ten minutes coding, ten mathematics, ten evaluation and fifteen system design. Grade correctness, assumptions, communication and testing separately.',
      assumptions='Questions are educational and answers depend on the stated task. Version-specific library behavior should be checked rather than guessed.',
      advantages='Mixed reasoning practice transfers better than isolated definitions and reveals mathematical and engineering gaps.',
      limits='A finite bank cannot cover every role or company. Memorized answers can fail when assumptions change.',
      mistakes='Answering with tool names only, hiding uncertainty, quoting a formula without symbols and claiming personal deployment experience from a local toy lab misrepresent competence.',
      compare='Flashcards support recall; coding tasks test implementation; design discussions test tradeoffs. Combine them with review of real project evidence.',
      exercise='Debug an inference function that silently fills every missing feature with zero. Answer: define per-feature missingness policy, validate schema and test absent versus legitimate zero values before modifying the model.',
      problem='A classifier catches one of three positives with no false positives. Answer: precision one, recall one third; perfect precision does not mean all positives were found.',
      quiz='For rare fraud with a fixed investigator budget, which report is most decision-relevant? A: training accuracy alone; B: held-out precision/recall at the investigation budget; C: number of model layers. Answer B. The report should match the actual decision capacity and use leakage-safe evaluation.',
      project='Run a mock interview with the worked questions and two capstone failure cases. Deliver timed notes, solutions, tests and a revision plan linked to lesson IDs. A reviewer should be able to verify claims from the repository.',
      interview='How do you handle an unknown API detail? Answer: state the uncertainty, explain the expected contract and verify official documentation. What if a model looks too good? Answer: investigate leakage, duplicates and target timing before celebrating.',
      summary='Prepare by reasoning through contracts, calculations and failures. Clear assumptions and verifiable project evidence are stronger than slogans.',
      refs=[('Scikit-learn pitfalls','https://scikit-learn.org/stable/common_pitfalls.html'),('Python tutorial','https://docs.python.org/3/tutorial/')])

    author('portfolio','resume-projects-and-github-portfolio',
      title='Resume and GitHub portfolio: make engineering claims verifiable',
      intro='A portfolio should let another engineer reproduce a project and assess its limits. A resume condenses that evidence into accurate claims about what you built, tested and learned. Local experiments, optional examples and live deployments must remain clearly distinguished.',
      objective='write evidence-backed project descriptions, package a reproducible README and avoid unsupported result or deployment claims.',
      why='A long tool list does not show how a system works or what was verified. Reviewers need a concrete problem, accessible source, data provenance and trustworthy results.',
      use='The capstone library contains complete CPU projects and observed JSON reports. These can support claims about pipelines, tests and evaluation, while unexecuted framework snippets cannot support claims of production deployment.',
      intuition='Treat every bullet as a claim with a receipt. The receipt can be source code, a documented command, actual test output or a measured result under stated conditions.',
      theory='A strong README states problem, dataset/source/rights, setup, command, architecture, split/preprocessing, baseline, actual results, tests and limitations. Keep dependencies and required hardware explicit. A resume bullet names the implemented behavior and evidence without inflating scale or impact. Distinguish individual work from team contributions. Do not claim customer gains from synthetic data or an API deployment from a local dictionary. Keep private data, credentials and prohibited artifacts out of public repositories. Screenshots supplement runnable source rather than replacing it. Link model/system cards and failure analysis. If the project changes after reporting results, regenerate evidence and preserve revision references.',
      math='No invented resume-scoring formula is needed. Use a claim-to-evidence relation: each quantitative or operational statement should resolve to a reproducible artifact, measured run and relevant scope. Unknown business impact remains unknown.',
      symbols='A claim is a sentence about implemented behavior or measured outcome. Evidence is source, tests or observed output tied to a revision. Scope states dataset, environment and whether the work is local, optional or deployed.',
      derive='List the project\'s actual outputs and checks. Draft a concise problem/implementation/result description. Verify each noun and number against source and run records. Add limitations and setup instructions, then ask a reviewer to run the documented command from a clean environment. Revise any claim that cannot be reproduced or whose scope is ambiguous.',
      numeric='An honest statement is: implemented a local sentiment pipeline and reported macro F1 0.5 on four synthetic challenge strings, including negation failures. Claiming a 50% customer-satisfaction improvement from that number would change both metric and population without evidence.',
      code='''claims=[{'text':'local pipeline reload parity','evidence':'test_portfolio_capstones.py','scope':'trusted temporary artifact'},{'text':'synthetic sentiment macro F1','evidence':'portfolio-results.json','scope':'four authored challenge strings'}]
assert all(c['text'] and c['evidence'] and c['scope'] for c in claims)
assert all('customer impact' not in c['text'] for c in claims)''',
      numpy='''import numpy as np
results=np.array([.5,.9333333333333332])
assert np.isfinite(results).all() and ((0<=results)&(results<=1)).all()
# Different tasks: averaging these values is not a meaningful portfolio score.
assert len(results)==2''',
      framework='The standard library can verify that a packaged README and source exist in a temporary example bundle. A real repository review additionally checks commands, licenses and actual tests; no GitHub publication is performed here.\n\n```python\nimport tempfile\nfrom pathlib import Path\nwith tempfile.TemporaryDirectory() as tmp:\n    root=Path(tmp); (root/"README.md").write_text("Problem, setup, data, results and limitations.",encoding="utf-8")\n    (root/"train.py").write_text("# public teaching source\\n",encoding="utf-8")\n    assert (root/"README.md").is_file() and (root/"train.py").is_file()\n```',
      output='The checks validate a claim-record shape and a minimal file bundle. They do not certify a portfolio, publish a repository or establish business impact.',
      visual='actual source + tests + observed results -> scoped claims -> reproducible README -> concise resume bullet -> reviewer verification',
      practical='Pin example commands to a revision and include failures worth discussing. Prefer a few complete projects over many empty templates. Review repository contents for data rights and secrets before sharing.',
      assumptions='You have permission to share code/data and can accurately describe your contribution. Recorded metrics match the current experiment revision.',
      advantages='Verifiable portfolios build trust and make technical interviews more concrete. Failure analysis demonstrates judgment as well as implementation.',
      limits='A local project does not establish production experience. Public evidence may be limited by privacy or employer restrictions, requiring appropriately scoped descriptions.',
      mistakes='Inventing user impact, hiding required downloads, claiming optional unrun models were trained and presenting team work as solely personal are misleading.',
      compare='A resume is a concise index of evidence; a README is an execution/interpretation guide; a model card describes intended use and limitations. They serve different readers and should agree.',
      exercise='Rewrite a bullet saying deployed enterprise AI after running a local notebook. Answer: state the actual implemented pipeline, dataset, tests and measured result, and describe deployment as a proposed extension if it was not performed.',
      problem='Can metrics from Iris and a synthetic sentiment corpus be averaged into one accuracy claim? Answer: no. Different tasks, labels and evaluation populations do not form a meaningful shared denominator.',
      quiz='Which resume claim is supported by the local artifact capstone? A: operated a cloud endpoint for customers; B: verified trusted pipeline serialization and reload prediction equality locally; C: proved all model artifacts are safe. Answer B. The source and tests establish that narrow behavior, while the other claims exceed the evidence.',
      project='Package three complete capstones with READMEs and actual evidence, then write one scoped resume bullet per project. Deliver a reviewer checklist and a clean reproduction record; publish only through your chosen authorized workflow.',
      interview='What did you personally implement? Answer: identify concrete modules and decisions. What failed? Answer: use an actual recorded case and explain the next experiment rather than inventing a success story.',
      summary='Make claims traceable to code and observed evidence. Clear scope and reproducibility are part of professional communication.',
      refs=[('GitHub README guidance','https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes'),('Model Cards paper','https://arxiv.org/abs/1810.03993')])


if __name__=='__main__': run()
