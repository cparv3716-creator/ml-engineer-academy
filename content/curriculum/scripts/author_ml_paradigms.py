"""Seven learning-paradigm foundations with checked numerical examples."""
from author_math_linear import add, RECORDS
from math_ml_publication import publish

START = len(RECORDS)
REF = [('Scikit-learn user guide', 'https://scikit-learn.org/stable/user_guide.html')]


def ml(slug, **r):
    r['_track'] = 'ml-foundations'
    r['references'] = REF
    r.setdefault('numpy', 'The NumPy scratch block makes the objective or update explicit. Check shapes before reducing across observations, preserve a separate feature axis, and compare a small hand-computed result before using a larger dataset. Vectorization is an implementation technique, not a different learning principle.')
    r.setdefault('library_text', 'The professional example uses the bundled, measured Iris dataset with fixed choices and no network download. It checks an implementation property rather than promising a predictive score. Dataset availability and deterministic computation do not establish representativeness or causal validity.')
    ml_record = r
    add(slug, **ml_record)


ml('ai-vs-ml-vs-dl',
intro=r'Artificial intelligence describes systems performing tasks associated with intelligent behavior. Machine learning develops behavior from data, while deep learning uses multilayer learned representations within machine learning. These categories overlap with many engineering methods rather than defining a universal ranking of quality.',
objective=r'distinguish hand-coded rules, fitted models and multilayer representations through explicit computations',
why=r'Choosing a tool requires understanding what is learned, what is specified manually, and what evidence supports the decision. Calling a system AI does not establish that its parameters were learned.',
application=r'A flower-sorting system could use a human-written threshold, a fitted linear classifier, or a neural network. Data volume, error costs, latency and interpretability determine which is appropriate.',
intuition=r'A rule system uses instructions chosen by a person. A learned model uses a family and an optimization rule chosen by a person, then adjusts parameters from examples. A deep model also learns intermediate feature transformations.',
theory=r'AI includes symbolic search, planning and rule-based systems that need not be ML. ML includes linear models, trees, nearest neighbors and neural networks. Deep learning generally refers to multiple learned representation layers; the exact depth threshold is contextual. Training is not inference, and learned systems still contain human decisions about targets, architectures and evaluation.',
formula=r'A rule may be $r(x)=\mathbf1[x_1>c]$. A linear model is $f_w(x)=w^Tx+b$. A two-layer network is $h=\max(0,W_1x+b_1)$ and $f(x)=W_2h+b_2$. Training minimizes $n^{-1}\sum_i\ell(f_\theta(x_i),y_i)$.',
symbols=r'$x$ is an input vector, c a threshold, the indicator returns zero or one, w weights, b an intercept, W layer matrices, h hidden activations, n training count, $\ell$ a loss, $\theta$ all trainable parameters and $y_i$ targets. The max is coordinatewise ReLU.',
derive=r'A linear layer maps input coordinates to weighted sums. Composing two linear layers without a nonlinearity gives $W_2(W_1x+b_1)+b_2$, which is still one affine map after collecting terms. Inserting ReLU creates regions with different active hidden units, so the resulting map need not be globally affine. Learning these matrices is a separate operation from evaluating the displayed formula.',
numeric=r'For input $(-1,2)$, take hidden weights equal to the two-by-two identity and zero biases. ReLU yields $(0,2)$. With output weights $(1,3)$, output is 6. At input $(1,2)$ it is 7. A hand-set network demonstrates computation; it has not learned anything until parameters are fitted from data.',
code='''import numpy as np
W1 = np.eye(2)
W2 = np.array([1., 3.])
def network(x):
    return W2 @ np.maximum(0., W1@np.asarray(x))
assert network([-1., 2.]) == 6.
assert network([1., 2.]) == 7.
A = np.array([[1., 2.], [3., 4.]])
B = np.array([[2., 0.], [0., 3.]])
x = np.array([1., -1.])
np.testing.assert_allclose(B@(A@x), (B@A)@x)''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
X, y = load_iris(return_X_y=True)
model = DecisionTreeClassifier(max_depth=2, random_state=7).fit(X, y)
p = model.predict_proba(X[:5])
assert p.shape == (5, 3)
np.testing.assert_allclose(p.sum(axis=1), 1.)''',
output=r'The scratch block verifies specified network outputs and affine-layer collapse. The library fits an actual tree and checks probability normalization. It is ML without being deep learning. Training-set predictions are not a held-out benchmark.',
visual=r'Draw nested conceptual regions labeled AI, ML and DL, but add branches for symbolic methods and classical estimators. Beside them draw input → affine → ReLU → affine to locate learned representations.',
practice=r'Begin with a clear task and baseline rather than a label such as AI-powered. Depth, data size, compute and interpretability are design choices, not evidence that the model is suitable.',
assumptions=r'The hierarchy is a practical terminology convention; boundaries vary by field. The explicit network assumes finite real inputs and fixed weights during inference.',
advantages=r'The distinction makes learning and evaluation responsibilities visible. Dense two-layer inference costs $O(dh+hk)$ for d inputs, h hidden units and k outputs.',
limitations=r'More representational capacity can require more data and stronger regularization. No algorithm category guarantees fairness, robustness, calibration or causal understanding.',
mistakes=r'Do not call a fixed neural formula trained. Do not equate deep with always better. Do not confuse automated execution of a rule with data-driven parameter fitting.',
comparison=r'Rules are inspectable but can be brittle; classical ML often works well on tabular data; deep models can learn complex representations but add optimization and operational demands.',
exercise=r'Remove ReLU and derive the equivalent single weight matrix. Answer: multiply the two matrices in order and combine biases as $W_2b_1+b_2$. Verify on several vectors.',
math=r'With scalar layers $h=2x+1$ and output $3h-4$, find the equivalent map. Answer: $6x-1$. Nonlinear activation would generally prevent this collapse.',
quiz=('Must every AI system learn from training data?', 'Yes', 'No', 'B', 'Rule-based search and planning can be AI methods without learned parameters.'),
project='Specify an Iris sorting task, a human threshold baseline and a fitted tree. Describe training information, expected error costs and a held-out evaluation plan. Do not claim superiority from inspecting the same fitted rows.',
interview=r'Why do nonlinearities matter in multilayer networks? Answer: otherwise affine layers collapse into one affine map. Is all ML supervised? Answer: no; learning objectives can use labels, unlabeled structure or interactive rewards.',
summary=r'Separate the task category, source of learned behavior and representation family. Evaluate the actual system rather than inferring capability from its name.')

