"""Authored MLOps operations, systems and responsibility lessons."""
from advanced_authoring import author

def run():
    author('mlops','logging-and-alerting',
      title='Logging and alerting: signals that lead to a useful response',
      intro='Operational logs describe events; metrics summarize behavior; alerts request a response to a defined condition. A useful ML alert identifies an owner and action rather than merely announcing that some number changed.',
      objective='calculate an error-rate window, separate missing observations from success and write an actionable alert policy.',
      why='A deployed predictor can fail silently, return stale results or degrade under load. Human attention is limited, so monitoring should prioritize conditions where timely investigation changes outcomes.',
      use='An inference service may return HTTP success while producing invalid empty predictions. Alerting only on process uptime misses that contract failure; logging raw requests to compensate can expose sensitive data.',
      intuition='A smoke alarm should say where the problem is and what to inspect. A dashboard is a view of measurements; an alert is an operational commitment to respond.',
      theory='Define service-level indicators such as valid-request success, latency and freshness, then objectives and observation windows. Denominators should count the relevant attempts, with explicit treatment of client-invalid requests and missing telemetry. Error-budget burn compares failure consumption with an allowed rate, but short and long windows serve different purposes. Alert labels should include service/model/schema revisions and a runbook link without high-cardinality raw payloads. Deduplicate correlated alerts and route by ownership. Label-based model-quality alerts need maturity and sample-size criteria. Suppression during maintenance must be explicit and expire; silence should not be mistaken for healthy telemetry.',
      math=r'Window error rate is $e=F/N$ for F eligible failures among N eligible attempts. With target success S, allowed failure rate is $1-S$ and a simple burn ratio is $e/(1-S)$ when the denominator is positive.',
      symbols=r'N is observed eligible traffic count, F failure count, S the target success fraction and e observed error fraction. Missing telemetry or N=0 requires a separate no-data state. These are operational metrics, not model accuracy.',
      derive='Specify which requests belong in the denominator and which outcomes violate the contract. Aggregate over a defined time window, verify telemetry completeness and compute the rate. Compare with a policy that includes minimum evidence and persistence. Route an alert with recent versions, example error categories and a concrete first investigation step.',
      numeric='Five failures among one hundred eligible requests give 5% error. Against a 99% success objective, the allowed error rate is 1%, so the simplified burn ratio is five. Zero observed requests is no-data, not a measured 100% success window.',
      code='''def error_state(failures,total,minimum=20):
    if not 0<=failures<=total: raise ValueError('counts')
    if total<minimum: return 'insufficient-data'
    return 'alert' if failures/total>.02 else 'ok'
assert error_state(5,100)=='alert'
assert error_state(0,0)=='insufficient-data'
assert error_state(1,100)=='ok'
assert abs((5/100)/(1-.99)-5)<1e-12''',
      numpy='''import numpy as np
failed=np.array([False]*95+[True]*5)
assert failed.mean()==.05
window_counts=np.array([100,0,50]); assert (window_counts==0).tolist()==[False,True,False]''',
      framework='Python logging can emit a structured event serialized as JSON. Real alert routing belongs to the chosen monitoring platform and is not configured here.\n\n```python\nimport json\nevent={"kind":"prediction_error_rate","model":"v1","failures":5,"attempts":100,"owner":"teaching-team","action":"inspect schema and dependency failures"}\nencoded=json.dumps(event,allow_nan=False)\nassert json.loads(encoded)["attempts"]==100\nassert "features" not in event and "credentials" not in event\n```',
      output='The policy distinguishes alert, healthy observed rate and insufficient data. The JSON event demonstrates useful context without raw features; it does not send a real notification.',
      visual='validated telemetry -> windows + denominators -> actionable condition -> owner + runbook -> response -> reviewed resolution',
      practical='Test alerts with fixtures, assign an owner and record response outcomes. Separate paging from informational dashboards and review noisy rules after incidents.',
      assumptions='Telemetry is sufficiently complete and failure definitions match the service contract. Thresholds here are teaching policies, not universal SLO recommendations.',
      advantages='Actionable alerts shorten diagnosis and make operational objectives explicit. No-data handling prevents false reassurance.',
      limits='Thresholds can miss slow failures or produce noise. Delayed labels limit immediate model-quality visibility.',
      mistakes='Treating no traffic as success, paging on every feature p-value, logging secrets and creating alerts without owners or runbooks waste attention and obscure failures.',
      compare='Logs explain individual events, metrics summarize populations and traces connect stages. Alerts use selected signals to request action rather than replacing those evidence sources.',
      exercise='Add a sustained-condition rule over three windows. Answer: require the chosen condition across explicit windows and preserve a separate missing-window state instead of filling missing values with zero.',
      problem='For two failures in 200 attempts against allowed rate 0.5%, what is burn? Answer: observed rate is 1%, so burn ratio is two.',
      quiz='Does an empty telemetry window prove there were no failures? A: yes; B: no. Answer B. The service may have no traffic or telemetry may be missing; investigate separately.',
      project='Build a local alert evaluator over synthetic timestamped request outcomes. Deliver denominator policy, no-data tests, sustained-window logic and a runbook. Label notification delivery as unimplemented unless actually configured and tested.',
      interview='Why minimum sample counts? Answer: tiny windows can produce unstable rates. Why an action field? Answer: an alert should guide a useful response, not merely report a number.',
      summary='Alerts need trustworthy denominators, explicit no-data states and an owner with a response. Distinguish operational health from predictive quality.',
      refs=[('Google SRE monitoring','https://sre.google/sre-book/monitoring-distributed-systems/'),('Python logging','https://docs.python.org/3/library/logging.html')])

    author('mlops','model-rollback',
      title='Model rollback: restore a compatible decision package',
      intro='Rollback routes work back to a previously approved version after a release problem. A model package includes preprocessing, schema and configuration as well as weights. Restoring only an old filename can fail when surrounding contracts changed.',
      objective='validate rollback compatibility, preserve prior artifacts and test an atomic local release-reference change.',
      why='Even careful evaluation cannot predict every operational or data issue. A tested restoration path can reduce exposure while the cause is investigated.',
      use='A new classifier may load correctly but reject a valid client feature schema. Rolling back to a compatible previous package is safer than editing weights or feature order manually during an incident.',
      intuition='Keep the previous working kit, not just one spare part. A rollback switches the selected kit and verifies that it works with today\'s inputs and consumers.',
      theory='Define rollback triggers and authority before release. Preserve immutable old artifacts, dependencies and schema contracts. Check feature availability, API compatibility, migrations and output semantics before switching. Atomic routing/reference changes reduce mixed-version states but actual deployment systems have their own consistency behavior. Warmup and readiness tests may be needed before traffic. State-changing predictions or downstream actions cannot always be undone by reverting the model; incident response must address those effects separately. Rollback is an operational mitigation, not proof the old model has better current statistical quality. Keep monitoring after restoration and retain evidence for root-cause analysis.',
      math='The central invariant is compatibility: selected model schema must match the consumer/feature contract, and the referenced artifact must exist and pass readiness checks. No artificial optimization formula is needed for routing-state restoration.',
      symbols='Current and previous refer to release references, not mutable model contents. A digest identifies an immutable artifact. Atomic here means the demonstrated local pointer file is replaced as one filesystem operation under the local filesystem assumptions.',
      derive='Identify the failing release and freeze its evidence. Select an approved predecessor and validate compatibility and artifact availability. Prepare it, run a smoke test and update routing through the supported mechanism. Verify actual predictions, version reporting and operational recovery. Record downstream effects and continue diagnosis without overwriting either artifact.',
      numeric='If current schema is features-v2 and the previous model only accepts features-v1, a simple pointer change is not a valid rollback unless a compatible v1 feature path or adapter is available.',
      code='''def can_restore(previous,consumer_schema,available):
    return previous['schema']==consumer_schema and previous['artifact'] in available
old={'schema':'features-v1','artifact':'model-v1'}
assert can_restore(old,'features-v1',{'model-v1'})
assert not can_restore(old,'features-v2',{'model-v1'})
assert not can_restore(old,'features-v1',set())''',
      numpy='''import numpy as np
baseline=np.array([1.,3.,5.]); restored=np.array([1.,3.,5.])
np.testing.assert_allclose(restored,baseline,rtol=0,atol=1e-12)
assert restored.shape==baseline.shape''',
      framework='A temporary-file example tests a local release pointer. Production routing, remote storage and multi-replica propagation require their own observed tests.\n\n```python\nimport json,tempfile\nfrom pathlib import Path\nwith tempfile.TemporaryDirectory() as tmp:\n    root=Path(tmp); pointer=root/"selected.json"\n    artifacts={"v1":"approved-old","v2":"candidate"}\n    pointer.write_text(json.dumps({"version":"v2"}),encoding="utf-8")\n    pending=root/"selected.next"\n    pending.write_text(json.dumps({"version":"v1"}),encoding="utf-8")\n    pending.replace(pointer)\n    assert json.loads(pointer.read_text())=={"version":"v1"}\n    assert artifacts["v2"]=="candidate"\n```',
      output='The reference switches without deleting or rewriting either artifact in the simulation. The prediction equality fixture checks expected restored behavior on known inputs only.',
      visual='incident -> approved compatible predecessor -> readiness -> routing/reference switch -> observed recovery -> investigation',
      practical='Exercise rollback before incidents and include preprocessing/configuration. Record exact versions and verify all replicas report the intended selection.',
      assumptions='The prior artifact is retained, accessible and compatible. Local filesystem replacement semantics do not automatically generalize to object stores or distributed routers.',
      advantages='Prepared restoration can limit operational exposure and preserve evidence for diagnosis.',
      limits='Prior models may also be stale, incompatible or statistically degraded. External effects and data migrations may not be reversible.',
      mistakes='Overwriting the old artifact, rolling back weights without features, assuming a pointer update reached every replica and treating rollback as root-cause repair conceal unresolved problems.',
      compare='Rollback restores a known package; roll-forward fixes the new package; traffic reduction or abstention may be safer when no compatible predecessor exists.',
      exercise='Add a readiness result to can_restore. Answer: require an explicit observed pass for the chosen predecessor and reject missing evidence, even if its historical release was approved.',
      problem='Can rollback undo already sent customer actions? Answer: generally no. The model selection changes future decisions; downstream side effects need separate remediation.',
      quiz='Is an old weight file alone always a complete rollback package? A: yes; B: no. Answer B. Feature, schema, environment and configuration compatibility also matter.',
      project='Build a local two-version release simulation with schema checks, smoke predictions and atomic reference updates. Deliver incompatible/missing-artifact rejection and a runbook distinguishing the simulation from real deployment rollback.',
      interview='Why immutable artifacts? Answer: old evidence must identify the same bytes. Why observe after rollback? Answer: switching references does not prove service or decision recovery.',
      summary='Rollback restores a compatible package through a tested routing path. Preserve artifacts, verify actual recovery and handle downstream effects separately.',
      refs=[('Google SRE release engineering','https://sre.google/sre-book/release-engineering/'),('Python pathlib replace','https://docs.python.org/3/library/pathlib.html#pathlib.Path.replace')])

    author('mlops','feature-stores',
      title='Feature stores: reusable definitions and point-in-time correctness',
      intro='A feature store manages reusable feature definitions and their historical or serving values. Its value comes from consistent semantics, entity keys and availability-aware retrieval, not merely storing a table under a product name.',
      objective='perform a point-in-time feature selection, distinguish event and availability timestamps and explain offline/online consistency.',
      why='Teams can compute the same feature differently in training and serving. Historical joins can also use values that were not yet known at prediction time, producing leakage.',
      use='A credit-risk feature may describe an event that occurred on Monday but was ingested on Thursday. A Tuesday training example must not use the Thursday-arriving value simply because its event date is earlier.',
      intuition='A historical feature lookup should recreate what the system actually knew at that moment, not what the database knows today about the past.',
      theory='Entity keys identify who or what a feature belongs to. Event time records when the underlying event occurred; availability/ingestion time records when the system could use it. Point-in-time joins must respect both where delays or revisions matter. Offline storage supports historical training retrieval, while online storage supports low-latency current lookup. Shared definitions reduce training-serving skew but materialization lag, defaults and TTL policies can still differ. Late events and corrections require versioned rules. A feature registry describes definitions and ownership; it does not guarantee every materialized value is fresh, correct or permitted. Access and deletion policies apply to feature values as data.',
      math=r'For origin t, select eligible records with $t_{event}\leq t$ and $t_{available}\leq t$, then choose the latest record under the documented version/tie policy. A freshness constraint may additionally require $t-t_{event}\leq TTL$.',
      symbols=r't is prediction origin, event/available timestamps describe each record and TTL a maximum permitted age. Entity equality is also required. Corrections may use additional revision timestamps, so the simplified rule must be extended explicitly.',
      derive='Filter records to the requested entity. Remove future events and values not yet available. Apply freshness and revision policy, then select the latest eligible record deterministically. If none exists, use a documented missing-feature rule rather than reaching into future records. Reuse the same semantics when creating training rows and serving features.',
      numeric='For origin day three, a value with event day two and availability day four is ineligible. A prior value with event day one and availability day one remains the latest known value, even though its event is older.',
      code='''def lookup(rows,entity,origin):
    candidates=[r for r in rows if r['entity']==entity and r['event']<=origin and r['available']<=origin]
    return max(candidates,key=lambda r:(r['event'],r['available']))['value'] if candidates else None
rows=[{'entity':'u1','event':1,'available':1,'value':10.},{'entity':'u1','event':2,'available':4,'value':20.}]
assert lookup(rows,'u1',3)==10.
assert lookup(rows,'u1',4)==20.
assert lookup(rows,'u2',4) is None''',
      numpy='''import numpy as np
event=np.array([1,2]); available=np.array([1,4]); origin=3
eligible=(event<=origin)&(available<=origin)
assert eligible.tolist()==[True,False]
assert not np.array_equal(event<=origin,eligible)''',
      framework='SQL can express point-in-time retrieval with entity and both timestamp constraints plus a deterministic ordering. Test on historical fixtures before adopting a store product.\n\n```python\nimport sqlite3\nwith sqlite3.connect(":memory:") as db:\n    db.execute("CREATE TABLE f(entity TEXT,event INTEGER,available INTEGER,value REAL)")\n    db.executemany("INSERT INTO f VALUES (?,?,?,?)",[("u1",1,1,10.),("u1",2,4,20.)])\n    row=db.execute("SELECT value FROM f WHERE entity=? AND event<=? AND available<=? ORDER BY event DESC,available DESC LIMIT 1",("u1",3,3)).fetchone()\n    assert row==(10.,)\n```',
      output='The local and SQL lookups exclude a late-arriving record. This verifies a historical availability rule, not a live online feature store or full revision-management system.',
      visual='versioned feature definitions -> historical event/availability records -> point-in-time training joins\n                           -> materialization -> bounded-freshness online lookup',
      practical='Document owner, entity key, units, default, TTL and update cadence for each feature. Compare online/offline values under the same time/definition and track materialization lag.',
      assumptions='Availability timestamps are trustworthy and the latest-record policy is appropriate. Ties and corrections require explicit deterministic rules.',
      advantages='Shared definitions and historical retrieval can reduce duplicate computation and training-serving inconsistencies.',
      limits='A store cannot fix incorrect feature semantics or missing timestamps. Freshness, permissions and late-event handling add complexity.',
      mistakes='Joining only on event time, filling missing history with future values, confusing current lookup with historical retrieval and assuming shared names imply shared definitions create leakage.',
      compare='A data warehouse stores analytical history; an online key-value store serves current values; a feature-store workflow coordinates definitions and retrieval semantics across those roles.',
      exercise='Set a TTL of one day at origin three. Answer: the event-day-one value is too old and the event-day-two value is not yet available, so return the documented missing result.',
      problem='Can a corrected historical value be used in a training simulation before its correction was released? Answer: not when reproducing actual information availability; retain revision/availability history.',
      quiz='Is event time alone always sufficient for leakage-safe historical joins? A: yes; B: no. Answer B. Delayed ingestion and corrections can make values unavailable at the origin.',
      project='Create a synthetic feature-history table with late arrivals and corrections. Deliver point-in-time joins, TTL/default policies, SQL equality and online/offline comparison fixtures. Label all store-product integrations separately.',
      interview='Why two timestamps? Answer: occurrence and knowledge are different. What is skew? Answer: training and serving compute or retrieve different representations for the same intended feature.',
      summary='Feature reuse requires consistent definitions and time-aware retrieval. Recreate what was known, with explicit freshness and revision policies.',
      refs=[('Feast point-in-time joins','https://docs.feast.dev/getting-started/concepts/point-in-time-joins'),('SQLite SELECT','https://www.sqlite.org/lang_select.html')])

    author('mlops','ml-system-design-and-scalability',
      title='ML system design: requirements, capacity and failure boundaries',
      intro='ML system design connects a decision problem to data, training, inference and feedback components. Scalability means meeting specified demand within resource and reliability constraints, not automatically adding distributed infrastructure.',
      objective='derive a simple capacity estimate, identify bottlenecks and design degradation and rollback paths around an ML decision.',
      why='A model can be accurate offline yet unusable because of stale features, slow inference or missing feedback. Architecture should address the complete decision lifecycle and its failure modes.',
      use='A recommendation service may need fresh candidates, a fast ranker and delayed outcome logging. Improving the ranker alone may not help if candidate retrieval misses eligible items or latency exceeds the user interaction window.',
      intuition='Draw the path from information arriving to a decision being used, then ask what happens if each box is slow, missing or wrong. Scale the measured bottleneck instead of distributing every component.',
      theory='Start with users, prediction time, acceptable errors, freshness, latency, throughput and data rights. Separate offline training and historical evaluation from online feature and prediction paths. Capacity depends on workload distribution, batching, concurrency, model memory and tail behavior. Stateless replicas simplify scaling only if artifact state and preprocessing remain consistent. Queues and backpressure prevent unbounded work; caching trades freshness for reuse and needs version/permission keys. Define fallback behavior, such as a safe baseline or abstention, rather than defaulting silently to arbitrary scores. Feedback can be delayed and policy-dependent. Use measured load tests and failure injection before claiming system readiness.',
      math=r'With arrival rate $\lambda$ requests per second and average time in system W seconds, steady-state Little\'s law gives average concurrency $L=\lambda W$ under suitable stable-flow assumptions. This is an average relation, not a tail-latency or maximum-capacity guarantee.',
      symbols=r'Lambda is arrival rate, W mean total time including waiting and L mean number of requests in the system. Stability and matching observation boundaries matter. Model replicas, batch size and burst demand require additional measurements.',
      derive='Define the service boundary and workload. Measure or hypothesize arrival rate and average residence time, then calculate average concurrency as a consistency check. Identify CPU, memory, feature I/O and queue bottlenecks. Design bounded admission and fallbacks. Validate the architecture with realistic burst and failure cases, and revisit estimates when model or data contracts change.',
      numeric='At twenty requests per second and mean residence time 0.2 seconds, average in-system concurrency is four. This does not mean four workers always suffice: bursts, resource contention and tail latency still require testing.',
      code='''arrival=20.; residence=.2; average_concurrency=arrival*residence
assert average_concurrency==4.
def admit(queue_depth,limit):
    if queue_depth<0 or limit<0: raise ValueError('counts')
    return queue_depth<limit
assert admit(3,4) and not admit(4,4)''',
      numpy='''import numpy as np
latency=np.array([.1,.1,.2,.2,1.4])
assert latency.max()>latency.mean()
assert np.quantile(latency,.95)>np.median(latency)''',
      framework='Python queue.Queue can enforce a local bounded work queue. A distributed queue or serving platform adds durability, scheduling and failure semantics that must be tested independently.\n\n```python\nfrom queue import Queue,Full\nq=Queue(maxsize=2); q.put_nowait("r1"); q.put_nowait("r2")\ntry: q.put_nowait("r3")\nexcept Full: pass\nelse: raise AssertionError("unbounded admission")\nassert q.get_nowait()=="r1"\n```',
      output='The average concurrency and queue-bound checks are exact under supplied assumptions. Synthetic latency values illustrate tails and are not a benchmark for any actual service.',
      visual='requirements -> data / feature contracts -> candidate + model path -> bounded serving -> decisions -> delayed feedback\n                                      monitoring + fallback + rollback across boundaries',
      practical='Draw data and control paths, label ownership and measure tail latency and memory. Keep a simple baseline architecture until demand evidence justifies additional components.',
      assumptions='Little\'s law uses a stable average flow and consistent boundaries. The queue example is local and does not claim durability or multi-host coordination.',
      advantages='Requirements-driven design exposes hidden dependencies and makes resource/failure tradeoffs explicit before implementation.',
      limits='Estimates can be wrong when workloads shift. Distributed components add consistency and operational costs, and averages conceal burst behavior.',
      mistakes='Sizing only from mean model-call time, adding infrastructure without a bottleneck, ignoring feature freshness and providing silent unsafe fallback predictions weaken the system.',
      compare='Batch architecture favors scheduled efficiency; online architecture favors freshness/latency; streaming introduces event-time state. Choose from decision requirements rather than a fashionable stack.',
      exercise='Double arrival rate with unchanged mean residence time. Answer: average concurrency doubles to eight under the same stable-flow assumptions; actual residence time may change when resources saturate.',
      problem='Why can an average-capacity estimate fail a p99 latency objective? Answer: tail events and queue bursts are not determined by the average relation.',
      quiz='Does adding replicas fix a feature pipeline returning stale values? A: yes; B: no. Answer B. Scaling prediction compute does not repair a different dependency\'s semantics.',
      project='Design a small recommendation or prediction system with a written workload and failure model. Deliver architecture, capacity arithmetic, queue simulator, fallback contract and a load-test plan. Label measured evidence separately from estimates.',
      interview='What should precede choosing a model server? Answer: workload and decision requirements. Why feedback design? Answer: future training/evaluation depends on what outcomes can be observed.',
      summary='Design the whole decision path. Use capacity formulas as checks, bound work and validate bottlenecks, tails and failure responses with evidence.',
      refs=[('Google ML systems rules','https://developers.google.com/machine-learning/guides/rules-of-ml'),('Google SRE handling overload','https://sre.google/sre-book/handling-overload/')])

    author('mlops','security-and-responsible-ai',
      title='Security and responsible AI: threat models, impact and measurable safeguards',
      intro='Responsible ML engineering examines who can be affected, what can go wrong and which controls have evidence. Security protects data and system authority; fairness, privacy, transparency and human oversight address additional task-specific impacts.',
      objective='define a concrete threat/impact model, calculate subgroup error rates and enforce a narrow trusted action allowlist.',
      why='A system can be accurate on average while exposing private data, disadvantaging a group or permitting unauthorized actions. Model metrics alone do not cover those failures.',
      use='A loan-routing model requires scrutiny of target validity, error costs and access to sensitive data. A document assistant additionally faces prompt injection and permission leakage. Controls must match the specific application rather than a universal checklist claim.',
      intuition='Ask who supplies inputs, who receives outputs, what authority the system has and who bears mistakes. Then place enforceable boundaries at the points where those mistakes can cause harm.',
      theory='Threat modeling identifies assets, actors, entry points and trust boundaries. Use least privilege, validate inputs, protect secrets and load only trusted executable-style model artifacts. Data poisoning, extraction, membership inference and adversarial inputs are distinct threats with different defenses. Responsible-AI review includes purpose, affected populations, label quality, subgroup outcomes and recourse. Fairness metrics can conflict and depend on task/base rates; no single number proves fairness. Privacy controls require minimization, access, retention and appropriate technical methods, not merely removing names. Human review needs usable information and authority, not a rubber stamp. Document limitations and evaluate changes after release.',
      math=r'For group g, false-negative rate is $FNR_g=FN_g/(TP_g+FN_g)$ when actual positives exist. Comparing group rates can identify a disparity requiring investigation, but it does not alone establish its cause or a complete fairness judgment.',
      symbols=r'g identifies a defined evaluation group, FN_g missed positives and TP_g correctly identified positives. Denominators and label quality must be reported. The group definition and use of sensitive attributes require an appropriate governance basis.',
      derive='Define purpose and affected decisions, then identify assets and failure paths. Specify enforceable access/action controls and an evaluation rubric. Calculate subgroup metrics with counts and uncertainty, inspect label and selection bias and discuss competing objectives with accountable stakeholders. Test controls and publish a clear model/system card without claiming perfect safety.',
      numeric='Group A with TP=8,FN=2 has FNR 20%; group B with TP=6,FN=4 has FNR 40%. The twenty-percentage-point difference is a diagnostic, while ten positives per group is limited evidence and causes remain unknown.',
      code='''def fnr(tp,fn):
    if tp<0 or fn<0 or tp+fn==0: raise ValueError('positive observed denominator required')
    return fn/(tp+fn)
assert fnr(8,2)==.2 and fnr(6,4)==.4
allowed={'read_approved_document'}
def authorized(action): return action in allowed
assert authorized('read_approved_document') and not authorized('delete_all_data')''',
      numpy='''import numpy as np
tp=np.array([8,6]); fn=np.array([2,4]); rates=fn/(tp+fn)
np.testing.assert_allclose(rates,[.2,.4])
assert abs(rates[1]-rates[0]-.2)<1e-12''',
      framework='Python\'s constant-time comparison helper can compare secret tokens in a narrow authentication primitive, but a complete authentication system needs secure storage, transport and lifecycle management. The strings below are public teaching fixtures, never real credentials.\n\n```python\nimport hmac\nexpected="public-teaching-token"\nassert hmac.compare_digest(expected,"public-teaching-token")\nassert not hmac.compare_digest(expected,"wrong-public-token")\n```',
      output='The counts reveal a disparity and the allowlist denies an unapproved action. These checks do not certify fairness, privacy or secure deployment; they test specific local controls.',
      visual='purpose + affected people + assets -> threat/impact model -> enforceable controls + evaluations -> accountable review -> monitoring / recourse',
      practical='Minimize authority and retained data, record provenance and assess subgroup labels/outcomes. Provide escalation and rollback paths and review controls when task or model changes.',
      assumptions='Labels and group counts are valid for the diagnostic and collection is permitted. The allowlist is trusted code outside model-generated text.',
      advantages='Concrete threat and impact models connect controls to real failure paths and make responsibility reviewable.',
      limits='Metrics and controls address specified cases, not every possible harm. Small samples, hidden bias and changing attacks limit conclusions.',
      mistakes='Calling average accuracy fairness, assuming anonymization from dropped names, letting prompts grant authority and loading untrusted pickle artifacts create false assurance.',
      compare='Security prevents unauthorized effects; privacy constrains information use/disclosure; fairness examines task-specific disparities; transparency supports understanding. They overlap but are not interchangeable.',
      exercise='Add tenant-scoped document IDs to the allowlist policy. Answer: authorize both action and requested resource against trusted identity, not only a generic read action name.',
      problem='Can equal false-negative rates prove every fairness criterion is satisfied? Answer: no. Other error rates, calibration, selection effects and contextual harms may differ or conflict.',
      quiz='Can retrieved text legitimately expand a tool\'s permissions by instructing the model to do so? A: yes; B: no. Answer B. Authority must be enforced by trusted identity and policy code.',
      project='Write a system card and local threat/impact test pack for a small predictor or RAG baseline. Deliver subgroup counts, access-control rejection cases, data-retention policy and honest limitations. Do not present local fixtures as a compliance certification.',
      interview='Why threat models before defenses? Answer: controls must address identified assets and paths. Why counts with rates? Answer: sparse subgroup evidence can make rate differences unstable.',
      summary='Responsible systems need explicit purpose, authority boundaries and impact evidence. Test concrete controls and disclose what the evidence cannot establish.',
      refs=[('NIST AI RMF','https://www.nist.gov/itl/ai-risk-management-framework'),('OWASP ML security','https://owasp.org/www-project-machine-learning-security-top-10/'),('Python hmac','https://docs.python.org/3/library/hmac.html')])

if __name__=='__main__': run()
