"""Authored lifecycle, inference, packaging and versioning lessons."""
from advanced_authoring import author, optional_example

def run():
    author('mlops','ml-lifecycle-in-production',
      title='The production ML lifecycle: evidence before promotion',
      intro='A production model is part of a changing decision system. Data collection, training, evaluation, release and monitoring form a repeated lifecycle. A useful artifact needs provenance and operational evidence, not just an attractive training metric.',
      objective='define lifecycle artifacts and promotion gates and distinguish model quality from service readiness.',
      why='Training creates a candidate, not a deployment decision. Teams need repeatable evidence that the candidate uses permitted data, meets task criteria and can be operated and reversed.',
      use='A churn predictor may improve average ranking while becoming slower or failing on a new customer segment. Promotion must consider those consequences under a versioned task and service contract.',
      intuition='Treat a candidate like a release package with an evidence folder. Moving it to production requires checking the folder, not merely renaming the newest file best_model.',
      theory='Start with users, decision time, labels and error costs. Version data, code, configuration, environment and feature schema. Train on the permitted split and evaluate against a baseline with subgroup and temporal checks where appropriate. A release record links the selected artifact to actual evaluation and operational tests. Deployment can begin in shadow or a bounded rollout, with observability and rollback. Monitoring identifies service, data and eventual label-based quality changes. Feedback collection can itself be selective, so retraining data require review. Separate a model registry record, a deployment routing decision and a running service; none automatically implies the others exist.',
      math=r'A promotion policy can require $q\geq q_{min}$ and $l\leq l_{max}$ plus mandatory provenance and compatibility checks. q is a task metric and l a measured latency statistic; inequalities alone do not establish representative evaluation.',
      symbols=r'q_min is a minimum validated quality target, l_max an operational latency budget, and q,l actual measurements under a documented protocol. A missing measurement is not a passing zero. Gate values are project policy and need justification.',
      derive='Define acceptance evidence before comparing candidates. Build the candidate and record its versions. Run data, prediction and operational checks. Reject missing or failed evidence, review the concrete release record and then apply the rollout policy. Keep the previous compatible artifact and routing configuration available. Monitor the actual release rather than assuming offline evidence remains valid forever.',
      numeric='A hypothetical quality requirement 0.8 and latency budget 50 ms are met by measured values 0.82 and 40 ms, but a missing schema-compatibility check still blocks the policy. These numbers illustrate gate logic and are not results for any real model.',
      code='''def eligible(evidence):
    needed={'quality','latency_ms','provenance_ok','schema_ok'}
    if not needed<=evidence.keys(): return False
    return evidence['quality']>=.8 and evidence['latency_ms']<=50 and evidence['provenance_ok'] is True and evidence['schema_ok'] is True
assert eligible({'quality':.82,'latency_ms':40,'provenance_ok':True,'schema_ok':True})
assert not eligible({'quality':.82,'latency_ms':40,'provenance_ok':True})''',
      numpy='''import numpy as np
quality=np.array([.82,.79,.85]); latency=np.array([40.,30.,70.])
assert ((quality>=.8)&(latency<=50)).tolist()==[True,False,False]''',
      framework='A standard-library dataclass can represent a release reference, while actual registry products add persistence and workflows. This record is not an external registry registration.\n\n```python\nfrom dataclasses import dataclass\n@dataclass(frozen=True)\nclass ReleaseRef:\n    model_id:str\n    code_commit:str\n    data_revision:str\n    schema_revision:str\nr=ReleaseRef("toy-v1","teaching-code","data-v1","schema-v1")\nassert r.data_revision=="data-v1" and r.schema_revision=="schema-v1"\n```',
      output='The local policy rejects incomplete evidence and applies independent quality and latency gates. The release record is illustrative metadata, not a claim of deployed infrastructure.',
      visual='frame -> version data -> train candidate -> evaluate -> package -> controlled release -> monitor -> reviewed update',
      practical='Assign owners for data, training, serving and incident response. Keep test data separate from repeated model selection. Record actual execution evidence and rollback compatibility for every release.',
      assumptions='The chosen metrics and budgets reflect the real decision. Measurements are representative and provenance fields refer to available artifacts.',
      advantages='Explicit lifecycle evidence makes decisions inspectable and reduces reliance on hidden notebook state or the latest filename.',
      limits='Gates cannot anticipate every distribution shift or social consequence. Passing offline checks is not universal production certification.',
      mistakes='Promoting on training score, treating missing evidence as success, confusing registry entry with live deployment and automatically retraining on biased feedback can damage the system.',
      compare='Ordinary software releases version code; ML releases also depend on data and fitted state. Continuous training and continuous deployment are distinct workflows with separate gates.',
      exercise='Add an artifact-reload check to the policy. Answer: require an explicit true result from an actual reload/prediction comparison and reject missing or failed values.',
      problem='Can a quality improvement alone justify promotion when latency violates the service objective? Answer: not under the stated joint policy; investigate the tradeoff and revise policy through a documented decision if appropriate.',
      quiz='Does a registered model automatically mean a running production endpoint exists? A: yes; B: no. Answer B. Registration, routing and service execution are separate states.',
      project='Create a local release-evidence manifest for an existing small classifier. Deliver code/data/schema references, actual evaluation, reload checks and a simulated promotion decision. Label the simulation and avoid claiming a deployment.',
      interview='Why version data separately? Answer: the same code can learn different models from changed data. Why keep rollback evidence? Answer: an older artifact may no longer match current features or clients.',
      summary='Production ML is an evidence-driven lifecycle. Candidate quality, artifact provenance and operational readiness must remain distinct and testable.',
      refs=[('Google ML engineering rules','https://developers.google.com/machine-learning/guides/rules-of-ml'),('MLflow model registry','https://mlflow.org/docs/latest/ml/model-registry/')])

    author('mlops','batch-inference-and-real-time-inference',
      title='Batch and real-time inference: freshness, latency and row identity',
      intro='Inference applies a fitted model to new inputs. Batch inference processes a bounded collection, while real-time inference responds to individual or small groups of requests under latency constraints. The same prediction function can support both with different orchestration.',
      objective='preserve IDs and order across chunked batches, choose an inference mode from freshness requirements and define retry behavior.',
      why='Not every decision needs an online endpoint. Scheduled processing can be efficient and reliable when data freshness permits it; interactive decisions need predictable latency and admission control.',
      use='A nightly lead-scoring report can use batch inference. A transaction decision may need immediate prediction. Returning yesterday\'s score faster does not meet a requirement for newly available features.',
      intuition='Batch work is a scheduled tray of orders; online work arrives one order at a time. Both use the same trusted recipe, but queues, failure handling and freshness expectations differ.',
      theory='Batch jobs need stable input partitions, row IDs and atomic or versioned output publication. Chunking controls memory but must preserve alignment and define partial-failure behavior. Online services need validated bounded requests, compatible model state and controlled concurrency. Microbatching groups nearby requests to improve throughput at the cost of waiting. Caches require keys including relevant feature/model versions and must respect freshness and permissions. Retries should avoid duplicate side effects through idempotent output keys. Model inference repeatability depends on preprocessing, artifact and any stochastic generation settings, not only the endpoint path.',
      math=r'Throughput is $N/t$ for N completed predictions over elapsed time t under a stated workload. End-to-end latency includes queue, preprocessing, model and output stages. A batch-size increase can improve throughput while increasing per-request waiting.',
      symbols=r'N counts completed valid predictions, t elapsed wall time, and latency refers to individual request completion time. The example calculates values from supplied numbers; it does not claim measured service throughput.',
      derive='Start with decision freshness and latency needs. Define the pure prediction contract and row IDs. For batch mode, partition inputs and publish outputs with source/artifact versions. For online mode, validate requests and bound work. Measure the whole path using representative sizes and concurrency, then evaluate whether the mode meets the decision requirement.',
      numeric='Completing 100 predictions in two seconds is 50 predictions per second for that workload. A two-row batch with IDs b,a must retain those IDs even if internal execution is reordered; positional guessing is unsafe.',
      code='''def predict_rows(rows,batch_size=2):
    if type(batch_size) is not int or batch_size<1: raise ValueError('batch size')
    ids=[r['id'] for r in rows]
    if len(set(ids))!=len(ids): raise ValueError('duplicate id')
    out=[]
    for start in range(0,len(rows),batch_size):
        for row in rows[start:start+batch_size]: out.append({'id':row['id'],'score':2*row['x']+1})
    return out
assert predict_rows([{'id':'b','x':2.},{'id':'a','x':1.}])==[{'id':'b','score':5.},{'id':'a','score':3.}]
assert predict_rows([])==[] and 100/2==50''',
      numpy='''import numpy as np
x=np.array([2.,1.,4.]); scores=2*x+1
np.testing.assert_array_equal(scores,[5.,3.,9.])
chunks=[scores[i:i+2] for i in range(0,len(scores),2)]
np.testing.assert_array_equal(np.concatenate(chunks),scores)''',
      framework='Scikit-learn predict accepts a batch matrix and returns aligned rows. A transport layer or scheduled job should reuse a persisted fitted pipeline rather than refitting on inference input.\n\n```python\nfrom sklearn.linear_model import LinearRegression\nimport numpy as np\nm=LinearRegression().fit([[0.],[1.],[2.]],[1.,3.,5.])\nnp.testing.assert_allclose(m.predict([[2.],[1.]]),[5.,3.])\n```',
      output='The chunked function preserves input IDs and returns an empty result for empty input. The library result verifies row alignment, not a live batch platform or endpoint.',
      visual='versioned inputs -> validate + IDs -> bounded batch / online queue -> fitted pipeline -> aligned versioned outputs',
      practical='Define freshness, payload limits, retries, partial failures and output publication. Monitor missing or duplicate predictions as well as latency and throughput.',
      assumptions='The teaching prediction is deterministic and input rows have stable unique IDs. Actual batch-size choices require memory and latency measurements.',
      advantages='Batching can amortize overhead; real-time serving supports fresh interactive decisions. Shared prediction logic reduces mode-specific skew.',
      limits='Batch outputs become stale between runs; online serving adds availability and concurrency obligations. Microbatch waiting can violate latency goals.',
      mistakes='Refitting at inference, losing IDs during chunking, claiming throughput from one model-call timer and caching without version/freshness keys cause incorrect decisions.',
      compare='Streaming inference processes ongoing events with event-time and state concerns. Scheduled batch and request/response serving use different freshness and failure contracts.',
      exercise='Run the same rows with batch size one and three. Answer: predictions and ID order should be identical under this deterministic contract; write an equality check.',
      problem='Can a system with high throughput still have poor latency? Answer: yes. Large batches or long queues can complete many predictions per second while individual requests wait too long.',
      quiz='Does chunking permit dropping stable IDs if row positions appear unchanged? A: yes; B: no. Answer B. IDs protect joins and diagnostics when retries, filtering or reordering occur.',
      project='Build a local chunked inference job over a synthetic CSV with stable IDs. Deliver idempotent output naming, duplicate rejection, actual throughput measurements and an online-mode design comparison without claiming a service deployment.',
      interview='Why choose batch? Answer: when freshness permits it and operational simplicity/efficiency help. Why measure end to end? Answer: preprocessing and queueing may dominate model time.',
      summary='Choose inference mode from the decision contract. Preserve identity and artifact state, bound work and measure the complete path.',
      refs=[('Scikit-learn pipeline','https://scikit-learn.org/stable/modules/compose.html#pipeline'),('Google ML production guidance','https://developers.google.com/machine-learning/guides/rules-of-ml')])

    author('mlops','docker-and-containers',
      title='Docker and containers: package trusted inference reproducibly',
      intro='A container image packages filesystem content and execution metadata. A running container uses host-kernel isolation with resource and permission controls. Packaging helps reproduce an environment but does not automatically make arbitrary untrusted code safe.',
      objective='explain image/container differences, design a small build context and identify reproducibility and runtime-control requirements.',
      why='A Python environment alone may omit native libraries and system assumptions. An image can package more of that runtime boundary and provide a versioned deployment unit.',
      use='A trusted prediction service can be built from source, pinned dependencies and an approved model artifact. The application still needs limits, artifact trust and rollout checks; a successful image build is not a successful deployment.',
      intuition='An image is a prepared recipe and filesystem snapshot. A container is a running instance with temporary writable state. Persistent data and secrets need explicit handling outside that disposable instance.',
      theory='Build context determines which files are sent to the builder; a .dockerignore prevents unrelated data, caches and secrets entering that context. Layers can reuse cached dependency installation, but mutable base tags or unpinned packages reduce reproducibility. Pin reviewed base digests in actual releases and record the selected architecture. Run with a nonroot user, minimal writable locations and resource limits where appropriate. Do not bake credentials into layers or build arguments. Bind mounts and host access can weaken isolation. CPU/GPU compatibility depends on host drivers and runtime support. This lesson provides a learner-owned packaging exercise and does not build or modify the repository\'s actual runner.',
      math='No artificial numerical model is needed. An artifact identity should link image digest, code revision, dependency resolution and model revision. Identical source text does not guarantee identical image bytes when base layers or network inputs change.',
      symbols='An image tag is a movable name; a digest identifies content. Build context is the input file set. Runtime limits describe a running process boundary, not properties guaranteed by the Dockerfile alone.',
      derive='Choose the trusted program and its file/dependency contract. Create a minimal learner directory, exclude unrelated files and write a Dockerfile with an explicit workdir and user. Build with recorded inputs, run a bounded smoke test and inspect the result. Add health, shutdown and filesystem tests before considering a service rollout. Record any Docker execution as actual evidence rather than inferring it from a valid-looking file.',
      numeric='A context containing one 1 KB program and a 1 GB training archive can needlessly send the archive to the builder unless excluded. The size example illustrates context ownership; it is not a measured build.',
      code='''from pathlib import PurePosixPath
files=['app.py','requirements.txt','data/train.parquet','.env','.venv/cache']
def included(name):
    path=PurePosixPath(name)
    return path.name!='.env' and path.parts[0] not in {'data','.venv'}
assert [p for p in files if included(p)]==['app.py','requirements.txt']''',
      numpy='''import numpy as np
logical_sizes=np.array([1000,100,1_000_000_000],dtype=np.int64)
assert logical_sizes[:2].sum()==1100
assert logical_sizes.sum()>1_000_000_000''',
      framework='Illustrative Dockerfile for a separate learner directory containing a trusted app.py; the base tag is intentionally a starting point that must be resolved to a reviewed digest for a release. No container build/run is claimed here.\n\n```dockerfile\nFROM python:3.12-slim\nWORKDIR /app\nRUN useradd --create-home learner\nCOPY app.py /app/app.py\nUSER learner\nCMD ["python", "app.py"]\n```\n\nFor an actual dependency-bearing service, install a reviewed resolution and copy only required artifacts. Test read-only and resource-constrained runtime settings separately.',
      output='The Python filter illustrates minimal-context selection and is not a complete .dockerignore parser. The Dockerfile is external-runtime guidance, not an executed isolation certification.',
      visual='reviewed source + dependencies + base -> image build -> digest -> controlled runtime -> observed smoke tests',
      practical='Scan and update base images, keep secrets in runtime secret mechanisms and record platform compatibility. Use immutable references for release and a tested rollback image.',
      assumptions='Only trusted application code is packaged. Host and container runtime are correctly configured. The illustrated file filter is deliberately narrow.',
      advantages='Images package system-level dependencies and provide a portable deployment reference across compatible runtimes.',
      limits='Host kernels, drivers and configuration still matter. Containers alone are not sufficient isolation for arbitrary hostile code.',
      mistakes='Copying the entire workspace with secrets, using only mutable latest tags, running privileged unnecessarily and treating a build as operational proof create fragile or unsafe packages.',
      compare='Virtual environments isolate Python packages; containers add filesystem/process packaging; virtual machines provide a different kernel boundary. Choose controls for the actual trust and deployment model.',
      exercise='Add model artifacts to the build policy. Answer: include only approved versioned artifacts needed for inference, verify checksums and avoid copying training data or credentials.',
      problem='Why can rebuilding the same Dockerfile produce a different image? Answer: mutable base tags, package indexes, timestamps and build inputs can change unless explicitly controlled.',
      quiz='Does a Dockerfile with USER alone prove untrusted-code execution is safely isolated? A: yes; B: no. Answer B. Isolation requires a threat-appropriate runtime and host controls beyond one image instruction.',
      project='Package a trusted deterministic learner script in a separate directory. Deliver Dockerfile, exclusion rules, resolved base/dependency records and actual build/run evidence when Docker is available. Clearly label unexecuted commands otherwise.',
      interview='Image versus container? Answer: packaged content versus running instance. Why avoid secrets in layers? Answer: deleting a later file does not guarantee earlier layer content disappears.',
      summary='Containers package a runtime boundary. Minimal context, immutable inputs, nonroot execution and actual runtime tests make the package reviewable.',
      refs=[('Docker build best practices','https://docs.docker.com/build/building/best-practices/'),('Docker security','https://docs.docker.com/engine/security/')])

    author('mlops','mlflow-experiment-tracking-and-model-registry',
      title='MLflow: experiment evidence, model records and registry boundaries',
      intro='Experiment tracking records what ran and what it produced. A model registry organizes named model versions and references. MLflow provides implementations of these workflows, while the validity of metrics and promotion decisions remains the engineer\'s responsibility.',
      objective='define a complete run record, distinguish parameters/metrics/artifacts and explain logging versus registration versus deployment.',
      why='Comparing many notebooks from memory is unreliable. Searchable run metadata and versioned artifacts make model selection and later diagnosis more reproducible.',
      use='A team comparing regularization settings needs the same split and metric protocol plus code/data references. A high score from an unknown dataset revision should not silently replace a well-documented candidate.',
      intuition='A run is an experiment folder with a receipt, measurements and files. A registry is an index of selected model packages. Neither folder nor index automatically starts a running prediction service.',
      theory='Parameters record chosen settings; metrics record measurements, potentially over steps; artifacts are files such as fitted models, plots and data manifests. An experiment groups related runs. Record dataset identity, split, code and environment alongside hyperparameters. Logging a fitted model packages it under a run/model record; registering creates a named version reference in a configured registry. Alias and deployment conventions depend on the selected MLflow version and backend. Avoid treating historical lifecycle-stage names as universal current deployment state. Tracking stores may contain sensitive data and require access/retention policies. Local file tracking can demonstrate logging without credentials or an external server.',
      math=r'If candidate quality scores are $q_i$, selecting $\arg\max_i q_i$ is meaningful only under a shared evaluation protocol and justified metric direction. Repeatedly tuning on one validation set can overfit that selection even when every run is logged.',
      symbols=r'i indexes candidate runs, q_i a measured task score and argmax the index with highest score. Loss metrics may need minimization instead. Tracking captures evidence; it does not make incompatible scores comparable.',
      derive='Define the task and fixed evaluation split. Start a run, log safe configuration and provenance, fit the candidate and compute actual metrics. Log artifacts and preserve the run ID. Compare compatible runs, review a selected package and register its version if using a registry. Deploy through a separate tested workflow with rollback and monitoring.',
      numeric='Scores 0.81 and 0.83 on different test populations cannot be ranked fairly from the numbers alone. A run record with seed seven but no split/data revision remains incomplete.',
      code='''def comparable(a,b):
    fields=['data_revision','split_revision','metric']
    return all(a.get(k) is not None and a.get(k)==b.get(k) for k in fields)
a={'data_revision':'d1','split_revision':'s1','metric':'macro_f1','score':.81}
b={**a,'score':.83}
assert comparable(a,b)
assert not comparable(a,{**b,'split_revision':'s2'})''',
      numpy='''import numpy as np
scores=np.array([.81,.83,.80]); losses=np.array([.5,.4,.6])
assert scores.argmax()==1 and losses.argmin()==1''',
      framework=optional_example('Optional MLflow local tracking uses a temporary directory and logs only a computed arithmetic metric. It creates no external registry or deployment.','''import tempfile
from pathlib import Path
import mlflow
old=mlflow.get_tracking_uri()
with tempfile.TemporaryDirectory() as tmp:
    try:
        mlflow.set_tracking_uri((Path(tmp)/'runs').as_uri())
        mlflow.set_experiment('academy-local')
        with mlflow.start_run() as run:
            mlflow.log_param('fixture','two-residuals')
            mae=(abs(1.)+abs(-3.))/2
            mlflow.log_metric('mae',mae)
            run_id=run.info.run_id
        assert mlflow.get_run(run_id).data.metrics['mae']==2.
    finally: mlflow.set_tracking_uri(old)'''),
      output='The executed local comparison checks metadata compatibility. The optional MLflow metric derives from known residuals and is not fabricated model performance; its package execution remains separately labeled.',
      visual='training run -> parameters + measured metrics + artifacts -> comparison -> reviewed registry version -> separate deployment',
      practical='Record actual code/data/split/environment identities. Keep sensitive samples out of logs unless authorized and use explicit backend access controls. Test model reload independently of registry metadata.',
      assumptions='Metrics are computed correctly on compatible data and tracking settings point to an intended store. Optional APIs must be checked against the installed MLflow version.',
      advantages='Tracking makes experiment evidence searchable and links artifacts to runs. Registry versions provide stable references for review and release workflows.',
      limits='Tracking cannot prevent leakage or certify a model. A missing artifact or inaccessible storage can leave metadata without a reproducible package.',
      mistakes='Logging invented scores, comparing different splits, treating a registry alias as a live endpoint and assuming a seed fully identifies an experiment undermine evidence.',
      compare='Git tracks source, DVC tracks data/artifact references and experiment tracking records run outcomes. These should link together rather than compete as interchangeable systems.',
      exercise='Add metric direction to run comparison. Answer: record maximize or minimize with the metric definition so a lower loss is not ranked as a worse result accidentally.',
      problem='Can the highest validation score guarantee best test performance after hundreds of trials? Answer: no. Repeated selection can overfit validation; preserve an independent final evaluation.',
      quiz='Does logging a model automatically deploy it? A: yes; B: no. Answer B. Logging packages evidence; deployment requires separate serving actions and tests.',
      project='Track actual runs of an existing CPU classifier in an optional local MLflow store. Deliver provenance, real metrics, artifacts, reload checks and a README distinguishing tracking, registration and deployment.',
      interview='Parameter versus metric? Answer: chosen setting versus measured outcome. Why log split identity? Answer: scores from different populations are not directly comparable.',
      summary='Use tracking to preserve experiment evidence and registry versions to identify packages. Valid evaluation and actual deployment remain separate responsibilities.',
      refs=[('MLflow tracking','https://mlflow.org/docs/latest/ml/tracking/'),('MLflow registry','https://mlflow.org/docs/latest/ml/model-registry/')])

    author('mlops','dvc-and-dataset-versioning',
      title='DVC and dataset versioning: reproducible inputs beyond filenames',
      intro='Dataset versioning identifies which exact inputs a training run consumed. DVC links data and artifact references with Git-managed metadata while storing large content separately. A version label is useful only when it resolves to available, permitted data with a documented schema.',
      objective='create content hashes and provenance records, distinguish Git metadata from artifact storage and explain deterministic pipeline inputs.',
      why='A path such as data/latest.csv can point to different bytes tomorrow. Without input identity, the same training code and seed cannot reproduce the fitted model.',
      use='A feature dataset may be corrected after late labels arrive. A retraining run should record the corrected snapshot and release cutoff rather than silently reusing the old filename as if its contents were unchanged.',
      intuition='Keep a small catalog card in Git and the large package in approved storage. The card identifies the package, while permissions and retention determine whether someone can retrieve it later.',
      theory='DVC uses metadata and a content cache to track large files/directories and can define pipeline dependencies and outputs. Git tracks the metadata, not automatically every large data byte. Remote storage credentials must remain outside committed configuration. A checksum establishes content identity under a hash assumption, not legal rights, data quality or authenticity by itself. Dataset manifests should include source, license/allowed use, schema, collection/release dates and transformation code. Reproducible pipelines depend on explicit partitions and versions rather than reading latest data or current time implicitly. Deletion and privacy requirements can conflict with indefinite snapshot retention and need policy.',
      math=r'A content fingerprint is $h=H(b)$ for byte sequence b and a stated cryptographic hash H. Identical bytes yield the same fingerprint; changed serialization can change h even if a table appears semantically similar.',
      symbols=r'b is exact serialized content, H the selected hash algorithm and h its digest. A semantic dataset version may additionally describe row ordering, schema and logical transformations. Hash equality alone is not a complete provenance record.',
      derive='Select a permitted snapshot and serialize it under a documented format. Compute its digest, record schema/source/transform references and place content in approved storage. Commit only the intended metadata. Recreate a run by resolving the same metadata and verifying bytes before training. Test missing-content and wrong-hash failures explicitly.',
      numeric='The CSV bytes for rows a then b differ from rows b then a, so their byte hashes differ. If row order is semantically irrelevant, define a canonical ordering before hashing rather than assuming every serialization is equivalent.',
      code=r'''import hashlib
a=b'id,value\na,1\nb,2\n'; b=b'id,value\nb,2\na,1\n'
digest=lambda data:hashlib.sha256(data).hexdigest()
assert digest(a)==digest(a) and digest(a)!=digest(b)
manifest={'sha256':digest(a),'schema':'id:string,value:int','source':'synthetic teaching fixture'}
assert len(manifest['sha256'])==64''',
      numpy='''import numpy as np
rows=np.array([[2,20],[1,10]])
canonical=rows[np.argsort(rows[:,0],kind='stable')]
np.testing.assert_array_equal(canonical,[[1,10],[2,20]])
assert np.array_equal(canonical,canonical[np.argsort(canonical[:,0])])''',
      framework='DVC commands below belong in a separate learner repository with an explicitly chosen artifact remote. They are guidance, not a claim that data were uploaded or a remote configured in this project.\n\n```text\ndvc init\ndvc add data/train.csv\ngit add data/train.csv.dvc data/.gitignore .dvc\ngit commit -m "Record training snapshot"\n```\n\nConfigure storage and credentials according to official documentation and the organization\'s data policy before any push. A local cache alone is not a durable shared backup.',
      output='The fingerprint changes when exact bytes change, and canonical sorting demonstrates one possible deterministic representation rule. It does not replace a real data manifest or implement DVC\'s internal hash/cache format.',
      visual='permitted snapshot -> canonical serialization + provenance -> content storage\n                                              -> Git/DVC metadata -> verified training input',
      practical='Record source cutoff and label-availability dates. Verify artifact accessibility in a clean environment and plan retention and deletion. Avoid committing private raw data or remote credentials.',
      assumptions='The snapshot is permitted to retain and redistribute within the chosen workflow. Hash algorithm and serialization rules are recorded.',
      advantages='Data references can travel with code history while large artifacts remain in suitable storage. Explicit dependencies support reproducible pipelines.',
      limits='Version metadata cannot guarantee remote availability, rights or data correctness. Storage costs and privacy obligations remain.',
      mistakes='Using latest paths, assuming Git stores DVC content automatically, confusing a checksum with provenance and committing storage secrets make reproduction unreliable.',
      compare='Object-store versions identify storage objects; DVC integrates content references and pipelines with source history; database snapshots require transaction and extraction-time contracts.',
      exercise='Change one numeric value in the CSV and recompute the hash. Answer: the digest should differ, and the new manifest should identify the transformation/reason for the corrected snapshot.',
      problem='Can two byte-identical datasets have different allowed-use policies? Answer: yes. Content identity does not encode licensing, consent or access authorization.',
      quiz='Does committing a .dvc metadata file guarantee every collaborator already has the large data content? A: yes; B: no. Answer B. Content must exist in accessible approved storage or cache.',
      project='Version a small explicitly synthetic CSV in a separate learner repository. Deliver a provenance manifest, hashes, a documented local cache/remote policy and an actual restore-and-verify test when DVC is installed.',
      interview='Why hash before training? Answer: identify consumed bytes. Why not use current date as an implicit partition? Answer: reruns can silently consume different data.',
      summary='Version exact inputs and their meaning. Git metadata, artifact storage, hashes and governance are complementary parts of reproducibility.',
      refs=[('DVC getting started','https://dvc.org/doc/start'),('Python hashlib','https://docs.python.org/3/library/hashlib.html')])

if __name__=='__main__': run()