ml('traditional-programming-vs-ml',
intro=r'Traditional programming specifies a mapping through rules. Machine learning specifies an objective and model family, then estimates a mapping from data. A robust application often combines both approaches.',
objective=r'derive a fitted threshold from empirical error and compare it with a manually specified rule',
why=r'Some decisions are exact requirements and should be coded directly; others depend on noisy patterns that are hard to enumerate. The distinction determines what needs testing versus statistical validation.',
application=r'A system must reject invalid feature schemas by deterministic checks, while its prediction rule may be learned. Statistical training cannot replace access checks or physical unit validation.',
intuition=r'Hand-programmed rules write the decision boundary directly. Learning searches among permitted boundaries using examples and a score. Someone still chooses the search space and the score.',
theory=r'Training data, fitting procedure and model artifact form an additional dependency chain beyond source code. A model can change behavior when retrained even if application code is unchanged. Program correctness asks whether implementation meets a specification; predictive validity asks whether the fitted behavior serves the target population. Both require reproducible versioned inputs.',
formula=r'For threshold c, predict $f_c(x)=\mathbf1[x>c]$ and measure $\hat R(c)=n^{-1}\sum_i\mathbf1[f_c(x_i)\ne y_i]$. A fitted rule chooses $\hat c\in\arg\min_c\hat R(c)$ within a prespecified candidate set.',
symbols=r'$x_i$ is a scalar measurement, $y_i$ a binary training label, c a threshold candidate, n sample count, $\hat R$ empirical error and $\hat c$ the selected threshold. Arg min denotes the set of minimizing candidates.',
derive=r'For sorted distinct measurements, predictions change only when a threshold crosses an observed value. Therefore candidate thresholds between consecutive values, plus endpoints, cover every distinct training labeling. Evaluate each candidate’s errors, choose a minimum with a documented tie rule, then freeze it before evaluating held-out rows. Using held-out errors to choose the threshold would turn those rows into validation data.',
numeric=r'Let measurements be $(1,2,3,4)$ and labels $(0,0,1,1)$. Threshold 2.5 predicts every label correctly; threshold 1.5 mislabels measurement 2 and has error $1/4$. Zero training error does not imply all future measurements follow this rule.',
code='''import numpy as np
x = np.array([1., 2., 3., 4.])
y = np.array([0, 0, 1, 1])
candidates = np.array([1.5, 2.5, 3.5])
errors = np.array([np.mean((x>c) != y) for c in candidates])
np.testing.assert_allclose(errors, [.25, 0., .25])
chosen = candidates[np.argmin(errors)]
assert chosen == 2.5''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
X, y = load_iris(return_X_y=True)
binary = (y == 0).astype(int)
stump = DecisionTreeClassifier(max_depth=1, random_state=7).fit(X[:, 2:3], binary)
assert stump.get_depth() == 1
assert set(stump.predict(X[:8, 2:3])).issubset({0, 1})''',
output=r'The candidate errors are independently specified and checked. The professional stump uses its own impurity criterion, so it need not reproduce the toy error-search procedure. Both examples fit actual rules rather than simulating an unavailable service.',
visual=r'Draw the four toy points on a line, color by label and move a threshold between them. Beside it show a pipeline with schema checks before prediction: learned behavior operates inside deterministic boundaries.',
practice=r'Version model data and source separately. Keep safety constraints explicit even when a prediction component is probabilistic. Document tie rules and changes in training population when updating the artifact.',
assumptions=r'The toy rule assumes one scalar feature and binary labels. Training labels are trusted for the example but real labels can be noisy or reflect an unsuitable target.',
advantages=r'Learning can compress many examples into a small rule. Naively testing k thresholds on n rows costs $O(kn)$; sorted cumulative-count methods can reduce the search after sorting.',
limitations=r'A fitted rule inherits data bias and may fail under distribution shift. A hard-coded rule can also encode wrong assumptions; inspectability does not make it correct.',
mistakes=r'Do not replace exact invariants with learned guesses. Do not treat unit tests on a model artifact as sufficient evidence of generalization. Do not retrain on evaluation labels after reporting them as unseen.',
comparison=r'Use deterministic algorithms when the mapping is known and exact. Use statistical estimation when observed examples support a useful uncertain relationship. Hybrid systems combine both.',
exercise=r'Change the second toy label to one. Answer: threshold 1.5 becomes error-free on these four rows, illustrating how a fitted boundary changes with training data. Recompute rather than reusing the previous threshold.',
math=r'If a rule misclassifies 3 of 12 examples, compute empirical error. Answer: $3/12=0.25$. This fraction alone says nothing about confidence without a sampling model.',
quiz=('Should training replace a deterministic authorization check?', 'Yes, enough data makes it reliable', 'No, enforce the exact rule', 'B', 'Authorization is a requirement, not a prediction target to approximate.'),
project='Build a validated input schema around a one-feature Iris stump. Test schema rejection separately from a held-out prediction experiment and document which evidence supports each claim.',
interview=r'What changes when retraining is introduced? Answer: data, objective and selection become versioned behavior dependencies. Why test both code and model? Answer: implementation correctness and statistical usefulness are different questions.',
summary=r'Learn uncertain mappings inside explicit program constraints. Track data-dependent decisions and distinguish code verification from predictive evaluation.')

