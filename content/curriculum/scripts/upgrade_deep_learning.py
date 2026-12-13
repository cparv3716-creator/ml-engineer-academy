"""Fourteen inspected deep-learning publications beyond the completed reference/pilot."""
from upgrade_pilot import augment
from upgrade_python_foundations import profile

PROFILES={
'deep-learning-artificial-neurons-and-perceptrons':profile(
 'A perceptron draws a linear decision boundary and moves it when a labeled example is on the wrong side. Its raw score is not a probability.',
 'Compute a weighted sum plus bias, then multiply by the signed label. The demonstrated rule counts zero signed margin as a mistake. A mistake shifts weights toward the input for a positive label or away for a negative label. Train through repeated passes without resetting state; inseparable data require a stopping budget.',
 'At input [2,1], zero weights/bias produce score and signed margin zero. With positive label and step 0.5, weight increments are [1,0.5] and bias increment 0.5. New score is 2*1+1*0.5+0.5=3. The next visit to this same row makes no update because its margin is positive.',
 'Repeat the update with label minus one from the original zero state. Hint 1: multiply every increment by the signed label. Hint 2: recompute the signed margin after updating. Worked solution: weights [-1,-0.5], bias -0.5, score minus three and signed margin plus three. This is a correct negative-class prediction, not a negative probability.',
 'Do not encode labels zero/one in this signed-margin update without adapting it. A hard threshold lacks useful ordinary derivatives for standard backpropagation. Zero-error convergence needs the stated separability assumptions.',
 'Why is the initial zero score updated in this implementation?',['Its signed margin satisfies the nonpositive mistake rule.','It already predicts probability one.','The input is missing.'],0,'The code explicitly includes the boundary in y*z<=0; other tie conventions must be stated.'),
'deep-learning-sigmoid-tanh-relu-leaky-relu-gelu-and-softmax':profile(
 'Activation functions change what combinations of features a network can represent. Softmax instead compares a collection of output scores to produce a coupled probability vector.',
 'Sigmoid and tanh saturate, reducing local derivatives in their tails. ReLU keeps positive inputs and discards negative ones; its kink needs a framework convention. Leaky ReLU retains a chosen negative slope. GELU uses a Gaussian-CDF weighting. Stable softmax shifts all logits equally before exponentiation.',
 'At zero sigmoid gives 0.5 and slope 0.25, while tanh gives zero and slope one. For minus two, ReLU gives zero and alpha=0.1 leaky ReLU gives minus 0.2. Equal logits [1000,1000] shift to [0,0], exponents [1,1], normalized [0.5,0.5].',
 'Change logits to [0,log(3)] and add one thousand to both. Hint 1: exponential ratios are one to three. Hint 2: the shared shift cancels. Worked solution: both vectors produce [0.25,0.75] with stable evaluation. Do not compare this across libraries without matching the axis and finite-input policy.',
 'Do not apply softmax before a loss expecting raw logits. Softmax output coordinates share a denominator, so changing one score changes other probabilities. ReLU has no ordinary derivative at zero.',
 'What happens to softmax after adding a common finite constant to every logit?',['The probabilities remain unchanged.','Every probability increases by the constant.','Normalization is no longer possible.'],0,'The common exponential factor cancels from numerator and denominator.'),
'deep-learning-loss-functions':profile(
 'A loss translates prediction mistakes into an optimization signal. Its units, target type and reduction determine what gradients mean.',
 'Squared loss treats numeric distances as meaningful. Categorical cross entropy scores the assigned probability of one class, while independent binary outputs address a different multilabel structure. Mean versus sum reduction changes gradient scale. Masked sequence losses must count valid positions rather than padding.',
 'Predictions [1,3] versus targets [2,1] give residuals [-1,2], squares [1,4], summed loss five and mean 2.5. Equal binary-class logits assign probability one-half to either class, giving cross entropy log two. Duplicating the batch preserves mean 2.5 but doubles sum five to ten.',
 'Add a padding position with an arbitrary prediction. Hint 1: exclude its contribution using the mask. Hint 2: also exclude it from the mean denominator. Worked solution: with two valid errors one/four and one padded cell, valid mean remains 5/2, not 5/3. Keep target shape/dtype consistent with the selected framework loss.',
 'A mean-over-elements loss can scale differently from a mean-over-examples loss. Do not double-normalize logits or treat a training objective as numerically equal to a business metric.',
 'Why does duplicating an identical batch leave mean loss unchanged?',['Both loss sum and contributing element count double.','Each original error becomes zero.','Autograd divides by model size.'],0,'The same per-element contributions are averaged over twice as many elements.'),
'deep-learning-adam-and-adamw':profile(
 'Adam keeps a smoothed direction and squared-gradient scale. AdamW separately shrinks parameters, so weight decay is not simply another gradient passed through adaptive scaling.',
 'The first/second exponential moments start at zero and need update-index bias correction. Epsilon stabilizes the denominator. Decoupled decay acts on the parameter separately from the normalized gradient step. Reusing moment state while restarting the time counter changes the algorithm.',
 'First gradient two gives first moment 0.2, second moment 0.004. Correcting by 0.1 and 0.001 yields two and four. Gradient step is about 0.1; decay factor is 0.99, so parameter one becomes about 0.89. Without decay it would be about 0.9.',
 'Use zero gradient on fresh zero-moment state. Hint 1: corrected moments stay zero. Hint 2: retain the decay factor. Worked solution: with lr=0.1,decay=0.1 and parameter one, new parameter is 0.99. With old nonzero moments, zero current gradient can still produce adaptive motion; specify the optimizer state in the experiment.',
 'Do not equate a gradient tensor containing zero with absent gradient handling in every optimizer. Specify epsilon placement, parameter groups and update count when reproducing a framework step.',
 'What distinguishes AdamW decay from L2 added to an adaptive loss gradient?',['Decay shrinks the parameter separately from adaptive gradient normalization.','AdamW has no moment state.','The learning rate disappears.'],0,'Adaptive scaling of an L2 gradient generally gives a different update than a separate parameter shrink.'),
'deep-learning-weight-initialization':profile(
 'Initialization sets the scale and diversity of signals before learning. Many input contributions add together, so weight scale should account for how many terms enter a neuron.',
 'The variance argument assumes approximately independent zero-mean weights and inputs with suitable moments. Under symmetric preactivations, ReLU keeps about half the second moment. He scaling balances that loss using fan-in. The second-moment statement is not the same as post-ReLU variance because ReLU output need not have zero mean.',
 'At fan-in one hundred, weight variance 2/100=0.02 gives standard deviation sqrt(0.02), about 0.141421. Approximate preactivation variance is 100*0.02=2; post-ReLU second moment is about one. Fan-in four hundred gives standard deviation sqrt(0.005), about 0.070711.',
 'Quadruple fan-in while preserving approximate signal scale. Hint 1: divide the weight variance by four. Hint 2: standard deviation is a square root. Worked solution: variance 0.005, standard deviation half the original. Test dimensions when applying an initializer; Linear weights are stored output-by-input in PyTorch.',
 'Zero hidden weights preserve symmetry between otherwise identical units. Zero biases alone do not erase diversity from random hidden weights. Treat variance propagation as an approximation, not proof for correlated real activations.',
 'Why does standard deviation halve when fan-in quadruples under He scaling?',['It scales as the inverse square root of fan-in.','Every neuron loses half its parameters.','The input variance must become zero.'],0,'Weight variance is proportional to one over fan-in; taking its square root produces the stated change.'),
'deep-learning-dropout-and-regularization':profile(
 'Dropout perturbs hidden representations during training. Inverted dropout rescales surviving activations so their conditional expectation stays at the original activation.',
 'A Bernoulli keep mask is sampled with probability q. Dividing a kept activation by q balances the zeroed cases in expectation. This statement is local to a fixed pre-dropout activation; passing it through later nonlinearities does not preserve the entire network’s expected output. Standard evaluation disables dropout.',
 'For h=4,q=0.5, outputs zero/eight each occur with probability one-half. Mean is four and variance sixteen. For h=3,q=0.75, outputs zero/four occur with probabilities 0.25/0.75, giving mean three and variance three. Their values are not equally likely in the second case.',
 'Calculate the second case with probability weights. Hint 1: use 0.25*0+0.75*4 for the mean. Hint 2: variance weights are the same probabilities. Worked solution: 0.25*(0-3)**2+0.75*(4-3)**2=3. An unweighted average of the two possible values would wrongly give two.',
 'eval and no_grad control different things: module behavior versus gradient recording. Keep/drop probabilities are complements and easy to swap. q must be positive for this inverted scaling formula.',
 'For keep probability 0.75, why is averaging zero and four equally wrong?',['Their probabilities are 0.25 and 0.75, not equal.','Dropout cannot return zero.','The activation must always equal four.'],0,'Expectation weights each possible value by its actual probability.'),
'deep-learning-batch-normalization-and-layer-normalization':profile(
 'Normalization needs an answer to “which values are compared together?” Batch normalization and layer normalization choose different axes and therefore react differently to other batch members.',
 'For a row-batch matrix, simplified BatchNorm computes per-feature statistics down rows, while LayerNorm computes across each row’s feature coordinates. Epsilon prevents zero-denominator singularities. Learned gamma/beta then restore adjustable scale/offset. BatchNorm’s running-state evaluation differs from its training forward statistics.',
 'Rows [1,3],[5,7] give column means [3,5] but row means [2,6]. Within the first row, deviations [-1,1] and variance one normalize near [-1,1]. Gamma two and beta 0.5 give near [-1.5,2.5], with tiny epsilon effects retained in code.',
 'Set gamma zero and beta three. Hint 1: multiplication removes every normalized coordinate. Hint 2: offset applies afterward. Worked solution: all outputs become three. Then compare changing a different row: it can affect training BatchNorm statistics, while ordinary rowwise LayerNorm of the first row is unchanged.',
 'Do not promise exact unit variance when epsilon is nonzero or confuse forward batch variance with framework running-variance update conventions. eval does not itself disable autograd.',
 'Which statistics does LayerNorm(2) use on the first row in this example?',['That row’s two feature values.','All rows’ first feature only.','Previously fitted dataset labels.'],0,'The normalized last dimension contains the two coordinates of each row independently.'),
'deep-learning-pytorch':profile(
 'Autograd records a computation so backward can calculate derivatives. The optimizer is a separate mechanism that uses those derivatives to change parameters.',
 'Training deliberately clears accumulated gradients, runs a forward pass, evaluates a scalar loss, calls backward, then steps the optimizer. eval changes module behavior; no_grad changes graph recording. Neither implies the other. A state_dict omits external preprocessing and the complete training recipe.',
 'At zero slope/bias, inputs [0,1] predict [0,0] against [1,3]. Residuals [-1,-3] give MSE five. Weight gradient is (2*(-1)*0+2*(-3)*1)/2=-3; bias gradient is (2*(-1)+2*(-3))/2=-4. Step 0.1 gives slope 0.3,bias 0.4 and predictions [0.4,0.7].',
 'Call backward on a fresh equal loss twice without zeroing. Hint 1: parameter.grad is an accumulator. Hint 2: recompute the graph rather than reusing a freed graph unintentionally. Worked solution: first stored gradients [-3,-4] become [-6,-8]. Clear gradients before each intended ordinary update; accumulation is useful only when its scaling is deliberate.',
 'backward does not update weights and step does not compute missing derivatives. Match tensor device/dtype to the model. The optional CPU framework block is syntax-checked here, not claimed executed.',
 'What changes parameters in the demonstrated training sequence?',['optimizer.step using existing gradients.','Calling eval alone.','Reading loss.item alone.'],0,'Backward populates derivatives; the optimizer applies its update rule afterward.'),
'deep-learning-tensorflow-and-keras':profile(
 'Keras layers express the model; TensorFlow’s gradient tape differentiates the recorded computation. A logits-aware loss connects the output score with the intended classification target.',
 'Set the intended Keras backend before importing it. Dense parameters may be built lazily from input shape. The binary loss here consumes raw logits and applies stable sigmoid-cross-entropy internally. A manual GradientTape derivative and a compiled train_on_batch step serve different roles.',
 'Input two and zero weight/bias give logit zero, positive probability 0.5 and target one. Binary-logit derivative is p-y=-0.5. Weight gradient multiplies by input two to give minus one; bias gradient is minus 0.5. At step 0.1 parameters become 0.1/0.05 and the new logit is 0.25.',
 'Switch target to zero from the same initial parameters. Hint 1: probability stays 0.5 before the update. Hint 2: p-y becomes positive. Worked solution: gradients one/0.5, new parameters -0.1/-0.05, new logit -0.25. The direction reverses; neither scenario changes weights until an update is applied.',
 'from_logits must match the model output. Do not apply sigmoid twice. The optional TensorFlow/Keras block requires those packages and is not recorded as executed by the core example runner.',
 'Why does the positive target produce a negative initial logit gradient?',['p-y=0.5-1=-0.5, so a descent update raises the logit.','The target is missing.','The bias gradient must always be zero.'],0,'Subtracting a negative gradient increases the score toward a higher positive-class probability.'),
'deep-learning-cnn':profile(
 'A convolutional filter reuses the same small weighted pattern across spatial positions. Sharing parameters makes it different from assigning a separate weight to every image location.',
 'Deep-learning “convolution” usually computes cross-correlation without flipping the filter. Valid windows fit entirely within the input. Stride, padding and dilation control output locations; channel dimensions determine how many kernel weights contribute. Pooling aggregates locally without learned filter weights.',
 'Input [1,2,3,4] with [1,-1] gives windows [1,2],[2,3],[3,4]. Dot products are 1-2,2-3,3-4, all minus one. Eight RGB 3-by-3 filters each need twenty-seven weights and one bias, totaling 8*28=224, independent of image width.',
 'Reverse the filter signs. Hint 1: recompute one window by hand. Hint 2: linearity reverses every output. Worked solution: filter [-1,1] produces [1,1,1]. At stride two only starts zero and two fit this input; distinguish output sampling from changing the kernel.',
 'Do not reverse the kernel while comparing with a cross-correlation framework call. Assert batch/channel/length ordering. Translation equivariance is affected by boundaries/stride and is not universal invariance.',
 'Why do all three outputs equal minus one?',['The same adjacent-difference filter sees a unit rise at every window.','The filter was trained to predict a class.','The input is a probability distribution.'],0,'The shared kernel computes current value minus next value; every neighboring increment is one.'),
'deep-learning-rnn':profile(
 'A recurrent state is a running summary whose next value depends on both the old summary and the next observation. The same parameters are reused at each position.',
 'Unrolling creates a repeated computation graph; parameter gradients add across uses. A linearized recurrence makes memory decay visible, while a real RNN may add nonlinearities and more dimensions. Repeated state sensitivities can vanish or explode. Clipping limits gradient magnitude, not lost information.',
 'With retention 0.5, initial state zero and inputs [2,0,0], states are two,one,0.5. Reversing inputs gives zero,zero,two. Initial-state sensitivity after three steps is 0.5 cubed=0.125. These values illustrate the linear recurrence, not the randomly initialized tanh framework layer.',
 'Set retention to one. Hint 1: write the recurrence at each input. Hint 2: every earlier contribution is retained without decay in this linear example. Worked solution: [2,0,0] yields [2,2,2] and initial-state sensitivity one. This does not prove long-range gradients stay intact in a nonlinear trained RNN.',
 'Reset state between independent examples. Truncated backprop detaches gradient history even when forward state is carried. Result shape conventions retain layer/direction axes for final hidden state.',
 'Why does reversing the sequence change the final state?',['Earlier inputs are repeatedly multiplied by retention before the final position.','Every RNN sorts input values.','The bias is retrained during inference.'],0,'The recurrence weights contributions by their position in the sequence; order is part of the computation.'),
'deep-learning-lstm-and-gru':profile(
 'Gates let a recurrent unit choose what to retain, add and expose. LSTM’s cell memory and visible hidden state are related but distinct quantities.',
 'The cell update adds retained old content and gated candidate content. A local direct derivative through the cell is the forget gate when other dependencies are held fixed; this does not include all paths through state-dependent gates. GRU update-gate naming and interpolation conventions must be matched before comparing libraries.',
 'Old cell two, forget 0.9,input gate 0.2,candidate -0.5 give 1.8-0.1=1.7. Output gate 0.8 multiplies tanh(1.7), giving about 0.7483. Under the lesson’s GRU convention, (1-0.25)*2+0.25*(-1)=1.25.',
 'Choose forget one and input gate zero. Hint 1: calculate the cell before hidden state. Hint 2: output gate can still change. Worked solution: cell remains two; hidden is output_gate*tanh(2), so changing output gate changes hidden without changing retained cell. State this distinction rather than using one variable for both.',
 'Do not mix opposite update-gate conventions between equations and framework code. Bidirectional encoders use future context and cannot be treated as strict online predictors without that context.',
 'Does retained cell content force an unchanged hidden output?',['No; the output gate can change exposure of that content.','Yes; cell and hidden are the same variable.','Only if all inputs are missing.'],0,'The LSTM separates cell storage from the gated tanh-transformed hidden representation.'),
'deep-learning-attention':profile(
 'Attention separates matching from payload: a query matches keys, then the resulting weights combine values. A large matching weight says where information is read, not necessarily why a final decision is correct.',
 'Queries/keys share a dot-product width; values can have a different width. Softmax normalizes scores per query after masks exclude illegal keys. Dividing by square root of key width controls score scale under approximate unit-variance assumptions. An entirely masked row has no valid normalized distribution.',
 'Scalar query one and keys [0,log3] give scores [0,log3], exponents [1,3], weights [0.25,0.75]. Values [10,20] combine to 2.5+15=17.5. Swapping only values gives five+7.5=12.5 while weights stay fixed. Masking the second key leaves output ten.',
 'Mask both keys and define the response. Hint 1: there is no legal weight vector summing to one over zero positions. Hint 2: do not accept accidental NaNs as a feature. Worked solution: validate at least one legal key or apply a deliberately defined fallback. Separately swap values to verify matching and aggregation are distinct operations.',
 'Boolean mask meanings differ across APIs; an explicit additive mask can make the exclusion convention clearer. Disable attention dropout explicitly for deterministic evaluation where the API requires it. Attention weights alone are not a causal explanation.',
 'Why do weights stay fixed when only values are swapped?',['The scores depend on queries and keys, not the payload values in this fixture.','Softmax ignores all input.','The output is always the arithmetic mean.'],0,'Matching is already determined before the values are combined.'),
'deep-learning-transformers':profile(
 'A Transformer block combines information across positions with attention, then transforms each position’s representation with a shared feedforward network. Residual paths preserve a direct route through each sublayer.',
 'In the shown pre-normalized architecture, normalize before a sublayer and add its output back to the residual stream. Feedforward operates positionwise. Position information must be supplied deliberately; an untrained encoder block with zero inputs is a shape check, not a language model. Causal masks constrain access, not automatically dense-memory allocation.',
 'Length four gives sixteen dense attention scores and ten causal legal entries, from row counts one,two,three,four. Length eight gives sixty-four dense scores but thirty-six legal causal entries. A residual vector [1,2] plus update [0.1,-0.2] gives [1.1,1.8].',
 'Double length from four to eight. Hint 1: square length for dense scores. Hint 2: use L*(L+1)/2 for causal legal pairs. Worked solution: dense sixteen becomes sixty-four; legal ten becomes thirty-six. A naive masked dense implementation may still store sixty-four entries, so distinguish arithmetic legality from actual memory behavior.',
 'Do not claim attention alone supplies sequence position. norm_first, positional mechanisms and feedforward choices vary across architectures. Framework shape assertions do not establish trained language ability.',
 'Why can a causal mask allow thirty-six scores while an implementation allocates sixty-four?',['A dense matrix can store masked entries too.','The mask increases sequence length.','Causal attention uses no keys.'],0,'Masking constrains contributions; dense storage need not omit disallowed cells.')
}

