"""Reviewed foundation pilot; preserves correct existing theory and publication metadata."""
import re
from lesson_upgrade_tools import ROOT,nodes,read_json,fences,save_upgrade
from guided_code import readable,walkthrough


def augment(lid,profile,stage='foundation-pilot'):
    lesson=nodes()[lid]; source=(ROOT/lesson['path']).read_text(encoding='utf-8')
    for before,after in profile.get('sourceFixes',[]):
        assert before in source or after in source,(lid,'source correction no longer matches; inspect before regenerating')
        source=source.replace(before,after)
    sections=dict(re.findall(r'^## ([^\n]+)\n(.*?)(?=^## |\Z)',source,re.M|re.S))
    # These markers delimit additive teaching material, not executable MDX nodes.
    for heading,body in sections.items():
        sections[heading]=body.split('\n### Guided code walkthroughs',1)[0].split('\n### Guided teaching lab',1)[0].split('\n### Guided mathematical steps',1)[0].rstrip()
    before_codes=[code for language,code in fences(source) if language=='python']
    old_examples=[]
    for path in sorted((ROOT/'quizzes').glob('*.json')):
        data=read_json(path)
        if isinstance(data,list): old_examples.extend(r for r in data if r.get('lesson')==lid and 'code' in r)
    expected=[]
    for code in before_codes:
        match=next(r for r in old_examples if r['code']==code)
        expected.append(match['stdout'])
    core_index=0
    for heading,body in sections.items():
        explanations=[]
        def transform(match):
            nonlocal core_index
            language=match.group(1).strip(); code=match.group(2).rstrip('\n')
            if not language.startswith('python'): return match.group(0)
            if language=='python':
                code=profile.get('replacement',{}).get(core_index,readable(code)); core_index+=1
            else: code=readable(code)
            steps=walkthrough(code)
            explanations.append(('Core example' if language=='python' else 'Optional framework example',steps))
            return f'```{language}\n{code}\n```'
        body=re.sub(r'^```([^\n]*)\n(.*?)^```[ \t]*$',transform,body,flags=re.M|re.S)
        if explanations:
            body+='\n\n### Guided code walkthroughs\n\n'
            for number,(label,steps) in enumerate(explanations,1):
                body+=f'**{label} {number}: read before executing.**\n\n'
                body+='\n'.join(f"- Line {s['lineStart']}: {s['explanation']}" for s in steps)+'\n\n'
            body+='Predict the checked values first. Assertions are silent on success; printed output, where present, is shown in the original expected-output block. Each core program remains independent.'
        sections[heading]=body
    sections['Intuitive explanation']+='\n\n### Guided teaching lab\n\n'+profile['intuition']
    sections['Detailed theory']+='\n\n### Guided teaching lab\n\n'+profile['internal']
    sections['Solved numerical example']+='\n\n### Guided teaching lab\n\n'+profile['trace']
    sections['Coding exercises']+='\n\n### Guided teaching lab\n\n'+profile['exercise']
    sections['Common mistakes']+='\n\n### Guided teaching lab\n\n'+profile['debug']
    if profile.get('visual'):
        sections['Visualization']+='\n\n### Guided teaching lab\n\n```text\n'+profile['visual']+'\n```\n\nTrace one input through these boundaries and name the state or evidence produced at each arrow.'
    steps=profile.get('derivation',[])
    blocks=[]
    if steps:
        sections['Step-by-step derivation']+='\n\n### Guided mathematical steps\n\n'+'\n\n'.join(f'**Step {i}.** {why}\n\n$${latex}$$' for i,(latex,why) in enumerate(steps,1))
        blocks.append(dict(id='worked-derivation',kind='derivation',title=profile.get('mathTitle','Reveal the mathematical reasoning'),steps=[dict(latex=latex,explanation=why) for latex,why in steps]))
    question,options,index,feedback=profile['check']
    blocks.append(dict(id='guided-check',kind='knowledgeCheck',prompt=question,options=options,correctIndex=index,explanation=feedback))
    if profile.get('preset'):
        blocks.append(dict(id='parameter-experiment',kind='experiment',title=profile.get('experimentTitle','Change one value and predict the result'),preset=profile['preset'],instructions=profile['instructions']))
    for title,code,command_steps in profile.get('additionalWalkthroughs',[]):
        sections['Professional library implementation']+='\n\n### Guided code walkthroughs\n\n**'+title+'**\n\n'+'\n'.join(f"- Line {step['lineStart']}: {step['explanation']}" for step in command_steps)
    # All-fence indices are calculated only after the final source is assembled.
    final='\n'.join('## '+heading+'\n'+body for heading,body in sections.items())
    walks=[(f'Understand Python example {i+1}',code,walkthrough(code)) for i,(language,code) in enumerate(fences(final)) if language.startswith('python')]
    walks.extend(profile.get('additionalWalkthroughs',[]))
    save_upgrade(lid,sections,blocks,walks,stage=stage,math_status='complete' if steps else profile.get('mathStatus','not-applicable'),stdouts=expected)