ml('supervised-learning',
intro=r'Supervised learning estimates a relationship between inputs and observed targets. The labels define the task, and their timing, meaning and quality determine what a fitted predictor can legitimately learn.',
objective=r'derive empirical squared-risk minimization for a constant predictor and distinguish conditional from causal prediction',
why=r'Examples with targets allow us to score candidate predictions and estimate a mapping without hand-writing every rule. The score must correspond to the real decision objective.',
application=r'A flower measurement can predict a species label; a service can predict future demand from information available at the decision time. A feature computed after the outcome would violate that timing requirement.',
intuition=r'A teacher supplies example answers, but the model must work on new questions. Memorizing the teaching sheet is not the same as learning a useful relationship.',
theory=r'Population risk averages loss over the target input-output distribution. Empirical risk replaces that expectation with a training average. A model family limits possible predictors; fitting chooses parameters within it. Evaluation on independent relevant data estimates generalization. Even perfect conditional prediction does not establish what would happen under an intervention.',
formula=r'$R(f)=E[\ell(f(X),Y)]$ and $\hat R(f)=n^{-1}\sum_i\ell(f(x_i),y_i)$. Under squared loss, the optimal constant is $c=E[Y]$, and the optimal unrestricted conditional predictor is $f(x)=E[Y\mid X=x]$.',
symbols=r'$X,Y$ denote random inputs and targets; $x_i,y_i$ observed pairs, f a prediction function, $\ell$ loss, R population risk, $\hat R$ training risk, n count and c a constant prediction. Conditional expectation averages among outcomes associated with an input.',
derive=r'For a constant c, expand $E[(Y-c)^2]=E[Y^2]-2cE[Y]+c^2$. Differentiate to obtain $2c-2E[Y]$; zero gives $c=E[Y]$, and positive second derivative proves a minimum. For a predictor depending on x, apply the same argument separately to each conditional distribution of Y given x. In a finite sample, replacing expectations by means gives the training-target mean.',
numeric=r'With targets $(1,2,6)$, their mean is 3. Squared residuals from constant 3 are $(4,1,9)$, giving mean loss $14/3$. At constant 2, squared residuals are $(1,0,16)$, giving $17/3$. Training loss is lower at the derived optimum.',
code='''import numpy as np
y = np.array([1., 2., 6.])
c = y.sum()/len(y)
assert c == 3.
np.testing.assert_allclose(np.mean((y-c)**2), 14/3)
assert np.mean((y-c)**2) < np.mean((y-2.)**2)
np.testing.assert_allclose(np.sum(y-c), 0.)''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.dummy import DummyClassifier
X, y = load_iris(return_X_y=True)
model = DummyClassifier(strategy='prior').fit(X, y)
np.testing.assert_allclose(model.predict_proba(X[:2]), np.full((2, 3), 1/3))''',
output=r'The scratch block checks the exact mean-loss minimizer. The real-data library baseline estimates class priors, not a sophisticated flower model. Probability normalization is checked without inventing held-out performance.',
visual=r'Draw labeled points and a horizontal constant line. Show how shifting that line changes the residual rectangles. Then show separate training and evaluation boxes, with a one-way arrow carrying the frozen predictor.',
practice=r'Write the prediction time, target definition and allowable feature timestamps before training. Compare against an honest baseline. Keep entity groups together if multiple rows belong to one subject.',
assumptions=r'The expected-risk formulation requires a defined target distribution and integrable loss. The mean-optimality derivation requires finite second moment for finite squared risk.',
advantages=r'Targets provide a direct training signal and task-specific evaluation. Computing a constant squared-loss optimum costs $O(n)$ and requires only the target mean.',
limitations=r'Label noise, selection and deployment shift can undermine training. Strong predictive correlation does not establish a treatment effect or fairness.',
mistakes=r'Do not leak labels into features or optimize against test outcomes. Do not assume the training loss equals deployment risk. Do not confuse regression of an observational target with a causal effect estimate.',
comparison=r'Unsupervised learning uses no target for its defining objective. Reinforcement learning uses consequences of actions over time rather than a fixed table of independent answers.',
exercise=r'Use absolute loss instead of squared loss on $(1,2,6)$. Answer: the median 2 minimizes absolute error, demonstrating that changing loss changes the optimal prediction.',
math=r'Show empirical squared loss decomposes into sample variance plus squared distance from the sample mean. Answer: expand $y_i-c=(y_i-\bar y)+(\bar y-c)$; the cross term sums to zero.',
quiz=('Does the best squared-loss predictor necessarily equal the conditional median?', 'Yes', 'No, it is the conditional mean', 'B', 'The conditional median corresponds to absolute loss under the usual minimization conditions.'),
project='Specify an Iris prediction task, fit a prior baseline using only training rows and report the evaluation protocol before fitting a richer model. Include an audit for target and timestamp leakage.',
interview=r'Why separate risk and empirical risk? Answer: one is a distributional expectation, the other a finite-data estimate optimized during training. What defines the task? Answer: target semantics, available inputs, decision time and loss.',
summary=r'Supervision supplies target-linked loss. Derive the estimator for that loss and evaluate the frozen result on data representing intended use.')