MATH={
'deep-learning-artificial-neurons-and-perceptrons':[(r'z=w^Tx+b,\quad m=yz','x is input, w weights, b bias, y signed label equal to minus one or plus one, z score and m signed margin.'),(r'm\le0\Longrightarrow w\leftarrow w+\eta yx,\quad b\leftarrow b+\eta y','eta is positive update size; this implementation treats a zero margin as a mistake.'),(r'w=(0,0)^T+0.5(1)(2,1)^T=(1,0.5)^T','Apply the two feature increments from the original state.'),(r'b=0.5,\quad z=1(2)+0.5(1)+0.5=3','Add the bias increment and recompute; score three is not a probability.')],
'deep-learning-sigmoid-tanh-relu-leaky-relu-gelu-and-softmax':[(r'\sigma(z)=(1+e^{-z})^{-1}','sigma maps scalar logit z to a sigmoid output.'),(r'\sigma\prime(z)=e^{-z}(1+e^{-z})^{-2}=\sigma(z)(1-\sigma(z))','Differentiate the reciprocal using the chain rule and then factor in terms of the sigmoid output.'),(r'\sigma(0)=1/2,\quad\sigma\prime(0)=1/4','Evaluate the nonsaturated zero-logit case.'),(r'p_i=\frac{e^{z_i-m}}{\sum_j e^{z_j-m}},\quad m=\max_j z_j','For finite logits, factor out their common e^m to obtain stable normalized probabilities.')],
'deep-learning-loss-functions':[(r'L_{\mathrm{sum}}=\sum_{i=1}^n(\widehat y_i-y_i)^2','n is contributing numeric target count, y targets and yhat predictions.'),(r'L_{\mathrm{sum}}=(-1)^2+2^2=5,\quad L_{\mathrm{mean}}=5/2=2.5','Evaluate the two independent residual contributions and normalize.'),(r'L_{\mathrm{class}}=-\log p_y=-\log(1/2)=\log2','For a separate class example, p_y is predicted probability of the true class y.'),(r'L_{\mathrm{masked}}=\frac{\sum_i m_i\ell_i}{\sum_i m_i}','m_i is one for a valid position and zero for padding; ell_i is its loss. The denominator must be positive.')],
'deep-learning-adam-and-adamw':[(r'm_1=0.9(0)+0.1(2)=0.2,\quad v_1=0.999(0)+0.001(2^2)=0.004','m and v are first/squared-gradient exponential moments initialized at zero; subscript one is the first update.'),(r'\widehat m_1=0.2/(1-0.9)=2,\quad\widehat v_1=0.004/(1-0.999)=4','Correct startup bias using the same update index.'),(r'\theta_1=(1-\eta\lambda)\theta_0-\eta\frac{\widehat m_1}{\sqrt{\widehat v_1}+\epsilon}','theta is the parameter, eta step size, lambda decoupled decay and epsilon positive denominator stabilizer.'),(r'\theta_1\approx0.99(1)-0.1(2/2)=0.89','Use eta=lambda=0.1 and ignore only the tiny epsilon for this rounded hand value.')],
'deep-learning-weight-initialization':[(r'z=\sum_{j=1}^d w_jx_j','d is fan-in; w_j random initial weights and x_j input coordinates.'),(r'\operatorname{Var}(z)\approx d\operatorname{Var}(w_j)E[x_j^2]','Under independent zero-mean weights and suitable input moments, cross terms vanish.'),(r'E[\operatorname{ReLU}(z)^2]\approx\tfrac12E[z^2]','For symmetric preactivations, rectification keeps half the second moment; this is not the output variance.'),(r'\operatorname{Var}(w_j)=2/d\Longrightarrow\mathrm{std}(w_j)=\sqrt{2/100}\approx0.141421','He fan-in scaling compensates for that rectification under the stated approximation.')],
'deep-learning-dropout-and-regularization':[(r'\widetilde h=Mh/q,\quad M\sim\operatorname{Bernoulli}(q),\quad0<q\le1','h is a fixed activation, q keep probability and M the random keep mask.'),(r'E[\widetilde h]=E[M]h/q=qh/q=h','Expectation weights the two mask outcomes by their actual probabilities.'),(r'\operatorname{Var}(\widetilde h)=h^2q(1-q)/q^2=h^2(1-q)/q','Scale the Bernoulli variance; this describes perturbation conditional on h.'),(r'h=3,\ q=0.75\Longrightarrow\operatorname{Var}(\widetilde h)=9(0.25)/0.75=3','The exercise has outcomes zero/four, not equally likely.')],
'deep-learning-batch-normalization-and-layer-normalization':[(r'\mu=(1+3)/2=2,\quad v=((1-2)^2+(3-2)^2)/2=1','Compute mean mu and population-style variance v over this row’s two normalized coordinates.'),(r'\widehat x_i=(x_i-\mu)/\sqrt{v+\epsilon}','epsilon is a small positive stabilizer; normalized values approach [-1,1] as epsilon tends to zero.'),(r'y_i=\gamma\widehat x_i+\beta','Learned gamma and beta adjust normalized scale and offset.'),(r'\gamma=2,\ \beta=0.5\Longrightarrow y\approx(-1.5,2.5)','Apply the affine parameters, retaining the epsilon approximation in the claim.')],
'deep-learning-pytorch':[(r'L=\tfrac12[(w(0)+b-1)^2+(w(1)+b-3)^2]','This half factor averages two squared errors; it is not an extra half-squared-error convention.'),(r'w=b=0\Longrightarrow L=(1+9)/2=5','Evaluate the two training residuals before differentiating.'),(r'\partial L/\partial w=[2(-1)(0)+2(-3)(1)]/2=-3','Weight sensitivity multiplies each residual by its own input.'),(r'\partial L/\partial b=[2(-1)+2(-3)]/2=-4','Bias sensitivity is one on both observations.'),(r'(w,b)_{\mathrm{new}}=(0,0)-0.1(-3,-4)=(0.3,0.4)','Use the same old parameters for both gradients and update together.')],
'deep-learning-tensorflow-and-keras':[(r'z=wx+b=0,\quad p=\sigma(z)=0.5','w=b=0, x=2; p is the positive-class probability before the update.'),(r'L(z,y)=\log(1+e^z)-yz','For finite scalar binary target y, this is the logit-space Bernoulli negative log likelihood; frameworks evaluate it stably.'),(r'\partial L/\partial z=\sigma(z)-y=0.5-1=-0.5','Differentiate the log-sum-exp term and linear target term.'),(r'\partial L/\partial w=-0.5(2)=-1,\quad\partial L/\partial b=-0.5','Apply local sensitivities x and one.'),(r'w_{\mathrm{new}}=0.1,\quad b_{\mathrm{new}}=0.05,\quad z_{\mathrm{new}}=0.25','Subtract gradients with eta=0.1 and recompute the new score.')],
'deep-learning-cnn':[(r'y_i=\sum_{j=0}^{k-1}w_jx_{i+j}+b','For valid stride-one cross-correlation, k is kernel length, w weights, b bias and i window start.'),(r'y_0=1(1)+(-1)(2)=-1','Calculate the first two-element window.'),(r'y_1=1(2)-3=-1,\quad y_2=1(3)-4=-1','Reuse the same weights at the other valid positions.'),(r'P=C_{\mathrm{out}}(C_{\mathrm{in}}k_hk_w+1)=8(3\cdot3\cdot3+1)=224','For the separate 2D RGB example, P counts weights plus one bias per output channel.')],
'deep-learning-rnn':[(r'h_t=ah_{t-1}+x_t,\quad h_0=0','This is a scalar linear teaching recurrence: a retention coefficient, x_t next input and h_t hidden state.'),(r'h_1=0.5(0)+2=2,\quad h_2=0.5(2)+0=1','Process the first two inputs in order.'),(r'h_3=0.5(1)+0=0.5','The early input is repeatedly attenuated.'),(r'\partial h_3/\partial h_0=a\cdot a\cdot a=0.125','Multiply local state sensitivities along the three recurrent edges; real nonlinear RNN Jacobians add further factors.')],
'deep-learning-lstm-and-gru':[(r'c_t=f_tc_{t-1}+i_tg_t','c is cell memory, f forget gate, i input gate and g candidate content in the scalar worked example.'),(r'c_t=0.9(2)+0.2(-0.5)=1.7','Retain old content and add the gated negative candidate.'),(r'h_t=o_t\tanh(c_t)=0.8\tanh(1.7)\approx0.748327','o is output gate and h visible hidden state; it differs from stored cell content.'),(r'h_t^{\mathrm{GRU}}=(1-z)h_{t-1}+z\widetilde h_t=0.75(2)+0.25(-1)=1.25','For the independent GRU convention here, z weights the new candidate; match conventions when using a library.')],
'deep-learning-attention':[(r's_j=q^Tk_j/\sqrt{d_k}','q and k_j are query/key vectors with shared width d_k; here d_k=1 and q=1, so scores are zero and log three.'),(r'a_j=e^{s_j}/\sum_r e^{s_r}\Longrightarrow a=(1,3)/4=(0.25,0.75)','a is the normalized matching-weight vector; use a maximum shift for general finite scores.'),(r'o=\sum_j a_jv_j=0.25(10)+0.75(20)=17.5','v_j are payload values and o the weighted output.'),(r'o_{\mathrm{swapped\ values}}=0.25(20)+0.75(10)=12.5','Change payload only; query/key matching weights remain the same.')],
'deep-learning-transformers':[(r'N_{\mathrm{dense}}=L^2','L is sequence length; a dense single-head score table has one query/key pair for each ordered position pair.'),(r'N_{\mathrm{causal}}=\sum_{t=1}^L t=L(L+1)/2','Position t can read itself and its t-1 predecessors.'),(r'L=4\Longrightarrow N_{\mathrm{dense}}=16,\quad N_{\mathrm{causal}}=10','Count storage-shaped pairs and permitted pairs separately.'),(r'L=8\Longrightarrow N_{\mathrm{dense}}=64,\quad N_{\mathrm{causal}}=36','Doubling length quadruples dense score entries; masking does not itself prove reduced storage.')]
}

