"""Authored factorization, ranking and reinforcement-learning foundations."""
from advanced_authoring import author, optional_example

def run():
    author('specialized','matrix-factorization',
      title='Matrix factorization: latent user-item interactions',
      intro='Matrix factorization predicts a user-item value through the dot product of compact latent vectors. It learns shared interaction structure from observed entries rather than treating a mostly missing rating table as a complete dense matrix.',
      objective='derive observed-rating factor gradients, calculate a simultaneous update and distinguish SVD from sparse supervised factorization.',
      why='A full preference table has too many unknowns to estimate every entry independently. Low-dimensional user and item vectors share evidence and impose a structured approximation.',
      use='A recommendation service can score known users against known items using latent vectors, then apply availability and consumed-item filters. New users and items still require fallbacks or additional content features.',
      intuition='Describe each user and item using a few learned coordinates. Their alignment predicts preference, but coordinates are learned for prediction and do not automatically correspond to named human concepts.',
      theory='A common explicit-rating model includes a global mean, user bias, item bias and latent dot product. Fit only observed entries with regularization. Dense SVD of a zero-filled table solves a different problem because missing values become numeric observations. Latent factors are not uniquely interpretable: rotations can preserve dot products. Compute gradients from the old user and item vectors before updating either, unless implementing an intentionally sequential convention. Implicit-feedback factorization uses different confidence or ranking objectives and negative-sampling assumptions. Temporal validation and cold-start evaluation remain necessary.',
      math=r'$\hat r_{ui}=\mu+b_u+b_i+p_u^Tq_i$. For one observed residual $e=\hat r-r$, use $L=e^2/2+\lambda(\|p\|^2+\|q\|^2)/2$. Then $\nabla_pL=eq+\lambda p$ and $\nabla_qL=ep+\lambda q$.',
      symbols=r'r is the observed rating, r-hat predicted rating, mu global mean, b user/item biases, p user vector and q item vector. Lambda is nonnegative regularization strength. e is prediction minus target, so gradient signs follow that convention.',
      derive='Differentiate the half-squared residual: the outer derivative is e and the derivative of the dot product with respect to p is q. The penalty contributes lambda times p. Repeat for q. Store both gradients before subtracting learning-rate multiples, preserving the intended simultaneous step.',
      numeric='Ignoring biases, let p=[1,0], q=[0,1], r=1 and lambda=0. Prediction is zero and e=-1. Gradients are [0,-1] and [-1,0]. At learning rate 0.1, new vectors are [1,0.1] and [0.1,1], giving prediction 0.2.',
      code='''p=[1.,0.]; q=[0.,1.]; target=1.; eta=.1
e=sum(a*b for a,b in zip(p,q))-target
gp=[e*b for b in q]; gq=[e*a for a in p]
pn=[a-eta*g for a,g in zip(p,gp)]; qn=[a-eta*g for a,g in zip(q,gq)]
assert pn==[1.,.1] and qn==[.1,1.]
assert abs(sum(a*b for a,b in zip(pn,qn))-.2)<1e-12''',
      numpy='''import numpy as np
p=np.array([1.,.2]); q=np.array([.3,1.]); target=.8; lam=.1
def loss(p): return .5*(p@q-target)**2+.5*lam*(p@p+q@q)
gradient=(p@q-target)*q+lam*p; h=1e-6
numeric=np.array([(loss(p+h*np.eye(2)[j])-loss(p-h*np.eye(2)[j]))/(2*h) for j in range(2)])
np.testing.assert_allclose(gradient,numeric,atol=1e-9)''',
      framework=optional_example('PyTorch embedding tables provide trainable user/item rows. This is a shape and parameter-selection lab, not a trained recommender.','''import torch
users=torch.nn.Embedding(3,2); items=torch.nn.Embedding(4,2)
u=torch.tensor([0,1]); i=torch.tensor([2,3])
prediction=(users(u)*items(i)).sum(dim=-1)
assert prediction.shape==(2,)
assert users.weight.numel()+items.weight.numel()==14'''),
      output='The simultaneous update increases the chosen pair\'s prediction toward its target. Finite differences verify the penalized user-vector gradient independently. No recommendation-quality result is inferred from one pair.',
      visual='observed user/item IDs -> latent lookup + biases -> predicted rating -> masked loss -> factor updates',
      practical='Persist ID maps with factors, exclude ineligible items and record feedback semantics. Tune rank and regularization on temporal validation, then evaluate ranking as well as rating error.',
      assumptions='Observed explicit ratings match the squared-error objective. Latent rank is adequate and IDs are known at inference or have a fallback.',
      advantages='Compact factors share information across many pairs and permit efficient vectorized scoring of candidate items.',
      limits='Cold start, exposure bias and weak interpretability remain. A low rating error does not guarantee useful top-k recommendations.',
      mistakes='Zero-filling missing ratings as targets, updating q using an already-updated p unintentionally, losing ID maps and naming latent dimensions without evidence misrepresent the model.',
      compare='Neighborhood methods use direct observed similarities. Dense SVD factorizes a fully specified matrix; observed-entry factorization optimizes a different missing-data objective.',
      exercise='Add lambda=0.1 to the numerical example. Answer: gradients become [0.1,-1] and [-1,0.1], adding shrinkage toward zero while retaining the residual-driven terms.',
      problem='For 100 users, 200 items and rank eight, how many factor entries? Answer: (100+200)*8=2400, excluding global/user/item biases and optimizer state.',
      quiz='Is SVD of a zero-filled missing-rating table identical to observed-entry squared-loss factorization? A: yes; B: no. Answer B. The zero-filled objective treats missing entries as actual zeros.',
      project='Implement masked explicit-rating factorization on a documented synthetic interaction fixture. Deliver finite-difference gradients, old-value simultaneous updates, temporal holdout, cold-start fallback and measured rating/ranking results from an actual run.',
      interview='Why regularize factors? Answer: sparse observations can support large unstable vectors. Why are latent axes not unique? Answer: suitable joint transformations preserve the predictive dot products.',
      summary='Factorization learns compact interactions under a stated observed-data objective. Preserve masks, ID mappings, gradient conventions and ranking evaluation.',
      refs=[('Matrix factorization techniques','https://datajobs.com/data-science-repo/Recommender-Systems-%5BNetflix%5D.pdf'),('PyTorch Embedding','https://docs.pytorch.org/docs/stable/generated/torch.nn.Embedding.html')])

    author('specialized','ranking-metrics',
      title='Ranking metrics: precision, recall, MRR and NDCG',
      intro='Ranking evaluation asks whether useful items appear near the top of an ordered list. Different metrics emphasize list purity, relevant-item coverage, first success or graded utility. Candidate selection and relevance labeling are part of the evaluation definition.',
      objective='calculate top-k precision/recall, MRR and a stated NDCG convention and explain sampled-negative evaluation limits.',
      why='A recommender can predict rating values reasonably yet order the most useful items poorly. Rank-aware metrics measure the returned list rather than only pointwise prediction error.',
      use='A learning platform may show five recommended courses. Precision at five describes how many displayed items are relevant, while recall measures how much known relevant material was recovered. Diversity and prerequisites may matter beyond either metric.',
      intuition='Ask several questions about a recommendation shelf: how many displayed items help, how many useful items were missed, how soon the first useful item appears and whether highly useful items are placed early.',
      theory='Precision@k divides relevant retrieved items by the chosen displayed-list denominator; recall@k divides by the gold relevant set size. MRR uses only the first relevant rank. NDCG discounts lower positions and normalizes against an ideal ordering. Gain conventions vary: this lesson explicitly uses linear relevance gain, matching the shown scikit-learn call; exponential gains are another convention. Evaluate per user/query before aggregating with declared weighting. Sampled negatives can make ranking easier than full-catalog evaluation and metrics depend on the sampler. Unknown relevance is not automatically irrelevance, and future interactions are incomplete proxies shaped by exposure.',
      math=r'$P@k=|R_k\cap G|/k$, $Recall@k=|R_k\cap G|/|G|$. With linear graded gain, $DCG@k=\sum_{j=1}^{k}rel_j/\log_2(j+1)$ and $NDCG=DCG/IDCG$ for positive ideal gain.',
      symbols=r'R_k is a deduplicated returned prefix, G relevant IDs, j one-based rank and rel_j nonnegative graded relevance. IDCG is DCG under the ideal relevance ordering for the same candidate universe. Empty gold and zero ideal gain need explicit conventions.',
      derive='Count relevant IDs in the top-k prefix for precision and recall. For DCG, divide each relevance grade by a logarithmic rank discount and sum. Sort grades descending to calculate ideal DCG, then normalize. For reciprocal rank, find the first relevant position and invert it; later relevant items do not affect that query\'s reciprocal rank.',
      numeric='Returned IDs [a,b,c] with gold IDs b, c, d and e have precision 2/3 and recall 2/4. The first relevant rank is two, so reciprocal rank is 0.5. Linear grades [0,3,1] yield DCG=3/log2(3)+1/2, about 2.3928, then divide by ideal DCG.',
      code='''import math
returned=['a','b','c']; gold={'b','c','d','e'}
assert len(set(returned)&gold)/3==2/3
assert len(set(returned)&gold)/len(gold)==.5
rr=1/next(rank for rank,key in enumerate(returned,1) if key in gold)
assert rr==.5
grades=[0.,3.,1.]; dcg=sum(g/math.log2(j+1) for j,g in enumerate(grades,1))
ideal=sum(g/math.log2(j+1) for j,g in enumerate(sorted(grades,reverse=True),1))
assert 0<dcg/ideal<1''',
      numpy='''import numpy as np
grades=np.array([0.,3.,1.]); discount=np.log2(np.arange(1,4)+1)
dcg=(grades/discount).sum(); ideal=(np.sort(grades)[::-1]/discount).sum()
assert abs(dcg-(3/np.log2(3)+.5))<1e-12
assert (np.sort(grades)[::-1]/discount).sum()/ideal==1.''',
      framework='Scikit-learn ndcg_score uses the supplied nonnegative relevance values directly as gains. Scores below induce the intended ordering; ties require the library\'s documented tie treatment.\n\n```python\nfrom sklearn.metrics import ndcg_score\nimport numpy as np\ngrades=np.array([[0.,3.,1.]])\nassert abs(ndcg_score(grades,[[0.,3.,1.]])-1.)<1e-12\nassert 0<ndcg_score(grades,[[3.,2.,1.]])<1\n```',
      output='The ranking recovers half the known relevant set and has its first hit at rank two. Perfect NDCG in the library example means ideal order for those supplied grades, not a proven business benefit.',
      visual='fixed candidate universe + relevance labels -> ranked prefix -> per-query metrics -> declared aggregate',
      practical='Report k, candidate universe, gain convention, tie policy and negative sampler. Include catalog coverage, diversity and cold-start slices when they matter to the product.',
      assumptions='Gold relevance is meaningful and grades are nonnegative. Returned IDs are unique and eligible. The ideal ranking uses the same evaluation universe.',
      advantages='Rank metrics emphasize what users see and allow distinct coverage and early-utility measurements. NDCG supports graded relevance.',
      limits='Offline labels are incomplete and exposure-biased. A single metric can ignore diversity, novelty, fairness or learning prerequisites.',
      mistakes='Mixing linear and exponential gain conventions, reporting sampled-negative results as full-catalog results, averaging pooled hits instead of query metrics unintentionally and duplicating IDs distort evaluation.',
      compare='Rating MSE measures numeric prediction errors. MRR emphasizes first success, recall emphasizes coverage and NDCG accounts for graded early placement.',
      exercise='Move b to rank one while keeping the same returned set. Answer: precision and recall stay unchanged but reciprocal rank increases from 0.5 to one.',
      problem='Can recall@k exceed one for valid deduplicated IDs and gold sets? Answer: no. The intersection cannot contain more members than the gold set.',
      quiz='Does MRR reward a second relevant item once the first relevant rank is fixed? A: yes; B: no. Answer B. Its query-level value depends only on first success.',
      project='Build a ranking-evaluation CLI with explicit candidate sets and graded labels. Deliver hand-calculation fixtures, empty-gold/tie policies, full versus sampled-candidate comparisons and a README explaining which product goals each metric misses.',
      interview='Why state the gain convention? Answer: different NDCG gains produce different scores and preferences. Why candidate-universe reporting? Answer: ranking among easy sampled distractors can exaggerate effectiveness.',
      summary='Ranking metrics encode different notions of utility. Fix candidates, labels, gains, ties and aggregation before comparing systems.',
      refs=[('Scikit-learn NDCG','https://scikit-learn.org/stable/modules/generated/sklearn.metrics.ndcg_score.html'),('Introduction to Information Retrieval evaluation','https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html')])

    rl_lessons()


