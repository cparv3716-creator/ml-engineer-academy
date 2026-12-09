# Published lesson review — 2026-12-09

Scope: all 24 published academy curriculum lessons on `integration/curriculum`, based on unified commit `8a48ccbb5578d9b32f351fe0dbc5782d2924da54`. No publication status is inferred from a heading count or a successful code run. This review combines source inspection, hand calculations and the declared automated checks; it is not a learning-outcomes certification.

Every row below was checked for objectives, visible/metadata prerequisites, explanations, applications, assumptions, limitations, exercises, answers and reference relevance. All Python fences are now required to have matching execution fixtures. Mathematical content uses static dollar-delimited KaTeX, and the compiler rejects executable MDX nodes. External reference relevance was reviewed; this does not assert perpetual availability of every external URL. The cached CampusX observations remain dated 2026-12-08.

| Lesson ID | Technical/answer checkpoint | Review action or bounded limitation |
|---|---|---|
| python-python-introduction | 12×3=36; nested print returns None after its side effect. | Retained; no prior programming required. |
| python-installation-and-environment-setup | Interpreter identity is distinct from editor and package location. | Retained direct interpreter commands; no claim that venv is a sandbox. |
| python-variables | Integer rebinding preserves the prior binding; list alias observes append. | Added an explicit list-literal/append preview so the example does not assume a later collections lesson. |
| python-data-types-and-type-conversion | Nonempty 'False' is truthy; negative int conversion truncates toward zero. | Retained precision caveat and missing-versus-zero distinction. |
| python-operators | Negative floor quotient/remainder satisfy the reconstruction identity; exponent precedence is correct. | Retained; numerical/identity comparisons are distinguished. |
| python-conditions | Boundary 0.7 belongs to review; lower thresholds cannot reduce a fixed set of selected valid scores. | Retained simple branch example; validation is limited to its numeric contract. |
| python-loops | Sum 12, final index 2; halving 8 takes three steps to reach 1. | Added list-literal preview; retained stopping-condition and exclusive-range explanations. |
| python-strings | Slice stop excluded, internal whitespace retained, formatting rounds display. | Retained exact-affix versus strip warning and CSV-parser distinction. |
| python-lists | sorted returns a new list; append returns None; shallow copies do not isolate nested values. | Retained mutation/copy counterexamples. |
| python-tuples | Singleton comma and conditional hashability are correctly explained. | Retained tuple-containing-list counterexample; no deep-immutability claim. |
| python-sets | Intersection identifies shared entity; True/1/1.0 collapse to one member. | Retained deterministic sorted display and lost-frequency warning. |
| python-dictionaries | get does not insert; membership tests keys; counts sum to the proper frequency denominator. | Retained explicit missing-key/None distinction. |
| python-functions | Mean returns 4; MSE exercise is 0.5; mutable default is evaluated once. | Removed irrelevant set/dictionary completion gates from its metadata prerequisites. |
| python-comprehensions | Filtering gives [9], generator sum is 13; transform versus filter answer is correct. | Retained lazy/eager and scope distinctions. |
| python-basic-problem-solving | Zero survives the None filter; count 3 and mean 4 are correct. | Retained restricted input contract and explicit missingness policy. |
| data-tools-array-creation-dimensions-and-shape | Means [3,20], product [12,26,40]; unaugmented design is full rank, intercept augmentation is deficient. | Retained rank distinction and no promised speedup; all five blocks covered. |
| data-tools-series-dataframes-and-inspection | A mean 37.5, B mean 35, weighted total 36; count/size semantics and cardinality checks agree. | Retained GroupBy/DataFrame size distinction and all-missing-sum warning; all four blocks covered. |
| mathematics-limits-and-derivatives | Square derivative, chain-rule update 1→1.4 and loss 4→2.56 verified. | Added central-difference truncation-error derivation with bounded third-derivative assumption; algebra is now an actual prerequisite. |
| mathematics-conditional-probability-and-bayes-theorem | Expected counts 90 true/495 false flags give 2/13; no independence assumption in Bayes derivation. | Retained separate independence assumptions for the binomial illustration. |
| eda-data-leakage | Training-only mean 3 differs from leaky mean 106/3. | Retained distinction between an information boundary violation and guaranteed score improvement. |
| supervised-simple-linear-regression | OLS coefficients (1,1), simultaneous gradients and alternate-target MSE 0.5 verified. | Added zero-mean Gaussian qualification, defined squared Euclidean norm, and required partial derivatives/dot products before the lesson. |
| deep-learning-backpropagation-and-chain-rule | Sigmoid/BCE chain gives p-y; weight/bias gradients -1/-0.5 and update logit 0.25 verified. | Forward propagation and mathematical chain rule now precede backpropagation; no PyTorch training claim. |
| nlp-generative-rag-evaluation | Recall cases 1/2 and 1 give macro 0.75 versus pooled 2/3. | Reject noninteger/Boolean k explicitly; retrieval and split foundations replace unrelated Bayes dependency. Lexical baseline is not called a generator. |
| mlops-model-serialization | Linear score 36 versus reordered 57; parity and trusted local Joblib round trip are bounded checks. | Added actual file-lifetime prerequisite; retain integrity/authenticity and untrusted-deserialization caveats. |

## Assessment changes

The nine published guide MCQs now expose `options`, zero-based `correctOption` and an answer matching the selected option, while retaining their detailed explanation. This removes a normalization ambiguity for future consumers. Questions must reference an objective in the actual Learning objectives section. Assessment assemblies can reference only question-bank IDs, not executable example IDs. Existing public counts remain 70 exercises, 40 quiz questions and five published assemblies.

## Availability and remaining quality work

Six published units now correctly declare immediate prerequisites whose catalog units remain planned: derivatives, Bayes, regression, backpropagation, RAG evaluation and serialization. The detailed list is in `references/prerequisite-audit.json`. Correcting the requirements does not create those missing foundation lessons or change the 24/261 status split. The ten editorial drafts address some Python/data gaps but are intentionally not served through the published catalog.

Some first-fortnight headings remain brief or inapplicable to a pure language concept; a full NumPy/library implementation is intentionally not manufactured for those topics. Their second debugging prompts are still broad practice prompts rather than an automatically graded exam. Lesson mini-projects are educational briefs, not delivered application integrations. Browser visual/accessibility review, a complete mock interview bank and review of optional Excel/Parquet labs remain pending.

## Primary references checked for this increment

- [Python control flow and functions](https://docs.python.org/3.12/tutorial/controlflow.html).
- [Python errors and exceptions](https://docs.python.org/3.12/tutorial/errors.html).
- [NumPy broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html).
- [Pandas merging](https://pandas.pydata.org/docs/user_guide/merging.html).
- [SQLite SELECT semantics](https://www.sqlite.org/lang_select.html).
