"""Eleven inspected service/artifact publications; examples remain learner-local."""
from upgrade_pilot import augment
from upgrade_python_foundations import profile

PROFILES={
'software-engineering-apis-and-rest':profile(
 'An API is an agreement about meaning and failures, not just an accepted JSON shape. A two-number request still needs named/order semantics to produce the intended score.',
 'The scratch function validates exact fields, length and finite numeric values, explicitly excluding booleans. Serialization is a separate boundary. HTTP method semantics, authorization and retry/idempotency policy are not implemented merely by this local function.',
 'Documented order [feature0,feature1]=[2,3] gives 2*2-3=1. Swapping them gives 2*3-2=4, though both payloads have the same numeric shape. The response includes teaching model version, while allow_nan=False rejects a nonfinite JSON output.',
 'Design a batch of at most ten rows. Hint 1: validate outer count before inference. Hint 2: preserve each row’s ID/order. Worked solution: reject eleven rows, validate every two-feature vector, then either reject the whole request on one invalid row or return explicit per-row failures under a documented contract. Never silently return zero for a rejected row.',
 'POST is not inherently idempotent. GET must not hide arbitrary side effects. The local JSON round trip opens no endpoint and verifies no network authorization or service availability.',
 'Why is a two-element numeric schema insufficient by itself?',['It omits which feature each position represents.','Every two-element vector has the same prediction.','JSON forbids all floats.'],0,'Shape validity cannot distinguish a legal but semantically swapped feature order.'),
'software-engineering-fastapi-and-pydantic':profile(
 'Typed request models can reject malformed data before inference. Their coercion rules are part of the contract, so annotations alone do not mean strict types.',
 'The optional standalone FastAPI example declares bounds, forbids extras and checks finiteness. Pydantic may coerce values into floats under this configuration, while the scratch function explicitly rejects numeric strings. This intentional difference should be understood before choosing strictness. No repository API is changed.',
 'Features [2,3] yield one. The scratch validator rejects [1], [NaN,2] and ["2",3]. The optional TestClient checks a valid request and a one-feature validation error. That test opens no server socket and does not establish authentication or production concurrency.',
 'Add unexpected debug to the optional request. Hint 1: inspect ConfigDict(extra="forbid"). Hint 2: inference should not see rejected extra fields. Worked solution: request validation returns an error rather than using debug to change execution. If numeric-string rejection is required too, configure and test strict fields explicitly instead of assuming float annotations do it.',
 'async does not by itself make CPU inference nonblocking. Model loading belongs in trusted lifecycle code. The optional framework example is syntax-checked, not claimed executed in core validation.',
 'Why can scratch and Pydantic handling of "2" differ?',['The scratch checks exact types; the shown Pydantic configuration may coerce.','Every Python annotation enforces strict runtime type.','HTTP automatically forbids all strings.'],0,'Coercion must be a deliberate tested choice rather than an inferred property of annotations.'),
'software-engineering-logging-and-configuration':profile(
 'A prediction is determined by both model state and decision configuration. Logging resolved nonsecret settings makes two otherwise identical runs explainable.',
 'Define precedence, parse environment strings and validate values once. Named loggers emit events through configured handlers; metrics and traces serve other observability roles. Temporary test handlers must be cleaned up so repeated checks do not duplicate events.',
 'Probability 0.7 passes threshold 0.5 but not threshold 0.8. Both use the same probability; a changed decision policy explains the difference. The local logging sink records INFO prediction_complete run=r1 model=v1 followed by newline, then restores prior logger state.',
 'Add a strictly positive batch_size. Hint 1: reject bool even though Python treats it as an integer subclass. Hint 2: distinguish parsing a configuration string from accepting a typed value. Worked solution: convert the declared environment text once, require an actual integer greater than zero, and record the resolved nonsecret value with threshold/model revision.',
 'Logging an error does not handle it. Do not dump raw records, tokens or credentials to explain a threshold issue. Frozen fields do not validate every semantic constraint automatically.',
 'Why can identical model weights produce different binary decisions here?',['The threshold configuration changed.','The JSON encoder retrained the model.','Logging changed the labels.'],0,'The decision rule uses model probability together with a separately versioned threshold.'),
'software-engineering-dependency-management':profile(
 'A requirement range is a set of allowed versions; an environment record describes the versions actually installed. Reproducibility needs the latter as well as compatibility intent.',
 'Invoke package tools through the intended Python interpreter. A virtual environment separates project package installations but not every host library or hardware property. Distribution names and import names can differ. Optional dependency groups keep core examples lighter than full framework environments.',
 '`numpy>=2,<3` admits many releases; the metadata lookup records the installed distribution’s actual version rather than asserting a universal one. scikit-learn is the distribution name while sklearn is the import module. pip check checks declared installed dependency consistency, not all scientific correctness.',
 'Record the scikit-learn distribution and selected interpreter. Hint 1: use metadata.version("scikit-learn"). Hint 2: compare sys.executable with the environment path you intended. Worked solution: save the observed strings without hard-coding another machine’s versions; import sklearn separately. Platform-specific wheels and GPU builds need separate compatibility checks.',
 'A freeze file is an environment observation, not a cross-platform guarantee. Installing with a different pip can target another interpreter. Do not require optional heavyweight frameworks to run a lightweight arithmetic example.',
 'Why use python -m pip from the chosen environment?',['It selects that interpreter’s package-management context.','It guarantees every package version is scientifically correct.','It removes all operating-system differences.'],0,'Interpreter selection prevents a common installation/import mismatch; broader compatibility still needs testing.'),
'software-engineering-debugging':profile(
 'A good debugging step narrows a mismatch to the smallest reproducible computation. Start by asking which values were paired and which shapes were intended.',
 'The scratch example separates corresponding-row error from every-pair error. Both programs can run, but only one answers the intended metric question. Tracebacks locate observed failure operations; root causes can originate in earlier shape or schema transformations.',
 'Matched predictions/targets [1,3] give residuals [0,0], MSE zero. Cross-comparisons give [[0,-2],[2,0]], squares totaling eight over four cells, MSE two. The discrepancy arises from pairing, not failed optimizer convergence.',
 'Write a precondition before computing paired loss. Hint 1: compare intended shapes and row identities. Hint 2: do not reshape an arbitrary matrix until it stops raising. Worked solution: explicitly reject incompatible prediction/target shapes, verify aligned IDs, then compute corresponding residuals. Keep this tiny fixture as a regression test.',
 'Assertions can be disabled under optimized Python; use explicit errors for external input validation. Do not swallow shape defects with blanket exception handlers or return a plausible zero score.',
 'Why does the cross-comparison metric equal two despite perfect matched predictions?',['It evaluates four pairs including two unrelated mismatches.','The predictions are stochastic.','MSE must always be nonzero.'],0,'The computation changed the unit from matched observation to every possible pair.'),
'mlops-ml-lifecycle-in-production':profile(
 'A release is a chain of evidence from a declared task to a running, observable procedure. A registry record, deployment choice and live service are distinct states.',
 'The gate checks all required evidence rather than comparing one quality score alone. Data, split, schema, code, configuration and environment revisions support reproducibility. Deployment needs fallback/rollback and label-based monitoring; retraining feedback can be selectively observed.',
 'Hypothetical quality 0.82 exceeds threshold 0.8 and latency forty milliseconds meets fifty, but omitting schema_ok makes eligible return False. Adding provenance_ok and schema_ok as literal True completes this toy gate. These are policy examples, not measured model results.',
 'Add artifact_reload_ok. Hint 1: extend both required keys and the Boolean condition. Hint 2: the value must come from an actual trusted reload/prediction check. Worked solution: reject a missing/false check; do not insert True merely to satisfy the gate. Preserve the validation evidence reference with the release record.',
 'A higher quality score alone does not override schema incompatibility. Monitoring drift is not direct proof of predictive degradation. A local dataclass is not an externally persisted registry or deployed endpoint.',
 'Why does the missing schema check block this policy?',['All required release evidence must be present and pass.','Latency forty exceeds fifty.','The dataclass automatically deploys the model.'],0,'The policy is conjunctive and rejects missing evidence even if the displayed quality/latency values meet thresholds.'),
'mlops-model-serialization':profile(
 'An artifact must preserve both numbers and their meanings. Two feature vectors of the same length can produce different answers if their order no longer matches the trained weights.',
 'The JSON state is a narrow linear-model representation, not arbitrary Python execution. Validate version, unique names, dimensions, finite coefficients and request keys before computing. A joblib round trip is safe only for pretrusted artifacts; checks after loading cannot make a hostile pickle safe.',
 'Weights [2,5], bias one and named input area ten/rooms three give twenty plus fifteen plus one=36. An unlabelled swap [3,10] gives six plus fifty plus one=57. The JSON implementation looks up names in declared feature order, rather than relying on mapping insertion order.',
 'Add a duplicate feature-name test. Hint 1: a set comparison alone loses duplicates. Hint 2: require len(set(names))==len(names) before alignment. Worked solution: reject duplicated names, nonfinite weights, unequal lengths and unsupported schema version; separately validate the exact request feature keys. Preserve a known prediction fixture after reload.',
 'A checksum compared against an equally replaceable digest does not establish authenticity. One parity prediction does not prove universal equivalence. JSON parsing alone does not validate field semantics.',
 'Why does the named JSON computation resist arbitrary request key ordering?',['It reads each feature by the artifact’s declared feature-name sequence.','Dictionaries sort all numbers automatically.','Feature order never matters to linear models.'],0,'Explicit name lookup aligns values with their corresponding coefficients.'),
'mlops-batch-inference-and-real-time-inference':profile(
 'Batch inference processes an identified set of records; online inference serves bounded requests. Both need the same saved preprocessing/model contract even when their scheduling differs.',
 'Chunking bounds the working set but must preserve row identity and partial-failure policy. Microbatching can trade waiting for throughput. A cached prediction key must include relevant input/model/schema versions. Refit is a training operation, not an inference implementation detail.',
 'Rows b with x=2 and a with x=1 predict five and three in that input order. Batch sizes one or three must preserve those values and IDs under the deterministic contract. A hypothetical hundred predictions in two seconds means fifty per second for that workload, not a per-request latency guarantee.',
 'Compare batch sizes one and three on five uniquely identified rows. Hint 1: calculate the same scalar rule per row. Hint 2: compare entire ID/score outputs. Worked solution: the outputs match exactly; only chunk boundaries differ. Reject repeated IDs unless the output contract explicitly supports them.',
 'Throughput and latency use different units. Do not infer p95 request latency from aggregate predictions per second. Repeated writes need an idempotent output policy to avoid duplicate effects.',
 'Why retain row IDs even if the model returns a vector in order?',['Later scheduling or joining can reorder results and needs explicit alignment.','IDs increase model accuracy automatically.','Batch size determines the true label.'],0,'Identity is an engineering contract that prevents positional guessing across pipeline boundaries.'),
'mlops-docker-and-containers':profile(
 'A container packages a userspace execution environment. The build context is the material sent to the builder, so controlling that context is part of controlling what enters the image.',
 'The path-filter fixture is a simple illustrative policy, not a complete implementation of Docker ignore rules. The Dockerfile chooses base userspace, working directory, copied program and nonroot runtime user. It does not install an application’s missing dependencies or supply a hardened arbitrary-code sandbox.',
 'The fixture starts with app.py,requirements.txt,data/train.parquet,.env,.venv/cache. Its declared filter retains only app.py and requirements.txt. A one-kilobyte program plus a gigabyte archive illustrates why excluding unrelated training data matters, but no build time or transfer measurement is claimed.',
 'Add approved inference artifacts to a separate learner build policy. Hint 1: include only the specific model revision needed. Hint 2: distinguish an artifact from training data. Worked solution: allow the reviewed model path/digest, keep credentials and raw training archive excluded, resolve the base image to a reviewed digest for release and test runtime behavior separately.',
 'A mutable base tag is not an immutable release. Bind mounts/host permissions can weaken isolation. This lesson has not built a container or changed the repository’s execution service.',
 'What does USER learner change in the illustrative Dockerfile?',['The default runtime user after that instruction.','It encrypts every model artifact.','It proves a secure untrusted-code sandbox.'],0,'Running nonroot is one configuration choice; isolation and permissions need additional explicit design and tests.'),
'mlops-mlflow-experiment-tracking-and-model-registry':profile(
 'Tracking records what happened in a run. Registration names artifact versions. Deployment routes real requests. These are related workflows, not interchangeable claims.',
 'Parameters describe settings, metrics describe observations and artifacts store files. Run comparisons require matching data/split/metric definitions and direction. A local optional MLflow run logs a computed arithmetic MAE; it neither creates an external registry nor deploys a service.',
 'Scores 0.81 and 0.83 are comparable under the toy helper only when data revision, split revision and metric match. Changing split s1 to s2 makes it return False. The independent local metric uses residual magnitudes one and three, average two.',
 'Add metric direction to comparison. Hint 1: macro F1 is usually maximized while MAE is minimized. Hint 2: record the actual metric definition with its direction. Worked solution: require equal direction metadata and rank lower MAE as better under identical evaluation data, without treating that one number as full release evidence.',
 'A seed without data/split provenance is incomplete reproducibility. Historical registry stages are not universal current deployment states. The optional tracking block is syntax-checked, not claimed executed here.',
 'Why cannot 0.83 automatically outrank 0.81 from different test populations?',['The evaluations may measure different difficulty/population contracts.','Every metric must be minimized.','Tracking software guarantees comparability.'],0,'The score only has meaning with its metric, split and target population.'),
'mlops-dvc-and-dataset-versioning':profile(
 'Dataset versioning connects data bytes with the code and policy that produced them. A content hash identifies a representation, not whether the data are correct or authorized.',
 'Git can track DVC metadata while the data live in a separate content cache/remote. Byte ordering and encoding affect hashes. Canonicalization can establish semantic ordering rules but must be deliberate. A local cache alone is not a shared durable backup.',
 'CSV rows a then b serialize differently from rows b then a, so their byte hashes differ even if a row-order-insensitive analysis would consider the record set equivalent. The manifest records a 64-character SHA-256 hex string, declared schema and synthetic source.',
 'Correct one value and create a new manifest. Hint 1: hash the exact resulting bytes. Hint 2: record why and how the snapshot changed. Worked solution: the new digest differs and the manifest links correction code/source revision; old and new identities remain distinguishable. Do not embed remote credentials in committed metadata.',
 'Checksums do not establish data quality, rights or authenticity on their own. Privacy/deletion policy can constrain snapshot retention. The DVC commands are learner guidance; no data upload is claimed.',
 'Why can reordered CSV rows have different hashes but equivalent unordered record sets?',['Byte identity and application-level semantic equivalence are different contracts.','SHA-256 always ignores row order.','A hash proves each row is correct.'],0,'Hashes compare the serialized representation; canonical ordering is an explicit additional policy.')
}

