"""Authored normalization, framework and architecture labs."""
from advanced_authoring import author, optional_example

def run():
    author('deep-learning','batch-normalization-and-layer-normalization',
      title='Batch normalization and layer normalization: choose the axes',
      intro='Normalization layers transform intermediate activations using means and variances, followed by learned scales and shifts. Batch normalization and layer normalization differ mainly in which values share statistics. That difference changes behavior for small batches, sequences and inference.',
      objective='calculate normalization statistics, identify the normalized axes and explain training-versus-evaluation behavior.',
      why='Internal activation scales can vary during training. Normalization changes optimization geometry and can make some training recipes easier to tune. It does not guarantee Gaussian activations, independence or immunity to a poor learning rate.',
      use='A sequence model often needs per-token feature normalization independent of other requests in the batch. A convolutional classifier may instead estimate channel statistics over a batch and spatial positions. These are different statistical contracts.',
      intuition='Batch normalization compares a feature with that feature in other examples. Layer normalization compares the coordinates of one example or token with one another. Always circle the values used to calculate one mean before writing code.',
      theory='For row-batch matrices, a simplified BatchNorm uses statistics down each feature column; LayerNorm uses statistics across each row. Convolutional BatchNorm also includes spatial positions per channel. Training BatchNorm usually updates running statistics; evaluation uses those stored estimates. LayerNorm ordinarily computes current-sample statistics at both training and evaluation. Learned gamma and beta can restore or adjust scale and offset. Epsilon avoids division by zero. Framework running-variance estimators and update conventions can differ from the batch variance used in the forward calculation; document those distinctions when reproducing exact results.',
      math=r'$\mu=|S|^{-1}\sum_{i\in S}x_i$, $v=|S|^{-1}\sum_{i\in S}(x_i-\mu)^2$, and $y_i=\gamma_i(x_i-\mu)/\sqrt{v+\epsilon}+\beta_i$. The set S specifies the normalized axes and therefore the algorithm.',
      symbols=r'S is the collection of scalar values sharing statistics; its size is the normalization count. Mu is their mean, v the forward-pass population-style variance, epsilon a positive stabilizer, gamma a learned scale and beta a learned offset. Parameter sharing depends on the layer definition.',
      derive='Subtracting the group mean makes centered values sum to zero. Dividing by the square root of variance plus epsilon gives variance v/(v+epsilon), slightly below one when epsilon is positive. The learned affine transformation then changes the normalized scale and mean. This explains why a normalization layer need not output zero-mean unit-variance final values.',
      numeric='For a row [1,3], mean=2 and variance=1. With epsilon approaching zero, the normalized row is [-1,1]. With gamma=2 and beta=0.5, the output approaches [-1.5,2.5]. For matrix rows [1,3] and [5,7], column-wise means are [3,5], while row-wise means are [2,6].',
      code='''import math
x=[1.,3.]; mu=sum(x)/len(x); var=sum((v-mu)**2 for v in x)/len(x)
y=[2*(v-mu)/math.sqrt(var+1e-8)+.5 for v in x]
assert mu==2 and var==1
assert abs(y[0]+1.5)<1e-7 and abs(y[1]-2.5)<1e-7''',
      numpy='''import numpy as np
X=np.array([[1.,3.],[5.,7.]])
layer=(X-X.mean(axis=1,keepdims=True))/np.sqrt(X.var(axis=1,keepdims=True)+1e-8)
batch=(X-X.mean(axis=0,keepdims=True))/np.sqrt(X.var(axis=0,keepdims=True)+1e-8)
np.testing.assert_allclose(layer,[[-1,1],[-1,1]],atol=1e-7)
np.testing.assert_allclose(batch,[[-1,-1],[1,1]],atol=1e-7)''',
      framework=optional_example('PyTorch LayerNorm(2) normalizes the last dimension. BatchNorm1d(2) interprets two feature channels and maintains running state by default.','''import torch
x=torch.tensor([[1.,3.],[5.,7.]])
ln=torch.nn.LayerNorm(2); bn=torch.nn.BatchNorm1d(2)
assert torch.allclose(ln(x),torch.tensor([[-1.,1.],[-1.,1.]]),atol=1e-4)
bn.train(); _=bn(x); before=bn.running_mean.clone()
bn.eval(); _=bn(x)
assert torch.equal(before,bn.running_mean)'''),
      output='The two normalizations differ on the same matrix solely because of their statistics axes. The framework check also verifies that evaluation does not keep updating running means.',
      visual='choose axes -> group mean / variance -> center / scale -> learned affine output',
      practical='Specify tensor layout, statistics axes, epsilon and mode when saving or reproducing a model. Test inference on a single request as well as a batch. BatchNorm running state belongs in the checkpoint.',
      assumptions='The grouping is appropriate for the representation. Small or shifted batches can produce unreliable BatchNorm estimates. LayerNorm mixes features within a sample, so feature identity and last-dimension layout matter.',
      advantages='LayerNorm avoids cross-example dependence in its statistics. BatchNorm can work well in established convolutional training recipes and includes useful learned affine parameters.',
      limits='Normalization is not data preprocessing or a general distribution-shift fix. Training and serving differences can expose poor running statistics.',
      mistakes='Normalizing the batch axis accidentally, forgetting eval, assuming output variance is exactly one with epsilon, or omitting stored running state can change predictions.',
      compare='Input standardization fits statistics on training data before the model. GroupNorm and InstanceNorm choose other within-example groups; they are architectural alternatives rather than synonyms.',
      exercise='Set gamma to zero and beta to three. Answer: every output coordinate becomes three regardless of normalized input. This demonstrates the role of the learned affine parameters.',
      problem='What is normalized variance when v=1 and epsilon=0.25? Answer: 1/(1+0.25)=0.8 before the learned affine transformation, not exactly one.',
      quiz='Does ordinary LayerNorm require other examples in a serving batch? A: yes; B: no. Answer B. Its statistics are computed within the configured dimensions of each sample or token.',
      project='Compare batch and layer normalization on fixed synthetic tensors, including a constant row and shifted batch. Deliver axis diagrams, train/eval tests, running-state checks and a clear statement that this is a semantics lab rather than a benchmark.',
      interview='Why can BatchNorm change a prediction when batch composition changes in training? Answer: other rows change its normalization statistics. Why is epsilon needed? Answer: constant groups can have zero variance.',
      summary='Normalization is defined by its axes, statistics and mode. Follow centering with an explicit learned affine transformation and preserve required state.',
      refs=[('Batch normalization paper','https://arxiv.org/abs/1502.03167'),('Layer normalization paper','https://arxiv.org/abs/1607.06450'),('PyTorch normalization layers','https://docs.pytorch.org/docs/stable/nn.html#normalization-layers')])

    author('deep-learning','pytorch',
      title='PyTorch: tensors, autograd and a complete CPU training step',
      intro='PyTorch combines array operations with automatic differentiation and reusable model modules. A reliable training loop makes data shapes, gradient recording, optimizer state and evaluation mode explicit. We first reproduce the underlying calculation with NumPy so framework behavior has an independent reference.',
      objective='write a forward/loss/backward/update loop, reset accumulated gradients and verify a tiny model learns on CPU.',
      why='Manually differentiating every new architecture is error-prone. Autograd records tensor operations and computes vector-Jacobian products while modules organize parameters, buffers and reusable transformations.',
      use='A small regression training job is a useful first smoke test for a model pipeline. If a model cannot fit a simple linear synthetic relationship, investigate the loop before adding more data, layers or a GPU.',
      intuition='Tensors hold values; a computation graph records how values were made. The loss is the starting point of a backward traversal. An optimizer changes leaf parameters using the stored gradients, then the next iteration builds a new graph.',
      theory='Only appropriate floating or complex tensors can require gradients. Gradients accumulate into parameter grad fields, so zero_grad must be intentional. backward computes derivatives but does not change parameters; step updates parameters but does not create gradients. no_grad prevents graph recording for enclosed operations, while eval changes module behavior. Neither implies the other. A state_dict contains model parameters and persistent buffers, not the training recipe or fitted external preprocessing. Moving a model to a device must agree with input device and dtype. CPU is sufficient for this tiny lab; no CUDA installation is necessary.',
      math=r'Use $\hat y_i=wx_i+b$ and $L=n^{-1}\sum_i(\hat y_i-y_i)^2$. The gradients are $\partial L/\partial w=(2/n)\sum_i(\hat y_i-y_i)x_i$ and $\partial L/\partial b=(2/n)\sum_i(\hat y_i-y_i)$. These provide independent references for autograd.',
      symbols=r'x and y are training feature and target scalars, w and b learned parameters, n the number of rows, and L the mean squared loss. A batch tensor here has shape [n,1], including the target, so subtraction compares corresponding rows only.',
      derive='Apply the chain rule to each squared residual: differentiate the square, then the affine prediction. Average across rows. The optimizer subtracts a learning-rate multiple of those derivatives. Repeating this sequence changes parameters; retaining old gradient values without clearing them instead sums derivatives from multiple passes.',
      numeric='At w=0, b=0 with x=[0,1] and y=[1,3], predictions are zero, loss=5, weight gradient=-3 and bias gradient=-4. With learning rate 0.1, the new parameters are w=0.3 and b=0.4.',
      code='''x=[0.,1.]; y=[1.,3.]; w=0.; b=0.
r=[w*a+b-t for a,t in zip(x,y)]
loss=sum(v*v for v in r)/2
dw=sum(2*v*a for v,a in zip(r,x))/2; db=sum(2*v for v in r)/2
assert (loss,dw,db)==(5.,-3.,-4.)''',
      numpy='''import numpy as np
X=np.array([[0.],[1.]]); y=np.array([[1.],[3.]])
w=np.zeros((1,1)); b=np.zeros(1); r=X@w+b-y
dw=2*X.T@r/len(X); db=2*r.mean(axis=0)
w-=.1*dw; b-=.1*db
np.testing.assert_allclose(w,[[.3]]); np.testing.assert_allclose(b,[.4])''',
      framework=optional_example('Complete deterministic CPU training uses only the two explicitly synthetic rows. This is an optimization smoke test; held-out real-world performance is not claimed.','''import torch
torch.manual_seed(3)
x=torch.tensor([[0.],[1.]]); y=torch.tensor([[1.],[3.]])
model=torch.nn.Linear(1,1)
with torch.no_grad(): model.weight.zero_(); model.bias.zero_()
opt=torch.optim.SGD(model.parameters(),lr=.1)
for _ in range(400):
    model.train(); opt.zero_grad(set_to_none=True)
    loss=torch.nn.functional.mse_loss(model(x),y)
    loss.backward(); opt.step()
model.eval()
with torch.no_grad(): prediction=model(x)
assert torch.allclose(prediction,y,atol=1e-4)'''),
      output='The hand and NumPy checks agree on the first update. The optional framework loop checks repeated fitting rather than reporting a fabricated benchmark. Assertions and saved predictions should be inspected before scaling the experiment.',
      visual='tensor batch -> model -> scalar loss -> backward -> optimizer step\n                    evaluation: eval + no_grad -> predictions',
      practical='Overfit a tiny batch, check finite losses and gradients, then introduce a held-out split. Save feature schema, environment versions, random seed and training configuration alongside state_dict.',
      assumptions='The core model and data are small dense CPU tensors. This tutorial uses a differentiable squared loss and a stable step size for the chosen inputs.',
      advantages='Autograd reduces derivative bookkeeping while leaving normal Python control flow available. Modules expose trainable state and reusable layers.',
      limits='Autograd differentiates bugs faithfully. Numerical nondeterminism, device differences and omitted preprocessing can still prevent reproducibility.',
      mistakes='Using item before backpropagation detaches a scalar value, forgetting zero_grad accumulates gradients, and constructing optimizer parameter lists before replacing model modules can leave new parameters untrained.',
      compare='NumPy is a clear reference for arithmetic but does not provide built-in reverse-mode autograd. Keras offers a higher-level training interface and custom loops through its backend.',
      exercise='Call backward twice on newly computed equal losses without clearing gradients. Answer: stored gradients add. Verify a doubled gradient, then restore an explicit zero_grad before each intended update.',
      problem='Why must targets have shape [n,1] here? Answer: subtracting a target of shape [n] from predictions [n,1] can broadcast to [n,n], comparing each prediction with every target.',
      quiz='Does backward update weights by itself? A: yes; B: no. Answer B. It computes and accumulates gradients; the optimizer step applies the update rule.',
      project='Turn the optional loop into a reproducible CPU regression project. Deliver a training function, shape and gradient checks, saved model state, reload prediction equality and a README distinguishing the synthetic smoke test from held-out evaluation.',
      interview='How do eval and no_grad differ? Answer: module behavior versus graph recording. What belongs in a resumable checkpoint? Answer: model, optimizer, scheduler and step/random state plus external configuration.',
      summary='A training step has four distinct computations: prediction, loss, derivatives and update. Control accumulation, modes, shapes and saved state explicitly.',
      refs=[('PyTorch basics','https://docs.pytorch.org/tutorials/beginner/basics/intro.html'),('PyTorch autograd','https://docs.pytorch.org/docs/stable/notes/autograd.html')])

    author('deep-learning','tensorflow-and-keras',
      title='TensorFlow and Keras: model, loss and training contracts',
      intro='Keras supplies composable layers and a high-level training API; TensorFlow is one supported computational backend. The same model can also be trained with a custom differentiation loop. Knowing both interfaces helps distinguish framework convenience from the underlying learning algorithm.',
      objective='build a dense Keras model, align logits and labels and verify one TensorFlow gradient against hand calculation.',
      why='Standard training infrastructure repeats across models: batching, callbacks, metric tracking and validation. A high-level API reduces that repeated code while custom loops retain control for unusual objectives.',
      use='A tabular classifier prototype can use fit for fast iteration, then a custom loop when it needs a task-specific optimization step. Whichever interface is used, validation data and preprocessing must have an explicit ownership boundary.',
      intuition='A layer is a transformation with state. A model connects layers, compile chooses the training recipe, and fit repeatedly applies it. GradientTape is the lower-level notebook recording the operations needed to differentiate a scalar loss.',
      theory='Keras 3 can use different backends; set the intended backend before importing keras. This lesson explicitly selects TensorFlow. Build input shapes before inspecting weights, because layer parameters may be created lazily. Dense kernels use input-by-output orientation. from_logits must agree with whether the model output already includes sigmoid or softmax. fit can accept validation data, but choosing a random split may be wrong for grouped or chronological records. Metrics are observations, not necessarily the differentiable objective. TensorFlow graph compilation can improve throughput but introduces tracing and shape considerations absent from the simple eager lab.',
      math=r'For one dense unit, $z=xw+b$. Binary cross entropy from logits is $L=\log(1+e^z)-yz$, giving $\partial L/\partial w=(\sigma(z)-y)x$. An optimizer step subtracts the learning rate times this gradient.',
      symbols=r'x is one numeric input, w the kernel weight, b the bias, z the unbounded score, y a binary target and sigma the sigmoid function. L is one-example log loss. In batched training the framework reduction must specify which examples or elements are averaged.',
      derive='The dense layer performs the same affine operation as the earlier NumPy model. Differentiate log-sum-exp to obtain sigmoid, subtract the target term, then multiply by the derivative of the affine score with respect to its weight. GradientTape should reproduce this local chain-rule result.',
      numeric='For x=2, w=0, b=0 and y=1, the logit is zero, sigmoid=0.5 and loss=log(2). The weight gradient is -1 and bias gradient -0.5. At learning rate 0.1 the first update gives w=0.1 and b=0.05.',
      code='''import math
x=2.; w=0.; b=0.; y=1.
p=1/(1+math.exp(-(x*w+b)))
dw=(p-y)*x; db=p-y
assert (dw,db)==(-1.,-.5)
assert (w-.1*dw,b-.1*db)==(.1,.05)''',
      numpy='''import numpy as np
x=np.array([[2.]]); w=np.array([[0.]]); b=np.array([0.])
z=x@w+b; y=np.array([[1.]])
loss=np.logaddexp(0,z)-y*z
np.testing.assert_allclose(loss,[[np.log(2)]])
assert z.shape==y.shape==(1,1)''',
      framework=optional_example('Requires TensorFlow and Keras 3 in an isolated environment; no GPU is needed for these small tensors. The gradient assertion is an independent hand-calculation check.','''import os
os.environ['KERAS_BACKEND']='tensorflow'
import keras
import tensorflow as tf
model=keras.Sequential([keras.Input(shape=(1,)),keras.layers.Dense(1,kernel_initializer='zeros',bias_initializer='zeros')])
x=tf.constant([[2.]]); y=tf.constant([[1.]])
with tf.GradientTape() as tape:
    z=model(x,training=True)
    loss=tf.reduce_mean(tf.nn.sigmoid_cross_entropy_with_logits(labels=y,logits=z))
grads=tape.gradient(loss,model.trainable_variables)
tf.debugging.assert_near(grads[0],tf.constant([[-1.]]))
model.compile(optimizer=keras.optimizers.SGD(.1),loss=keras.losses.BinaryCrossentropy(from_logits=True))
model.train_on_batch(x,y)
tf.debugging.assert_near(model.layers[0].kernel,tf.constant([[.1]]))'''),
      output='The executed core verifies arithmetic and target shapes. The optional framework example checks automatic differentiation and one high-level update. TensorFlow execution is not asserted by merely compiling the Python source.',
      visual='Input -> Dense logits -> from_logits loss -> tape / fit -> optimizer',
      practical='Pin a tested environment, record the backend and specify input/target dtypes. Keep validation callbacks separate from the final test evaluation. Export preprocessing contracts together with the model.',
      assumptions='The selected Keras backend is TensorFlow and the labels are independent binary outcomes. The eager gradient lab contains no custom compiled graph or distributed training.',
      advantages='The high-level API provides batching and training utilities; custom loops expose the same mathematical machinery for specialized cases.',
      limits='Backend portability is not automatic for arbitrary TensorFlow-specific operations. Serialization and serving formats require explicit compatibility testing.',
      mistakes='Setting backend after imports, applying sigmoid while also claiming raw logits, changing shapes across traced calls unintentionally and treating training metrics as test estimates are common errors.',
      compare='PyTorch uses explicit training loops as a common starting point. Keras fit abstracts those steps, while GradientTape restores lower-level control; neither removes the need to understand the loss.',
      exercise='Change the target to zero and repeat the first gradient. Answer: weight gradient becomes +1 and bias gradient +0.5, so the update lowers the logit instead of raising it.',
      problem='How many parameters does Dense(3) have for four input features? Answer: the kernel contains 4*3=12 weights and the bias has three entries, totaling fifteen.',
      quiz='Does from_logits=True match a final raw Dense score? A: yes; B: no. Answer A. It tells the loss to perform the stable probability normalization internally.',
      project='Create matching NumPy and Keras one-layer models with copied weights. Deliver forward and gradient equality tests, a tiny training script, environment instructions and reload checks. Label all unexecuted optional runs in the README.',
      interview='Why do parameters sometimes appear only after building a model? Answer: dimensions are needed to allocate layer state. What does compile specify? Answer: optimizer, loss and training metrics, rather than performing learning immediately.',
      summary='Keras organizes models and training, TensorFlow computes tensor operations and gradients. Preserve shape, backend and logits contracts across both interfaces.',
      refs=[('Keras training guide','https://keras.io/guides/training_with_built_in_methods/'),('TensorFlow autodiff','https://www.tensorflow.org/guide/autodiff')])

    author('deep-learning','cnn',
      title='Convolutional neural networks: local filters and shared weights',
      intro='A convolutional network reuses a small learned filter across positions. This encodes locality and parameter sharing, making it useful for grids such as images. We calculate a complete small filter operation before discussing channels, padding and pooling.',
      objective='calculate a convolutional output, derive spatial dimensions and distinguish shared filters from dense connections.',
      why='A dense layer connected to every image pixel ignores spatial locality and can require many parameters. Reusing a local filter detects a pattern wherever it appears while keeping parameter count independent of image area.',
      use='An image quality classifier can detect local edges or textures before combining them into image-level evidence. Real deployment still needs checks for lighting changes, resolution changes and class-dependent errors.',
      intuition='Slide a stencil over the image, multiply corresponding entries and sum. One filter produces one response map. Several learned filters produce several channels, which subsequent layers combine into increasingly task-specific representations.',
      theory='Most deep-learning libraries implement cross-correlation, without reversing the filter; it is conventionally called convolution. Each output channel has a kernel spanning every input channel. Stride controls movement; padding controls borders; dilation spaces kernel positions. Pooling aggregates nearby responses without learned kernel weights. Translation equivariance is an architectural tendency under suitable conditions, not complete translation invariance: padding, strides, boundaries and pooling affect it. A classifier usually combines feature maps using pooling and a final prediction head. Data augmentation should reflect legitimate label-preserving transformations.',
      math=r'For a single valid one-dimensional filter, $y_i=\sum_{j=0}^{K-1}w_jx_{i+j}+b$. For spatial input length N, padding P, stride S and dilation D, output length is $\lfloor(N+2P-D(K-1)-1)/S\rfloor+1$.',
      symbols=r'x is the input sequence, w the shared filter, b one filter bias, i an output position and j a filter offset. K is kernel size; N,P,S,D describe input length, padding, stride and dilation. Apply the output-length formula independently to image height and width.',
      derive='A dilated kernel spans D(K-1)+1 input positions. After adding both padded borders, subtract that span to count how far the first position may move. Divide by stride, take the floor for complete placements and add the initial placement. The same weight vector appears in every local sum, establishing parameter sharing.',
      numeric='For input [1,2,3,4], filter [1,-1], zero bias and stride one, valid output is [-1,-1,-1]. With an RGB input, eight 3-by-3 filters have 8*(3*3*3+1)=224 parameters including biases, independent of image width and height.',
      code='''x=[1.,2.,3.,4.]; w=[1.,-1.]
y=[sum(w[j]*x[i+j] for j in range(len(w))) for i in range(len(x)-len(w)+1)]
assert y==[-1.,-1.,-1.]
assert 8*(3*3*3+1)==224''',
      numpy='''import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
x=np.array([1.,2.,3.,4.]); windows=sliding_window_view(x,2)
y=windows@np.array([1.,-1.])
np.testing.assert_allclose(y,[-1.,-1.,-1.])
assert (8+2*1-1*(3-1)-1)//2+1==4''',
      framework=optional_example('PyTorch Conv1d expects batch, channel and length axes. Set the weight explicitly to verify cross-correlation rather than relying on a random filter.','''import torch
conv=torch.nn.Conv1d(1,1,kernel_size=2,bias=False)
with torch.no_grad(): conv.weight.copy_(torch.tensor([[[1.,-1.]]]))
x=torch.tensor([[[1.,2.,3.,4.]]])
assert torch.equal(conv(x),torch.tensor([[[-1.,-1.,-1.]]]))'''),
      output='The filter reports neighboring differences; it does not identify an object or learn a useful image representation. The shape check demonstrates how stride changes the number of complete placements.',
      visual='image grid -> shared local kernels -> feature maps -> nonlinearity -> pooling -> head',
      practical='Assert channel layout and input normalization. Split by subject or acquisition source where images are correlated. Test border behavior and resize policy because these change what patterns the model sees.',
      assumptions='Local grid neighborhoods contain meaningful structure. Filter sharing across locations is appropriate. The core example uses valid padding, unit dilation and no trained parameters.',
      advantages='Local connectivity reduces parameter count and reuses pattern detectors across positions. Efficient libraries provide batched convolution kernels.',
      limits='Long-range relationships may require depth, dilation or attention. Small shifts can change strided outputs. Dataset shortcuts and acquisition artifacts remain possible.',
      mistakes='Mixing channel-first and channel-last layouts, assuming library filters are mathematically flipped, or claiming pooling guarantees all translation invariance causes incorrect reasoning.',
      compare='Dense layers make unrestricted connections but discard locality unless encoded in features. Attention connects positions through data-dependent weights rather than fixed local kernel placement.',
      exercise='Use filter [-1,1] instead. Answer: all three outputs become +1. This sign reversal is a quick check that input and kernel ordering are understood.',
      problem='Find output length for N=10,K=3,P=0,S=2,D=1. Answer: floor((10-3)/2)+1=4, corresponding to starts 0,2,4,6.',
      quiz='Does increasing image width increase the number of parameters in a fixed convolution layer? A: yes; B: no. Answer B. The same filters are reused, although activation size and computation increase.',
      project='Create synthetic stripe images with documented generation rules and train a small CPU CNN in the optional framework. Deliver group-safe splits, shape tests, a confusion matrix and failures under shifted brightness or stripe position. Report measured results only.',
      interview='What is the difference between a kernel and a feature map? Answer: learned local weights versus position-indexed responses. Why multiple input channels? Answer: each filter combines local evidence across all channels.',
      summary='CNNs combine locality, shared weights and hierarchical representations. Calculate output shapes and distinguish equivariance from blanket invariance claims.',
      refs=[('PyTorch Conv2d','https://docs.pytorch.org/docs/stable/generated/torch.nn.Conv2d.html'),('Deep Learning, convolutional networks','https://www.deeplearningbook.org/contents/convnets.html')])

    author('deep-learning','rnn',
      title='Recurrent neural networks: state, sequence order and gradients',
      intro='An RNN carries a hidden state from one sequence position to the next. The same transition parameters are reused at every step, giving the model a compact way to depend on ordered history. We unroll a short recurrence and examine why long-range gradients can become difficult.',
      objective='trace a recurrent state, distinguish time and batch axes and explain truncated backpropagation through time.',
      why='An unordered bag of values cannot distinguish sequences with identical elements in different orders. A recurrent state provides an order-sensitive representation whose parameter count need not grow with sequence length.',
      use='A sensor classifier may combine recent readings before predicting a machine state. Sequence boundaries, padding, chronological validation and hidden-state resets matter as much as the recurrent layer choice.',
      intuition='The hidden state is a running notebook. Each new input updates the notebook using the same writing rule. Later predictions read the resulting summary, whose fixed size limits how much detailed history can be retained.',
      theory='The hidden state depends on the previous state and current input. Unrolling the recurrence creates an ordinary computation graph with shared parameters, so backpropagation through time sums parameter contributions across positions. Repeated multiplication by transition Jacobians can shrink or amplify sensitivities, producing vanishing or exploding gradients. Gradient clipping limits update-driving gradient norms but does not restore lost long-range information. Truncated backpropagation detaches state at chunk boundaries: forward memory can continue while gradient credit assignment is shortened. Independent examples must not accidentally share state.',
      math=r'$h_t=\tanh(W_xx_t+W_hh_{t-1}+b)$, followed by output $z_t=W_oh_t+c$. A linearized scalar recurrence $h_t=ah_{t-1}+x_t$ has sensitivity $\partial h_T/\partial h_0=a^T$, illustrating repeated Jacobian products.',
      symbols=r't indexes sequence position, h hidden state, x current input, z output score and T final sequence length. The W matrices and b,c biases are shared across time. In the scalar illustration a is a fixed transition multiplier, not an exponentiated parameter name.',
      derive=r'Substitute the recurrence backward: $h_2=a(ah_0+x_1)+x_2=a^2h_0+ax_1+x_2$. Repeating substitution yields the a-to-the-T sensitivity. In a nonlinear RNN each step contributes a matrix Jacobian and an activation derivative, so long products can become poorly scaled.',
      numeric='For h0=0, a=0.5 and inputs [2,0,0], hidden states are [2,1,0.5] in the linearized illustration. Initial-state sensitivity after three steps is 0.125. Reversing the input order to [0,0,2] gives final state 2, proving order matters.',
      code='''def states(xs,a=.5):
    h=0.; out=[]
    for x in xs: h=a*h+x; out.append(h)
    return out
assert states([2.,0.,0.])==[2.,1.,.5]
assert states([0.,0.,2.])[-1]==2.
assert .5**3==.125''',
      numpy='''import numpy as np
X=np.array([[1.],[0.],[-1.]])
Wx=np.array([[1.]]); Wh=np.array([[.5]]); h=np.zeros(1)
out=[]
for x in X:
    h=np.tanh(x@Wx+h@Wh); out.append(h.copy())
assert np.array(out).shape==(3,1)
assert np.isfinite(out).all() and abs(out[0][0]-np.tanh(1))<1e-12''',
      framework=optional_example('PyTorch RNN can use batch_first so input is [batch,time,features]. The returned final state retains a layer/direction dimension.','''import torch
torch.manual_seed(2)
rnn=torch.nn.RNN(input_size=1,hidden_size=3,batch_first=True)
x=torch.tensor([[[1.],[0.],[-1.]]])
out,last=rnn(x)
assert out.shape==(1,3,3) and last.shape==(1,1,3)
assert torch.allclose(out[:,-1,:],last[0])'''),
      output='The scratch linear recurrence isolates memory decay; the NumPy example adds the tanh nonlinearity. They are related demonstrations, not claimed numerically identical models. The optional framework verifies layout and final-state semantics.',
      visual='x1 -> transition -> h1 -> transition -> h2 -> transition -> h3\n                         ^ x2                 ^ x3',
      practical='Document whether predictions use each step, the last valid step or a pooled sequence. Mask padding and reset independent sequences. Fit preprocessing and validation splits without using future observations.',
      assumptions='Sequence order and boundaries are known. The fixed hidden width is sufficient for the intended signal. The scalar gradient illustration omits tanh specifically to isolate repeated multiplication.',
      advantages='Parameter sharing supports variable sequence lengths and streaming state updates. Memory at inference can remain bounded for a fixed hidden size.',
      limits='Sequential dependencies limit within-sequence parallelism. Long-range information can be compressed away, and gradient products can become unstable.',
      mistakes='Taking the final padded position, carrying hidden state across shuffled unrelated examples, and believing clipping solves vanishing gradients lead to misleading results.',
      compare='LSTM and GRU add gates for more controlled state updates. Attention accesses selected earlier representations directly instead of relying solely on one fixed-size recurrent state.',
      exercise='Set a to one in the linear recurrence. Answer: the final state becomes the running sum and the initial-state sensitivity stays one, though this does not reproduce an unconstrained nonlinear RNN.',
      problem='What is initial-state sensitivity with a=2 after five steps? Answer: 2 to the fifth is 32, showing amplification rather than decay.',
      quiz='Does truncated backpropagation necessarily reset the forward hidden value? A: yes; B: no. Answer B. Detaching a state stops earlier gradient paths while retaining its numerical value.',
      project='Build a synthetic sequence-order classifier whose classes have identical value counts but different order. Deliver a bag-of-values baseline, recurrent model, padding tests and length-generalization evaluation. Clearly separate training lengths from evaluation lengths.',
      interview='Why do gradients add for shared transition weights? Answer: one parameter affects the loss through many time positions. Why reset state? Answer: independent sequences should not inherit each other\'s history.',
      summary='RNNs encode order through shared recurrent state. Unrolling explains their gradients, while repeated Jacobians explain important long-range limitations.',
      refs=[('Deep Learning, sequence models','https://www.deeplearningbook.org/contents/rnn.html'),('PyTorch RNN','https://docs.pytorch.org/docs/stable/generated/torch.nn.RNN.html')])

    author('deep-learning','lstm-and-gru',
      title='LSTM and GRU: gated memory updates',
      intro='Gated recurrent models control what is retained and what is replaced. LSTM separates a cell state from an exposed hidden state; GRU uses a smaller set of gates with one main hidden state. Both remain recurrent models rather than unlimited memory systems.',
      objective='calculate an LSTM cell update, interpret gates and compare LSTM/GRU state and parameter tradeoffs.',
      why='A simple recurrent transition repeatedly rewrites its whole state. Gates create paths that can retain information with fewer destructive transformations and let the model learn when to update it.',
      use='A sequence labeler may need to retain a cue across several uninformative tokens. Gated memory can help, but unknown vocabulary, padding errors and distribution shift can still dominate model quality.',
      intuition='An LSTM has a storage register with a forget knob, an input knob and an output knob. The knobs lie between zero and one. A GRU blends a candidate update with retained state using fewer separate controls.',
      theory='Sigmoid gates depend on the current input and previous hidden state. A tanh candidate supplies bounded new content. The LSTM cell contains an additive update, which can provide a less attenuated gradient path when forget gates stay near one. That is a local path argument, not a guarantee of remembering arbitrarily long sequences: gates also depend on state and other derivative paths exist. A GRU combines retention and update through an interpolation; libraries can differ in the placement of reset operations and naming conventions. Bidirectional models use future sequence context and are inappropriate for strict online prediction unless that context is available.',
      math=r'$c_t=f_t\odot c_{t-1}+i_t\odot g_t$ and $h_t=o_t\odot\tanh(c_t)$. Gates f,i,o come from sigmoids and candidate g from tanh. One common GRU convention is $h_t=(1-z_t)\odot h_{t-1}+z_t\odot\tilde h_t$; verify the framework\'s gate convention.',
      symbols=r'c is LSTM cell state, h hidden state, f forget gate, i input gate, o output gate and g candidate content. The symbol $\odot$ means elementwise multiplication. In the stated GRU convention z is update weight and tilde h candidate state. Every gate can vary by coordinate and time.',
      derive='Retain f times the previous cell and add i times the candidate; only then expose a gated tanh of the new cell. Holding gates and candidate fixed, the derivative of the cell with respect to its previous value is f. Across several such local retention paths the product of forget gates controls decay. GRU interpolation similarly trades retaining old state against adopting the candidate.',
      numeric='Let previous cell=2, forget=0.9, input=0.2, candidate=-0.5 and output=0.8. The new cell is 1.8-0.1=1.7 and hidden state is 0.8*tanh(1.7), about 0.7483. In the stated GRU convention, previous state 2, candidate -1 and z=0.25 yield 1.25.',
      code='''import math
c=.9*2.+.2*(-.5); h=.8*math.tanh(c)
assert abs(c-1.7)<1e-12 and .748<h<.749
gru=(1-.25)*2.+.25*(-1.)
assert gru==1.25''',
      numpy='''import numpy as np
c0=np.array([2.,-2.]); f=np.array([.9,1.]); i=np.array([.2,0.])
g=np.array([-.5,.7]); c=f*c0+i*g
np.testing.assert_allclose(c,[1.7,-2.])
assert .99**100 < .37
assert .999**100 > .90''',
      framework=optional_example('PyTorch LSTM returns both hidden and cell state; GRU returns hidden state only. Tensor layouts are asserted explicitly.','''import torch
x=torch.zeros(2,4,3)
lstm=torch.nn.LSTM(3,5,batch_first=True)
out,(h,c)=lstm(x)
assert out.shape==(2,4,5) and h.shape==c.shape==(1,2,5)
gru=torch.nn.GRU(3,5,batch_first=True)
gout,gh=gru(x)
assert gout.shape==(2,4,5) and gh.shape==(1,2,5)'''),
      output='The arithmetic shows how an input gate can add a small negative correction while retaining most of the old cell. The repeated-forget calculation shows that even near-one gates can attenuate information over long spans.',
      visual='previous cell -> forget multiply -> add gated candidate -> new cell\n                                                  -> tanh + output gate -> hidden',
      practical='Choose hidden size and sequence length using a compute budget. Compare LSTM and GRU against simpler lag or pooled baselines. Preserve both LSTM states when streaming and reset at actual sequence boundaries.',
      assumptions='Gate values lie within the intended range. The hand example treats already-computed gate values as inputs; a trained cell must learn their affine projections.',
      advantages='Additive memory paths and learned retention often improve recurrent learning over a plain tanh transition. GRU can reduce parameter and state overhead.',
      limits='Gating does not remove sequential computation or guarantee reliable long-range recall. Larger recurrent models may overfit small datasets.',
      mistakes='Confusing cell and hidden state, assuming all frameworks use the same update-gate convention, and using bidirectional future information in an online forecast cause subtle failures.',
      compare='Plain RNNs are simpler but lack gates. Transformers use attention-based access to earlier positions and have different memory and parallelization tradeoffs.',
      exercise='Set forget=1 and input=0. Answer: the cell value is retained exactly, while the hidden value can still change if the output gate changes. Cell and hidden state are not interchangeable.',
      problem='What is the retention factor after 100 steps with forget gate 0.99? Answer: about 0.366, showing that a gate near one is not equivalent to perfect retention.',
      quiz='Does an LSTM expose the entire cell state unchanged as its hidden output? A: yes; B: no. Answer B. The output gate multiplies tanh of the cell state.',
      project='Compare a plain RNN, GRU and LSTM on a synthetic delayed-cue task. Deliver identical splits, parameter counts, sequence-length stress tests and per-seed results. Do not infer universal architecture rankings from one synthetic task.',
      interview='Why can the cell help gradients? Answer: its additive retention path can have derivative near one. Why is this not a guarantee? Answer: gate products, alternate paths, optimization and data all matter.',
      summary='Gates implement learned retention and replacement. Track state definitions and framework conventions before comparing LSTM and GRU implementations.',
      refs=[('LSTM paper','https://www.bioinf.jku.at/publications/older/2604.pdf'),('PyTorch LSTM','https://docs.pytorch.org/docs/stable/generated/torch.nn.LSTM.html'),('PyTorch GRU','https://docs.pytorch.org/docs/stable/generated/torch.nn.GRU.html')])

    author('deep-learning','attention',
      title='Attention: queries, keys, values and masks',
      intro='Attention constructs an output by weighting a collection of value vectors. A query determines what information is requested, keys determine matching scores and values carry the information returned. We compute one exact weighted lookup before introducing masks and multiple queries.',
      objective='derive scaled dot-product attention, compute its output and enforce a causal or padding mask.',
      why='A fixed-size recurrent summary can become an information bottleneck. Attention lets each query retrieve a mixture of selected representations directly, rather than requiring all useful information to survive in one state.',
      use='A translation decoder can retrieve relevant source-word representations. In self-attention, every token can request information from other permitted tokens. Retrieval weights describe an internal computation, not necessarily a faithful explanation of a model decision.',
      intuition='A query is a search request, keys are index descriptions and values are stored payloads. Softmax turns matching scores into a distribution, and the answer is a weighted blend rather than a hard single-item selection.',
      theory='Queries and keys must have the same feature width for dot products; values may have a different width. Self-attention obtains Q,K,V from the same sequence, while cross-attention uses different query and source representations. Under approximately independent unit-variance query/key coordinates, dot-product variance grows with key width, motivating division by its square root. A mask excludes disallowed positions before normalization. Every query needs at least one legal key; an entirely masked row has no defined probability distribution. Multihead attention repeats learned projections to allow distinct matching patterns before combining outputs.',
      math=r'$A=\operatorname{softmax}(QK^T/\sqrt{d_k}+M)$ and $O=AV$. Softmax normalizes each query row over keys. The additive mask M is zero for allowed matches and negative infinity for excluded matches.',
      symbols=r'Q has one query per row, K one key per row and V one value per row. $d_k$ is query/key width. A contains nonnegative row-normalized weights; O contains retrieved output vectors. M has query-by-key shape. The superscript T transposes keys so each query compares with every key.',
      derive=r'Compute each query-key dot product, scale it by $1/\sqrt{d_k}$, add the mask and apply stable row-wise softmax. Multiplying A by V forms weighted sums. If q and k coordinates are independent with unit variance, each product has variance one and the sum of $d_k$ products has variance $d_k$; scaling approximately restores unit variance.',
      numeric='Take one scalar query q=1, keys [0,log(3)] and values [10,20]. The exponentiated scores are [1,3], so weights are [0.25,0.75] and output=17.5. If the second key is masked, the only allowed weight is one and output becomes 10.',
      code='''import math
scores=[0.,math.log(3.)]; e=[math.exp(s) for s in scores]
a=[v/sum(e) for v in e]; out=sum(w*v for w,v in zip(a,[10.,20.]))
assert abs(a[1]-.75)<1e-12 and abs(out-17.5)<1e-12''',
      numpy='''import numpy as np
Q=np.array([[1.]]); K=np.array([[0.],[np.log(3.)]]); V=np.array([[10.],[20.]])
s=Q@K.T; e=np.exp(s-s.max(axis=1,keepdims=True)); A=e/e.sum(axis=1,keepdims=True)
np.testing.assert_allclose(A@V,[[17.5]])
masked=np.array([[0.,-np.inf]]); e=np.exp(masked)
np.testing.assert_allclose(e/e.sum(axis=1,keepdims=True),[[1.,0.]])''',
      framework=optional_example('PyTorch scaled_dot_product_attention handles scaling internally. Use explicit additive masks when avoiding API-specific Boolean-mask conventions.','''import torch, math
q=torch.tensor([[[[1.]]]])
k=torch.tensor([[[[0.],[math.log(3.)]]]])
v=torch.tensor([[[[10.],[20.]]]])
out=torch.nn.functional.scaled_dot_product_attention(q,k,v,dropout_p=0.)
assert torch.allclose(out,torch.tensor([[[[17.5]]]]))'''),
      output='The output is a convex combination of the supplied value vectors for this single-head operation. Learned output projections and later residual layers can change that property for the full block.',
      visual='queries x keys -> scaled scores + mask -> row softmax -> weighted values',
      practical='Test masks with tiny hand-computable examples, including padding and causal boundaries. Inspect memory as sequence length grows: dense score storage scales with query count times key count.',
      assumptions='Every row has a legal key and logits are finite on legal positions. The variance heuristic assumes approximate independence; learned representations need not satisfy it exactly.',
      advantages='Attention offers content-dependent access across positions and parallel computation across queries. Cross-attention can combine distinct modalities or sequences.',
      limits='Dense attention can require quadratic storage and arithmetic in sequence length. Weights alone do not establish causal explanations or factual grounding.',
      mistakes='Applying a mask after softmax without renormalization, normalizing across the wrong axis, double scaling and permitting future tokens in a causal model break the intended computation.',
      compare='Hard nearest-neighbor retrieval selects items; soft attention forms differentiable mixtures. RNNs summarize sequentially; convolution uses fixed local neighborhoods.',
      exercise='Swap values while keeping keys fixed. Answer: weights stay [0.25,0.75] but output becomes 12.5. Matching and payload are distinct roles.',
      problem='For independent unit-variance coordinates and key width 64, what is unscaled score standard deviation? Answer: sqrt(64)=8; dividing by eight restores the approximate scale.',
      quiz='Does attention softmax normalize over feature coordinates? A: yes; B: no. Answer B. In this formulation each query normalizes over the available key positions.',
      project='Build a NumPy attention visualizer with two queries, padding and causal masks. Deliver exact weight tables, row-sum tests, an all-masked-row rejection and a memory calculation for growing sequence lengths.',
      interview='How do keys differ from values? Answer: keys determine matches; values determine the returned mixture. Why mask future tokens? Answer: an autoregressive prediction may only use information available at its position.',
      summary='Attention separates matching from payload, scales scores, applies legal-position masks and normalizes over keys. Shape and mask checks are essential.',
      refs=[('Attention Is All You Need','https://arxiv.org/abs/1706.03762'),('PyTorch scaled dot product attention','https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html')])

    author('deep-learning','transformers',
      title='Transformers: attention blocks, residual paths and sequence objectives',
      intro='A Transformer stacks attention and positionwise feedforward sublayers with residual connections and normalization. Position information and masks determine which sequence relationships the stack can represent. Encoder, decoder and encoder-decoder models share components but solve different prediction problems.',
      objective='trace a pre-normalized Transformer block, distinguish architecture families and calculate dense-attention scaling.',
      why='Attention supplies content-dependent communication; a complete sequence model also needs local feature transformation, stable depth and order information. The Transformer block combines these components into a reusable architecture.',
      use='An encoder can support text classification, a decoder can generate continuations, and an encoder-decoder model can transform a source sequence into a target sequence. Architecture choice follows available context and supervision rather than model popularity.',
      intuition='Attention lets positions exchange messages. A feedforward network edits each position\'s received representation. Residual paths preserve a route for the old representation, while normalization controls the inputs to each transformation.',
      theory='In a pre-normalized block, normalize before each sublayer and add its output back to the residual stream. A feedforward network applies the same two affine transformations and nonlinearity independently at each position. Multihead attention uses distinct projections and combines their outputs. Without position-dependent inputs or mechanisms, ordinary self-attention cannot inherently identify sequence order beyond masks. Positional embeddings, relative biases and rotary mechanisms are different solutions. Encoder attention typically sees the full source; decoder self-attention is causal; encoder-decoder architectures add cross-attention. Exact normalization, position and feedforward choices vary across models.',
      math=r'$U=X+\operatorname{Attention}(\operatorname{LN}(X))$ and $Y=U+\operatorname{FFN}(\operatorname{LN}(U))$ describe a simplified pre-normalized block. The positionwise network is $\operatorname{FFN}(h)=W_2\phi(W_1h+b_1)+b_2$. Dense attention forms an $L\times L$ score matrix per head.',
      symbols=r'X is a sequence of residual vectors, U the intermediate stream and Y the block output. LN is layer normalization, phi a nonlinear activation and W,b learned feedforward parameters. L is sequence length. All residual additions require matching feature dimensions; the displayed FFN uses column-vector notation for one position.',
      derive='Start with a normalized view of the residual stream, compute attention and add the result to the original stream. Normalize that updated stream, apply the same feedforward transformation at every position and add again. Pairwise query-key comparisons require L times L scores, so doubling sequence length quadruples their count, holding heads and width fixed.',
      numeric='With sequence length four and one attention head, there are sixteen dense scores. At length eight there are sixty-four. A causal mask permits 4+3+2+1=10 positions at length four, although a naive dense implementation may still allocate all sixteen scores.',
      code='''L=4
dense=L*L; causal=sum(range(1,L+1))
assert dense==16 and causal==10
assert (2*L)**2==4*dense
x=[1.,2.]; update=[.1,-.2]
assert [a+b for a,b in zip(x,update)]==[1.1,1.8]''',
      numpy='''import numpy as np
L=4; allowed=np.tril(np.ones((L,L),dtype=bool))
assert allowed.sum()==10 and not allowed[0,1]
X=np.arange(12,dtype=float).reshape(4,3)
mu=X.mean(axis=-1,keepdims=True); var=X.var(axis=-1,keepdims=True)
N=(X-mu)/np.sqrt(var+1e-5)
assert N.shape==X.shape
np.testing.assert_allclose(N.mean(axis=-1),0.,atol=1e-12)''',
      framework=optional_example('PyTorch TransformerEncoderLayer can demonstrate a pre-normalized block. This untrained block has no positional embeddings unless you provide them separately.','''import torch
torch.manual_seed(1)
block=torch.nn.TransformerEncoderLayer(d_model=8,nhead=2,dim_feedforward=16,dropout=0.,batch_first=True,norm_first=True)
block.eval(); x=torch.zeros(2,4,8)
with torch.no_grad(): y=block(x)
assert y.shape==(2,4,8) and torch.isfinite(y).all()'''),
      output='The core checks validate mask structure and scaling, while the optional block verifies tensor shape and finite values. No pretrained language knowledge is present in randomly initialized weights.',
      visual='tokens + position -> [norm -> attention -> residual -> norm -> FFN -> residual] x depth -> head',
      practical='Specify causal and padding masks, position conventions and normalization placement. Use small sequence lengths for CPU experimentation. Pretraining useful large models requires substantially more data and compute than this architecture lab.',
      assumptions='Residual widths agree and attention masks reflect the intended information access. Synthetic tensors test mechanics rather than language understanding.',
      advantages='Attention enables flexible cross-position communication; shared positionwise networks and residual structure make deep stacks reusable across tasks.',
      limits='Dense attention costs grow quickly with context length. Architecture capacity does not guarantee factuality, calibration or safe generation.',
      mistakes='Omitting position information, leaking future tokens, confusing encoder output with generated text and interpreting random-block outputs as learned embeddings are serious conceptual errors.',
      compare='RNNs process recurrent state sequentially, CNNs emphasize local neighborhoods and Transformers use attention-based communication. Efficient attention variants change implementation or connectivity tradeoffs rather than removing every scaling limit.',
      exercise='Count legal causal scores at length eight. Answer: 8*9/2=36. Explain separately whether the chosen implementation stores a dense 64-entry matrix.',
      problem='Does a residual addition double the feature width? Answer: no. It adds corresponding coordinates, so width stays fixed; concatenation would be a different operation.',
      quiz='Does an encoder-only random Transformer automatically generate meaningful continuations? A: yes; B: no. Answer B. Meaningful generation requires a suitable objective, output head, decoding process and trained parameters.',
      project='Implement a tiny character-level causal model as an optional CPU exercise with an explicitly provided short corpus. Deliver train/validation token splits, shift/mask tests, loss curves and generated samples labeled as toy outputs rather than useful language-model performance.',
      interview='What distinguishes pre-norm from post-norm? Answer: normalization placement relative to the residual addition. Why does length dominate attention memory? Answer: each query can compare with every key.',
      summary='A Transformer is more than attention: residuals, normalization, position, feedforward layers, masks and training objective jointly define the model.',
      refs=[('Attention Is All You Need','https://arxiv.org/abs/1706.03762'),('PyTorch TransformerEncoderLayer','https://docs.pytorch.org/docs/stable/generated/torch.nn.TransformerEncoderLayer.html')])

if __name__=='__main__': run()