ml('unsupervised-learning',
intro=r'Unsupervised learning searches for structure without using a target label in its defining objective. Structure depends on the representation and criterion; it is not automatically a discovery of natural categories.',
objective=r'derive the centroid update for squared-distance clustering and interpret its objective',
why=r'Many datasets lack labels, or the goal is exploration and representation rather than predicting an existing annotation. An explicit objective prevents vague claims that an algorithm found the truth.',
application=r'Grouping flowers by measured geometry can support exploration. Species labels can be withheld during fitting, then used for a separate descriptive audit without redefining them as discovered clusters.',
intuition=r'Place representative points among observations and repeatedly give each representative the nearby observations it explains best. What counts as nearby depends on scales and distance choices.',
theory=r'Clustering, dimensionality reduction, density estimation and anomaly detection are different unsupervised tasks. For k-means, assignment and centroid steps each do not increase squared-distance objective, but generally converge only to a local solution. Choosing k, scaling features and interpreting groups all require judgment. An unsupervised transform fitted using test rows can still leak distributional information into a predictive evaluation.',
formula=r'$J=\sum_i\lVert x_i-\mu_{z_i}\rVert^2$, where $z_i\in\{1,\ldots,k\}$. Given assignments, $\mu_j=n_j^{-1}\sum_{i:z_i=j}x_i$. Given centers, $z_i=\arg\min_j\lVert x_i-\mu_j\rVert^2$.',
symbols=r'$x_i$ is observation i, $\mu_j$ center j, $z_i$ its assigned cluster, k chosen cluster count, $n_j$ cluster size, J total within-cluster squared distance and the norm Euclidean. Empty clusters need an explicit policy.',
derive=r'Hold assignments fixed. Differentiate the jth cluster loss with respect to its center to obtain $2\sum_{i:z_i=j}(\mu_j-x_i)$. Setting it to zero gives $n_j\mu_j=\sum_i x_i$, so the center is the mean when the cluster is nonempty. With centers fixed, each observation independently minimizes its contribution by choosing the closest center. Alternating the two minimizations cannot increase J, but does not prove a global minimum.',
numeric=r'For scalar points $(0,2,8,10)$ with initial centers 0 and 10, nearest-center assignments produce groups $(0,2)$ and $(8,10)$. New centers are 1 and 9. Initial squared-distance sum is 8; after updating it is $1+1+1+1=4$.',
code='''import numpy as np
x = np.array([[0.], [2.], [8.], [10.]])
centers = np.array([[0.], [10.]])
distance = np.sum((x[:, None, :]-centers[None, :, :])**2, axis=2)
z = distance.argmin(axis=1)
updated = np.array([x[z==j].mean(axis=0) for j in range(2)])
np.testing.assert_allclose(updated.ravel(), [1., 9.])
assert np.sum((x-updated[z])**2) == 4.
assert np.sum((x-centers[z])**2) == 8.''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
X = StandardScaler().fit_transform(load_iris().data)
model = KMeans(n_clusters=3, n_init=10, random_state=7).fit(X)
manual = np.sum((X-model.cluster_centers_[model.labels_])**2)
np.testing.assert_allclose(model.inertia_, manual)
assert model.cluster_centers_.shape == (3, 4)''',
output=r'The toy step halves the specified objective. The Iris check validates library inertia against direct residual arithmetic, not species recovery or deployment quality. Cluster numbers are arbitrary identifiers.',
visual=r'Draw points on a line with two center markers and midpoint boundary. Move each center to its group mean. In two dimensions, squared-Euclidean assignments produce Voronoi regions.',
practice=r'Choose feature units and objective before interpreting groups. Audit stability across initializations and reasonable preprocessing choices. Keep held-out rows out of transform fitting if the unsupervised result feeds a predictive pipeline.',
assumptions=r'The toy update has nonempty clusters and finite Euclidean inputs. Squared distance favors compact roughly spherical groups after the chosen scaling.',
advantages=r'No target labels are needed for fitting. One dense k-means assignment/update iteration costs $O(nkd)$ for n rows, k clusters and d features.',
limitations=r'Initialization and k matter; outliers can dominate means. Nonconvex groups and unequal densities can make k-means an inappropriate model.',
mistakes=r'Do not equate cluster IDs to class IDs without a mapping. Do not pick k solely because the dataset happens to contain that many annotated species. Labels used for tuning cease to be an independent audit.',
comparison=r'PCA minimizes low-rank reconstruction error; density models estimate probability; DBSCAN uses neighborhood density. They answer different questions from centroid clustering.',
exercise=r'Start both centers within the first pair of points and repeat updates. Answer: follow the assignments and means, monitor J, and document any empty-cluster policy. A different initialization can alter the local solution.',
math=r'Why does the cluster mean minimize squared distance? Answer: the derivative vanishes at the mean and Hessian is twice cluster size times identity, positive definite for a nonempty cluster.',
quiz=('Do unsupervised clusters necessarily recover real categories?', 'Yes', 'No', 'B', 'The objective optimizes chosen geometry, not semantic truth.'),
project='Cluster scaled Iris measurements without passing species labels. Compare objective and stability across fixed seeds, then perform a separately labeled species audit with no claim of causal or natural-category discovery.',
interview=r'Can unsupervised preprocessing leak? Answer: yes, fitting its statistics on evaluation rows can contaminate a predictive study. Why scale features? Answer: Euclidean distances otherwise reflect arbitrary measurement magnitudes.',
summary=r'Unsupervised learning needs an explicit structural objective, representation and evaluation story. Useful geometry is not automatically semantic truth.')