MATH={
'software-engineering-apis-and-rest':[(r's(x_0,x_1)=2x_0-x_1','s is the documented score and x0/x1 have fixed feature meanings.'),(r's(2,3)=1,\quad s(3,2)=4','Equal vector length does not preserve meaning under feature swapping.')],
'software-engineering-debugging':[(r'L_{\mathrm{paired}}=((1-1)^2+(3-3)^2)/2=0','Match each prediction with its corresponding target.'),(r'L_{\mathrm{cross}}=(0^2+(-2)^2+2^2+0^2)/4=2','The accidental every-pair calculation introduces two unrelated mismatches.')],
'mlops-model-serialization':[(r'\widehat y=w_{\mathrm{area}}x_{\mathrm{area}}+w_{\mathrm{rooms}}x_{\mathrm{rooms}}+b','Names align the two features with their weights and intercept b.'),(r'\widehat y=2(10)+5(3)+1=36','Use the named request values.'),(r'\widehat y_{\mathrm{swapped}}=2(3)+5(10)+1=57','A positional swap changes the prediction despite preserving width.')],
'mlops-batch-inference-and-real-time-inference':[(r'\mathrm{throughput}=N/\Delta t=100/2=50\ \mathrm{predictions/second}','N is completed predictions and Delta t elapsed workload time; these hypothetical numbers do not specify individual latency.'),(r'B=\lceil N/b\rceil=\lceil5/3\rceil=2','For five rows and positive batch size b=3, two chunks cover the rows, with the final chunk shorter.')]
}