def rl_lessons():
    author('specialized','agent-environment-states-actions-and-rewards',
      title='Reinforcement learning: agent, environment and episode contracts',
      intro='Reinforcement learning studies decisions whose consequences affect future observations and rewards. An agent chooses actions, an environment responds and a learning procedure uses collected experience. A tiny deterministic environment makes these interfaces concrete without suggesting real-world autonomy.',
      objective='implement reset/step semantics, calculate a discounted return and distinguish observations, states and terminal events.',
      why='A supervised label for the best action is often unavailable. Decisions can change later opportunities, so the objective depends on a sequence of outcomes rather than a single independent prediction.',
      use='A simulated routing or control task may require trading immediate cost against reaching a later goal. Real deployment requires a valid simulator, constrained actions and domain-specific risk evaluation; this lesson only uses a local toy line world.',
      intuition='An agent moves through a small game, observes what happened and receives feedback. A reward describes the objective supplied by the designer, which may or may not capture the behavior actually desired.',
      theory='The underlying state contains information needed for transition dynamics; the observation is what the agent receives and can be partial. Actions must belong to the defined action space. reset starts an episode and returns the initial observation and metadata. step returns a new observation, reward and episode-status information. A true terminal state ends the modeled task; a time-limit truncation stops data collection without necessarily ending the underlying process. These flags affect bootstrapping in value learning. Rewards may be sparse or delayed, and maximizing a proxy can exploit specification errors. Evaluation should separate training exploration from the chosen evaluation policy and use repeated seeds where stochasticity exists.',
      math=r'The discounted return from a start is $G_0=\sum_{t=0}^{T-1}\gamma^t r_{t+1}$. For $0\leq\gamma<1$, distant rewards receive smaller weights; episodic finite returns can also use gamma one under suitable conditions.',
      symbols=r'T is episode length, r_(t+1) reward after action t, gamma discount factor and G0 total discounted reward. State s, action a and next state s-prime describe one transition; an observation may not uniquely identify s.',
      derive='Reset to an initial state, choose a legal action, apply the environment transition and record the resulting reward. Continue until the task terminates or a collection limit truncates the episode. Multiply the first reward by one, the next by gamma and so on before summing. Do not confuse the reward received now with the value of all later outcomes.',
      numeric='For rewards [0,1,2] and gamma=0.5, return is zero plus 0.5 plus 0.25*2=1. In a three-position line world starting at zero, two right actions reach state two; the second action receives reward one and terminates.',
      code='''class LineWorld:
    def reset(self): self.state=0; self.done=False; return self.state,{}
    def step(self,action):
        if self.done: raise RuntimeError('reset after termination')
        if action not in (0,1): raise ValueError('action')
        self.state=max(0,min(2,self.state+(1 if action else -1)))
        self.done=self.state==2
        return self.state,float(self.done),self.done,False,{}
env=LineWorld(); assert env.reset()[0]==0
assert env.step(1)[:3]==(1,0.,False)
assert env.step(1)[:3]==(2,1.,True)
assert sum((.5**t)*r for t,r in enumerate([0.,1.,2.]))==1.''',
      numpy='''import numpy as np
rewards=np.array([0.,1.,2.]); discounts=.5**np.arange(3)
assert rewards@discounts==1.
observations=np.array([0,1,2]); assert observations.shape==(3,)''',
      framework=optional_example('Gymnasium documents the reset/step contract used by modern environments. This standard toy environment needs the optional package but no pretrained model or GPU.','''import gymnasium as gym
env=gym.make('FrozenLake-v1',is_slippery=False)
obs,info=env.reset(seed=1)
obs,reward,terminated,truncated,info=env.step(1)
assert env.observation_space.contains(obs)
assert isinstance(terminated,bool) and isinstance(truncated,bool)
env.close()'''),
      output='The environment reaches its goal in exactly two chosen moves. This verifies an interface and reward definition, not a learned policy or a useful real-world controller.',
      visual='agent action -> environment transition -> observation + reward + termination flags -> agent',
      practical='Document state, observation, actions, rewards and episode limits before selecting an algorithm. Keep the environment deterministic for interface tests, then add controlled stochastic tests separately.',
      assumptions='The line world is fully observed and deterministic with a simple terminal goal. Its reward is an intentionally narrow teaching objective.',
      advantages='A local environment makes delayed feedback and episode semantics testable without external systems. Transition traces are easy to inspect.',
      limits='Toy success does not establish simulator fidelity or real control performance. Reward design and partial observability can dominate algorithm choice.',
      mistakes='Stepping after termination, treating observations as guaranteed full states, merging truncation with termination and equating reward maximization with desired real behavior cause conceptual errors.',
      compare='Supervised learning predicts supplied labels; reinforcement learning learns from action-dependent feedback. Planning uses known dynamics; learning may estimate behavior from experience.',
      exercise='Add a step limit that truncates before the goal. Answer: return truncated true while keeping terminated false when the task itself has not ended. Require reset before collecting a fresh episode.',
      problem='For rewards [1,1,1] with gamma=0.9, calculate return. Answer: 1+0.9+0.81=2.71.',
      quiz='Is an observation always the complete environment state? A: yes; B: no. Answer B. Partial observability can hide information relevant to future transitions.',
      project='Build and document the line-world environment with action validation, terminal and truncation tests and a random-policy baseline. Deliver transition traces and a README explaining why it is a simulator exercise rather than deployed control.',
      interview='Why distinguish termination and truncation? Answer: one ends the modeled return while the other may only stop collection. Why define reward carefully? Answer: the learner optimizes the supplied proxy.',
      summary='RL begins with a precise sequential environment contract. Separate state, observation, immediate reward, return and episode stopping semantics.',
      refs=[('Gymnasium environment API','https://gymnasium.farama.org/api/env/'),('Sutton and Barto textbook','http://incompleteideas.net/book/the-book-2nd.html')])

    author('specialized','policies-and-mdp',
      title='Policies and Markov decision processes: values from transitions',
      intro='A Markov decision process specifies states, actions, transition probabilities and rewards. A policy chooses actions from states. Value functions summarize expected future return under a policy or an optimal decision rule.',
      objective='state the Markov assumption, derive a Bellman expectation equation and solve a small discounted policy value.',
      why='Sequential decisions need a model of how actions affect future opportunities. The MDP formalism separates the environment dynamics from the agent\'s policy and learning algorithm.',
      use='A simplified maintenance policy can trade inspection cost against future failures. The model is useful only if its state captures relevant history and transition/reward estimates reflect the intended setting.',
      intuition='A state value is the immediate reward plus the discounted value of where the next transition may lead. A policy supplies the action probabilities used to average those possibilities.',
      theory='The Markov property says the next transition distribution depends on current state/action rather than additional past history, once state is specified. An observation that omits relevant variables may violate that assumption for the agent. Policies can be deterministic or stochastic. State value averages over policy actions; action value conditions on one chosen action before following the policy. Bellman equations express consistency, not an optimization algorithm by themselves. For finite discounted MDPs with gamma below one and bounded rewards, policy evaluation has a unique fixed point. Optimality replaces policy averaging with a best-action choice under the model.',
      math=r'$V^\pi(s)=\sum_a\pi(a\mid s)\sum_{s\prime}P(s\prime\mid s,a)[r(s,a,s\prime)+\gamma V^\pi(s\prime)]$. For a fixed finite policy, $V=r_\pi+\gamma P_\pi V$, hence $(I-\gamma P_\pi)V=r_\pi$.',
      symbols=r'V-pi is expected discounted state value under policy pi, P transition probabilities, r expected transition reward and gamma discount. s-prime is a successor state. P-pi and r-pi average transitions/rewards under policy actions; I is the identity matrix.',
      derive='Separate the first reward from the remaining discounted return. Condition on the policy\'s action, then on the successor state. The remainder is the successor value under the same policy. Stack one equation per state into matrix form and solve the resulting linear system rather than explicitly inverting a matrix in code.',
      numeric='A single continuing state returns reward one and transitions to itself. With gamma=0.5, V=1+0.5V, so V=2. In a terminal state with no future rewards the value is zero under the chosen episodic convention.',
      code='''gamma=.5; reward=1.; value=reward/(1-gamma)
assert value==2.
assert reward+gamma*value==value
policy=[.25,.75]
assert sum(policy)==1. and all(p>=0 for p in policy)''',
      numpy='''import numpy as np
P=np.array([[.5,.5],[0.,1.]])
r=np.array([1.,0.]); gamma=.9
V=np.linalg.solve(np.eye(2)-gamma*P,r)
np.testing.assert_allclose(V,r+gamma*P@V,atol=1e-12)
assert abs(V[0]-1/.55)<1e-12 and V[1]==0.''',
      framework='NumPy solve is a professional linear-system primitive for this finite known-policy model. Large or unknown MDPs require iterative dynamic programming or sampled learning rather than constructing a dense transition matrix. The independent fixed-point assertion checks the solved equations, not model fidelity.',
      output='The computed values satisfy the Bellman equations exactly within numerical tolerance. The second state is represented as a zero-reward self-loop; its zero value matches the stated terminal-like convention.',
      visual='MDP dynamics + policy -> expected immediate reward / transition matrix -> Bellman fixed point -> state values',
      practical='Validate transition row sums and reward units. State whether rewards attach to states, actions or transitions. Check whether the chosen observation actually supports the Markov assumption.',
      assumptions='The finite example uses known stationary transitions and bounded rewards with gamma below one. Real process drift or hidden variables can invalidate its policy values.',
      advantages='The formalism makes assumptions explicit and supports exact small-model checks. Policy and environment responsibilities remain separate.',
      limits='State spaces can be enormous or partially observed. Incorrect dynamics yield precisely solved but misleading values.',
      mistakes='Using transition rows that do not sum to one, confusing policy probabilities with transition probabilities, assuming every observation is Markov and applying discounted uniqueness arguments at gamma one without conditions are errors.',
      compare='Dynamic programming uses known transitions; temporal-difference learning estimates values from sampled transitions. Partially observable problems require additional state estimation or history representations.',
      exercise='Change the continuing-state discount to 0.9. Answer: value becomes ten for reward one per step. The reward scale did not change; the effective future weighting did.',
      problem='Why not directly use matrix inverse in implementation? Answer: solving the linear system is generally more numerically appropriate and avoids explicitly forming an unnecessary inverse.',
      quiz='Does a Bellman expectation equation itself choose the optimal policy? A: yes; B: no. Answer B. It evaluates the policy appearing in the expectation; optimality needs an action-selection condition.',
      project='Define a two-state, two-action synthetic MDP with valid probabilities. Deliver policy evaluation, an optimal-action comparison, transition validation and sensitivity to model changes. Separate exact model values from empirical rollouts.',
      interview='What is Markov? Answer: current state/action suffice for the next transition distribution. How do V and Q differ? Answer: V averages the first policy action while Q conditions on it.',
      summary='Policies act within an MDP; values satisfy expected-return consistency equations. Exact solutions are valuable checks whose usefulness depends on the model assumptions.',
      refs=[('Sutton and Barto textbook','http://incompleteideas.net/book/the-book-2nd.html'),('NumPy solve','https://numpy.org/doc/stable/reference/generated/numpy.linalg.solve.html')])

    author('specialized','q-learning',
      title='Q-learning: sampled Bellman targets and terminal transitions',
      intro='Q-learning estimates action values from sampled transitions. Its target uses the best estimated next-state action value, while the behavior collecting data may explore. A small table exposes the update before neural approximation is introduced.',
      objective='derive a tabular Q-learning update, apply terminal-aware bootstrapping and train a bounded deterministic toy policy.',
      why='Exact transition probabilities may be unknown. Sampled experience can update a value table without constructing a complete environment model.',
      use='A local navigation simulator can provide transition samples for learning. Real applications need much stronger evidence about state representation, exploration costs and evaluation than success in a three-state teaching world.',
      intuition='Keep a score for every state-action pair. After trying an action, compare the current score with immediate reward plus the best estimated future score. Move partway toward that target.',
      theory='Q-learning is off-policy because the maximizing target need not use the behavior action that collected the data. In tabular finite stationary settings, convergence requires conditions such as sufficient visitation and appropriate learning-rate schedules; a fixed-rate short toy loop is not that theorem. True terminal transitions have no future task return. Time-limit truncation may still bootstrap if the underlying task continues, using the correct final observation. The max operator can overestimate noisy values, motivating variants such as double Q-learning. State aliasing and poor exploration can prevent reliable learning even when the update is implemented correctly.',
      math=r'$y=r+\gamma(1-d)\max_{a\prime}Q(s\prime,a\prime)$ and $Q(s,a)\leftarrow Q(s,a)+\alpha[y-Q(s,a)]$. Here d marks true task termination, not every collection cutoff.',
      symbols=r's,a are current state/action, s-prime successor state, r observed reward, gamma discount, alpha learning rate and y the sampled target. Q stores expected return estimates. d is one for true terminal transitions and zero otherwise.',
      derive='Start from the Bellman optimality target: immediate reward plus discounted best successor action value. Replace the transition expectation with one observed sample. Subtract the old estimate to form a temporal-difference error and add an alpha fraction. On terminal transitions, remove the successor term so nonexistent future value cannot inflate the update.',
      numeric='With Q=2, reward=1, gamma=0.9, next maximum=4 and alpha=0.5, nonterminal target=4.6 and new Q=3.3. If truly terminal, target=1 and new Q=1.5 regardless of the stored successor values.',
      code='''def update(old,reward,next_max,terminal,alpha=.5,gamma=.9):
    target=reward+(0. if terminal else gamma*next_max)
    return old+alpha*(target-old)
assert abs(update(2.,1.,4.,False)-3.3)<1e-12
assert update(2.,1.,999.,True)==1.5''',
      numpy='''import numpy as np
Q=np.zeros((3,2)); gamma=.9
# Fixed exploratory trajectory visits the two useful right actions repeatedly.
for _ in range(100):
    for s in [0,1]:
        nxt=s+1; terminal=nxt==2; reward=float(terminal)
        target=reward+(0. if terminal else gamma*Q[nxt].max())
        Q[s,1]+=.5*(target-Q[s,1])
np.testing.assert_allclose(Q[:2,1],[.9,1.],atol=1e-8)
assert Q[:2].argmax(axis=1).tolist()==[1,1]''',
      framework='NumPy is a suitable professional implementation for a finite table. Gymnasium supplies environment contracts for a broader loop, but the tested fixed trajectory intentionally does not claim coverage of all actions or a general convergence guarantee. Neural action-value frameworks are introduced in the DQN lesson.',
      output='The table learns the two repeatedly sampled useful actions in this deterministic fixture. Unvisited left-action entries remain zero; their values are not validated by this run.',
      visual='transition sample -> reward + terminal-aware max next Q -> TD error -> selected table entry update',
      practical='Log visitation counts, episode returns and independent evaluation episodes. Validate action/state ranges and termination semantics before tuning learning rates.',
      assumptions='The table has a finite fixed state/action space and the toy dynamics are stationary. The execution example visits a prescribed subset, so its claims are correspondingly limited.',
      advantages='Tabular Q-learning is compact, model-free and independently testable with exact small environments.',
      limits='Tables do not scale to high-dimensional observations. Exploration and convergence conditions matter, and noisy max estimates can be biased.',
      mistakes='Bootstrapping through a true terminal state, calling a fixed-rate toy run a convergence proof, confusing behavior and target policies and ignoring unvisited entries exaggerate success.',
      compare='SARSA uses the next behavior action in its target and is on-policy under the usual setup. Dynamic programming averages known transitions rather than sampling them.',
      exercise='Set alpha to one for a terminal reward of three. Answer: the selected entry becomes three immediately, replacing its previous estimate with the sampled target.',
      problem='Why is Q-learning called off-policy? Answer: its target follows a greedy next action even when the behavior policy explored a different action.',
      quiz='Should a true terminal target include gamma times an arbitrary stored terminal-state value? A: yes; B: no. Answer B. The modeled task has ended, so no future return is bootstrapped.',
      project='Extend the line world with both actions and an epsilon-greedy behavior policy. Deliver visitation heatmaps, bounded episodes, terminal tests, training curves and evaluation against the known small-model optimum.',
      interview='What is the TD error? Answer: target minus current estimate. Why care about visitation? Answer: unobserved state-action pairs cannot be reliably learned from absent evidence.',
      summary='Q-learning moves sampled action values toward a terminal-aware greedy target. Separate the update equation from exploration and convergence claims.',
      refs=[('Q-learning paper','https://link.springer.com/article/10.1007/BF00992698'),('Gymnasium time-limit handling','https://gymnasium.farama.org/tutorials/gymnasium_basics/handling_time_limits/')])

    author('specialized','exploration-and-exploitation',
      title='Exploration and exploitation: learning while choosing actions',
      intro='Exploitation chooses actions believed to be best; exploration collects information about alternatives. The balance affects both immediate reward and what the learner can know. A simple epsilon-greedy policy makes this tradeoff explicit without guaranteeing efficient exploration in every environment.',
      objective='derive epsilon-greedy action probabilities, implement seeded tie handling and separate exploratory training from policy evaluation.',
      why='Choosing only the currently highest estimated action can prevent discovering a better option. Estimates based on limited experience need additional observations, but information gathering can have a real cost.',
      use='A local bandit simulator can compare exploration policies under known reward distributions. Real recommendation experiments need authorization, exposure logging and product safeguards; this lesson runs only synthetic local selection.',
      intuition='Sometimes try another route to learn whether it is better. Random exploration is simple, but a coin flip does not know which uncertainty is useful or whether an action is costly.',
      theory='Epsilon-greedy selects a uniformly random legal action with probability epsilon and a greedy action otherwise. The random branch can choose the greedy action too, so epsilon is not the probability of choosing a nongreedy action. Tie handling must be explicit: first-index argmax can create arbitrary action bias; random selection among ties is another convention. A decaying epsilon schedule trades continued discovery against exploitation but may stop exploration too soon. Bandits lack state transitions, while MDP exploration must reach informative states through action sequences. Training returns under exploration and evaluation returns under a fixed policy measure different behavior. Multiple seeds and uncertainty reporting are important for stochastic comparisons.',
      math=r'With A legal actions and one unique greedy action, $P(a^*)=1-\epsilon+\epsilon/A$, while each other action has probability $\epsilon/A$. With m equally chosen greedy ties, each tied action receives $(1-\epsilon)/m+\epsilon/A$.',
      symbols=r'A counts legal actions, epsilon lies between zero and one, a-star is a unique maximizing estimated action and m counts tied maxima. Probabilities describe the specified behavior policy, not the chance that an action is truly optimal.',
      derive='Split selection into two mutually exclusive branches. The greedy branch contributes probability one minus epsilon to the selected maximum or shares it across ties. The uniform branch contributes epsilon divided by action count to every action. Add branch contributions for each action and verify the probabilities sum to one.',
      numeric='With four actions, epsilon=0.2 and one greedy action, its probability is 0.8+0.05=0.85; each other action gets 0.05. Thus nongreedy selection happens 15% of the time, not 20%.',
      code='''A=4; epsilon=.2
p=[epsilon/A]*A; p[2]+=1-epsilon
assert abs(p[2]-.85)<1e-12
assert abs(sum(p)-1)<1e-12
assert abs(1-p[2]-.15)<1e-12''',
      numpy='''import numpy as np
rng=np.random.default_rng(9); q=np.array([0.,0.,2.,0.]); epsilon=.2
actions=[]
for _ in range(10000):
    if rng.random()<epsilon: action=int(rng.integers(len(q)))
    else:
        tied=np.flatnonzero(q==q.max()); action=int(rng.choice(tied))
    actions.append(action)
frequency=np.bincount(actions,minlength=4)/len(actions)
assert abs(frequency[2]-.85)<.03
assert set(actions)=={0,1,2,3}''',
      framework='NumPy Generator provides an explicit local random-number source without mutating unrelated global RNG state. Professional RL frameworks expose exploration schedules, but their legal-action masking and evaluation modes still require tests. The fixture deliberately holds Q values fixed to check policy probabilities rather than learning an environment.',
      output='The sampled frequency is close to the analytically derived probability under a fixed seed and broad tolerance. It validates action sampling, not exploration efficiency or regret on a real task.',
      visual='estimated action values + legal actions -> explore coin -> uniform legal action / greedy tie policy -> action',
      practical='Log exploration rate, legal-action sets and visitation. Evaluate a fixed policy separately and compare several seeds. For constrained tasks, exclude forbidden actions before both random and greedy selection.',
      assumptions='The action set is finite and nonempty. Epsilon is in range and reward-generating dynamics remain fixed in the probability illustration.',
      advantages='Epsilon-greedy is easy to implement and reason about. Explicit randomness supports reproducible sampler tests.',
      limits='Uniform exploration may waste trials or fail to reach rare informative states. Decay schedules do not automatically satisfy useful coverage conditions.',
      mistakes='Equating epsilon with nongreedy probability, ignoring ties, exploring forbidden actions and comparing exploratory training returns with greedy evaluation returns mix different policies.',
      compare='Upper-confidence approaches use uncertainty estimates; Thompson sampling samples from a belief model. Their benefits depend on modeling assumptions and are not supplied by epsilon-greedy alone.',
      exercise='Set epsilon to one. Answer: all legal actions are uniform regardless of current values. Set epsilon to zero and verify only maximizing actions are selected under the tie policy.',
      problem='With two tied maxima among four actions and epsilon=0.2, what probability does each tied maximum get? Answer: 0.8/2+0.2/4=0.45; each remaining action gets 0.05.',
      quiz='With a unique best estimate, can the random exploration branch still choose that greedy action? A: yes; B: no. Answer A. Uniform random selection includes every legal action.',
      project='Implement a synthetic stationary three-arm bandit with known reward distributions. Deliver epsilon schedules, random and greedy baselines, multiple-seed cumulative rewards and visitation counts. Keep the environment local and distinguish simulated reward from real user benefit.',
      interview='Why can pure greedy learning get stuck? Answer: it may never collect evidence about alternatives. Why mask actions before exploration? Answer: random selection must obey the same legality constraints.',
      summary='Exploration changes both data collection and reward. Derive actual action probabilities, define ties and keep evaluation policies distinct.',
      refs=[('Sutton and Barto textbook','http://incompleteideas.net/book/the-book-2nd.html'),('NumPy Generator','https://numpy.org/doc/stable/reference/random/generator.html')])

    author('specialized','deep-q-networks',
      title='Deep Q-networks: replay, target networks and bootstrapped loss',
      intro='A Deep Q-network replaces a tabular action-value table with a neural function. Experience replay and a slower target network reduce particular instabilities caused by correlated samples and moving bootstrapped targets. They do not restore the simple guarantees of tabular Q-learning.',
      objective='construct a terminal-aware DQN target, gather selected-action predictions and separate online from target-network gradients.',
      why='High-dimensional observations make explicit state-action tables impractical. Function approximation shares information across inputs, but combining approximation, bootstrapping and off-policy data can destabilize learning.',
      use='An agent in a local simulator may receive continuous sensor vectors. A small neural network can output one value per discrete action, while replay stores previous transitions for bounded minibatch updates.',
      intuition='Train a predictor against yesterday\'s more slowly changing answer key rather than letting every update instantly rewrite both the prediction and its target. Replay mixes older examples so consecutive correlated events do not dominate each minibatch.',
      theory='The online network predicts Q for each action; select only the column for the action actually taken when computing the transition loss. The target network supplies next-state values with gradient recording disabled. Periodic hard copies or soft updates synchronize target parameters. Replay stores state, action, reward, next state and stopping semantics; capacity and sampling define the data distribution. Huber loss can reduce the influence of large TD residuals compared with squared error. Standard DQN uses a max over target-network outputs; Double DQN separates action selection from evaluation. Discrete-action DQN is not directly a continuous-action policy.',
      math=r'$y_i=r_i+\gamma(1-d_i)\max_a Q_{\bar\theta}(s_i\prime,a)$. A simple objective is $L=(2B)^{-1}\sum_i(Q_\theta(s_i,a_i)-\operatorname{stopgrad}(y_i))^2$.',
      symbols=r'B is minibatch size, theta online parameters and theta-bar target parameters. d marks true termination, r reward, s-prime successor state and a_i the recorded action. stopgrad treats the target as constant during this update; the half factor simplifies derivative scaling.',
      derive='Sample a replay minibatch. Compute online action scores for current states and gather the recorded-action values. Compute successor target scores without gradients, take their action maximum and remove future value for terminal transitions. Subtract fixed targets from selected online predictions, apply a loss and update online parameters. Synchronize target state only according to the chosen schedule.',
      numeric='Two transitions have rewards [1,2], next maximum values [4,100], terminal flags [false,true] and gamma=0.9. Targets are [4.6,2], not [4.6,92]. With current selected predictions [3,3], half-mean squared loss is ((-1.6)^2+1)/4=0.89.',
      code='''reward=[1.,2.]; next_max=[4.,100.]; terminal=[False,True]; pred=[3.,3.]
target=[r+(0. if d else .9*n) for r,n,d in zip(reward,next_max,terminal)]
loss=sum((p-y)**2 for p,y in zip(pred,target))/(2*len(pred))
assert abs(target[0]-4.6)<1e-12 and target[1]==2.
assert abs(loss-.89)<1e-12''',
      numpy='''import numpy as np
Q=np.array([[3.,1.],[0.,3.]])
actions=np.array([0,1]); selected=Q[np.arange(2),actions]
np.testing.assert_allclose(selected,[3.,3.])
reward=np.array([1.,2.]); done=np.array([False,True]); nxt=np.array([4.,100.])
target=reward+.9*(~done)*nxt
np.testing.assert_allclose(target,[4.6,2.])''',
      framework=optional_example('This complete PyTorch minibatch update uses tiny synthetic state tensors. It tests target detachment and action gathering, not a trained agent or game score.','''import torch
torch.manual_seed(2)
online=torch.nn.Linear(2,2); target=torch.nn.Linear(2,2)
target.load_state_dict(online.state_dict()); target.eval()
opt=torch.optim.SGD(online.parameters(),lr=.01)
states=torch.tensor([[1.,0.],[0.,1.]]); actions=torch.tensor([0,1])
reward=torch.tensor([1.,2.]); done=torch.tensor([False,True])
with torch.no_grad(): y=reward+.9*(~done)*target(states).max(dim=1).values
chosen=online(states).gather(1,actions[:,None]).squeeze(1)
loss=torch.nn.functional.smooth_l1_loss(chosen,y)
opt.zero_grad(); loss.backward(); opt.step()
assert not y.requires_grad and all(p.grad is None for p in target.parameters())'''),
      output='The terminal sample ignores an arbitrarily large successor value. The selected-action array excludes unchosen action columns. The optional update checks that gradients stay out of target parameters.',
      visual='replay minibatch -> online selected Q --------> TD loss -> online update\n               -> detached target max + reward -> fixed target\n                            online -> scheduled target synchronization',
      practical='Test terminal handling, action indices and target synchronization before long runs. Log TD losses, returns, exploration, replay coverage and several evaluation seeds. Save both networks and training state for resumption.',
      assumptions='Actions are finite and discrete, the observation representation is adequate and replay data are compatible with the task. Synthetic minibatches do not establish stable long-run learning.',
      advantages='Neural approximation supports large observation spaces; replay reuses data and target networks reduce immediate target movement.',
      limits='Training can remain unstable and sample-intensive. Reward specification, simulator mismatch and exploration remain unresolved by the architecture.',
      mistakes='Backpropagating through target values, fitting every action to the same transition reward, bootstrapping terminal states and reporting a one-step loss as agent performance are incorrect.',
      compare='Tabular Q-learning stores explicit entries. DQN shares neural parameters; Double DQN modifies max-target bias, while policy-gradient methods optimize a policy through a different objective.',
      exercise='Mark both transitions terminal. Answer: targets become [1,2] regardless of successor outputs. Add this as a regression test.',
      problem='For half-mean squared loss over B samples, what is derivative with respect to selected prediction q_i? Answer: (q_i-y_i)/B because y_i is detached.',
      quiz='Should target-network outputs receive gradients during the ordinary DQN TD update? A: yes; B: no. Answer B. They are fixed bootstrapping targets for that update.',
      project='Create an optional CPU DQN for the documented line world, with bounded replay and target synchronization. Deliver tabular baseline comparisons, terminal tests, several seeds and actual evaluation returns. State that toy success does not demonstrate real-world control readiness.',
      interview='Why replay? Answer: reuse data and reduce immediate temporal correlation in minibatches. Why target networks? Answer: slow the changes in bootstrapped targets, without guaranteeing convergence.',
      summary='DQN combines neural Q values with replay and detached target estimates. Check action selection, terminal masks and network synchronization before interpreting learning curves.',
      refs=[('DQN paper','https://arxiv.org/abs/1312.5602'),('PyTorch DQN tutorial','https://docs.pytorch.org/tutorials/intermediate/reinforcement_q_learning.html')])


if __name__=='__main__': run()
