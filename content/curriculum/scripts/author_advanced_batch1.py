"""Authored neural foundations and training, publication batch one."""
from advanced_authoring import author, optional_example

def run():
    author('deep-learning','artificial-neurons-and-perceptrons',
      title='Artificial neurons and the perceptron learning rule',
      intro='A neuron first combines measurements, then applies an activation. A perceptron is a particular threshold neuron with a mistake-driven training rule. Learning this small model separates representation, prediction and parameter updates before we build networks.',
      objective='calculate a weighted score, implement a perceptron update, and identify linearly inseparable data.',
      why='A manually chosen threshold cannot adapt its feature weights from labeled examples. The perceptron supplies a simple iterative correction: move the boundary toward a misclassified positive example and away from a misclassified negative example.',
      use='A routing baseline might combine queue length and ticket age into an escalation decision. Start with a transparent linear baseline before adding hidden layers; inspect false positives and false negatives separately rather than treating the training error as business value.',
      intuition='Imagine a balance with adjustable weights. Each feature pushes the score up or down, the bias moves the tipping point, and the threshold turns the score into a class. A mistake nudges the balance in the direction of the correct label.',
      theory='Use labels -1 and +1, not probabilities. A nonpositive signed margin is treated as a mistake, including the zero boundary. Process examples repeatedly, updating only mistakes. Convergence is guaranteed for finite linearly separable data under the usual perceptron assumptions; it is not guaranteed for noisy or inseparable data. Set an epoch limit and monitor validation behavior. A perceptron and a biological neuron are different models. The hard threshold has no useful ordinary gradient for standard backpropagation; logistic neurons instead use a smooth score-to-probability map.',
      math=r'For a feature vector, $z=\sum_j w_jx_j+b$. Predict +1 when $z\geq0$, otherwise -1. On $yz\leq0$, update $w_j\leftarrow w_j+\eta yx_j$ and $b\leftarrow b+\eta y$. The signed margin measures whether the score agrees with the label.',
      symbols=r'$x_j$ is feature j, $w_j$ its weight, b the bias, z the score, y the true signed label, and $\eta>0$ the step size. The summation visits every input feature. The margin yz is positive only for a correctly signed nonzero score.',
      derive='For a mistaken positive point, adding a positive multiple of its vector increases its own score by the step size times its squared length. A negative label reverses the direction. The bias update changes the threshold even when all features are zero. These local improvements can interfere across examples, explaining why separability matters.',
      numeric='With x=[2,1], w=[0,0], b=0, y=+1 and step size 0.5, the margin is zero. Update to w=[1,0.5], b=0.5. The same point now scores 3. The value 3 is a margin score, not a 300% probability.',
      code='''x=[2.,1.]; w=[0.,0.]; b=0.; y=1.; eta=.5
z=sum(a*c for a,c in zip(w,x))+b
if y*z <= 0:
    w=[a+eta*y*c for a,c in zip(w,x)]; b+=eta*y
assert w==[1.,.5] and b==.5
assert sum(a*c for a,c in zip(w,x))+b==3.''',
      numpy='''import numpy as np
X=np.array([[0,0],[0,1],[1,0],[1,1]])
w=np.array([1.,1.]); b=-1.5
pred=np.where(X@w+b>=0,1,-1)
assert pred.tolist()==[-1,-1,-1,1]''',
      framework='Scikit-learn exposes fit and predict while retaining a maximum iteration budget. The fixed AND truth table is an illustration, not an estimate of generalization.\n\n```python\nfrom sklearn.linear_model import Perceptron\nX=[[0,0],[0,1],[1,0],[1,1]]; y=[-1,-1,-1,1]\nm=Perceptron(max_iter=1000,tol=None,shuffle=False).fit(X,y)\nassert m.predict(X).tolist()==y\n```',
      output='The scratch update produces the predicted score exactly. The array boundary implements AND. Agreement on four training points demonstrates representability, while providing no evidence about noisy support tickets.',
      visual='features -> weighted sum + bias -> threshold -> signed class\n                       ^ mistake-driven update',
      practical='Scale continuous inputs using training data only, cap training epochs, and compare with a majority-class baseline. Record label encoding because switching 0/1 and signed-label update conventions silently changes the algorithm.',
      assumptions='Inputs are finite numeric vectors of consistent length. A separating hyperplane is needed for the classical convergence statement. Binary labels and an explicit boundary tie convention are part of the contract.',
      advantages='The update is inexpensive, interpretable and suitable for demonstrating online learning. Memory grows with feature count rather than the number of examples.',
      limits='A single hyperplane cannot represent XOR on its raw two-dimensional inputs. Scores are uncalibrated and the final boundary depends on example order.',
      mistakes='Do not call the hard threshold differentiable, assume every dataset is separable, or run an uncapped loop until all mistakes disappear. A zero margin needs an explicit training convention.',
      compare='Logistic regression optimizes a smooth likelihood and estimates probabilities under its model. A multilayer network can construct nonlinear features, while a kernel method changes the representation implicitly.',
      exercise='Implement a maximum-epoch training loop and count mistakes. Answer: initialize weights once, visit each labeled row, apply the signed-margin update, append the epoch mistake count, and stop at zero mistakes or the cap. Never reset weights inside the row loop.',
      problem='Can one threshold classify XOR? Answer: the two positive corners require scores above zero and the two negative corners below zero; adding the positive inequalities contradicts the sum of the negative inequalities. A nonlinear feature or hidden layer is required.',
      quiz='Does the perceptron score directly estimate probability? A: yes; B: no. Answer B. The score is unbounded and lacks a probabilistic link function.',
      project='Build an online synthetic ticket classifier with a fixed train/validation split. Deliver the update loop, signed-label tests, an epoch mistake chart and an XOR failure demonstration. Compare with logistic regression using identical features and splits.',
      interview='Why include a bias? Answer: without it the separating hyperplane must pass through the origin. Why can training cycle? Answer: contradictory or inseparable labels prevent a zero-mistake separator.',
      summary='A neuron combines inputs; a perceptron thresholds the score and corrects mistakes. Separate the prediction rule, training update and convergence assumptions.',
      refs=[('Scikit-learn Perceptron','https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Perceptron.html'),('Deep Learning, feedforward networks','https://www.deeplearningbook.org/contents/mlp.html')])

    author('deep-learning','neural-networks-and-forward-propagation',
      title='Neural networks: forward propagation and shape contracts',
      intro='A feedforward network composes simple transformations. Hidden layers construct representations; an output layer turns the final representation into task-specific scores. Forward propagation computes predictions with fixed parameters. Training adds a loss, derivatives and updates afterward.',
      objective='trace a two-layer network numerically, verify batch shapes and explain why nonlinear hidden activations matter.',
      why='A raw linear decision boundary may miss useful combinations of features. Composing nonlinear transformations allows the model to express interactions learned from data instead of requiring every interaction to be manually specified.',
      use='A fraud model may combine transaction amount with recent activity. Hidden units can respond to combinations, but added flexibility also increases the need for representative held-out data, monitoring and simpler baseline comparisons.',
      intuition='A layer is a bank of adjustable feature detectors. Each detector receives the previous representation and emits a new measurement. The next layer works with those measurements rather than returning to the original inputs.',
      theory='Store a batch as rows. Matrix multiplication computes every example and every hidden unit together; the bias broadcasts across rows. ReLU sets negative hidden scores to zero. The output layer here is linear, so its values are logits or regression scores rather than probabilities. Hidden layers are called hidden because their desired values are not supplied as labels. Parameter sharing across examples is essential: adding a batch row does not add another set of weights. Two affine layers without a nonlinear activation collapse to one affine layer and cannot add expressive power.',
      math=r'$H=\operatorname{ReLU}(XW_1+b_1)$ and $Z=HW_2+b_2$. For batch size n, input width d, hidden width h and output width c, the shapes are $X:n\times d$, $W_1:d\times h$, $H:n\times h$, $W_2:h\times c$ and $Z:n\times c$.',
      symbols=r'X contains input rows, H hidden activations and Z output scores. $W_1,W_2$ are learned matrices; $b_1,b_2$ are bias vectors. ReLU applies $\max(0,u)$ separately to each scalar u. The dimensions n,d,h,c count examples, input features, hidden units and outputs.',
      derive=r'For one hidden unit k, compute $H_{ik}=\max(0,\sum_jX_{ij}W_{1,jk}+b_{1,k})$. Apply the same rule to every row and unit. Then combine hidden units with the second matrix. Without ReLU, substitution gives $Z=X(W_1W_2)+(b_1W_2+b_2)$, an affine map again.',
      numeric='Let x=[1,2], first-layer columns [1,-1] and [-1,1], biases zero. The hidden scores are [-1,1], so ReLU yields [0,1]. Output weights [2,3] and bias -1 produce 2. A network with these shapes has 4+2+2+1=9 trainable scalar parameters.',
      code='''x=[1.,2.]; columns=[[1.,-1.],[-1.,1.]]
h=[max(0.,sum(a*b for a,b in zip(x,col))) for col in columns]
z=sum(a*b for a,b in zip(h,[2.,3.]))-1
assert h==[0.,1.] and z==2.''',
      numpy='''import numpy as np
X=np.array([[1.,2.],[2.,1.]])
W1=np.array([[1.,-1.],[-1.,1.]])
H=np.maximum(0,X@W1)
Z=H@np.array([[2.],[3.]])-1
np.testing.assert_allclose(Z,[[2.],[1.]])
assert H.shape==(2,2) and Z.shape==(2,1)''',
      framework=optional_example('PyTorch Linear stores weights as output-by-input, the transpose of our row-batch notation. Copying parameters explicitly exposes this convention.','''import torch
net=torch.nn.Sequential(torch.nn.Linear(2,2),torch.nn.ReLU(),torch.nn.Linear(2,1))
with torch.no_grad():
    net[0].weight.copy_(torch.tensor([[1.,-1.],[-1.,1.]])); net[0].bias.zero_()
    net[2].weight.copy_(torch.tensor([[2.,3.]])); net[2].bias.fill_(-1.)
assert torch.allclose(net(torch.tensor([[1.,2.]])),torch.tensor([[2.]]))'''),
      output='Both implementations return the same hidden values and score. This verifies arithmetic and shape conventions, not a trained predictor. The second batch row changes the input while reusing the same nine parameters.',
      visual='X (n,d) -> affine -> ReLU H (n,h) -> affine -> scores Z (n,c)',
      practical='Assert feature order and batch dimensions at model boundaries. Choose the last activation and loss together. Keep training and inference preprocessing identical and save that preprocessing with the model.',
      assumptions='All rows use the same feature definition. Input data are finite; dimensions agree. The example has fixed manually chosen weights and contains no optimization or learned performance claim.',
      advantages='Layers reuse efficient matrix kernels and build compositional representations. The same forward computation supports one example or a batch.',
      limits='More width and depth increase capacity and computation, without guaranteeing that the training data identify a useful solution. Extrapolation remains uncertain.',
      mistakes='Transposing a matrix until code runs can silently change feature semantics. Do not confuse a hidden activation with a probability or a forward pass with learning.',
      compare='Feature engineering supplies chosen interactions explicitly. Networks learn them through a task loss. Tree ensembles represent conditional partitions rather than repeated affine maps.',
      exercise='Add one output unit and count parameters. Answer: a two-unit output needs four hidden-to-output weights and two biases; total parameters become 4+2+4+2=12. Preserve the batch row axis.',
      problem='What happens when the hidden nonlinearity is removed? Answer: multiplying the weight matrices and composing the biases gives a single affine transformation, as shown in the derivation.',
      quiz='Does doubling batch size double trainable parameters? A: yes; B: no. Answer B. Parameters are shared across examples; activation memory and arithmetic grow with batch size.',
      project='Implement an XOR forward network and compare its predictions with a single perceptron. Deliver shape tests, hand-selected weights, a grid of predicted scores and a statement that selecting weights by hand is not model training.',
      interview='What does hidden mean? Answer: hidden activations are intermediate values without direct training labels. Why assert shapes? Answer: legal broadcasting can compute a different objective without raising an exception.',
      summary='Forward propagation composes shared parameterized layers. Track shapes, introduce nonlinearities and distinguish scores from probabilities and updates.',
      refs=[('Deep Learning, feedforward networks','https://www.deeplearningbook.org/contents/mlp.html'),('PyTorch Linear','https://docs.pytorch.org/docs/stable/generated/torch.nn.Linear.html')])

    author('deep-learning','sigmoid-tanh-relu-leaky-relu-gelu-and-softmax',
      title='Activation functions: gates, saturation and probability maps',
      intro='An activation changes what a layer can represent and how derivatives travel backward. Hidden activations and output probability maps serve different roles. We compare six common choices using values, local derivatives and stable numerical computations.',
      objective='compute activations and derivatives, implement stable softmax and choose an activation consistent with a task loss.',
      why='Stacking affine maps alone remains affine. Hidden nonlinearities enable richer functions; output mappings can enforce the range or normalization required by a probabilistic model.',
      use='A binary escalation model can use sigmoid probabilities, while an exclusive category classifier uses softmax across categories. A multilabel classifier instead needs one sigmoid per label because several labels may be true simultaneously.',
      intuition='ReLU is a switch with a straight positive branch. Sigmoid and tanh smoothly saturate. Leaky ReLU keeps a small negative slope. GELU smoothly weights an input using its magnitude. Softmax compares scores within one group rather than processing each score independently.',
      theory='Sigmoid has derivative p(1-p), at most one quarter, so repeated saturated derivatives can shrink gradients. Tanh is zero-centered but also saturates. ReLU has derivative one for positive inputs and zero for negative inputs; it is not ordinarily differentiable at zero. Leaky ReLU uses a chosen negative slope. Exact GELU is x times the standard Gaussian cumulative distribution; approximation settings may differ across frameworks. Softmax preserves score ordering but produces coupled probabilities. Subtracting the largest logit prevents exponential overflow without changing the normalized ratios.',
      math=r'$\sigma(x)=1/(1+e^{-x})$, $\tanh(x)=2\sigma(2x)-1$, $\operatorname{ReLU}(x)=\max(0,x)$, $\operatorname{LReLU}(x)=\max(\alpha x,x)$ for $0<\alpha<1$, and $\operatorname{GELU}(x)=x\Phi(x)$. Softmax is $p_j=e^{z_j-m}/\sum_k e^{z_k-m}$ with $m=\max_k z_k$.',
      symbols=r'x is a scalar activation input. z is a vector of logits; j and k index categories. p is a probability vector and m the largest score. Alpha is the chosen negative slope. $\Phi$ is the cumulative distribution function of a zero-mean unit-variance Gaussian.',
      derive=r'Divide numerator and denominator of ordinary softmax by $e^m$ to obtain the stable form. For sigmoid, differentiate the reciprocal and collect the result as $\sigma(x)(1-\sigma(x))$. For tanh the derivative is $1-\tanh^2(x)$. For GELU the product rule gives $\Phi(x)+x\phi(x)$, where $\phi$ is the standard Gaussian density.',
      numeric='At zero, sigmoid is 0.5 with derivative 0.25; tanh is zero with derivative one. ReLU(-2)=0 and LeakyReLU(-2)=-0.2 with alpha=0.1. For logits [1000,1000], subtract 1000 to get [0,0], giving probabilities [0.5,0.5] without overflow.',
      code='''import math
def softmax(z):
    m=max(z); e=[math.exp(v-m) for v in z]
    return [v/sum(e) for v in e]
assert softmax([1000.,1000.])==[.5,.5]
assert max(0.,-2.)==0.
assert abs(max(.1*-2.,-2.)+.2)<1e-12''',
      numpy='''import numpy as np
from scipy.special import expit, ndtr
x=np.array([-2.,0.,2.])
np.testing.assert_allclose(expit(x)+expit(-x),1.)
gelu=x*ndtr(x)
assert gelu[0]<0 and gelu[1]==0 and gelu[2]>1.9
z=np.array([[1000.,1000.],[0.,1.]])
e=np.exp(z-z.max(axis=1,keepdims=True)); p=e/e.sum(axis=1,keepdims=True)
np.testing.assert_allclose(p.sum(axis=1),1.)''',
      framework='SciPy provides stable expit and softmax routines. PyTorch nn.GELU and nn.LeakyReLU are hidden-layer modules; use BCEWithLogitsLoss or CrossEntropyLoss on logits when those losses already include the required stable normalization.\n\n```python\nfrom scipy.special import softmax\nimport numpy as np\nnp.testing.assert_allclose(softmax([1000.,1000.]),[.5,.5])\n```',
      output='The checks verify normalization, symmetry of sigmoid and the small negative GELU response. GELU is not a hard nonnegative gate. Softmax sums to one along the selected class axis, not across unrelated examples.',
      visual='hidden score -> ReLU / tanh / GELU -> representation\nclass logits -> stable softmax across classes -> probabilities',
      practical='Inspect activation and gradient distributions during debugging. Select softmax dimensions explicitly, and avoid an extra probability transformation before a logits-based loss.',
      assumptions='The softmax group contains mutually exclusive outcomes. Logits are finite. Leaky ReLU slope is fixed; framework conventions at nonsmooth points must be documented.',
      advantages='ReLU is inexpensive, tanh is bounded and centered, GELU supplies a smooth gate, and stable softmax provides normalized comparisons across a finite category set.',
      limits='No activation prevents all optimization failures. Softmax confidence does not establish calibration; saturated sigmoids can produce tiny derivatives.',
      mistakes='Do not use softmax for independent multilabel outputs, normalize across the batch, or assume the derivative at a ReLU kink is an ordinary derivative.',
      compare='A linear output suits unconstrained regression; sigmoid suits independent binary outcomes. ReLU and GELU are generally representation choices rather than final categorical probability models.',
      exercise='Add the same constant to every softmax logit. Answer: probabilities remain unchanged because the common exponential factor cancels. Test both a moderate constant and 1000 using the stable implementation.',
      problem='Compute the diagonal softmax derivative. Answer: differentiating a normalized exponential gives p_j(1-p_j); the off-diagonal derivative is -p_j p_k, demonstrating coupling between classes.',
      quiz='Can exact GELU output a negative value? A: yes; B: no. Answer A. A negative input multiplied by a positive Gaussian cumulative probability remains negative.',
      project='Create an activation comparison notebook plotting values and local slopes over [-6,6]. Include an extreme-logit stability test and a two-row softmax axis test. Explain which plots concern hidden representations and which concern output probabilities.',
      interview='Why subtract the maximum logit? Answer: ratios stay unchanged while the largest exponent becomes one. Why can ReLU units stop learning? Answer: persistently negative inputs have zero local slope.',
      summary='Activation choice changes representation and gradient flow. Stable output normalization and an appropriate loss are as important as hidden-layer choice.',
      refs=[('Keras activations','https://keras.io/api/layers/activations/'),('SciPy softmax','https://docs.scipy.org/doc/scipy/reference/generated/scipy.special.softmax.html')])

    author('deep-learning','loss-functions',
      title='Loss functions: likelihoods, reductions and stable logits',
      intro='A loss translates a prediction error into an optimization objective. Selecting it defines which errors the learner emphasizes. We derive squared error and cross entropy from simple probability models, then verify stable logits-based evaluation.',
      objective='derive MSE and categorical cross entropy, select correct target encodings and diagnose reduction or broadcasting errors.',
      why='Accuracy is discontinuous with respect to model scores, so small useful score changes may leave it unchanged. A differentiable surrogate gives the optimizer a local signal while the evaluation metric measures task consequences.',
      use='An expensive missed fraud case may require weighted training and a separate decision threshold. A house-price error has a numeric magnitude. These objectives are different; choosing an inappropriate loss can optimize the wrong behavior even when the code runs.',
      intuition='A loss is a scoring rule for predictions. Squared error charges disproportionately for large residuals. Log loss charges for assigning low probability to the observed outcome. Reduction decides how individual charges become one training number.',
      theory='MSE corresponds to a Gaussian conditional model with fixed variance when its mean is predicted. Cross entropy corresponds to categorical negative log likelihood. Binary cross entropy treats one binary target, or independent binary targets in a multilabel task. A multiclass target is typically an integer class index; one-hot targets are a different supported interface in some frameworks. Mean reduction averages over specified elements, while sum reduction changes gradient scale with batch size. Padding tokens require masks and a denominator counting valid positions. Training loss and business metrics need not match numerically.',
      math=r'$L_{MSE}=n^{-1}\sum_i(\hat y_i-y_i)^2$. For a true class t, $L_{CE}=\log\sum_j e^{z_j}-z_t$. For one binary label, $L_{BCE}=\log(1+e^z)-yz$. Evaluate both log sums with stable log-sum-exp rather than naive exponentials.',
      symbols=r'n counts examples, $\hat y_i$ is a predicted numeric value, $y_i$ its target, z a logit or logit vector, j a class index and t the observed class. In BCE, y is 0 or 1. Natural logarithms measure log loss in nats.',
      derive=r'The Gaussian density has a negative log proportional to squared residual plus a constant when variance is fixed. For categorical probabilities, $-\log p_t$ and the softmax definition give $-z_t+\log\sum_j e^{z_j}$. Substituting sigmoid into binary log loss gives the softplus expression, avoiding explicit logarithms of rounded zero probabilities.',
      numeric='For numeric predictions [1,3] and targets [2,1], squared errors are [1,4] and MSE=2.5. Two equal class logits give CE=log(2), about 0.6931. A binary positive target at logit 1000 has a loss near zero using a stable implementation.',
      code='''import math
y=[2.,1.]; pred=[1.,3.]
mse=sum((a-b)**2 for a,b in zip(pred,y))/len(y)
assert mse==2.5
assert abs(math.log(2.)-.6931471805599453)<1e-12''',
      numpy='''import numpy as np
from scipy.special import logsumexp
z=np.array([[0.,0.],[1000.,-1000.]])
t=np.array([1,0]); loss=logsumexp(z,axis=1)-z[np.arange(2),t]
np.testing.assert_allclose(loss,[np.log(2),0])
bce=np.logaddexp(0.,1000.)-1000.
assert np.isfinite(bce) and bce==0.''',
      framework=optional_example('PyTorch CrossEntropyLoss consumes raw class logits and integer targets. Do not apply softmax first.','''import torch
z=torch.tensor([[0.,0.],[1000.,-1000.]])
y=torch.tensor([1,0],dtype=torch.long)
loss=torch.nn.CrossEntropyLoss(reduction='none')(z,y)
assert torch.allclose(loss,torch.tensor([.69314718,0.]))'''),
      output='The exact hand MSE and equal-logit CE agree with code. The extreme-logit case tests stability, not predictive skill. A tiny training loss can coexist with poor validation performance or miscalibrated confidence.',
      visual='scores + targets -> per-example loss -> mask / weights -> scalar reduction',
      practical='Assert target dtype, allowed labels, prediction shape and the intended averaging denominator. Log both optimization loss and relevant held-out decision metrics.',
      assumptions='The likelihood describes the target type. Fixed Gaussian variance motivates unweighted MSE; varying noise or asymmetric costs may require a different objective. Class weights alter the statistical target.',
      advantages='Smooth surrogate losses support gradient-based training and provide a consistent objective across batches when reductions are explicit.',
      limits='MSE is sensitive to extreme residuals. Cross entropy can reward overconfident fits to noisy labels. A lower surrogate loss does not guarantee improved utility at a fixed threshold.',
      mistakes='Passing probabilities to a logits loss, giving floating class indices, averaging padded positions, and broadcasting [n] targets against [n,1] outputs are common silent errors.',
      compare='MAE is less sensitive to large residuals but nonsmooth at zero. Huber blends quadratic and linear regimes. Focal loss changes the weighting of easy examples and requires careful tuning and evaluation.',
      exercise='Compare sum and mean reduction on a duplicated batch. Answer: the sum doubles and the mean remains unchanged; gradients follow the same scaling when the duplicated examples have identical contributions.',
      problem='Differentiate MSE with respect to one prediction. Answer: the derivative is 2(prediction-target)/n. The factor two comes from the square and the denominator from averaging.',
      quiz='Should softmax precede CrossEntropyLoss on raw class scores? A: yes; B: no. Answer B. The loss already computes stable log normalization; applying softmax changes the intended logits objective.',
      project='Build a loss-debugging worksheet with binary, multiclass, multilabel and regression tensors. Deliver shape assertions, stable extreme-input tests, masked sequence reduction and numerical gradient checks on smooth cases.',
      interview='Why can loss improve while accuracy stays constant? Answer: correct-class probabilities can change without crossing a decision boundary. What does reduction control? Answer: how individual terms and their gradients are combined.',
      summary='Match loss to target semantics, derive its likelihood meaning and control numerical stability, masks and reductions explicitly.',
      refs=[('PyTorch loss functions','https://docs.pytorch.org/docs/stable/nn.html#loss-functions'),('SciPy logsumexp','https://docs.scipy.org/doc/scipy/reference/generated/scipy.special.logsumexp.html')])

    author('deep-learning','sgd-momentum-and-rmsprop',
      title='Gradient descent, SGD, momentum and RMSProp',
      intro='An optimizer converts derivatives into parameter updates. Full-batch gradient descent uses the whole training set; SGD uses sampled observations or minibatches. Momentum and RMSProp modify how gradient history affects future steps.',
      objective='compute sequential SGD, momentum and RMSProp updates and distinguish sampling noise from adaptive scaling.',
      why='A gradient points uphill locally, but the step length and direction history still need rules. Narrow curved valleys can make plain descent oscillate; gradients of different scales can make one global step size inefficient.',
      use='Training a neural classifier on a CPU may require many small batches because the whole dataset does not fit in memory. A stable optimizer permits useful progress under noisy gradients, but cannot repair mislabeled data or leakage.',
      intuition='SGD follows the latest slope. Momentum keeps a rolling velocity, smoothing persistent directions. RMSProp remembers recent squared slopes and divides by their typical magnitude, shrinking steps along coordinates with large recent gradients.',
      theory='A minibatch average is an unbiased full-data gradient estimate under uniform sampling and suitable independence assumptions, although its variance depends on batch construction. Momentum conventions differ: this lesson uses an unnormalized velocity accumulation. RMSProp maintains an exponential average of squared gradients. An epsilon protects the denominator but also affects updates for small gradients. These methods have state, so resumable training requires optimizer state as well as model weights. Shuffling correlated rows is not a substitute for a correct time-based evaluation split.',
      math=r'$\theta_{t+1}=\theta_t-\eta g_t$. Momentum uses $v_t=\beta v_{t-1}+g_t$ then subtracts $\eta v_t$. RMSProp uses $s_t=\rho s_{t-1}+(1-\rho)g_t^2$ then subtracts $\eta g_t/(\sqrt{s_t}+\epsilon)$ coordinatewise.',
      symbols=r'$\theta_t$ is the parameter vector before step t, $g_t$ the loss gradient, eta the learning rate, v accumulated velocity and s squared-gradient history. Beta and rho are decay factors between zero and one; epsilon is a positive numerical stabilizer.',
      derive=r'For a differentiable loss, the first-order change is approximately $g_t^T\Delta\theta$. Choosing $\Delta\theta=-\eta g_t$ makes it $-\eta\|g_t\|^2$, a local decrease for a sufficiently small step. Expanding the momentum recurrence shows older gradients weighted by powers of beta. Expanding RMSProp gives a weighted history of squared coordinate magnitudes.',
      numeric='For loss theta squared divided by two, theta=2 and eta=0.1, SGD gives 1.8 then 1.62. Momentum with beta=0.9 starts v=2, then v=0.9*2+1.8=3.6, producing theta=1.44 on step two. It moves farther because both gradients agree.',
      code='''theta=2.; v=0.; eta=.1
for _ in range(2):
    g=theta; v=.9*v+g; theta-=eta*v
assert abs(theta-1.44)<1e-12
plain=2.
for _ in range(2): plain-=.1*plain
assert abs(plain-1.62)<1e-12''',
      numpy='''import numpy as np
g=np.array([2.,.2]); s=np.zeros(2); rho=.9
s=rho*s+(1-rho)*g*g
step=.1*g/(np.sqrt(s)+1e-8)
np.testing.assert_allclose(s,[.4,.004])
np.testing.assert_allclose(step[0],step[1],rtol=2e-6)
assert np.isfinite(step).all()''',
      framework=optional_example('PyTorch SGD supports momentum; zero_grad clears the previous accumulated gradient before each new backward pass.','''import torch
p=torch.nn.Parameter(torch.tensor(2.))
opt=torch.optim.SGD([p],lr=.1,momentum=.9)
for _ in range(2):
    opt.zero_grad(); loss=p.square()/2; loss.backward(); opt.step()
assert torch.allclose(p.detach(),torch.tensor(1.44))'''),
      output='The two-step values expose momentum state and update ordering. RMSProp approximately equalizes these differently scaled initial gradients; epsilon prevents exact scale invariance.',
      visual='batch -> loss -> gradient -> optimizer state -> parameter update -> next batch',
      practical='Tune learning rate before adding complexity. Compare optimizers under a matched training budget, validation split and schedule. Save random-state and optimizer-state information when exact continuation matters.',
      assumptions='Local derivatives exist at the point or follow documented subgradient conventions. Sampling represents the intended objective. A local Taylor approximation does not justify arbitrarily large steps.',
      advantages='SGD has low state overhead; momentum exploits persistent directions; RMSProp adjusts coordinate scales using recent history.',
      limits='Momentum can overshoot after direction changes. Adaptive scaling introduces extra hyperparameters. No method guarantees a global optimum for general neural networks.',
      mistakes='Do not update a parameter before all simultaneous gradients are computed, reset optimizer state every batch, or confuse gradient accumulation with intentional larger-batch averaging.',
      compare='Full-batch descent has deterministic gradients for a fixed dataset but higher per-step cost. Adam combines first and second moment estimates with explicit bias correction.',
      exercise='Reverse the second gradient sign while retaining momentum state. Answer: with first velocity 2 and second gradient -1.8, the new velocity is zero for beta=0.9. Resetting state would instead move in the new direction immediately.',
      problem='For theta squared divided by two, when does plain descent converge? Answer: theta after a step is (1-eta)theta, so its magnitude contracts when the learning rate is strictly between zero and two; eta=2 oscillates without contraction.',
      quiz='Does RMSProp store only the latest raw gradient? A: yes; B: no. Answer B. It stores an exponentially weighted history of squared gradients for coordinate scaling.',
      project='Optimize a two-coordinate quadratic with different curvatures. Deliver loss trajectories for SGD, momentum and RMSProp, equal-budget comparisons and a learning-rate sweep. Report numerical convergence on this synthetic objective separately from model generalization.',
      interview='Why save optimizer state? Answer: velocities and squared-gradient averages determine the next update. Why can a large step increase loss? Answer: local linear reasoning neglects curvature over a large displacement.',
      summary='Gradients describe local sensitivity. Optimizers add step size, sampling and state; their conventions must be explicit and independently checked.',
      refs=[('PyTorch optimizers','https://docs.pytorch.org/docs/stable/optim.html'),('Deep Learning, optimization','https://www.deeplearningbook.org/contents/optimization.html')])

    author('deep-learning','adam-and-adamw',
      title='Adam and AdamW: moments, bias correction and weight decay',
      intro='Adam smooths gradients and their squares to form adaptive updates. AdamW separates weight decay from that adaptive gradient transformation. This distinction matters whenever the coordinate scaling is different across parameters.',
      objective='derive bias-corrected moments, calculate the first Adam step and distinguish L2 regularization from decoupled weight decay.',
      why='Initializing moving averages at zero makes their early values too small. Adam corrects this initialization effect. Decoupling decay prevents the strength of parameter shrinkage from being rescaled unpredictably by the adaptive denominator.',
      use='Transformer training commonly uses Adam-like optimizers. In a practical training recipe, learning rate, warmup, decay exclusions and checkpoint state are part of the algorithm; the optimizer name alone does not specify a reproducible experiment.',
      intuition='Keep one notebook for the recent direction and another for recent squared magnitudes. Correct both notebooks for their empty start, then take a direction step normalized by magnitude. AdamW separately shrinks the existing parameters.',
      theory='Moment estimates are exponential averages, not full sample statistics. Bias correction uses the update index, so restarting that index while retaining other state is inconsistent. AdamW applies decay separately from the loss gradient; L2 inside an adaptive optimizer generally yields a different update. Biases and normalization scales are often excluded from decay by a documented parameter-group policy. Epsilon placement and implementation details can differ across libraries. Adaptive methods are useful defaults, but learning-rate schedules and held-out measurements remain essential.',
      math=r'$m_t=\beta_1m_{t-1}+(1-\beta_1)g_t$, $v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2$. Correct with $\hat m_t=m_t/(1-\beta_1^t)$ and $\hat v_t=v_t/(1-\beta_2^t)$. AdamW updates $\theta_{t+1}=(1-\eta\lambda)\theta_t-\eta\hat m_t/(\sqrt{\hat v_t}+\epsilon)$.',
      symbols=r't starts at one for the first update; g is the gradient, m its first-moment history, v its uncentered second-moment history and hats mark bias-corrected estimates. Beta values are decay factors, eta is learning rate, lambda weight-decay strength and epsilon the denominator stabilizer. Squaring and division are coordinatewise.',
      derive=r'For a constant expected gradient, expanding the first recurrence gives expected m equal to the expected gradient times $1-\beta_1^t$. Division removes that initialization factor. The same argument applies to the expected squared gradient and v. Substituting a penalty gradient $\lambda\theta$ into g also changes m and v; direct multiplicative shrinkage does not, explaining the difference between coupled L2 and AdamW.',
      numeric='At first gradient g=2, beta1=0.9 and beta2=0.999, m=0.2 and v=0.004. Corrected values are 2 and 4. Ignoring tiny epsilon, the adaptive step with eta=0.1 is 0.1. Starting theta=1 with decay 0.1 gives theta about 0.89 rather than 0.9.',
      code='''import math
g=2.; m=.1*g; v=.001*g*g
mh=m/(1-.9); vh=v/(1-.999)
theta=(1-.1*.1)*1.-.1*mh/(math.sqrt(vh)+1e-8)
assert abs(mh-2)<1e-12 and abs(vh-4)<1e-11
assert abs(theta-.89)<1e-8''',
      numpy='''import numpy as np
g=np.array([2.,-4.]); m=.1*g; v=.001*g*g
update=.1*(m/(1-.9))/(np.sqrt(v/(1-.999))+1e-8)
np.testing.assert_allclose(update,[.1,-.1],atol=1e-8)
assert not np.allclose(update,.1*g)''',
      framework=optional_example('Use AdamW explicitly and record parameter groups. This one-step CPU check follows the hand convention.','''import torch
p=torch.nn.Parameter(torch.tensor(1.,dtype=torch.float64))
opt=torch.optim.AdamW([p],lr=.1,betas=(.9,.999),eps=1e-8,weight_decay=.1)
p.grad=torch.tensor(2.,dtype=torch.float64); opt.step()
assert abs(p.item()-.89)<1e-8'''),
      output='The initial normalization makes different nonzero gradient magnitudes produce approximately equal step magnitudes, while preserving signs. This is not equivalent to discarding gradient magnitude forever; later state and epsilon affect the result.',
      visual='gradient -> first / second moments -> bias correction -> adaptive step\nparameter -> independent decay -----------------------> new parameter',
      practical='Checkpoint model, optimizer, schedule and step count together. Log group-specific decay and learning rate. Test one small update when migrating frameworks rather than assuming identical names imply identical numerics.',
      assumptions='Moment hyperparameters lie below one and start with zero state in this derivation. Gradients are finite. Epsilon is positive. The example uses a fixed supplied gradient rather than learning from a dataset.',
      advantages='Adam adapts coordinate scales and smooths noisy directions; AdamW gives a clearer independent decay control for adaptive training.',
      limits='Additional state increases memory. Adaptive normalization does not guarantee the best generalization or convergence for every objective. Decay and schedule still require validation.',
      mistakes='Forgetting bias correction, resetting t each epoch, conflating L2 with AdamW, or silently decaying every normalization parameter changes the intended training recipe.',
      compare='Momentum SGD stores one velocity and preserves raw gradient scale. RMSProp stores squared-gradient history without Adam-style first-moment bias correction. AdamW adds explicit decoupled shrinkage.',
      exercise='Set the supplied gradient to zero on a fresh AdamW parameter. Answer: the adaptive term is zero, but nonzero weight decay still multiplies the parameter by 1-eta*lambda. With old moment state, zero current gradient need not imply zero adaptive motion.',
      problem='What is m after two identical gradients of 2 with beta1=0.9? Answer: m1=0.2 and m2=0.38; dividing by 1-0.9 squared gives corrected m2=2.',
      quiz='Are L2 penalty and AdamW decay generally identical? A: yes; B: no. Answer B. Coupled penalties enter moment estimates and adaptive scaling, while AdamW applies separate parameter shrinkage.',
      project='Compare Adam and AdamW on a fixed small neural classifier. Deliver parameter groups, exact seed and split, train/validation curves, model norms and checkpoint-resume tests. Use measured results rather than promising one optimizer always wins.',
      interview='Why does the first Adam step resemble a sign step? Answer: corrected m is g and corrected v is g squared, so their ratio approximates sign(g). Why keep t? Answer: bias-correction factors depend on update count.',
      summary='Adam combines corrected moment estimates. AdamW decouples decay. Reproducibility requires the full state and update conventions, not just an optimizer name.',
      refs=[('Adam paper','https://arxiv.org/abs/1412.6980'),('Decoupled weight decay','https://arxiv.org/abs/1711.05101'),('PyTorch AdamW','https://docs.pytorch.org/docs/stable/generated/torch.optim.AdamW.html')])

    author('deep-learning','weight-initialization',
      title='Weight initialization: symmetry and variance propagation',
      intro='Initial weights determine the starting signal and gradient scales. Identical hidden units can remain indistinguishable, while poorly scaled random weights can make activations explode or vanish before learning begins.',
      objective='derive a fan-in variance rule, distinguish Xavier and He initialization and test layerwise signal scale.',
      why='An optimizer cannot reliably learn useful representations if every layer erases the signal or produces enormous values. Initialization aims to keep information and derivatives at workable scales while breaking symmetry between units.',
      use='When a deep classifier produces identical outputs for every input, examine its activations before changing the optimizer. An initialization check can identify a scaling problem before spending hours on training.',
      intuition='Each neuron adds many contributions. Increasing the number of inputs increases the variability of that sum, so each individual weight should usually become smaller as fan-in grows. ReLU then removes about half of a symmetric signal, motivating an extra variance factor.',
      theory='The derivation uses approximately independent, zero-mean weights and input components with common second moments. It is a design heuristic, not a guarantee for correlated real activations. Xavier balances input and output widths; He targets rectified layers using fan-in. Zero biases do not make random hidden weights symmetric. Initializing every hidden weight to zero does: units see the same values and receive matching gradients. A final output layer may have different task-specific initialization requirements. Normalization and residual paths modify signal propagation and must be considered together.',
      math=r'For $z=\sum_{j=1}^{d}w_jx_j$, the variance is approximately $d\operatorname{Var}(w)\operatorname{Var}(x)$ under the stated independence and zero-mean assumptions. Xavier normal uses $\operatorname{Var}(w)=2/(d+h)$; He normal uses $2/d$ for ReLU fan-in scaling.',
      symbols=r'd is fan-in, h fan-out, w a random weight, x an input component and z a preactivation. Var denotes variance. The He argument tracks the second moment after rectification; the ReLU output is not itself zero-mean, so variance and second moment must not be casually interchanged.',
      derive=r'Expand the variance of a sum: cross-covariance terms vanish under independence and zero means. Each product contributes the product of component variances. For a symmetric preactivation, ReLU keeps half its squared mass, so its second moment is half the preactivation second moment. Choosing weight variance 2/d approximately compensates that loss. Xavier instead balances forward and backward scaling across both widths.',
      numeric='With fan-in 100, unit input variance and weight variance 1, the preactivation variance is approximately 100. A He standard deviation sqrt(2/100), about 0.1414, gives preactivation variance about 2 and post-ReLU second moment about 1 under the approximation.',
      code='''import math
fan_in=100
std=math.sqrt(2/fan_in)
assert abs(std-.1414213562373095)<1e-12
pre_variance=fan_in*std**2
assert abs(pre_variance-2.)<1e-12
assert abs(.5*pre_variance-1.)<1e-12''',
      numpy='''import numpy as np
rng=np.random.default_rng(7)
W=rng.normal(0,np.sqrt(2/100),size=(100,2000))
assert abs(W.var()-.02)<.001
assert not np.array_equal(W[:,0],W[:,1])
X=rng.normal(size=(1000,100)); H=np.maximum(0,X@W)
assert .85 < np.mean(H**2) < 1.15''',
      framework=optional_example('PyTorch initialization operates in place. Linear stores fan-out by fan-in; its orientation matters when applying a custom initializer.','''import torch
layer=torch.nn.Linear(100,200)
torch.manual_seed(7)
torch.nn.init.kaiming_normal_(layer.weight,mode='fan_in',nonlinearity='relu')
torch.nn.init.zeros_(layer.bias)
assert layer.weight.shape==(200,100)
assert torch.count_nonzero(layer.bias)==0'''),
      output='The statistical check uses a fixed random seed and a deliberately broad tolerance. It tests approximate scale on synthetic Gaussian inputs; it does not prove stable propagation through every real network.',
      visual='fan-in contributions -> scaled random weights -> preactivation -> ReLU second moment',
      practical='Log layerwise activation second moments and gradient norms on a representative small batch. Check architecture conventions before manually overriding framework defaults.',
      assumptions='The simplified calculation neglects cross-correlations and uses symmetric preactivations. Real data, normalization, depth and activation choices can violate these assumptions.',
      advantages='Appropriate scaling is cheap and improves the starting numerical regime. Random differences allow hidden units to specialize.',
      limits='Initialization does not prevent overfitting, data leakage or all gradient problems. Finite samples and correlated activations can deviate substantially from the heuristic.',
      mistakes='Using unit variance for every width, applying a ReLU rule blindly to all activations, confusing variance with standard deviation and initializing all hidden weights identically are distinct errors.',
      compare='Xavier is a common starting point for approximately symmetric nonsaturating regimes; He targets rectifiers. Orthogonal initialization controls a different matrix property and is useful in some recurrent settings.',
      exercise='Increase fan-in from 100 to 400 under He normal. Answer: the standard deviation halves, from about 0.1414 to 0.0707, because it scales with the inverse square root of fan-in.',
      problem='Why do identical zero hidden weights fail to break symmetry? Answer: equal units produce equal activations and receive equal corresponding gradients, so gradient updates preserve their equality under identical connectivity.',
      quiz='Does zero bias alone make randomly weighted hidden units identical? A: yes; B: no. Answer B. Different random weight vectors already break symmetry even with equal zero biases.',
      project='Build a ten-layer synthetic signal propagation experiment using unit-scale, Xavier and He weights. Deliver layerwise second moments, gradient norms and a discussion of independence violations. Repeat several seeds rather than presenting one draw as a theorem.',
      interview='Why does width affect initialization? Answer: more summed contributions increase signal scale. Why distinguish second moment and variance after ReLU? Answer: rectification introduces a nonzero mean.',
      summary='Break hidden-unit symmetry and control signal scale. Fan-in rules follow approximate moment calculations whose assumptions should be visible.',
      refs=[('Xavier initialization paper','https://proceedings.mlr.press/v9/glorot10a.html'),('He initialization paper','https://arxiv.org/abs/1502.01852'),('PyTorch initialization','https://docs.pytorch.org/docs/stable/nn.init.html')])

    author('deep-learning','dropout-and-regularization',
      title='Dropout and regularization: training under controlled perturbation',
      intro='Regularization constrains how a model uses limited training evidence. Dropout randomly removes activations during training, while penalties and early stopping control learning in other ways. None substitutes for a correct validation split.',
      objective='derive inverted dropout scaling, distinguish training and inference behavior and design a fair regularization comparison.',
      why='A high-capacity model can fit accidental patterns. Perturbing intermediate representations discourages reliance on a single fragile activation, while parameter penalties or limited training reduce other forms of flexibility.',
      use='A text classifier with few labeled examples may memorize recurring identifiers. Dropout can help representations become less brittle, but removing leaked identifiers and validating across the appropriate time or group boundary come first.',
      intuition='Practice with randomly missing teammates so the remaining units cannot rely on one fixed partner. During evaluation all units participate. Inverted scaling makes the average training contribution match the evaluation contribution for a fixed input activation.',
      theory='A fresh Bernoulli mask is sampled during training. Inverted dropout divides kept activations by their keep probability, so inference uses the unmodified activations. The expectation statement is conditional on a fixed pre-dropout activation; it does not make the expected output of a nonlinear whole network equal to its deterministic output. L2 penalties add a weight cost, data augmentation changes observed inputs, and early stopping selects training duration using validation data. Standard dropout is disabled by evaluation mode, while special Monte Carlo uncertainty procedures deliberately keep it active and require a separate protocol.',
      math=r'Let $m_j\sim\operatorname{Bernoulli}(q)$ with keep probability $q=1-p$. Training uses $\tilde h_j=m_jh_j/q$. Then $E[\tilde h_j\mid h_j]=h_j$ and $\operatorname{Var}(\tilde h_j\mid h_j)=h_j^2(1-q)/q$. A separate L2 objective is $J=L+\lambda\|w\|^2/2$.',
      symbols=r'h is a fixed activation, m a zero/one mask, p the drop probability and q the keep probability. Tilde marks the perturbed value, E expectation and Var variance. L is task loss, w penalized weights and lambda the penalty strength. Require q positive; dropping every unit needs a separate convention.',
      derive=r'Because E[m]=q, dividing mh by q preserves h in expectation. Since $m^2=m$, the second moment is $h^2/q$; subtracting the squared mean gives the variance formula. Differentiating the separate half-squared L2 penalty adds $\lambda w$ to the loss gradient, which is distinct from dropout masking.',
      numeric='For h=4 and q=0.5, the perturbed activation is zero or eight with equal probability. Its mean is four and variance sixteen. At evaluation the activation is four. Increasing dropout does not reduce the conditional mean; it increases perturbation variance.',
      code='''h=4.; q=.5
possible=[0.*h/q,1.*h/q]
mean=sum(possible)/2
variance=sum((v-mean)**2 for v in possible)/2
assert possible==[0.,8.] and mean==4. and variance==16.''',
      numpy='''import numpy as np
rng=np.random.default_rng(11); h=np.full(100000,4.); q=.5
masked=(rng.random(h.shape)<q)*h/q
assert set(np.unique(masked))=={0.,8.}
assert abs(masked.mean()-4)<.05
np.testing.assert_allclose(h[:3],[4.,4.,4.])''',
      framework=optional_example('PyTorch modules switch behavior with train and eval. Evaluation mode and disabling gradient recording are separate controls.','''import torch
drop=torch.nn.Dropout(p=.5); x=torch.ones(100)
torch.manual_seed(11); drop.train(); y=drop(x)
assert set(y.tolist()) <= {0.,2.}
drop.eval()
with torch.no_grad(): z=drop(x)
assert torch.equal(z,x)'''),
      output='The exact two-outcome calculation and sampled average agree within sampling tolerance. The evaluation example is deterministic. These checks verify masking semantics, not a guarantee that dropout improves validation accuracy.',
      visual='training: activation -> random mask -> divide by keep probability\nevaluation: activation ---------------------> unchanged activation',
      practical='Tune dropout and penalty strength on validation data, record which layers are affected and preserve mode changes in inference code. Compare training curves under equal budgets and inspect both underfitting and overfitting.',
      assumptions='The simple moment calculation conditions on a fixed activation and uses an independent Bernoulli mask. Structured channel dropout or sequence masks have different dependence structures.',
      advantages='Dropout is inexpensive and introduces representation noise without collecting new data. Early stopping and penalties provide complementary controls.',
      limits='Too much masking can cause underfitting. Dropout may interact poorly with some normalization placements. Stochastic predictions are not automatically calibrated uncertainty estimates.',
      mistakes='Leaving training mode active in inference, scaling again at evaluation, calling eval equivalent to no_grad and tuning against the final test set invalidate common experiments.',
      compare='L2 constrains parameter magnitude; augmentation encodes input invariances; dropout perturbs hidden activity. Choose each according to the failure mode and verify its actual benefit.',
      exercise='Calculate the two possible values for h=3 and q=0.75. Answer: zero and four, with probabilities 0.25 and 0.75. Their mean is three; the variance is three.',
      problem='Does mean-preserving dropout preserve the whole network output? Answer: generally no. Nonlinear downstream transformations do not commute with expectation, so equal activation means do not imply equal expected predictions.',
      quiz='Should inverted dropout multiply activations by q at evaluation? A: yes; B: no. Answer B. Training already divided kept activations by q; standard evaluation uses the unmodified activation.',
      project='Train a small CPU classifier with three dropout rates and identical splits. Deliver mean and spread over several seeds, training/validation curves, an inference-mode test and a discussion of whether regularization actually helped.',
      interview='What does eval change? Answer: behavior of modules such as dropout and batch normalization. Does it disable autograd? Answer: no; gradient recording requires a separate context or tensor setting.',
      summary='Inverted dropout preserves individual activation means, changes their variance and switches off at standard evaluation. Validate regularization as an experiment rather than a universal improvement.',
      refs=[('Dropout paper','https://jmlr.org/papers/v15/srivastava14a.html'),('PyTorch Dropout','https://docs.pytorch.org/docs/stable/generated/torch.nn.Dropout.html')])

if __name__=='__main__': run()