ml('semi-supervised-learning',
intro=r'Semi-supervised learning combines labeled and unlabeled examples. Unlabeled geometry helps only under assumptions connecting that geometry to labels; additional unlabeled data can otherwise be unhelpful or harmful.',
objective=r'derive a graph-smoothing update and identify the cluster assumption it relies on',
why=r'Labels can be expensive while inputs are plentiful. A learning objective can use unlabeled structure to constrain predictions without pretending that missing labels are known answers.',
application=r'A small set of annotated flowers and many unannotated measurements can motivate label propagation. Neighbor similarity is useful only if the chosen features connect similar-label cases.',
intuition=r'Spread known label information across strong similarity links, keeping labeled anchors fixed. A bridge between two classes can spread the wrong information just as efficiently as the right one.',
theory=r'The smoothness assumption says nearby points under a meaningful representation tend to share labels. Graph propagation is often transductive: predictions concern the graph’s unlabeled nodes. Inductive deployment to new points requires an explicit extension. Self-training instead uses confident model predictions as pseudo-labels, which can reinforce mistakes. Confidence is not proof of correctness.',
formula=r'$E(f)=\tfrac12\sum_{i,j}W_{ij}(f_i-f_j)^2$. For an unlabeled node u, stationarity gives $f_u=\sum_jW_{uj}f_j/\sum_jW_{uj}$ when its weighted degree is positive.',
symbols=r'$W_{ij}$ is a nonnegative symmetric similarity, $f_i$ a scalar class score at node i, E smoothness energy, u an unlabeled node and j its neighbors. Labeled scores are clamped. Degree is the sum of weights connected to a node.',
derive=r'Differentiate the symmetric edge energy with respect to one free score. Terms touching the node contribute a common factor times the sum of weight times score difference. Setting the derivative to zero gives degree times the node score equal to the weighted sum of neighbors. Dividing by positive degree produces a weighted average. An unlabeled component with no labeled anchor cannot determine its label uniquely through smoothness alone.',
numeric=r'Consider a three-node chain with unit edge weights. Endpoint labels are 0 and 1; the middle score is t. Energy over the two unique edges is $t^2+(t-1)^2$. Its derivative is $4t-2$, giving t equal to 0.5. This is an ambiguous middle score, not confident evidence of either class.',
code='''import numpy as np
W = np.array([[0., 1., 0.], [1., 0., 1.], [0., 1., 0.]])
f = np.array([0., 0., 1.])
f[1] = W[1]@f/W[1].sum()
assert f[1] == .5
def energy(t):
    return t*t+(t-1)**2
assert energy(.5) < energy(0.)
assert energy(.5) < energy(1.)''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.semi_supervised import LabelSpreading
from sklearn.preprocessing import StandardScaler
X, y = load_iris(return_X_y=True)
labels = np.full(len(y), -1)
labels[[0, 50, 100]] = y[[0, 50, 100]]
model = LabelSpreading(kernel='rbf', gamma=.5, max_iter=200).fit(StandardScaler().fit_transform(X), labels)
assert model.label_distributions_.shape == (150, 3)
np.testing.assert_allclose(model.label_distributions_.sum(axis=1), 1.)''',
output=r'The graph example proves the middle harmonic score is one half. The library uses soft clamping with a fully connected RBF similarity and gamma 0.5 controlling distance decay. A sparse seven-neighbor version left some nodes without propagated label mass during validation; the connected example avoids that failure, illustrating the anchor assumption. Three selected labels are an illustration, not a reliable benchmark design.',
visual=r'Draw the chain with endpoint colors and a mixed middle node. Add a spurious high-weight cross-class edge to illustrate why a wrong similarity graph can propagate errors.',
practice=r'Keep a genuinely labeled validation set separate from pseudo-labels. Audit which population the unlabeled pool represents. Record whether evaluation is transductive or inductive and prevent accidental test-label use.',
assumptions=r'Weights are symmetric and nonnegative; unlabeled scores need positive degree and label-connected components. Useful statistical performance also requires geometry aligned with labels.',
advantages=r'The approach can exploit abundant inputs when labels are scarce. Dense graph storage costs $O(n^2)$; sparse neighborhood graphs reduce storage but require neighbor construction.',
limitations=r'Class bridges, distribution mismatch and poor scaling can cause negative transfer. Sparse labels may not identify all classes or graph components.',
mistakes=r'Do not describe pseudo-labels as ground truth. Do not hide evaluation labels and then use them to tune every graph choice. Do not present transductive fitting as unchanged new-sample deployment.',
comparison=r'Supervised learning uses only labeled objective terms; self-supervised learning creates targets from inputs; active learning chooses which examples to send for actual annotation.',
exercise=r'Change the middle node’s edge weights to 3 toward label 0 and 1 toward label 1. Answer: its harmonic score becomes $1/4$, reflecting graph weights rather than new observed labels.',
math=r'What happens to an isolated unlabeled node? Answer: its degree is zero and the displayed update is undefined; no graph evidence determines its label.',
quiz=('Is a high-confidence pseudo-label guaranteed correct?', 'Yes', 'No', 'B', 'A mistaken model can be confidently wrong and amplify its error during self-training.'),
project='Hide a fixed subset of Iris labels, fit label spreading and compare against a supervised baseline using a separately reserved labeled audit set. Report every label-selection and graph-tuning decision.',
interview=r'What is the cluster assumption? Answer: label changes tend to occur across low-density or weakly connected regions in a suitable representation. When can unlabeled data hurt? Answer: when that structure conflicts with target labels.',
summary=r'Unlabeled data supply structure, not verified answers. Make the geometry-label assumption and deployment setting explicit.')