WALKS={
'software-engineering-dependency-management':('Environment commands','python -m venv .venv\n.venv/Scripts/python.exe -m pip install -r requirements.txt\n.venv/Scripts/python.exe -m pip check\n.venv/Scripts/python.exe -m pip freeze',[
 'Create a learner-owned virtual environment at .venv using the selected Python interpreter.',
 'Install the learner requirements with that environment’s interpreter; this is a package mutation to perform only in the intended practice environment.',
 'Check declared installed dependency compatibility; this does not test model quality.',
 'List the observed installed resolution for documentation; this is not a universal cross-platform lock.']),
'mlops-docker-and-containers':('Read the illustrative Dockerfile','FROM python:3.12-slim\nWORKDIR /app\nRUN useradd --create-home learner\nCOPY app.py /app/app.py\nUSER learner\nCMD ["python", "app.py"]',[
 'Select a starting Python userspace image; resolve a reviewed immutable digest for an actual release.',
 'Set the working directory for later build/runtime steps.',
 'Create the account during image build; no host account is created by reading this lesson.',
 'Copy only the learner program from the declared build context to its image location.',
 'Use the created nonroot account for subsequent runtime execution.',
 'Declare the default program arguments without introducing a shell; dependencies and operational limits need separate configuration.']),
'mlops-dvc-and-dataset-versioning':('Snapshot commands','dvc init\ndvc add data/train.csv\ngit add data/train.csv.dvc data/.gitignore .dvc\ngit commit -m "Record training snapshot"',[
 'Initialize DVC metadata in a separate learner repository; this is guidance, not a command executed in this course branch.',
 'Track the chosen data path through DVC metadata/cache under the learner’s policy.',
 'Stage the generated data reference and repository configuration, rather than the large data bytes themselves.',
 'Commit the staged snapshot reference after inspecting it for secrets and unintended files.'])
}

if __name__=='__main__':
    for lid,activity in PROFILES.items():
        if lid in MATH: activity['derivation']=MATH[lid]
        if lid in WALKS:
            title,code,explanations=WALKS[lid]
            activity['additionalWalkthroughs']=[(title,code,[dict(lineStart=i,lineEnd=i,explanation=e) for i,e in enumerate(explanations,1)])]
        augment(lid,activity,stage='services-artifacts-11')
