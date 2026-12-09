"""Authored service contracts and reliable Python operations."""
from advanced_authoring import author, optional_example

def run():
    author('software-engineering','apis-and-rest',
      title='APIs and REST: contracts for model consumers',
      intro='An API is a contract through which software requests behavior or data. HTTP APIs expose methods, paths, headers, bodies and status codes. A prediction interface must specify feature semantics and failure behavior as carefully as successful output.',
      objective='define a versioned prediction contract, distinguish HTTP method semantics and validate a request without running a server.',
      why='A model function used by one notebook has implicit assumptions. Multiple clients need an explicit interface that remains understandable as implementations and artifacts change.',
      use='A batch client and an interactive client may both call prediction but have different payload sizes, retry rules and latency needs. A contract prevents each from guessing feature order or interpreting silent missing values differently.',
      intuition='A restaurant menu describes what can be ordered, required choices and possible outcomes. The kitchen can change internally while preserving the agreed order and response format.',
      theory='REST organizes interactions around resources and standardized HTTP semantics, not merely JSON over a URL. GET should be safe in its intended semantics and must not perform arbitrary mutations. POST commonly submits processing requests and is not inherently idempotent; retries may require an idempotency key for side effects. A prediction operation may be logically repeatable for a fixed artifact, but model updates or stochastic generation can change results. Validate content type, schema, bounds and authorization. Distinguish client-invalid input from server failure and service overload. Version compatible contracts deliberately and include model/schema revision where consumers need provenance.',
      math='The useful formalism is a contract: permitted request set D maps to documented response set R or specified errors. A prediction function f_version(x) should preserve row alignment and feature semantics. No artificial numerical derivation is needed for HTTP method semantics.',
      symbols='D denotes valid requests, R valid responses, x a request payload and version the selected schema/model contract. An HTTP status is transport/application signaling, not a model confidence value.',
      derive='Identify consumers and their inputs, then write the request fields, types, units and maximum size. Define response ordering, artifact identity and error cases. Implement pure validation and prediction separately from transport. Test valid, missing, extra, nonfinite and oversized inputs before wrapping the function in an HTTP framework.',
      numeric='A two-feature request with values [2,3] and a documented score 2*x0-x1 returns one. Swapping feature order returns four, showing why a legal numeric list without feature semantics is an incomplete contract.',
      code='''import math
def predict_request(payload):
    if not isinstance(payload,dict) or set(payload)!={'features'}: raise ValueError('fields')
    x=payload['features']
    if not isinstance(x,list) or len(x)!=2 or any(type(v) not in (int,float) or not math.isfinite(v) for v in x): raise ValueError('features')
    return {'score':2*x[0]-x[1],'model_version':'teaching-v1'}
assert predict_request({'features':[2.,3.]})['score']==1.
assert predict_request({'features':[3.,2.]})['score']==4.''',
      numpy='''import numpy as np
X=np.array([[2.,3.],[3.,2.]])
score=X@np.array([2.,-1.])
np.testing.assert_array_equal(score,[1.,4.])
assert score.shape==(len(X),)''',
      framework='The Python JSON library supports an offline wire-format round trip. allow_nan=False prevents emitting nonstandard JSON numeric values such as NaN. This checks serialization only; no HTTP endpoint is launched or integrated.\n\n```python\nimport json\nresponse={"score":1.,"model_version":"teaching-v1"}\nwire=json.dumps(response,allow_nan=False)\nassert json.loads(wire)==response\ntry: json.dumps({"score":float("nan")},allow_nan=False)\nexcept ValueError: pass\nelse: raise AssertionError("nonfinite output must fail")\n```',
      output='The same contract produces explicit aligned outputs and rejects nonstandard numeric serialization. The score is a deterministic teaching function, not a trained model or actual service response.',
      visual='consumer -> HTTP/schema/auth boundary -> pure prediction contract -> response validation -> consumer',
      practical='Publish concrete examples and error cases, bound payloads, document retries and retain schema/model provenance. Avoid placing sensitive values in URLs or logs.',
      assumptions='The example uses a fixed known two-feature order and trusted local prediction code. Transport, authentication and operational behavior require separate implementation tests.',
      advantages='Explicit contracts allow independent clients and implementation changes while keeping behavior reviewable.',
      limits='A schema alone cannot prove semantic correctness, authorization or latency. Contract evolution can break callers if compatibility is not tested.',
      mistakes='Calling every JSON endpoint REST, using GET for arbitrary side effects, returning success on invalid input and treating every POST retry as harmless create unreliable interfaces.',
      compare='A Python function contract is local; HTTP adds serialization, transport and remote failure. Batch files, queues and RPC use other delivery contracts with different operational tradeoffs.',
      exercise='Add a batch request with at most ten rows. Answer: validate outer size and each row, preserve row order and return a documented whole-request or per-row error policy.',
      problem='Can a repeatable prediction be assumed identical after a model-version change? Answer: no. Repeatability must specify artifact and preprocessing versions, and possibly decoding settings.',
      quiz='Is POST inherently safe to retry for arbitrary side-effecting operations? A: yes; B: no. Answer B. Retry semantics require an explicit idempotency and failure contract.',
      project='Write an offline prediction contract pack with valid/invalid JSON fixtures, pure validators and deterministic outputs. Deliver schema semantics, retry/error documentation and consumer examples. Server deployment is a separate optional extension.',
      interview='Why include units and order? Answer: numeric types alone do not define feature meaning. Why distinguish overload from invalid input? Answer: clients need different remediation and retry behavior.',
      summary='An API specifies successful and failed interactions. Preserve semantics, versions, row alignment and retry rules before adding transport.',
      refs=[('HTTP semantics RFC 9110','https://www.rfc-editor.org/rfc/rfc9110.html'),('Python JSON','https://docs.python.org/3/library/json.html')])

    author('software-engineering','fastapi-and-pydantic',
      title='FastAPI and Pydantic: typed boundaries around trusted inference',
      intro='FastAPI connects Python callables to HTTP routes, while Pydantic validates structured input and output models. Type annotations support tooling and runtime validation through those libraries, but ordinary Python hints alone do not enforce a request contract.',
      objective='define bounded typed request/response models, separate inference from transport and test rejection paths locally.',
      why='Handwritten request parsing is easy to make inconsistent. A typed schema centralizes field rules and lets a framework generate documentation, while custom validators capture domain constraints.',
      use='A prediction endpoint needs finite numeric features, a bounded batch and stable output names. A request containing strings, unexpected fields or the wrong feature width should fail before the model is invoked.',
      intuition='Pydantic is the checkpoint inspecting the package; FastAPI is the delivery counter routing it to a function. The model remains a separate trusted component with its own preprocessing and state.',
      theory='Pydantic may coerce some types unless configured otherwise; choose coercion deliberately rather than assuming every annotation is strict. Extra fields can be forbidden, numeric finiteness checked and collection lengths bounded. FastAPI derives request bodies from model annotations and serializes documented responses. Use application startup/lifespan for trusted model loading rather than loading on each request. async does not make CPU-bound model inference nonblocking by itself; execution placement and concurrency limits are separate design choices. Validation does not supply authentication, authorization or secure execution of arbitrary code. This lesson defines a standalone teaching example only and changes no repository API.',
      math=r'The teaching predictor is $s=2x_0-x_1$ for exactly two finite numeric features. Batch output length must equal batch input length under the stated whole-request policy. These invariants are independent of the web framework.',
      symbols=r'x0 and x1 are ordered feature values, s the returned score and n batch size when batching is added. Model version identifies the prediction rule; schema version identifies the request/response interpretation.',
      derive='Write and test a pure prediction function first. Define request validation for field presence, width, values and extras. Define a response model. Wrap the function with a route, then use an in-process test client to check successful serialization and invalid-input rejection. Test model invocation separately from schema behavior.',
      numeric='Features [2,3] produce score one. A one-value list is invalid, as is a NaN input. Returning a 200 response with a default zero score would conceal those client errors.',
      code='''import math
def score(features):
    if len(features)!=2 or any(type(x) not in (int,float) or not math.isfinite(x) for x in features): raise ValueError('two finite numbers required')
    return 2*features[0]-features[1]
assert score([2.,3.])==1.
for invalid in [[1.],[float('nan'),2.],['2',3.]]:
    try: score(invalid)
    except ValueError: pass
    else: raise AssertionError('invalid input accepted')''',
      numpy='''import numpy as np
X=np.array([[2.,3.],[1.,1.]])
assert X.ndim==2 and X.shape[1]==2 and np.isfinite(X).all()
np.testing.assert_allclose(X@np.array([2.,-1.]),[1.,1.])''',
      framework=optional_example('Requires FastAPI, Pydantic 2 and the test-client dependency stack in an isolated environment. No server socket is opened by TestClient.','''from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel,ConfigDict,Field,field_validator
import math
class Request(BaseModel):
    model_config=ConfigDict(extra='forbid')
    features:list[float]=Field(min_length=2,max_length=2)
    @field_validator('features')
    @classmethod
    def finite(cls,values):
        if not all(math.isfinite(x) for x in values): raise ValueError('finite')
        return values
class Response(BaseModel):
    score:float
app=FastAPI()
@app.post('/predict',response_model=Response)
def predict(body:Request): return Response(score=2*body.features[0]-body.features[1])
with TestClient(app) as client:
    assert client.post('/predict',json={'features':[2,3]}).json()=={'score':1.}
    assert client.post('/predict',json={'features':[2]}).status_code==422'''),
      output='The executed pure validator rejects explicit malformed feature examples. The optional framework allows Pydantic\'s documented float conversion behavior; a stricter coercion policy would need corresponding model configuration and tests.',
      visual='HTTP request -> Pydantic validation -> trusted predictor -> response model -> serialized response',
      practical='Pin compatible framework versions and test generated schemas and client behavior. Load trusted artifacts once, bound concurrency and include request/model IDs without logging sensitive feature values.',
      assumptions='The service only executes trusted prediction code. The optional schema intentionally permits its default numeric coercions and rejects extra fields.',
      advantages='Typed boundaries reduce repeated parsing and provide discoverable documentation. Pure inference remains testable independently of transport.',
      limits='Schemas do not enforce business semantics automatically. Framework validation alone does not provide deployment isolation, authorization or CPU scheduling.',
      mistakes='Assuming type hints alone validate, using async for heavy CPU work without a plan, loading untrusted pickle files and silently accepting extras or nonfinite values undermine reliability.',
      compare='Manual parsing is flexible but repetitive. Pydantic centralizes validation; FastAPI supplies HTTP integration. Batch jobs can reuse the pure predictor without either framework.',
      exercise='Forbid an extra field named debug. Answer: extra=forbid rejects it; verify the response is a validation error before inference. Do not use arbitrary request fields to control trusted execution.',
      problem='Why can a list of two numbers still be invalid? Answer: values may be nonfinite, out of domain, reversed in feature order or inconsistent with units even when length is correct.',
      quiz='Does declaring an async route automatically move CPU-bound inference off the event loop? A: yes; B: no. Answer B. Concurrency and execution placement require explicit design.',
      project='Create the optional standalone prediction app in a learner directory. Deliver request/response schemas, in-process contract tests, malformed-input coverage and a README. Label framework execution accurately and do not connect arbitrary code execution to the API.',
      interview='Why separate inference from the route? Answer: reuse and independent testing. Why test coercion? Answer: runtime validators may accept conversions the author did not intend.',
      summary='FastAPI handles transport and Pydantic handles chosen validation rules. Trusted prediction, schema semantics and execution placement remain explicit responsibilities.',
      refs=[('FastAPI request bodies','https://fastapi.tiangolo.com/tutorial/body/'),('Pydantic strict mode','https://docs.pydantic.dev/latest/concepts/strict_mode/')])

    author('software-engineering','logging-and-configuration',
      title='Logging and configuration: observable runs without hidden state',
      intro='Configuration selects a program\'s behavior, while logs record meaningful events from its execution. Both should be structured, bounded and tied to a run or request. They help reproduce ML work without exposing raw sensitive data.',
      objective='validate explicit configuration, emit inspectable contextual logs and separate operational events from model-quality measurements.',
      why='Hardcoded values and scattered print statements make it difficult to explain which model ran, which settings were used and where a failure occurred. Structured state and event records provide an inspectable trail.',
      use='A training run may differ because of a threshold, dataset revision or seed. An inference failure may depend on model version and schema, not the raw user payload. Recording the right context narrows debugging while minimizing unnecessary data exposure.',
      intuition='Configuration is the approved recipe; logs are the kitchen\'s event notebook. The recipe should be validated before cooking, and the notebook should record useful events without copying every private ingredient.',
      theory='Define configuration precedence explicitly, such as defaults then file then environment then command line, and record resolved nonsecret settings. Parse environment strings into validated types once. Libraries should use named loggers without repeatedly reconfiguring global handlers. Log levels separate diagnostics, normal milestones and failures; logging an error does not itself handle it. Structured events should include stable IDs and artifact revision. Avoid secrets, raw personal records and unbounded stack or payload dumps. Metrics aggregate numeric behavior; logs describe events; traces connect operations. These are complementary and have different retention and sampling needs.',
      math=r'For a threshold decision $\hat y=I(p\geq\tau)$, tau is configuration and the resulting decision is output. Record tau and model version for reproducibility. No numeric formula is required for logger hierarchy or handler ownership.',
      symbols=r'p is a predicted score interpreted under a model contract, tau the configured threshold in [0,1] for a probability decision and I an indicator. A run ID identifies an execution; it is not a model-quality metric.',
      derive='List settings that change behavior and their valid ranges. Resolve precedence, validate and freeze a run-level configuration. Initialize logging once at the application boundary. Emit concise start, completion and failure events with identifiers. Check a captured log fixture to verify fields and redaction rather than relying on console appearance.',
      numeric='With p=0.7, threshold 0.5 returns positive and threshold 0.8 negative. If the threshold is not recorded, identical model weights can appear to produce inconsistent decisions.',
      code='''from dataclasses import dataclass
@dataclass(frozen=True)
class Config:
    threshold:float=.5
    def __post_init__(self):
        if not 0<=self.threshold<=1: raise ValueError('threshold range')
a=Config(.5); b=Config(.8)
assert (.7>=a.threshold) and not (.7>=b.threshold)
try: Config(2.)
except ValueError: pass
else: raise AssertionError('invalid configuration')''',
      numpy='''import numpy as np
p=np.array([.2,.7,.9])
assert (p>=.5).tolist()==[False,True,True]
assert (p>=.8).tolist()==[False,False,True]''',
      framework='The standard logging library can be tested without printing or writing files. Remove the temporary handler afterward so repeated tests do not duplicate output.\n\n```python\nimport io,logging\nstream=io.StringIO(); logger=logging.getLogger("academy.teaching.config")\nhandler=logging.StreamHandler(stream); handler.setFormatter(logging.Formatter("%(levelname)s %(message)s"))\nlogger.addHandler(handler); old_level=logger.level; old_propagate=logger.propagate\nlogger.setLevel(logging.INFO); logger.propagate=False\ntry:\n    logger.info("prediction_complete run=%s model=%s","r1","v1")\n    assert stream.getvalue()=="INFO prediction_complete run=r1 model=v1\\n"\nfinally:\n    logger.removeHandler(handler); handler.close(); logger.setLevel(old_level); logger.propagate=old_propagate\n```',
      output='The captured event contains identifiers and no raw features. Threshold checks demonstrate behavior controlled by configuration, while logger cleanup prevents shared-process test contamination.',
      visual='defaults / file / environment / CLI -> validated resolved config -> run\nrun events -> named logger -> configured handler -> protected log destination',
      practical='Store resolved safe configuration with artifacts, use secret references instead of values and test redaction. Bound log volume and retention; include request IDs for diagnosis without treating logs as an unrestricted data lake.',
      assumptions='Threshold scores have the stated probability semantics. The logger fixture uses a dedicated name and restores shared state after testing.',
      advantages='Validated settings and contextual events improve reproducibility and diagnosis. Standard logging integrates libraries through a shared hierarchy.',
      limits='Logs can be incomplete, sampled or sensitive. Recording a configuration does not guarantee environment/data reproducibility.',
      mistakes='Logging credentials, repeatedly adding handlers, swallowing exceptions after an error log and leaving environment strings unparsed create security and debugging problems.',
      compare='Print is useful during exploration but lacks standard levels and routing. Experiment tracking stores parameters and metrics over runs; operational logging records execution events.',
      exercise='Add a positive batch-size configuration. Answer: parse to an integer, reject booleans or nonpositive values under a strict contract and include the resolved value in safe run metadata.',
      problem='Can a model-version ID alone reproduce a thresholded decision? Answer: not if preprocessing, threshold or feature schema changed; record those contracts too.',
      quiz='Does logging an exception automatically recover from it? A: yes; B: no. Answer B. Recovery or propagation is separate control flow.',
      project='Build a local prediction-run wrapper with validated config and captured structured events. Deliver precedence documentation, redaction tests, error propagation and a safe run record. Do not log full raw examples by default.',
      interview='Why restore log handlers in tests? Answer: shared logger state can duplicate or leak output across tests. Why record resolved settings? Answer: defaults and overrides can differ from the original config file.',
      summary='Configuration defines behavior; logs record events. Validate settings, own logger setup at boundaries and protect sensitive data.',
      refs=[('Python logging','https://docs.python.org/3/library/logging.html'),('Python dataclasses','https://docs.python.org/3/library/dataclasses.html')])

    author('software-engineering','dependency-management',
      title='Dependency management: reproducible environments and compatibility',
      intro='A Python project depends on an interpreter, packages and often native libraries. Dependency management records what is required and how an environment was actually resolved. Reproducibility needs more than a list of top-level package names.',
      objective='distinguish compatibility ranges from resolved versions, inspect installed metadata and document optional heavyweight dependencies.',
      why='The same source can behave differently across library versions or hardware builds. Isolated environments and explicit dependency records reduce accidental coupling between projects and make failures diagnosable.',
      use='A model artifact trained with one estimator version may not load reliably under another. A CPU tutorial should not silently require CUDA, external model weights or optional Excel engines.',
      intuition='A recipe lists acceptable ingredients; a shopping receipt records exactly what was bought. Compatibility ranges are the recipe, while a resolved environment record is the receipt for a particular platform.',
      theory='Virtual environments isolate Python package installation from other projects, though system libraries and hardware still matter. Use the chosen interpreter to invoke pip so installation targets the intended environment. Top-level requirements and transitive dependencies are different; a complete resolution includes both. A version range expresses compatibility intent, not a tested promise for every combination. Lock formats and hash policies depend on the packaging tool and platform. Native wheels have interpreter/platform/architecture tags; CPU and GPU builds can differ. Record Python version, OS, critical package versions and model artifact compatibility. Optional dependencies should be separated so a lightweight core can run without every framework.',
      math='No domain mathematics is needed. The key relation is compatibility: a requirement range accepts a set of versions, while a concrete environment selects one version/build for each resolved package. Equality of version strings alone may still omit platform and native-library differences.',
      symbols='In an example requirement `numpy>=2,<3`, numpy is the distribution name and the comparisons define an allowed major-version interval. Distribution names and import module names can differ, as scikit-learn and sklearn demonstrate.',
      derive='Create an isolated environment with an explicit interpreter. Install declared core requirements, resolve dependencies and record the actual result. Run the meaningful content/model checks. Test recreation in a fresh environment before claiming reproducibility. Label optional frameworks and downloads separately and avoid installing them into a shared application environment.',
      numeric='A requirement accepting versions from 2.0 up to but excluding 3.0 allows multiple possible NumPy releases. Two machines can satisfy that range with different builds; only an actual resolved record tells which was used.',
      code='''import sys
from importlib import metadata
record={'python':sys.version.split()[0],'numpy':metadata.version('numpy')}
assert record['python'] and record['numpy']
assert metadata.packages_distributions().get('numpy')
requirements=['numpy>=2,<3','pytest>=8,<10']
assert requirements[0].startswith('numpy')''',
      numpy='''import numpy as np
X=np.array([1.,2.,3.],dtype=np.float64)
assert X.dtype.itemsize==8
np.testing.assert_allclose(X.mean(),2.)
# A numeric smoke test checks one contract, not every version combination.
assert np.isfinite(X).all()''',
      framework='Use the packaging tools through the intended Python executable. These commands are instructions for a learner-created environment; this lesson does not claim they ran or modify shared root configuration.\n\n```text\npython -m venv .venv\n.venv/Scripts/python.exe -m pip install -r requirements.txt\n.venv/Scripts/python.exe -m pip check\n.venv/Scripts/python.exe -m pip freeze\n```\n\nOn Unix-like systems use .venv/bin/python. Freeze output is an environment observation, not universally portable across operating systems.',
      output='The executable block obtains real installed metadata without inventing version numbers. A successful numeric smoke test provides narrow evidence; the final project must record broader checks and recreation results.',
      visual='declared requirements -> isolated resolver + platform -> concrete installed environment -> validation -> reproducibility record',
      practical='Separate core, development and heavyweight optional dependencies. Store exact tested versions in run evidence and keep model/checkpoint loading compatibility documented. Use trusted package sources and never place credentials in committed URLs.',
      assumptions='The interpreter and package index are explicitly selected. Metadata inspection runs in the same environment as the examples being described.',
      advantages='Isolation prevents accidental cross-project changes. Concrete environment records make version-specific failures easier to reproduce.',
      limits='A package list alone does not capture OS libraries, data, model weights or nondeterministic hardware behavior. Locks may be platform-specific.',
      mistakes='Using pip from another interpreter, calling a loose range an exact lock, hiding optional GPU requirements and assuming package name equals import name confuse environment setup.',
      compare='Requirements ranges express supported intent; lock/resolution records express a concrete environment. Containers add a system packaging boundary but still need image and hardware provenance.',
      exercise='Inspect the scikit-learn distribution version and import sklearn. Answer: use metadata.version("scikit-learn") for the installed distribution; the import module is sklearn. Record both concepts correctly.',
      problem='Can two environments both satisfy `numpy>=2,<3` while differing? Answer: yes. Different accepted versions or platform builds satisfy the same range.',
      quiz='Does a successful install prove the model artifact is compatible and predictions correct? A: yes; B: no. Answer B. Run reload and prediction contracts in the resolved environment.',
      project='Create a separate minimal CPU ML environment and a recreation record. Deliver requirements, resolved versions, interpreter/OS details, actual smoke checks and optional framework notes. Do not call a failed download a successful framework validation.',
      interview='Why invoke python -m pip? Answer: it ties pip to the chosen interpreter. Why list optional dependencies separately? Answer: users can run lightweight work without unrelated heavy installations.',
      summary='Distinguish intended compatibility from observed resolution. Isolate environments, record real versions and test recreation and artifact behavior.',
      refs=[('Python packaging environments','https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/'),('Python importlib metadata','https://docs.python.org/3/library/importlib.metadata.html')])

    author('software-engineering','debugging',
      title='Debugging ML systems: reproduce, localize and verify the fix',
      intro='Debugging is a disciplined search for the cause of observed behavior. ML failures include exceptions, incorrect shapes, leakage and suspicious metrics. A reproducible failing example and an explicit hypothesis usually provide more progress than changing many hyperparameters at once.',
      objective='reduce a failure to a small example, inspect traceback and tensor contracts and add a regression check tied to the actual bug.',
      why='Complex pipelines contain many possible failure sources. Without isolation, a change that appears to help can merely hide the symptom or alter the data rather than correct the cause.',
      use='A regression model may show a strangely large loss because [n,1] predictions were subtracted from [n] targets, broadcasting to [n,n]. The program runs successfully, so an exception debugger alone will not reveal the semantic error.',
      intuition='Move from the symptom toward the first broken assumption. Check one boundary at a time, predict what should be there and compare the actual value before adding another fix.',
      theory='Start with exact command, inputs, environment and artifact revisions. Reproduce the issue, then minimize while preserving the failure. Tracebacks show call paths and the failing operation, but the root cause can originate earlier. Inspect shapes, dtypes, ranges, feature names and missingness at boundaries. Use assertions for internal developer invariants and explicit exceptions for public validation; Python optimization can disable assert statements. Numerical gradient checks, tiny-batch overfitting and simple baselines diagnose different learning failures. Avoid blanket exception handling that replaces errors with plausible outputs. Change one justified cause, rerun the failing case and add a focused regression test.',
      math=r'Correct paired MSE is $n^{-1}\sum_i(p_i-y_i)^2$. Accidental broadcasting can instead compute $n^{-2}\sum_i\sum_j(p_i-y_j)^2$, a different objective despite valid numeric output.',
      symbols=r'n is batch size, p_i the prediction for example i and y_i its paired target. The second expression compares every prediction against every target. Axis and row identity are part of mathematical correctness.',
      derive='Write the intended scalar equation first. Map its indices to tensor axes. If predictions have shape [n,1], targets must be aligned deliberately rather than relying on implicit broadcasting. Inspect the subtraction result shape before reducing. Correct the shape at the contract boundary and test an example where the wrong cross-pair objective differs sharply.',
      numeric='Predictions [1,3] and matching targets [1,3] should have zero MSE. Broadcasting a column prediction against a row target creates residuals [[0,-2],[2,0]], whose mean square is two.',
      code='''pred=[1.,3.]; target=[1.,3.]
paired=sum((p-y)**2 for p,y in zip(pred,target))/len(pred)
cross=sum((p-y)**2 for p in pred for y in target)/(len(pred)*len(target))
assert paired==0. and cross==2.''',
      numpy='''import numpy as np
pred=np.array([[1.],[3.]]); target=np.array([1.,3.])
wrong=pred-target
assert wrong.shape==(2,2) and np.mean(wrong**2)==2.
aligned=target.reshape(-1,1)
assert pred.shape==aligned.shape and np.mean((pred-aligned)**2)==0.''',
      framework='The standard traceback library can capture an error for inspection without printing sensitive payloads. A real diagnostic should preserve useful context and re-raise or handle the documented error rather than swallowing it.\n\n```python\nimport traceback\ndef validate_width(row):\n    if len(row)!=2: raise ValueError("expected two features")\ntry:\n    validate_width([1.])\nexcept ValueError:\n    report=traceback.format_exc()\n    assert "validate_width" in report and "expected two features" in report\nelse:\n    raise AssertionError("failure did not reproduce")\n```',
      output='The first two examples reproduce and correct a silent objective bug. The traceback fixture demonstrates controlled error inspection; no actual production incident or model-quality result is claimed.',
      visual='symptom -> exact reproduction -> smallest failing case -> broken invariant -> focused fix -> regression check',
      practical='Keep a short hypothesis log and preserve failing inputs under data policies. Inspect split logic when metrics look implausibly good, and distinguish data, numerical, code and infrastructure causes.',
      assumptions='The intended equation and input pairing are known. The minimal fixture preserves the relevant failure mechanism.',
      advantages='Small reproductions shorten feedback loops and meaningful regression tests prevent recurrence. Explicit hypotheses make reasoning reviewable.',
      limits='Not every failure is deterministic or local. Distributed, data-dependent and hardware-specific bugs can require traces and controlled environment recreation.',
      mistakes='Changing many settings at once, catching every exception, trusting legal broadcasting, adding a test that repeats the same bug and claiming a fix without rerunning the failing case obscure evidence.',
      compare='Profiling identifies resource bottlenecks; debugging identifies incorrect behavior; evaluation estimates model performance. A slow correct model and a fast incorrect model need different investigations.',
      exercise='Add a shape check before paired loss. Answer: require prediction and target arrays to have identical intended shapes and compatible row identities; raising a clear exception is better than silently reshaping arbitrary inputs.',
      problem='Can a lower loss after reshaping prove the model improved? Answer: not necessarily. The objective itself may have changed from an incorrect cross-pair calculation to the intended paired calculation.',
      quiz='Does an exception-free tensor computation guarantee the intended mathematical objective? A: yes; B: no. Answer B. Broadcasting and axis mistakes can produce valid but incorrect calculations.',
      project='Create a debugging workbook with the broadcasting bug, a leaked scaler and a wrong feature-order artifact. Deliver minimal reproductions, cause explanations, focused fixes and actual regression-test output.',
      interview='Why minimize a failing case? Answer: remove irrelevant moving parts while retaining the cause. Why investigate suspiciously excellent metrics? Answer: leakage can improve apparent scores while invalidating generalization evidence.',
      summary='Reproduce the symptom, identify the broken contract and verify one focused fix. Numeric output and passing execution are not enough to establish semantic correctness.',
      refs=[('Python traceback','https://docs.python.org/3/library/traceback.html'),('NumPy broadcasting','https://numpy.org/doc/stable/user/basics.broadcasting.html')])

if __name__=='__main__': run()