ml('self-supervised-learning',
intro=r'Self-supervised learning constructs prediction targets from the inputs themselves. It can learn useful representations without externally annotated semantic labels, but the pretext objective is not automatically the downstream task.',
objective=r'derive a masked-reconstruction objective and explain how target construction can create shortcuts',
why=r'Large input collections often contain predictable internal structure. Deliberately withholding part of that structure creates a training signal without manual annotation.',
application=r'An image patch can predict a masked neighbor, or a sequence prefix can predict the next token. In tabular data, one measurement can be predicted from others, provided the hidden target does not leak through preprocessing.',
intuition=r'Hide part of an observation, ask a model to reconstruct it, and use the known hidden value as the answer. The answer is generated by the task design, not invented by the model.',
theory=r'Masked prediction, autoregression and contrastive learning are distinct objective families. Reconstruction can favor low-level detail rather than semantic structure. Contrastive objectives depend on what counts as a positive pair and can learn invariances that erase useful target information. Downstream quality must be measured using the actual intended task after representation learning.',
formula=r'$L(\theta)=E_{X,M}[\lVert M\odot(X-f_\theta((1-M)\odot X,M))\rVert^2]$. For any fixed visible input v, the optimal squared-loss reconstruction is $E[X_{hidden}\mid X_{visible}=v]$.',
symbols=r'$X$ is an input vector, M a binary mask with one meaning hidden, $\odot$ coordinatewise multiplication, $f_\theta$ a reconstruction model, $\theta$ parameters and E an expectation over observations and masks. The mask is supplied so a hidden zero can be distinguished from an observed zero.',
derive=r'Condition on the visible input. For a single hidden coordinate with prediction a, expand conditional squared loss into conditional variance plus the square of a minus the conditional mean. The cross term vanishes by the definition of conditional mean. The minimum therefore predicts that mean, not necessarily the exact hidden realization. Apply the same reasoning coordinatewise when the loss sums hidden-coordinate squares.',
numeric=r'Use paired values where the second coordinate is twice the first: $(1,2),(2,4),(3,6)$. Hide the second coordinate and fit a one-weight reconstruction. The least-squares numerator is $1(2)+2(4)+3(6)=28$; denominator is $1+4+9=14$, giving weight 2 and exact reconstruction on these noise-free pairs.',
code='''import numpy as np
visible = np.array([1., 2., 3.])
hidden = np.array([2., 4., 6.])
w = (visible@hidden)/(visible@visible)
assert w == 2.
np.testing.assert_allclose(w*visible, hidden)
mask = np.array([0., 1.])
row = np.array([3., 6.])
np.testing.assert_allclose((1-mask)*row, [3., 0.])''',
library='''import numpy as np
from sklearn.datasets import load_iris
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
X = load_iris().data
train, test = train_test_split(np.arange(len(X)), test_size=.2, random_state=7)
model = LinearRegression().fit(X[train, :3], X[train, 3])
prediction = model.predict(X[test, :3])
assert prediction.shape == (len(test),)
assert np.isfinite(np.mean((prediction-X[test, 3])**2))''',
output=r'The toy reconstruction has exact slope 2 by construction. The Iris model predicts a held-out measurement without species labels; its actual loss is computed but no fixed score is promised. This is a small self-generated-target example, not a deep representation benchmark.',
visual=r'Draw an input row with one shaded hidden coordinate, an encoder/predictor box and an output coordinate. Show the untouched original hidden value feeding the loss but never the predictor input.',
practice=r'Split data before fitting preprocessing or generating overlapping views across entities. Audit whether the answer can be copied from another input channel. Specify which transformations should preserve meaning and which may destroy it.',
assumptions=r'The pretext task must retain a meaningful relation between visible and hidden information. The toy relation is deliberately deterministic; real conditional variability prevents exact reconstruction.',
advantages=r'Targets are available from the observations themselves and can support broad pretraining. The scalar scratch fit is $O(n)$; practical model cost depends on encoder architecture and objective.',
limitations=r'Shortcut solutions and mismatch with downstream needs can produce low pretext loss but poor utility. Training data can still carry privacy and bias concerns without manual labels.',
mistakes=r'Do not claim no targets exist: targets are constructed. Do not include the hidden coordinate in the visible input. Do not equate reconstruction quality with semantic understanding.',
comparison=r'Semi-supervised learning combines real annotations with unlabeled structure. Self-training generates model pseudo-labels. Self-supervision obtains targets from known input structure or transformations.',
exercise=r'Add a constant offset to the hidden coordinate and fit an intercept. Answer: include a column of ones in least squares; a slope-only model cannot generally represent the offset.',
math=r'If hidden Y equals twice visible X plus independent zero-mean noise, what is the squared-loss optimum? Answer: $2X$ conditionally; irreducible expected error is the noise variance.',
quiz=('Does low pretext loss guarantee high downstream accuracy?', 'Yes', 'No', 'B', 'The objectives can reward different information and shortcuts.'),
project='Predict one Iris measurement from the other three with entity-disjoint splits. Compare against a training-mean baseline and document why the result is a reconstruction study rather than species classification.',
interview=r'Why is target generation not a label bypass? Answer: it defines a different observable prediction problem. How can views create shortcuts? Answer: shared artifacts can reveal matching identity without learning the intended structure.',
summary=r'Construct targets carefully, prevent answer leakage and evaluate the actual downstream objective separately from pretext optimization.')