REPLACEMENTS={
'deep-learning-artificial-neurons-and-perceptrons':'''input_values = [2.0, 1.0]
weights = [0.0, 0.0]
bias = 0.0
signed_label = 1.0
learning_rate = 0.5
score = sum(weight * value for weight, value in zip(weights, input_values)) + bias
signed_margin = signed_label * score
if signed_margin <= 0:
    updated_weights = []
    for weight, value in zip(weights, input_values):
        updated_weights.append(weight + learning_rate * signed_label * value)
    weights = updated_weights
    bias = bias + learning_rate * signed_label
new_score = sum(weight * value for weight, value in zip(weights, input_values)) + bias
assert weights == [1.0, 0.5] and bias == 0.5
assert new_score == 3.0''',
'deep-learning-cnn':'''input_values = [1.0, 2.0, 3.0, 4.0]
kernel = [1.0, -1.0]
outputs = []
valid_window_count = len(input_values) - len(kernel) + 1
for window_start in range(valid_window_count):
    window_score = 0.0
    for kernel_position in range(len(kernel)):
        input_position = window_start + kernel_position
        contribution = kernel[kernel_position] * input_values[input_position]
        window_score = window_score + contribution
    outputs.append(window_score)
assert outputs == [-1.0, -1.0, -1.0]
assert 8 * (3 * 3 * 3 + 1) == 224''',
'deep-learning-rnn':'''def states(input_sequence, retention=0.5):
    hidden_state = 0.0
    history = []
    for input_value in input_sequence:
        hidden_state = retention * hidden_state + input_value
        history.append(hidden_state)
    return history
assert states([2.0, 0.0, 0.0]) == [2.0, 1.0, 0.5]
assert states([0.0, 0.0, 2.0])[-1] == 2.0
assert 0.5 ** 3 == 0.125''',
'deep-learning-attention':'''import math
scores = [0.0, math.log(3.0)]
largest_score = max(scores)
unnormalized_weights = [math.exp(score - largest_score) for score in scores]
normalizer = sum(unnormalized_weights)
attention_weights = [weight / normalizer for weight in unnormalized_weights]
values = [10.0, 20.0]
output = 0.0
for attention_weight, value in zip(attention_weights, values):
    output = output + attention_weight * value
assert abs(attention_weights[1] - 0.75) < 1e-12
assert abs(output - 17.5) < 1e-12'''
}

if __name__=='__main__':
    for lid,activity in PROFILES.items():
        activity['derivation']=MATH[lid]
        if lid in REPLACEMENTS: activity['replacement']={0:REPLACEMENTS[lid]}
        augment(lid,activity,stage='deep-learning-14')
