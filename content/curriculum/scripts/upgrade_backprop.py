"""Reference lesson: explicitly derived backpropagation before gradient checking."""
from lesson_upgrade_tools import render_code,save_upgrade

ID='deep-learning-backpropagation-and-chain-rule'


def upgrade():
    forward,forward_code,forward_walk=render_code([
        ('input_value = 2.0','The single observed feature x is two. It is data, not a parameter we train.'),
        ('target_value = 4.0','The known target y is four; prediction quality is measured against this value.'),
        ('weight = 1.0','Initialize the trainable weight w to one. Changing it changes input sensitivity.'),
        ('bias = 0.0','Initialize the trainable bias b to zero. A bias shifts the score independently of the input.'),
        ('learning_rate = 0.1','Choose eta=0.1 as the step size. It is a hyperparameter, not a learned gradient.'),
        ('preactivation = weight * input_value + bias','Compute z=wx+b=2 using the old parameters. This is the affine part of the forward pass.'),
        ('prediction = preactivation','Use the identity activation a(z)=z for this regression example. The activation derivative is one.'),
        ('residual = prediction - target_value','Define e as prediction minus target, giving -2. Keeping this sign convention prevents reversed updates.'),
        ('loss = 0.5 * residual ** 2','Compute half-squared error: one half times four gives loss two.'),
        ('loss_wrt_prediction = residual','Differentiating one half times the squared residual gives dL/dp=e=-2.'),
        ('prediction_wrt_preactivation = 1.0','Identity activation contributes dp/dz=1. This factor changes with another activation.'),
        ('preactivation_wrt_weight = input_value','Holding input and bias fixed, dz/dw=x=2.'),
        ('preactivation_wrt_bias = 1.0','Adding bias changes the affine score one-for-one: dz/db=1.'),
        ('weight_gradient = loss_wrt_prediction * prediction_wrt_preactivation * preactivation_wrt_weight','Multiply local derivatives along the weight-to-loss path: -2 times one times two equals -4.'),
        ('bias_gradient = loss_wrt_prediction * prediction_wrt_preactivation * preactivation_wrt_bias','The bias path contributes -2 times one times one, giving -2.'),
        ('updated_weight = weight - learning_rate * weight_gradient','Subtract the learning-rate-scaled gradient computed at the old parameters: 1-0.1*(-4)=1.4.'),
        ('updated_bias = bias - learning_rate * bias_gradient','Update bias with the same old forward/backward pass: 0-0.1*(-2)=0.2.'),
        ('updated_prediction = updated_weight * input_value + updated_bias','Run a new forward pass after updating both parameters; prediction becomes three.'),
        ('updated_loss = 0.5 * (updated_prediction - target_value) ** 2','Measure the new error rather than assuming a gradient step always helps; loss is now 0.5.'),
        ('assert (preactivation, prediction, residual, loss) == (2.0, 2.0, -2.0, 2.0)','Check every initial intermediate against the hand-derived values.'),
        ('assert (weight_gradient, bias_gradient) == (-4.0, -2.0)','Check the analytical gradients, not a finite-difference approximation.'),
        ('assert abs(updated_prediction - 3.0) < 1e-12 and abs(updated_loss - 0.5) < 1e-12','Use a small tolerance for floating arithmetic and verify the new prediction and loss.'),
    ])
    training,training_code,training_walk=render_code([
        ('input_value, target_value = 2.0, 4.0','Use exactly the same x and y as the first complete block; there is no hidden notebook state.'),
        ('weight, bias = 1.0, 0.0','Start from the original parameters, not the already-updated ones.'),
        ('learning_rate = 0.1','Keep the step size fixed so the numerical trajectory is reproducible.'),
        ('loss_history = []','Allocate a list of observed pre-update losses, preserving their order.'),
        ('for training_step in range(8):','Perform eight complete forward/backward/update cycles. range excludes its stop value.'),
        ('    prediction = weight * input_value + bias','Recompute prediction with this iteration\'s current parameters.'),
        ('    residual = prediction - target_value','Use the same prediction-minus-target sign convention every iteration.'),
        ('    loss_history.append(0.5 * residual ** 2)','Save the actual loss before changing parameters; the first entry is two.'),
        ('    weight_gradient = residual * input_value','Apply the previously derived chain-rule formula e*x at the current point.'),
        ('    bias_gradient = residual','Apply the previously derived bias gradient e.'),
        ('    weight = weight - learning_rate * weight_gradient','Update weight only after both gradients have been calculated from the same residual.'),
        ('    bias = bias - learning_rate * bias_gradient','Use that stored bias gradient; do not recompute it after the weight update.'),
        ('final_prediction = weight * input_value + bias','After eight updates, compute a fresh final prediction: 3.9921875.'),
        ('assert loss_history[:3] == [2.0, 0.5, 0.125]','Check the first three pre-update losses against the hand trajectory.'),
        ('assert abs(final_prediction - 3.9921875) < 1e-12','Verify the final value without claiming this one-point fit generalizes.'),
    ])
    checking,checking_code,checking_walk=render_code([
        ('import numpy as np','Import numerical arrays for a two-coordinate independent derivative check.'),
        ('parameters = np.array([1.0, 0.0], dtype=float)','Store [w,b] in the same order throughout the check.'),
        ('def loss_at(candidate_parameters):','Define a scalar loss evaluated at a supplied parameter vector.'),
        ('    weight, bias = candidate_parameters','Unpack in [weight,bias] order; swapping them would check another function.'),
        ('    prediction = weight * 2.0 + bias','Run the original one-neuron forward rule at the candidate point.'),
        ('    return 0.5 * (prediction - 4.0) ** 2','Return exactly the same half-squared loss that was analytically differentiated.'),
        ('epsilon = 1e-5','Choose a small finite perturbation. Smaller is not always better because of roundoff.'),
        ('numerical_gradient = np.zeros(2)','Allocate one approximate derivative for each parameter.'),
        ('for parameter_index in range(2):','Perturb one coordinate at a time, holding the other fixed.'),
        ('    perturbation = np.zeros(2)','Create an initially zero displacement for this coordinate.'),
        ('    perturbation[parameter_index] = epsilon','Set only the chosen coordinate to epsilon.'),
        ('    upper_loss = loss_at(parameters + perturbation)','Evaluate L at the slightly larger coordinate, without updating the model.'),
        ('    lower_loss = loss_at(parameters - perturbation)','Evaluate L at the slightly smaller coordinate.'),
        ('    numerical_gradient[parameter_index] = (upper_loss - lower_loss) / (2.0 * epsilon)','Use a central finite difference; this approximates a derivative using two loss evaluations.'),
        ('analytical_gradient = np.array([-4.0, -2.0])','Use the already derived exact formulas at [1,0] as the independent reference.'),
        ('np.testing.assert_allclose(numerical_gradient, analytical_gradient, rtol=1e-8, atol=1e-8)','Check agreement within finite-precision tolerance, not exact symbolic equality.'),
    ])
    multilayer,multilayer_code,multilayer_walk=render_code([
        ('import numpy as np','Use NumPy for assertions while keeping the two-layer calculation scalar and visible.'),
        ('input_value, target_value = 2.0, 4.0','Reuse x=2,y=4 so additional layers do not change the learning target.'),
        ('hidden_weight, hidden_bias = 0.5, 0.5','Set the hidden affine transformation; its preactivation is 1.5.'),
        ('output_weight, output_bias = 2.0, 0.0','Set a linear output layer receiving the hidden activation.'),
        ('hidden_preactivation = hidden_weight * input_value + hidden_bias','Compute z1=0.5*2+0.5=1.5.'),
        ('hidden_activation = max(0.0, hidden_preactivation)','Apply ReLU; because z1 is positive, h=1.5 and its local derivative is one.'),
        ('prediction = output_weight * hidden_activation + output_bias','Compute p=2*1.5+0=3.'),
        ('prediction_gradient = prediction - target_value','Start reverse accumulation at dL/dp=3-4=-1.'),
        ('output_weight_gradient = prediction_gradient * hidden_activation','The output weight derivative is -1*1.5=-1.5.'),
        ('output_bias_gradient = prediction_gradient','The output bias derivative is -1 because dp/db2=1.'),
        ('hidden_activation_gradient = prediction_gradient * output_weight','Carry the sensitivity backward through the OLD output weight: -1*2=-2.'),
        ('relu_gradient = 1.0 if hidden_preactivation > 0.0 else 0.0','Choose the stated ReLU derivative away from zero; this example is not at its kink.'),
        ('hidden_preactivation_gradient = hidden_activation_gradient * relu_gradient','Multiply by the activation derivative, giving dL/dz1=-2.'),
        ('hidden_weight_gradient = hidden_preactivation_gradient * input_value','Continue to the hidden weight: -2*2=-4.'),
        ('hidden_bias_gradient = hidden_preactivation_gradient','Continue to hidden bias through its derivative one, giving -2.'),
        ('np.testing.assert_allclose([output_weight_gradient, output_bias_gradient, hidden_weight_gradient, hidden_bias_gradient], [-1.5, -1.0, -4.0, -2.0])','Verify all four gradients against the hand derivation before any updates occur.'),
    ])
    professional,professional_code,professional_walk=render_code([
        ('import numpy as np','Create the parameter vector used by the professional numerical-check interface.'),
        ('from scipy.optimize import check_grad','Import SciPy\'s independent forward-difference checker; it is not backpropagation.'),
        ('def loss(parameters):','Define the scalar function being checked.'),
        ('    weight, bias = parameters','Interpret the two coordinates consistently.'),
        ('    return 0.5 * (2.0 * weight + bias - 4.0) ** 2','Return the same known half-squared loss.'),
        ('def analytical_gradient(parameters):','Supply the chain-rule result, evaluated at an arbitrary current point.'),
        ('    weight, bias = parameters','Unpack the point where the derivative is requested.'),
        ('    residual = 2.0 * weight + bias - 4.0','Compute the current signed residual, not a hardcoded starting error.'),
        ('    return np.array([residual * 2.0, residual])','Return [dL/dw,dL/db] in parameter order.'),
        ('gradient_error = check_grad(loss, analytical_gradient, np.array([1.0, 0.0]))','Ask the checker for the norm of the difference between analytic and approximate gradients.'),
        ('assert gradient_error < 1e-5','Allow forward-difference truncation/roundoff; passing checks support this implementation only.'),
    ])
    autograd,autograd_code,autograd_walk=render_code([
        ('import torch','Requires an optional CPU PyTorch installation; no pretrained model or GPU is needed.'),
        ('weight = torch.tensor(1.0, dtype=torch.float64, requires_grad=True)','Create a leaf parameter and ask autograd to track operations involving it.'),
        ('bias = torch.tensor(0.0, dtype=torch.float64, requires_grad=True)','Create a separate trainable bias with the same precision.'),
        ('prediction = weight * 2.0 + bias','Build the same forward computation graph as the hand example.'),
        ('loss = 0.5 * (prediction - 4.0) ** 2','Build the scalar half-squared loss in that graph.'),
        ('loss.backward()','Run reverse-mode automatic differentiation, accumulating derivatives in leaf .grad fields.'),
        ('assert weight.grad.item() == -4.0 and bias.grad.item() == -2.0','Compare automatic derivatives with the derived analytical values.'),
        ('with torch.no_grad():','Disable graph recording for the parameter update; this is separate from model evaluation mode.'),
        ('    weight -= 0.1 * weight.grad','Apply a gradient-descent weight update using the computed gradient.'),
        ('    bias -= 0.1 * bias.grad','Apply the bias update from the same backward pass.'),
        ('weight.grad = None','Clear accumulated weight gradients before a later training step.'),
        ('bias.grad = None','Clear bias gradients too; backward normally adds to existing .grad.'),
        ('assert abs((weight * 2.0 + bias).item() - 3.0) < 1e-12','Verify the resulting prediction independently of a training-accuracy claim.'),
    ],'python optional')
    derivation=[
        (r'z=wx+b','Combine the fixed input with trainable weight and bias.'),
        (r'p=a(z)=z','For this first regression neuron, choose identity activation.'),
        (r'e=p-y','Define signed residual consistently as prediction minus target.'),
        (r'L=\frac12 e^2','Square the residual to penalize either sign; the half simplifies differentiation.'),
        (r'\frac{\partial L}{\partial p}=\frac12\cdot2(p-y)\cdot1=p-y=e','Differentiate the square, then the inner residual. The target is fixed.'),
        (r'\frac{\partial p}{\partial z}=1','The identity activation passes sensitivity unchanged.'),
        (r'\frac{\partial z}{\partial w}=x','Hold input and bias fixed while varying weight.'),
        (r'\frac{\partial L}{\partial w}=\frac{\partial L}{\partial p}\frac{\partial p}{\partial z}\frac{\partial z}{\partial w}=ex','Multiply local sensitivities along the weight-to-loss path.'),
        (r'\frac{\partial z}{\partial b}=1','Bias adds directly to the preactivation.'),
        (r'\frac{\partial L}{\partial b}=e\cdot1\cdot1=e','The bias path has no input multiplier.'),
        (r'w_{new}=w-\eta ex,\qquad b_{new}=b-\eta e','Apply simultaneous descent updates only after the backward calculation.'),
    ]
    steps='\n\n'.join(f'**Step {i}.** {explanation}\n\n$${latex}$$' for i,(latex,explanation) in enumerate(derivation,1))
    sections={
      'Introduction':'Learning means changing parameters so a stated loss becomes smaller on training examples. Backpropagation computes the derivatives needed to decide a local change. It does not choose the learning rate, perform an optimizer update by itself, or prove generalization.\n\nWe begin with one numeric input and an identity-activation regression neuron, derive every gradient, and only then check the implementation. Later we add a nonlinear hidden layer and compare hand analysis with PyTorch autograd. Read in order: forward values, loss, local derivatives, chain rule, update, repetition, checks and layers.',
      'Learning objectives':'- `backprop-apply`: derive weight and bias gradients by multiplying local derivatives, with every symbol tied to a numeric value.\n- Trace a forward pass, explain the loss and apply simultaneous parameter updates.\n- Distinguish analytical derivatives, numerical finite differences and reverse-mode automatic differentiation.\n- Extend the calculation to a nonlinear hidden layer, and diagnose a wrong sign, missing factor or stale gradient.',
      'Why the concept exists':'A loss is a single number, but a network can contain millions of parameters. Trying random changes to each parameter is inefficient. The chain rule connects each parameter to the loss through intermediate computations; backpropagation reuses those intermediate values and accumulates derivatives backward. The single-neuron case is small enough to check manually before adding depth.',
      'Real-world motivation':'Imagine predicting an approximate energy requirement from one measurement. The input is observed data; the weight controls its influence and the bias shifts the prediction. A labeled target lets us measure error. This tiny synthetic example is arithmetic practice, not a trained energy model. A real task needs representative data, appropriate loss and held-out evaluation.',
      'Intuitive explanation':'Turn one knob a tiny amount and ask how the final loss would change. The weight first changes the preactivation, which changes the activation, which changes the loss. Local derivatives describe each link; multiply them along the path. A negative gradient says increasing that parameter locally decreases loss, so subtracting a negative gradient moves it upward.\n\n```text\nx=2, w=1 -> multiply -> + b=0 -> z=2 -> identity -> p=2 -> minus y=4 -> e=-2 -> square/2 -> L=2\nweight path: dz/dw=2      dp/dz=1       dL/dp=-2     product = -4\nbias path:   dz/db=1      dp/dz=1       dL/dp=-2     product = -2\n```',
      'Detailed theory':'''### First understand the forward ingredients
Input x is a measurement. Weight w and bias b are trainable parameters. The affine score z=wx+b is the preactivation. An activation a turns z into a prediction p. We choose identity a(z)=z first, so the numbers remain transparent; a sigmoid would instead constrain a binary probability. Do not silently change the activation or loss while keeping the same derivative.

### Error and loss have different roles
Residual e=p-y keeps direction: a prediction below its target has negative residual. Loss L=e squared divided by two is nonnegative and penalizes either direction. Its gradient keeps the direction needed for an update. We use ONE example and a HALF-squared loss throughout this first calculation. Ordinary unhalved MSE has an additional factor two; a mean over a batch introduces a denominator n.

### Derivatives are local rates of change
For f(u)=u squared, the slope is 2u. This follows by expanding ((u+h) squared minus u squared)/h=2u+h and letting h tend to zero. The factor one half cancels the two in our loss. Partial differentiation varies one parameter while treating the input, target and other parameters as fixed.

### A backward pass is different from an update
Forward propagation caches z,p,e,L at the current parameters. Backward propagation calculates their sensitivities. An optimizer uses the resulting gradients and a chosen learning rate. Both gradients must refer to the same forward pass: do not change w and then recompute the bias gradient from a different prediction.

### Three ways to obtain or assess derivatives
Analytical differentiation derives formulas from algebra and calculus. Numerical finite differences approximate slopes by evaluating nearby loss values; epsilon and roundoff matter. Automatic differentiation applies exact local derivative rules to the executed operation graph, up to floating arithmetic and chosen nonsmooth conventions. Autograd is not finite differences and does not discover whether your loss or labels were appropriate.''',
      'Mathematical formulation':r'''For the first neuron:

$$z=wx+b.$$
$$p=a(z)=z.$$
$$e=p-y.$$
$$L=\frac12(p-y)^2=\frac12e^2.$$

The squared error makes both overprediction and underprediction costly. The half changes gradient scale, not the location of a minimum. It is a convention we keep explicit throughout the code and examples.''',
      'Explanation of every symbol':r'''| Symbol | Meaning | Starting value |
|---|---|---:|
| x | Fixed input feature | 2 |
| y | Fixed target label/value | 4 |
| w | Trainable weight | 1 |
| b | Trainable bias | 0 |
| z | Preactivation wx+b | 2 |
| a | Activation function, identity here | a(z)=z |
| p | Prediction a(z) | 2 |
| e | Signed residual p-y | -2 |
| L | Half-squared loss | 2 |
| eta, written $\eta$ | Positive learning rate | 0.1 |

The notation $\partial L/\partial w$ means local loss sensitivity to w with the other independent quantities fixed. Subscripts new/old refer to update timing, not different examples. Later layer subscripts one and two identify layers.''',
      'Step-by-step derivation':steps+ r'''

### Carry the same reasoning through two layers
Now define $z_1=w_1x+b_1$, $h=\operatorname{ReLU}(z_1)$ and $p=w_2h+b_2$. Keep $L=(p-y)^2/2$.

$$\delta_2=\frac{\partial L}{\partial p}=p-y.$$
This is the output sensitivity, before any parameter update.

$$\frac{\partial L}{\partial w_2}=\delta_2h.$$
The output weight multiplies the hidden activation, so its local derivative is h.

$$\frac{\partial L}{\partial b_2}=\delta_2.$$
The output bias enters additively.

$$\frac{\partial L}{\partial h}=\delta_2w_2.$$
Send sensitivity backward through the OLD output weight.

$$\delta_1=\frac{\partial L}{\partial z_1}=\delta_2w_2\operatorname{ReLU}'(z_1).$$
Apply the hidden activation derivative. It is one for positive z1 and zero for negative z1; the ordinary derivative does not exist at zero.

$$\frac{\partial L}{\partial w_1}=\delta_1x.$$
Continue through the hidden input multiplication.

$$\frac{\partial L}{\partial b_1}=\delta_1.$$
The hidden bias again contributes a local factor one. Multiple downstream paths require adding their contributions; dropping one path loses part of the total derivative.''',
      'Solved numerical example':r'''### One neuron: forward, backward, update
$$z=1\cdot2+0=2.$$
$$p=2,\qquad e=2-4=-2.$$
$$L=\frac12(-2)^2=2.$$
$$\frac{\partial L}{\partial w}=(-2)\cdot1\cdot2=-4.$$
$$\frac{\partial L}{\partial b}=(-2)\cdot1\cdot1=-2.$$
$$w_{new}=1-0.1(-4)=1.4.$$
$$b_{new}=0-0.1(-2)=0.2.$$
$$p_{new}=1.4\cdot2+0.2=3.$$
$$L_{new}=\frac12(3-4)^2=0.5.$$

| Completed updates | Prediction | Loss |
|---:|---:|---:|
| 0 | 2 | 2 |
| 1 | 3 | 0.5 |
| 2 | 3.5 | 0.125 |
| 3 | 3.75 | 0.03125 |
| 8 | 3.9921875 | 0.000030517578125 |

### Change one thing before rerunning
If x becomes zero, the weight gradient e*x is zero but the bias gradient can remain nonzero. If prediction equals target, both gradients vanish in this smooth loss. With the original values but eta=0.5, the updated prediction becomes seven and loss becomes 4.5: an overly large step increases loss.

### Two layers: hand calculation
For x=2,y=4,w1=0.5,b1=0.5,w2=2,b2=0, z1=1.5,h=1.5,p=3,L=0.5. Output sensitivity is -1. Output gradients are -1.5 and -1. Hidden sensitivity is -1*2*1=-2, producing hidden gradients -4 and -2. A simultaneous step with eta=0.01 gives w1=0.54,b1=0.52,w2=2.015,b2=0.01; h becomes 1.6, prediction 3.234 and loss 0.293378. These numbers use old-layer weights for the backward pass.''',
      'Python implementation from scratch':'Predict each intermediate before running. All important operations have descriptive names. Assertions finish silently when the calculation agrees.\n\n'+forward+'\n\n### Repeated training, without hidden notebook state\n\n'+training,
      'NumPy implementation':'### Numerical check AFTER explaining analytical backpropagation\n\nThe central-difference calculation holds the other parameter fixed. It verifies the formula; it does not explain why the chain rule gave that formula.\n\n'+checking+'\n\n### A real two-layer analytical backward pass\n\nThis block differentiates the graph directly; it does not call a finite-difference routine.\n\n'+multilayer,
      'Professional library implementation':'### Independent numerical checking with SciPy\n\n'+professional+'\n\n### Reverse-mode automatic differentiation with PyTorch\n\nOptional CPU package example: syntax is checked, but execution is not claimed without an explicitly recorded PyTorch run. No model download or GPU is needed. `backward()` computes and accumulates gradients; it does not update parameters.\n\n'+autograd+'\n\nFor a minibatch, use the intended sum/mean reduction consistently. `model.eval()` changes modules such as dropout; it does not replace `torch.no_grad()` or clear gradients.',
      'Output interpretation':'The first program exposes z=2,p=2,e=-2,L=2, gradients -4/-2, then p_new=3,L_new=0.5. Repeated training evaluates the loss before each step and separately evaluates its final prediction. Finite differences agree near [-4,-2]; they are approximate checks of this implemented function. The two-layer block gives four distinct parameter gradients. Optional autograd applies the chain rule automatically to the same tensor graph. None of these one-point checks estimates real-world model quality.',
      'Visualization':'```text\nFORWARD:  x -> z1 -> ReLU h -> output p -> residual e -> loss L\nBACKWARD: dL/dw1 <- delta1 <- old w2 * delta2 <- delta2=e\nUPDATE:   compute all gradients first, then change all parameters\n```\n\nDraw each local derivative above its arrow. Start reverse traversal at dL/dL=1. Multiply along a path; add at shared nodes. The sidecar includes revealable derivation and walkthrough data plus a `single-neuron` experiment request. That data is not proof a frontend component currently implements or browser-tests it.',
      'Practical implications':'Debug with a tiny deterministic batch and verify shapes, residual signs and reductions. Train/validation/test data serve different purposes. A single example cannot identify a unique pair w,b: every pair satisfying 2w+b=4 fits it. Small training loss therefore does not establish unique parameters or useful generalization. Keep parameter updates separate from gradient computation and clear accumulated gradients intentionally.',
      'Assumptions':'The first model uses one fixed example, identity activation and half-squared loss. The multilayer example uses a positive hidden preactivation, avoiding the ReLU kink. Numerical checks use float64-scale inputs and finite epsilon. Core checks require only Python, NumPy and SciPy; PyTorch remains an optional separately labeled dependency.',
      'Advantages':'Computation graphs reuse forward values and local derivative rules. Reverse mode efficiently computes gradients of a scalar loss with respect to many parameters. The small examples let you inspect the exact sensitivities before trusting a framework.',
      'Limitations':'Backpropagation provides local gradients, not a global optimum or a guarantee that every finite step lowers loss. Saturation, non-smooth points, exploding/vanishing derivatives and incorrect objectives still matter. Finite differences can be noisy or expensive; autograd differentiates implemented mistakes faithfully.',
      'Common mistakes':'Wrong residual sign reverses descent. Forgetting x loses the weight-path derivative. Using newly updated output weights in a hidden gradient mixes evaluation points. Summing when the loss averages changes scale. Checking at a ReLU kink compares derivative conventions rather than an ordinary derivative. Repeated backward calls without clearing leaf gradients accumulate values. A gradient checker cannot detect that labels or target timing are inappropriate.',
      'Comparison with alternatives':'Analytical differentiation explains the algebra and supplies known reference values. Numerical finite differences approximate slopes through perturbed evaluations and help detect implementation mistakes. Automatic differentiation propagates local derivative rules on the actual graph, avoiding finite perturbations. Optimization is a further step: SGD/Adam choose how to use gradients. These roles are complementary.',
      'Coding exercises':'''Predict-the-output: after the first update, is the new prediction two, three or four? Answer: three, because both w=1.4 and b=0.2 must be used in the fresh forward pass.

Hint 1: write the new affine expression before evaluating it. Hint 2: keep x fixed at two. Worked solution: 1.4*2+0.2=3 and half-squared loss is 0.5.

Debugging: a learner writes weight_gradient=residual, then updates weight and recomputes residual before the bias update. Explain both errors. Hint: trace dz/dw, then ask which forward pass each gradient belongs to. Worked repair: compute weight_gradient=residual*input_value and bias_gradient=residual first; store both; update both parameters afterward. At the initial values the repaired gradients must be -4 and -2.

Extend the checked program to x=0,y=4,w=1,b=0. Solution: p=0,e=-4,L=8,dL/dw=0,dL/db=-4. At eta=0.1 only b changes, to 0.4. Include these exact assertions in your own complete script.''',
      'Mathematical exercises':r'''Derive the average weight gradient for n examples under $J=(1/(2n))\sum_i(w x_i+b-y_i)^2$. Hint 1: differentiate one term. Hint 2: differentiation is linear. Answer: $\partial J/\partial w=(1/n)\sum_i(w x_i+b-y_i)x_i$ and $\partial J/\partial b=(1/n)\sum_i(w x_i+b-y_i)$. Removing the half doubles both expressions.

Why can eta=0.5 overshoot in the one-example case? Holding x fixed, an update changes the residual by $e_{new}=(1-\eta(x^2+1))e$. For x=2 this factor is $1-5\eta$. Eta=0.1 gives 0.5 and contracts error; eta=0.5 gives -1.5 and magnifies it. This relation is specific to the identity neuron and this loss, not arbitrary networks.''',
      'Quiz with answer explanations':'Which pair is the analytical gradient at x=2,y=4,w=1,b=0 for the stated loss? A: weight -2, bias -4; B: weight -4, bias -2. Answer B. The weight path multiplies residual -2 by input two; the bias path multiplies by one. Neither finite differences nor an optimizer are needed to derive these values.',
      'Real-world mini-project':'Build a tiny regression training notebook from an explicitly generated dataset. Deliver a forward-value table, hand-derived gradients, a complete loop, finite-difference checks away from kinks, loss curves and held-out errors. Then add one hidden layer and compare its analytical/automatic gradients under the same reduction. Record optional framework execution honestly. Do not present this synthetic experiment as a deployed predictor.',
      'Interview questions':'What does backpropagation compute? Gradients through a computation graph. Why add contributions at reused nodes? The total derivative sums all downstream paths. Is automatic differentiation finite differences? No: it composes local derivative rules. Why is the bias gradient not multiplied by x? The derivative of wx+b with respect to b is one. Does a small training loss establish generalization? No: evaluation on appropriate unseen cases is separate.',
      'Revision summary':'Forward propagation computes values. The loss states what to minimize. Local derivatives and the chain rule give gradients. Reverse accumulation reuses intermediates; the optimizer then changes parameters. Recompute a forward pass after every update. Explain analytical backpropagation first, verify it numerically second, and use autograd with an understood graph and explicit gradient clearing.',
      'Further reading':'- [PyTorch automatic differentiation tutorial](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html).\n- [PyTorch autograd mechanics](https://docs.pytorch.org/docs/stable/notes/autograd.html).\n- [Deep Learning, feedforward networks](https://www.deeplearningbook.org/contents/mlp.html), chain-rule and computational-graph sections. The prose and worked examples here are original teaching material.',
    }
    blocks=[dict(id='chain-rule',kind='derivation',title='From forward values to parameter gradients',steps=[dict(latex=latex,explanation=explanation) for latex,explanation in derivation]),
      dict(id='one-neuron-lab',kind='experiment',title='Change one input or parameter',preset='single-neuron',instructions='Begin with x=2, w=1, b=0. Match the displayed activation/loss convention before comparing derivatives: this lesson first uses identity activation and half-squared error with y=4. Change weight, bias and input one at a time. Predict the affine score before observing it. If the shared component uses a different loss or activation, compare only the common forward calculation; do not transfer this gradient formula silently.'),
      dict(id='gradient-check-role',kind='knowledgeCheck',prompt='Why do we derive gradients before running finite differences?',options=['Finite differences explain the internal chain-rule paths.','The derivation explains the paths; finite differences independently check the implementation.','A passing numerical check proves generalization.'],correctIndex=1,explanation='A numerical approximation can agree with the derivative of a wrongly specified function. We first derive the intended graph and loss, then check its implemented derivatives.'),
      dict(id='bias-at-zero-input',kind='knowledgeCheck',prompt='At x=0,y=4,w=1,b=0, which gradients follow from this loss?',options=['Weight 0, bias -4.','Weight -4, bias 0.','Both zero because input is zero.'],correctIndex=0,explanation='The residual is -4. The weight path includes x=0, while the additive bias derivative is one.'),
      dict(id='simultaneous-update',kind='knowledgeCheck',prompt='Which output weight belongs in the hidden-layer backward pass?',options=['The value from the same forward pass.','The just-updated weight.'],correctIndex=0,explanation='All derivatives describe one evaluation point. Updating an output weight before computing hidden gradients mixes parameter states.'),
    ]
    save_upgrade(ID,sections,blocks,[('One neuron: every value and gradient',forward_code,forward_walk),('Eight repeated updates',training_code,training_walk),('Numerical finite differences',checking_code,checking_walk),('Analytical two-layer backpropagation',multilayer_code,multilayer_walk),('SciPy independent checker',professional_code,professional_walk),('PyTorch automatic differentiation',autograd_code,autograd_walk)],stage='reference')


if __name__=='__main__': upgrade()
