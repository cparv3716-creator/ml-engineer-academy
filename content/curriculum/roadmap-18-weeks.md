# Accelerated ML Engineer path — an 18-week first pass

Plan for 3–4 hours on six study days plus 45–60 minutes on a light seventh day: approximately 19–25 hours/week and 338–450 hours over 18 weeks. This is a first pass toward independent engineering practice, not mastery of all specializations. A week is an allocation, not a promise: use the exit checks to decide whether to repeat it.

Each normal day: 45–60 minutes of explanation and hand calculations, 90–120 minutes coding, 30–45 minutes exercises and retrieval practice. Keep a failure log. Attempt assessments before opening answers. Spend the seventh day on a 45–60 minute test and corrections; rest afterward.

| Week | Study sequence and practice | Evidence required to move on |
|---|---|---|
| 1 | Python introduction → installation/environment → variables → types/conversion → operators → conditions → loops. Day 1: setup + first script; day 2: variables/types; day 3: operators/conditions; day 4: loops; day 5: calculator; day 6: edge cases and debugging. | Run from a clean terminal; validate invalid input; predict 8/10 short program outputs; complete week-1 test. |
| 2 | Strings → lists → tuples → sets → dictionaries → functions → comprehensions → problem solving. Days 1–2: text/sequences; day 3: sets/mappings; day 4: functions; day 5: comprehensions; day 6: file processor + CSV report. | Explain aliasing and zero-vs-missing; write a mean function rejecting empty input; produce a reproducible CSV report; complete week-2 cumulative test. |
| 3 | NumPy shape/indexing/broadcasting and matrix operations; Pandas loading, filtering, missingness and grouped analysis. | Explain every axis in a transformation; validate join cardinality; regenerate an analysis from the CSV fixture. |
| 4 | SQL joins/aggregations; EDA; dataset provenance; plotting; train-only preprocessing. | A data-quality report and split policy; queries with manually checked totals; no target leakage. |
| 5 | Algebra, vectors, dot products, derivatives, chain rule and gradient descent. | Derive MSE gradients and check them with finite differences; identify shape errors. |
| 6 | Probability, Bayes, expectation, variance, sampling, confidence intervals, MLE and information theory. | Solve conditional-probability questions; interpret a CI without assigning a frequentist probability to the fixed parameter; distinguish association from causation. |
| 7 | Problem framing; baseline; linear/polynomial regression; Ridge/Lasso; regression metrics. | Fit and compare leakage-safe pipelines with cross-validation; inspect residuals and error units. |
| 8 | Logistic regression, log loss, confusion matrix, precision/recall, calibration and threshold selection. | Derive the binary log loss; choose a threshold on validation data using a stated cost model. |
| 9 | Trees, bagging, forests and boosting; imbalance; model selection. | Compare a dummy baseline and two ensembles under the same folds and search budget. |
| 10 | PCA, K-Means, DBSCAN, anomaly detection; limits of t-SNE/UMAP. | Explain the scale/distance choice; assess clusters without inventing ground truth. |
| 11 | End-to-end classical ML project; software structure, tests, configuration and logging. | A runnable repository, data provenance, locked environment, model card and held-out evaluation. |
| 12 | Neural networks, chain rule/backpropagation, optimizers and PyTorch. | Overfit a tiny batch deliberately, then train with proper validation; distinguish logits from probabilities. |
| 13 | CNNs and transfer learning; dataset and augmentation leakage. | Train an image classifier with a documented license, frozen/unfrozen comparison and error analysis. |
| 14 | TF-IDF baseline, embeddings, tokenization, attention and transformer foundations. | Compare a sparse text baseline and an embedding approach; inspect tokenization failures. |
| 15 | LLMs and RAG: chunking, retrieval, reranking, grounded answers and evaluation. | Build a cited-answer prototype with an abstention policy; measure retrieval and answer quality separately. |
| 16 | Model artifacts, batch and real-time inference, Docker, MLflow and DVC. | Reproduce training and inference from versioned inputs; document trusted artifact loading and schema checks. |
| 17 | CI/CD, monitoring, data/concept drift, rollback, cloud and responsible AI. | A deployment/rollback runbook and simulated drift investigation with explicit labels/latency limitations. |
| 18 | Capstone completion, system-design review, mock interviews and portfolio. | Demonstrate a reproducible system, answer design tradeoffs and publish a model card and failure analysis. |

Availability is separate from the roadmap: consult `manifest.json`. A planned lesson is not yet delivered learning material. Use official references while those lessons are authored. Week 3 has consolidated NumPy/Pandas guides, with finer-grained lessons still being expanded.

## Complete master curriculum

All 18 tracks in the manifest are the master map. After the first pass, deepen mathematics and evaluation, then choose a specialization: vision, NLP/LLMs, time series, recommendations or reinforcement learning. For each, complete its planned lessons, reproduce a baseline from an established paper and build an independently evaluated project. Study production operations alongside a real deployment. No fixed completion duration is asserted for this path.

The prerequisite graph records reviewed concept requirements, independently of catalog display order. Instructors may waive an edge after a diagnostic. Basic algebra has no Python requirement; classical NLP does not require transformers; time series, vision, recommendations and reinforcement learning have independent entry points. The accelerated path interleaves tracks. Some required foundational units remain planned, so publication of an advanced lesson does not imply its complete prerequisite pathway is available. Ten separately validated editorial drafts in `drafts/index.json` expand the accelerated path without altering catalog publication counts.

## Assessment gates

- Topic practice: explain one concept, predict one output and repair one bug.
- Module gate: at least 80% on the relevant topic questions plus a correct coding task, including edge cases.
- Weekly gate: 70% overall with no critical data leakage or unsafe-input failure; review weak objectives rather than memorizing answers.
- Cumulative gate: complete unseen variants of earlier problems; report attempted vs. correct counts and time.
- Portfolio gate: executable deliverables, provenance, meaningful baseline, justified metrics and honest limitations. A high training score alone does not pass.

Thresholds are proposed instructional policies, not psychometrically validated certification scores.