ml('reinforcement-learning',
intro=r'Reinforcement learning studies decisions whose actions affect rewards and future states. Unlike a fixed supervised dataset, data collection depends on the policy being evaluated and improved.',
objective=r'derive a Bellman backup and execute a deterministic temporal-difference update',
why=r'A locally attractive action can lead to poor future outcomes. Sequential decisions require assigning credit through time and considering what observations an action will make possible.',
application=r'An inventory policy trades current sales against future stockouts. The learner must consider delayed consequences and avoid treating an immediate reward as the entire objective.',
intuition=r'A policy chooses actions. A value estimates what follows if that policy is used. Exploration gathers information; exploitation uses current estimates. Neither is equivalent to guessing a class label in a fixed table.',
theory=r'A Markov decision process specifies states, actions, transition probabilities and reward distributions. The Markov assumption says current state contains the information needed for the transition model. Discounting bounds continuing returns when rewards are bounded and the discount is below one. Off-policy control can learn an optimal-action value from exploratory behavior, but convergence requires conditions beyond one update formula.',
formula=r'$G_t=\sum_{k=0}^{\infty}\gamma^kr_{t+k+1}$ and $Q^*(s,a)=E[r+\gamma\max_bQ^*(s\prime,b)\mid s,a]$. A Q-learning update is $Q(s,a)\leftarrow Q(s,a)+\alpha[r+\gamma\max_bQ(s\prime,b)-Q(s,a)]$.',
symbols=r'$s,a$ are current state/action, $s\prime$ next state, r immediate reward, $\gamma$ discount, $G_t$ discounted return from time t, k time offset, b a candidate next action, $Q^*$ optimal action value and $\alpha$ learning rate.',
derive=r'Separate the return into immediate reward plus discounted remaining return. Conditioning on the current state and action and taking expectations gives a recursive value relation. For optimal control, the next decision chooses the action with greatest future value. The sample backup replaces that expectation with one observed transition. Subtracting the current estimate gives temporal-difference error; moving partway toward the target is a stochastic approximation, not a proof that one observed target is correct.',
numeric=r'Suppose current Q is 1, reward is 2, discount is 0.9 and the best estimated next-action value is 4. The backup target is $2+0.9(4)=5.6$. With learning rate 0.5, the temporal-difference error is 4.6 and updated Q is $1+0.5(4.6)=3.3$. A terminal transition instead has no next-state bootstrap term.',
code='''import numpy as np
q = np.array([[1., 0.], [2., 4.]])
reward, gamma, alpha = 2., .9, .5
target = reward + gamma*q[1].max()
q[0, 0] += alpha*(target-q[0, 0])
np.testing.assert_allclose(target, 5.6)
np.testing.assert_allclose(q[0, 0], 3.3)
terminal_target = reward
assert terminal_target == 2.''',
library_text=r'Scikit-learn does not supply a general RL environment or agent. The following library example uses Iris as a finite, one-step full-information decision table. It illustrates expected reward only; it is explicitly not an interactive RL benchmark or trained control policy.',
library='''import numpy as np
from sklearn.datasets import load_iris
y = load_iris().target
actions = np.arange(3)
reward_table = (actions[None, :] == y[:, None]).astype(float)
expected_reward = reward_table.mean(axis=0)
np.testing.assert_allclose(expected_reward, np.full(3, 1/3))
assert reward_table.shape == (150, 3)''',
output=r'The scratch block verifies one exact update, including a separate terminal target. The library block is a labeled decision-table calculation, not evidence that a sequential policy learns or performs well.',
visual=r'Draw a loop from state to policy action to environment transition and reward to next state. Label the feedback delay and distinguish true terminal states from an experiment stopped by a time limit.',
practice=r'Specify environment dynamics, horizon, reward semantics and safety constraints before training. Evaluate with independent episodes and varied seeds. A time-limit truncation may require a bootstrap value; it is not automatically a terminal outcome.',
assumptions=r'Bellman optimality assumes the modeled Markov state and allowed policy class. The finite discounted example uses discount below one. Classical tabular convergence needs sufficient exploration and suitable learning-rate schedules.',
advantages=r'Sequential objectives capture delayed consequences. A tabular backup over A available next actions costs $O(A)$ and a Q table costs $O(SA)$ for S states.',
limitations=r'Exploration can be costly or unsafe. Reward misspecification can optimize unintended behavior. Off-policy and function-approximation combinations can be unstable.',
mistakes=r'Do not bootstrap beyond a genuine terminal state. Do not confuse a learning rate with a discount. Do not claim a supervised decision table demonstrates sequential RL performance.',
comparison=r'Supervised learning learns from provided targets; bandits have action-dependent rewards without state transitions; full RL includes effects on future states. Planning assumes a model of those dynamics.',
exercise=r'Recompute the numerical update for a terminal transition. Answer: target is 2 and the updated value is $1+0.5(2-1)=1.5$. Verify that no next-state maximum is used.',
math=r'For constant reward 1 and discount 0.5 in a continuing process, compute return. Answer: the geometric series sums to $1/(1-0.5)=2$.',
quiz=('What does the discount primarily control?', 'How future rewards contribute', 'The amount of parameter update per sample', 'A', 'The learning rate controls the update amount; discount weights delayed rewards.'),
project='Construct a two-state deterministic environment with documented transition and reward tables. Solve values by direct equations and verify iterative Bellman backups. Do not connect exploratory actions to a real consequential system.',
interview=r'Why is state definition important? Answer: missing history can violate the Markov model. How do terminal and truncated episodes differ? Answer: a true terminal has no future return; an artificial cutoff may still have one.',
summary=r'Model states, actions and delayed rewards, derive recursive values, and separate a numerical update demonstration from a validated learning agent.')

if __name__ == '__main__':
    publish(RECORDS[START:])