PROFILES={
 'python-variables':dict(
  intuition='Trace labels, not boxes that magically copy. Start with sample_count and saved_count both referring to the integer three. Rebinding sample_count to four leaves saved_count at three. A list is mutable: two names can still point to the same list after an append.',
  internal='Assignment first evaluates its right side, then binds a name. The integer object is not changed by rebinding. append changes an existing list and returns None; assigning its return value to your list name loses that name\'s reference. A shallow copy separates the outer list but can preserve references to nested mutable values.',
  trace='Before rebinding: sample_count=3 and saved_count=3. After rebinding: 4 and 3. Before append, measurements and shared_measurements refer to [1,2]; afterward both see [1,2,3]. Expected printed lines remain `4 3` and `[1, 2, 3]`. Change only shared_measurements to measurements.copy(): the second printed line becomes [1,2].',
  exercise='Predict the output before running: create a list [10], bind another name, then rebind only the first name to [20]. Hint 1: draw two arrows before rebinding. Hint 2: rebinding moves one arrow. Worked solution: the second name still refers to [10]. Debugging challenge: measurements=measurements.append(3). Repair: call measurements.append(3) as a statement; append returns None.',
  debug='Do not use object identity to infer whether arbitrary numeric computations are equal. Use equality for values and an explicit alias/mutation example to discuss shared objects. Avoid names such as list, sum or type that hide built-ins.',
  check=('Which change isolates an outer list from a later append through another name?',['Rebinding a second name with alias=values.','Using alias=values.copy().','Assigning values=values.append(3).'],1,'copy creates another outer list. Ordinary assignment shares the object; append mutates and returns None.'),
  replacement={0:'sample_count = 3\nsaved_count = sample_count\nsample_count = 4\nprint(sample_count, saved_count)\nmeasurements = [1, 2]\nshared_measurements = measurements\nshared_measurements.append(3)\nprint(measurements)'}),
 'python-loops':dict(
  intuition='A loop is a sequence of visible state changes. Keep an accumulator outside the loop if it must remember previous items. Read a while condition before every iteration, not only at the start.',
  internal='The for loop obtains the next item from an iterator and binds its loop variables. enumerate supplies zero-based indices unless configured otherwise. The while loop has a separate progress invariant: dividing a positive error by two eventually reaches the chosen boundary here. A changing floating error in a real optimizer still needs an iteration cap and a finite-value policy.',
  trace='The running total begins at zero. For values 2,4,6 it becomes 2,6,12; the final index is two, not three. The while state (steps,error) follows (0,8),(1,4),(2,2),(3,1). Since the condition is error greater than one, the final one is not processed again. Expected printed lines are `12 2` and `3 1.0`.',
  exercise='Move total=0 inside the for loop and predict the result. Hint 1: trace just two iterations. Hint 2: each iteration forgets previous work. Worked solution: the final total becomes six, not twelve; restore initialization before the loop. Change the while comparison to greater-than-or-equal and predict one extra iteration, ending with four steps and error 0.5.',
  debug='A counter records completed iterations; a zero-based last index records the final position. They are different. An empty iterable would never bind index, so do not read it without an empty-input policy.',
  check=('For range(3), which values are visited?',['1,2,3','0,1,2','0,1,2,3'],1,'range excludes the stop. A loop count of three is not a last index of three.'),
  replacement={0:'running_total = 0\nfor position, measurement in enumerate([2, 4, 6]):\n    running_total = running_total + measurement\nprint(running_total, position)\ncompleted_steps = 0\nremaining_error = 8\nwhile remaining_error > 1:\n    remaining_error = remaining_error / 2\n    completed_steps = completed_steps + 1\nprint(completed_steps, remaining_error)'}),
 'data-tools-array-creation-dimensions-and-shape':dict(
  intuition='Draw a three-row, two-column table and label the axes before calculating. A column mean leaves one number per feature; a row mean leaves one number per observation. Broadcasting follows axis lengths, not your intended business meaning.',
  internal='A shape describes the interpretation of a buffer through axes and strides. Reducing axis zero removes the observation axis and leaves two feature means. Subtracting a shape-(2,) vector repeats those feature values across rows. Reshape preserves element count but does not preserve the semantic meaning of rows; a legal reshape can still mix observations.',
  trace='For rows [1,10],[3,20],[5,30], the first column adds to nine and the second to sixty. Divide each by three: [3,20]. Subtraction gives [-2,-10],[0,0],[2,10]. Both centered column sums are zero. The dot products with [2,1] are 12,26,40; elementwise multiplication instead produces a 3-by-2 table.',
  exercise='Try subtracting one value per observation. Hint 1: compare (3,2) with (3,). Hint 2: broadcasting compares trailing axes. Worked solution: reshape the three row values to (3,1), then subtract. State the row-valued meaning rather than reshaping until the exception disappears.',
  debug='A vector with shape (n,) is not a column with shape (n,1). On a square matrix, a wrong-axis operation can accidentally be legal. Add a nonsquare fixture and assert expected values as well as shape.',
  derivation=[(r'\mu_1=(1+3+5)/3=3','Sum the first feature across three observations.'),(r'\mu_2=(10+20+30)/3=20','Use the same observation denominator for the second feature.'),(r'C_{ij}=X_{ij}-\mu_j','Subtract the feature-specific mean from each row.'),(r'\sum_i C_{ij}=\sum_iX_{ij}-3\mu_j=0','Verify the centered-column invariant without assuming the original values were zero.')],
  check=('What shape results from averaging a (3,2) feature matrix over axis zero?',['(3,)','(2,)','(3,2)'],1,'Axis zero is reduced. The two feature columns remain; keepdims=True would retain shape (1,2).')),
 'data-tools-series-dataframes-and-inspection':dict(
  intuition='Read a DataFrame as a table with labels AND a data contract. The index is not automatically a unique record key. Displaying a row does not prove that its missing measurement was zero.',
  internal='CSV parsing creates typed columns and missing markers. loc uses labels, iloc positions. GroupBy size counts rows, while a selected column\'s count excludes missing values. A merge pairs matching keys and can multiply rows when both sides repeat a key; this is why validate and row-count checks matter.',
  trace='Run from content/curriculum so the supplied synthetic CSV resolves. It has six sessions and five observed durations. Cohort A has 75 minutes over two observed rows, mean 37.5; cohort B has 105 over three, mean 35. The overall observed mean is 180/5=36. Averaging the two means equally gives 36.25 and weights the cohorts differently.',
  exercise='Predict the aggregate if a missing duration is filled with zero. Hint 1: the sum stays 180. Hint 2: the denominator becomes six. Worked solution: the mean becomes thirty and answers a different question. Debug a many-to-many merge by checking key multiplicities and adding the appropriate validate argument before trusting a summary.',
  debug='Filtering changes row positions but may retain old index labels. Resetting the index does not repair duplicate business keys. Keep session_id identity and missingness policies explicit.',
  derivation=[(r'N_A=3,\quad |O_A|=2','Count all cohort A rows and observed durations separately.'),(r'\bar x_A=(30+45)/2=37.5','Do not invent a third measured value.'),(r'm_A=(3-2)/3=1/3','The missing fraction uses all rows.'),(r'\bar x=(75+105)/(2+3)=36','Combine sums and observed counts, rather than equally weighting group means.')],
  check=('Which denominator does df.minutes.mean() use when one of six values is missing?',['All six rows, treating missing as zero.','Five observed values.','Only distinct learners.'],1,'Pandas mean skips missing values under the default policy. Repeated learners are still separate rows unless explicitly aggregated.')),
 'mathematics-limits-and-derivatives':dict(
  intuition='A derivative is a local slope, not an instruction to jump any distance. Picture a secant between x and x+h, then let the nonzero separation shrink. The limiting slope comes from algebra; plugging zero into the original fraction is invalid.',
  internal='The expansion cancels a common factor only while h is nonzero. The limit is applied after cancellation. A finite-difference estimate uses a chosen finite h and floating arithmetic, whereas the derivative is the limit. A gradient-descent update is a separate use of that derivative.',
  trace='For f(x)=x squared at x=3 and h=0.1, the forward slope is (9.61-9)/0.1=6.1. At h=0.01 it is 6.01. The exact limiting slope is six. For loss (w-3) squared at w=1, the derivative is -4, so eta=0.1 moves w to 1.4 and loss from four to 2.56.',
  exercise='Compute the left and right slopes of absolute value at zero. Hint 1: choose positive h. Hint 2: compare h and -h. Worked solution: right slope one, left slope minus one, so no ordinary derivative exists there. A numerical routine returning zero at the kink does not establish differentiability.',
  debug='Central differences at a nonsmooth point can hide disagreement between one-sided slopes. Very small h also increases cancellation risk. Test derivative checks at smooth points and explain the mathematical limit first.',
  derivation=[(r'f(x+h)=(x+h)^2=x^2+2xh+h^2','Expand the shifted square.'),(r'f(x+h)-f(x)=2xh+h^2','Subtract the original x squared.'),(r'\frac{2xh+h^2}{h}=2x+h,\quad h\ne0','Cancel h only while it is nonzero.'),(r'f\prime(x)=\lim_{h\to0}(2x+h)=2x','Take the limit of the simplified expression.'),(r'f\prime(3)=6','Evaluate the exact formula after deriving it.')],
  preset='gradient-descent',instructions='Use a smooth quadratic loss if that is the shared preset\'s documented objective. Change learning rate before changing the initial point. Predict whether a step moves against the local slope. Compare numerical values only when the preset uses the same objective and scaling as the lesson.',
  check=('Why can a central finite difference of absolute value at zero equal zero even though no derivative exists?',['It averages two sides whose limiting slopes disagree.','Every continuous function has derivative zero there.','A finite difference proves differentiability.'],0,'Symmetric differences can cancel across a kink. The derivative requires a consistent local limit, not only one symmetric quotient.')),
 'supervised-simple-linear-regression':dict(
  intuition='A line has a tilt and a vertical shift. Each observed point contributes a vertical error. Squaring makes signs unable to cancel; averaging gives the stated MSE scale. Three perfectly aligned points test arithmetic, not real forecasting skill.',
  internal='Set both partial derivatives to zero. The intercept equation forces the fitted line through the pair of sample means. Substituting that intercept into the slope equation leaves a centered cross-product divided by centered feature energy. A constant feature has zero centered energy, so the separate slope is not identified.',
  trace='For x=[1,2,3] and y=[2,3,4], means are two and three. Centered products are 1,0,1, sum two; centered feature squares are 1,0,1, also two. Slope=1 and intercept=1. At both parameters zero, MSE gradients are -40/3 and -6. The first eta=0.1 step reaches slope 4/3 and intercept 0.6, not the closed-form optimum.',
  exercise='Replace x by [2,2,2]. Hint 1: subtract its mean. Hint 2: inspect the slope denominator. Worked solution: centered feature energy is zero; many intercept/slope combinations produce the same constant fitted prediction. Reject this closed-form division or use a stated rank-aware least-squares convention.',
  debug='The regression lesson uses unhalved MEAN squared error. The reference backpropagation neuron uses a HALF-squared single-example loss. Their gradients therefore differ by explicit factors; matching code requires matching the objective, not memorizing a residual expression.',
  derivation=[(r'r_i=wx_i+b-y_i','Use prediction-minus-target residual consistently.'),(r'\frac{\partial J}{\partial b}=\frac2n\sum_i r_i=0','Set the intercept gradient of mean squared loss to zero.'),(r'w\bar x+b-\bar y=0','Divide the summed stationarity equation by the observation count.'),(r'b=\bar y-w\bar x','Solve the intercept in terms of the slope.'),(r'r_i=w(x_i-\bar x)-(y_i-\bar y)','Substitute and collect centered terms.'),(r'w\sum_i(x_i-\bar x)^2=\sum_i(x_i-\bar x)(y_i-\bar y)','Use the slope stationarity equation and zero sums of centered values.'),(r'w=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sum_i(x_i-\bar x)^2}','Divide only when the denominator is positive.')],
  preset='linear-regression',instructions='Begin with the three stated points if the shared preset allows editing them. Change slope while keeping intercept fixed, then reverse roles. Predict the residual directions and squared-error change. Preserve the displayed sum/mean/half convention when comparing losses.',
  check=('Why must the closed-form centered slope denominator be positive?',['Otherwise the feature is constant and slope/intercept are not separately identified.','Because negative targets cannot be modeled.','Because MSE requires every residual positive.'],0,'The denominator is centered feature energy. Zero means no feature variation; target signs and residual signs do not cause that rank failure.')),
 'mathematics-conditional-probability-and-bayes-theorem':dict(
  intuition='Make two physical piles: defective and normal parts. Then inspect only the flagged subpiles. The posterior denominator is every flag, not every defective part and not the whole population.',
  internal='Conditional probability restricts a denominator. The product rule expresses the same intersection in two orders, and the exhaustive defect/nondefect partition accounts for all flag causes. No independence between defects and flags is assumed.',
  trace='Out of ten thousand hypothetical parts, one hundred are defective. Ninety of those are flagged. Of nine thousand nine hundred normal parts, five percent gives 495 false flags. The flagged pile has 585 parts; ninety divided by 585 is 2/13, about 15.38%. These are expected counts from given teaching rates, not measured inspection results.',
  exercise='Raise prevalence to ten percent but keep sensitivity 90% and false-positive rate 5%. Hint 1: compute true and false flag mass separately. Hint 2: posterior counts only the flagged pile. Worked solution: 0.09/(0.09+0.045)=2/3. Debug the mistaken expression sensitivity/(sensitivity+false_positive_rate): it omits the population weights.',
  debug='A false-positive rate conditions on NORMAL items, while positive predictive value conditions on FLAGS. Drawing equally sized prior piles hides the base rate. A zero-probability flag event makes the conditional posterior undefined under this model.',
  derivation=[(r'P(D\cap F)=P(D\mid F)P(F)','Write the defect-and-flag intersection by conditioning on flags.'),(r'P(D\cap F)=P(F\mid D)P(D)','Write that same intersection by conditioning on defects.'),(r'P(D\mid F)=\frac{P(F\mid D)P(D)}{P(F)}','Equate both forms and divide only when flag probability is positive.'),(r'P(F)=0.9(0.01)+0.05(0.99)=0.0585','Add disjoint true-flag and false-flag paths.'),(r'P(D\mid F)=0.009/0.0585=2/13','Normalize the true-flag mass by all flags.')],
  check=('In the worked example, what is the denominator for defect given flag?',['100 defective parts.','585 flagged parts.','10000 total parts.'],1,'Conditioning on a flag restricts the population to the flagged pile: 90 true flags plus 495 false flags.')),
 'deep-learning-neural-networks-and-forward-propagation':dict(
  intuition='Think of the hidden layer as learned measurements that a later layer combines. A forward pass applies fixed parameters; learning requires a separately defined loss, backward pass and update.',
  internal='A batch matrix multiplies the same first-layer weights for every row. ReLU is applied coordinatewise. Bias broadcasts across observations, not across arbitrary axes. The output affine layer maps the hidden width to output width. Removing the hidden nonlinearity collapses the two affine transformations into another affine transformation.',
  trace='For input [1,2], hidden scores are [1-2,-1+2]=[-1,1]. ReLU gives [0,1]. Output weights [2,3] and bias -1 produce 0*2+1*3-1=2. For input [2,1], hidden activation is [1,0] and output becomes one. Both rows share nine parameters.',
  exercise='Remove ReLU and evaluate the first row. Hint 1: keep the negative hidden score instead of clipping it. Hint 2: then apply the output weights. Worked solution: [-1,1] gives -2+3-1=0, not two. Show why the graph still has layers but no extra nonlinear expressiveness.',
  debug='A framework can store Linear weights in the transpose orientation of a row-batch derivation. Copy weights deliberately and assert a hand-computed prediction; transposing until a shape error disappears is not a semantic check.',
  derivation=[(r'z_{1,1}=1\cdot1+2(-1)=-1','First hidden unit weights the two input coordinates.'),(r'z_{1,2}=1(-1)+2\cdot1=1','Second hidden unit uses a different weight column.'),(r'h=(\max(0,-1),\max(0,1))=(0,1)','Apply ReLU separately to each hidden score.'),(r'p=2h_1+3h_2-1=2','Combine the resulting hidden representation with the output layer.')],
  preset='single-neuron',instructions='First trace one affine unit independently using its input, weights and bias controls as supported. The full two-hidden-unit network in this lesson is calculated in the Python lab; do not assume this preset implements multilayer state. A multilayer visualizer is a separate backlog requirement.',
  check=('What adds nonlinear expressiveness to these stacked affine layers?',['Only having two matrix multiplications.','The ReLU between the affine maps.','Doubling the batch size.'],1,'Without the nonlinearity the weights and biases compose into a single affine map. Batch size changes work, not the number of shared parameters.'),
  replacement={0:'input_values = [1.0, 2.0]\nhidden_weight_columns = [[1.0, -1.0], [-1.0, 1.0]]\nhidden_activations = []\nfor weight_column in hidden_weight_columns:\n    hidden_score = 0.0\n    for input_value, weight_value in zip(input_values, weight_column, strict=True):\n        hidden_score = hidden_score + input_value * weight_value\n    hidden_activations.append(max(0.0, hidden_score))\noutput_score = hidden_activations[0] * 2.0 + hidden_activations[1] * 3.0 - 1.0\nassert hidden_activations == [0.0, 1.0]\nassert output_score == 2.0'}),
 'deep-learning-sgd-momentum-and-rmsprop':dict(
  intuition='A gradient describes a local uphill direction. Descent chooses the negative direction and a finite step size. Momentum also remembers earlier directions; RMSProp remembers recent squared magnitudes. Those histories are optimizer state, not new training data.',
  internal='For the scalar half-square, the gradient equals the current parameter. Compute it before updating. Momentum in this lesson is unnormalized: velocity=0.9*old_velocity+gradient. Some interfaces use other conventions, so copy an actual two-step numerical calculation rather than comparing optimizer names alone.',
  trace='Start parameter two, learning rate 0.1. Plain descent: gradient two gives 1.8; gradient 1.8 then gives 1.62. Momentum: velocity two gives 1.8; new velocity 0.9*2+1.8=3.6 gives 1.44. Both second steps begin at 1.8 but use different optimizer history.',
  exercise='Set the learning rate to 2.5 for the half-square. Hint 1: write parameter_new=(1-eta)*parameter. Hint 2: compare magnitudes. Worked solution: two becomes minus three, so loss grows from two to 4.5. A correct derivative does not justify an arbitrary finite step.',
  debug='Resetting velocity inside the loop removes momentum. Recomputing the second gradient from the original parameter makes a different algorithm. Clear framework gradients intentionally; optimizer history and accumulated .grad values are separate state.',
  derivation=[(r'L(\theta)=\frac12\theta^2','State the precise scalar objective.'),(r'g=\frac{dL}{d\theta}=\theta','Differentiate the half-square.'),(r'\theta_{new}=\theta-\eta g=(1-\eta)\theta','Apply the separate descent update.'),(r'|1-\eta|<1\iff0<\eta<2','For this quadratic only, derive the contraction interval.'),(r'\theta_1=2-0.1(2)=1.8,\quad\theta_2=1.8-0.1(1.8)=1.62','Evaluate two plain-descent steps at their current points.')],
  preset='gradient-descent',instructions='Use the shared preset\'s documented objective and starting point. Change only learning rate and observe loss after each full update. For a half-square compare the contraction factor 1-eta; do not assume that same interval applies to a differently scaled loss or multiple dimensions.',
  check=('Why does the second momentum update differ from plain descent here?',['The target changed.','Momentum retains earlier gradient direction in its velocity.','The parameter was reset.'],1,'Both methods reach 1.8 after one step. Momentum then uses velocity 3.6, while plain descent uses gradient 1.8.')),
}


if __name__=='__main__':
    for lesson_id,profile in PROFILES.items(): augment(lesson_id,profile)
