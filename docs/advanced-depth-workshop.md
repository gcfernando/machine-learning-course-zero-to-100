# 🔬 Advanced objective workshop

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Work the example and check the result</strong></p>

**Before you run the example.** What does changing the penalty do when the training rows stay fixed? Use [the data in lesson 14.3](../14-model-training-and-optimization/03-regularization-techniques/README.md#lesson-14-3-step-4) and [its worked reasoning](../14-model-training-and-optimization/03-regularization-techniques/README.md#lesson-14-3-step-5) to make a prediction. After the lab, [trace the application response](../14-model-training-and-optimization/03-regularization-techniques/README.md#lesson-14-3-step-7) and [try the lesson exercise](../14-model-training-and-optimization/03-regularization-techniques/README.md#lesson-14-3-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->
This workshop repairs concrete depth gaps found while reviewing the K21–K41 subject routes. Complete the linked numbered lesson, Python functions, arithmetic, probability and gradient bridges first. The examples use Python 3.12 and its standard library. Save a block in your own file and run it from any writable folder, or run the supplied checker from the course root.

```text
python tools/check_advanced_depth.py
```

Each case contains a worked calculation, explicit output, a changed-input exercise, a worked solution and a fresh retry. Predict and explain your result before opening either solution. A synthetic objective, fixed coefficient or supplied probability is identified beside its calculation. Framework installation and large-model claims require their own evidence.

| Case | What you will check |
|---|---|
| [Compare L1, L2, Elastic Net and decoupled decay](#penalties) | L1 regularization., L2 regularization., Elastic Net., Weight decay. |
| [Distinguish stochastic training changes and capacity limits](#training-changes) | Dropout., Label smoothing., Noise injection., Data augmentation., Model pruning., Capacity control., Early stopping. |
| [Search a declared space and preserve the final test](#search-spaces) | Hyperparameter search spaces., Grid search., Random search., Resource-aware optimization., Reproducible experiment tracking., Validation overfitting. |
| [Update a finite Bayesian surrogate and choose expected improvement](#bayesian-search) | Bayesian optimization. |
| [Allocate successive-halving and Hyperband budgets](#halving) | Successive halving., Hyperband., Multi-fidelity optimization. |
| [Copy a good training state and explore its rate](#population) | Population-based training. |
| [Search two tiny neural architectures under a parameter budget](#architecture) | Automated Machine Learning., Neural Architecture Search. |
| [Sum and decode paths in a categorical Hidden Markov Model](#hmm) | Hidden Markov Models., Probabilistic graphical models. |
| [Normalize a linear-chain conditional model over label sequences](#crf) | Conditional Random Fields. |
| [Transform a density with an invertible map](#normalizing-flow) | Normalizing flows. |
| [Compare a score, a denoising target and a flow velocity](#flow-score) | Score-based generative models., Flow matching., Diffusion models. |
| [Check discriminator and generator update directions](#gan) | Generative Adversarial Networks. |

<a id="penalties"></a>

## Compare L1, L2, Elastic Net and decoupled decay

<!-- advanced-depth-case: penalties -->

A one-coordinate fitting problem makes shrinkage visible. Minimize half the squared distance between w and a fitted signal z, plus lambda1 times |w| plus half lambda2 times w squared. Its minimizer is soft_threshold(z, lambda1)/(1+lambda2). L1 can make a coefficient exactly zero, L2 shrinks continuously, and Elastic Net combines both. These statements use this declared objective scaling and an unpenalized intercept is outside the fixture.

For an adaptive gradient step, a coupled L2 gradient is divided by the preconditioner. Decoupled decay multiplies the old weight by (1 − learning_rate × decay), separately from the preconditioned data gradient. With preconditioner one the steps agree under matching conventions. With another preconditioner they generally differ. Fit scaling and select penalties within development data before inspecting a final test.

### Run the worked example

```python
from math import copysign, isclose
def shrink(z, l1, l2):
    return copysign(max(abs(z)-l1, 0), z)/(1+l2)
assert shrink(.2, .5, 0) == 0
assert isclose(shrink(3, 0, 1), 1.5)
assert isclose(shrink(3, 1, 1), 1)
w, gradient, rate, decay, denominator = 2., 1., .1, .2, 2.
coupled = w-rate*(gradient+decay*w)/denominator
decoupled = w*(1-rate*decay)-rate*gradient/denominator
assert isclose(coupled, 1.93) and isclose(decoupled, 1.91)
print('L1 L2 ElasticNet', [shrink(3,1,0),shrink(3,0,1),shrink(3,1,1)])
print('coupled decoupled', round(coupled,3), round(decoupled,3))
```

Expected output

```text
L1 L2 ElasticNet [2.0, 1.5, 1.0]
coupled decoupled 1.93 1.91
```

> [!TIP]
> **Exercise.** Use z = −2, lambda1 = .5 and lambda2 = 1. Compute the Elastic Net solution. Set the update denominator to one and compare the two decay updates.

<details><summary><strong>Worked solution</strong></summary>

Soft-thresholding gives −1.5 and division by two gives −.75. Both one-denominator updates give 1.86. Agreement in that case does not establish agreement for adaptive denominators.

</details>

### Fresh retry

Use z = .4, lambda1 = .5 and lambda2 = 2. What is the fitted coefficient?

<details><summary><strong>Retry solution</strong></summary>

It is zero because the L1 threshold removes .4 before the positive L2 denominator is applied.

</details>

**Readiness check.** Continue when your changed calculation agrees, you can explain its assumptions, and you can name which information was supplied, fitted or reserved. If your result differs, inspect the declared formula and units before using the retry.

[Linear-model objectives](https://scikit-learn.org/1.6/modules/linear_model.html) · [Decoupled decay paper](https://arxiv.org/abs/1711.05101)

<a id="training-changes"></a>

## Distinguish stochastic training changes and capacity limits

<!-- advanced-depth-case: training-changes -->

For inverted dropout, keep activation a with probability q and return a/q when kept, otherwise zero. Averaging over the mask distribution preserves a. Individual training predictions still change. Inference disables this mask. Label smoothing replaces a one-hot target with (1−epsilon) times that target plus epsilon/K per class under the convention here. Noise injection perturbs the training input under a stated distribution. Augmentation additionally requires a target-preservation argument, such as a horizontal flip of a symmetric parcel category. A flip can invalidate a directional arrow label.

Pruning sets selected weights or structures to zero under a declared rule and changes capacity. Sparse values alone need runtime support to yield faster inference. Early stopping saves the checkpoint selected by development loss and restores it for final evaluation. It constrains the fitted procedure through selection time, and requires preserving that checkpoint's state.

### Run the worked example

```python
from math import isclose
a, q = 6., .75
assert isclose(q*(a/q)+(1-q)*0, a)
target = [(1-.1)*int(i==1)+.1/3 for i in range(3)]
assert isclose(sum(target),1) and target[1]>target[0]
weights=[.05,1.,-.8]
pruned=[w if abs(w)>=.1 else 0. for w in weights]
losses=[.8,.5,.6]
epoch=min(range(len(losses)),key=lambda i:(losses[i],i))
assert epoch==1 and pruned==[0.,1.,-.8]
print('kept activation', a/q, 'expected', a)
print('smoothed', [round(p,6) for p in target])
checkpoints=[{'weight':i+1} for i in range(len(losses))]
restored=checkpoints[epoch].copy()
assert restored['weight']==2
noise=[-.1,.1];augmented=[a+n for n in noise]
assert isclose(sum(augmented)/len(augmented),a)
image=[[1,0],[1,0]]
flipped=[row[::-1] for row in image]
assert [row[::-1] for row in flipped]==image
print('pruned',pruned,'checkpoint epoch',epoch)
```

Expected output

```text
kept activation 8.0 expected 6.0
smoothed [0.033333, 0.933333, 0.033333]
pruned [0.0, 1.0, -0.8] checkpoint epoch 1
```

> [!TIP]
> **Exercise.** For a = 4 and q = .5 compute a kept activation and its expectation. Smooth class zero with epsilon .2 over two classes. Pick a checkpoint from losses [.4,.3,.35].

<details><summary><strong>Worked solution</strong></summary>

Kept activation is eight and expectation is four. The smoothed target is [.9,.1]. Save zero-based epoch one, whose loss is .3.

</details>

### Fresh retry

A classifier reads left-arrow versus right-arrow images. Is a horizontal flip label-preserving?

<details><summary><strong>Retry solution</strong></summary>

It changes that task label. Either transform the label consistently or exclude the augmentation under the task contract.

</details>

**Readiness check.** Continue when your changed calculation agrees, you can explain its assumptions, and you can name which information was supplied, fitted or reserved. If your result differs, inspect the declared formula and units before using the retry.

[Dropout API](https://github.com/pytorch/pytorch/blob/v2.6.0/torch/nn/modules/dropout.py) · [Cross-entropy smoothing convention](https://github.com/pytorch/pytorch/blob/v2.6.0/torch/nn/modules/loss.py)

<a id="search-spaces"></a>

## Search a declared space and preserve the final test

<!-- advanced-depth-case: search-spaces -->

A search space defines eligible configurations before scores are opened. Grid search visits the Cartesian product. Random search samples from declared distributions and can revisit configurations. A log-uniform draw gives equal mass to equal log intervals, which is useful when rates span orders of magnitude. Seed reproducibility requires recording the generator, configuration, data, code and environment.

The fixture's score function is a declared synthetic development landscape, not a fitted model's achievement. Its known minimum lets us test proposal and selection mechanics. Increasing the number of development trials can overfit that development evidence. Use an outer evaluation or an untouched final test for the full selected procedure. Choose a tie rule and enforce resource constraints before ranking.

### Run the worked example

```python
import itertools, math, random
def development_error(rate, width):
    return (math.log10(rate)+1)**2 + (width-2)**2
grid=list(itertools.product([.01,.1,1.],[1,2]))
eligible=[(r,w) for r,w in grid if w<=2]
best=min(eligible,key=lambda c:(development_error(*c),c))
rng=random.Random(12)
rates=[10**rng.uniform(-2,0) for _ in range(4)]
assert best==(.1,2) and len(grid)==6
assert all(.01<=r<=1 for r in rates)
print('grid trials',len(grid),'selected',best)
import hashlib,json
record={'seed':12,'space':grid,'selected':best,'training_id':'fixture-v1',
        'code_id':'search-v1','python_contract':'3.12 stdlib'}
fingerprint=hashlib.sha256(json.dumps(record,sort_keys=True).encode()).hexdigest()
assert len(fingerprint)==64 and record['selected']==best
print('random rates in range',len(rates))
```

Expected output

```text
grid trials 6 selected (0.1, 2)
random rates in range 4
```

> [!TIP]
> **Exercise.** Add width three to the grid but retain the width-at-most-two budget. How many grid combinations exist, and how many are eligible?

<details><summary><strong>Worked solution</strong></summary>

Nine combinations exist and six are eligible. Budget filtering excludes three before selection. The final test still supplies no candidate-selection feedback.

</details>

### Fresh retry

Change the random seed. Which property is preserved?

<details><summary><strong>Retry solution</strong></summary>

The support [.01,1] and the sampling distribution are preserved. The exact sampled sequence generally changes.

</details>

**Readiness check.** Continue when your changed calculation agrees, you can explain its assumptions, and you can name which information was supplied, fitted or reserved. If your result differs, inspect the declared formula and units before using the retry.

[Scikit-learn search and nested evaluation](https://scikit-learn.org/1.6/modules/grid_search.html)

<a id="bayesian-search"></a>

## Update a finite Bayesian surrogate and choose expected improvement

<!-- advanced-depth-case: bayesian-search -->

Bayesian optimization uses a surrogate distribution over objective values, updates it with observed trials, and chooses another configuration with an acquisition rule. This small surrogate has two possible response curves H1 and H2, each initially equally likely. A noisy observation at A has standard deviation .2. Bayes' rule reweights the curves using their Gaussian likelihoods. Expected improvement averages max(best_observed − proposed_value,0) for minimization.

The code uses enumeration over a finite hypothesis space so every posterior and acquisition value is visible. Practical Gaussian-process or density-based surrogates generalize differently. The fixture evaluates latent curve values under a specified observation-noise model and makes no universal efficiency claim.

### Run the worked example

```python
from math import exp, isclose
curves=[{'A':.1,'B':.4,'C':.9},{'A':.5,'B':.2,'C':.1}]
observed, sigma=.2,.2
likelihood=[exp(-.5*((h['A']-observed)/sigma)**2) for h in curves]
posterior=[v/sum(likelihood) for v in likelihood]
best_observed=observed
ei={c:sum(p*max(best_observed-h[c],0) for p,h in zip(posterior,curves))
    for c in ['B','C']}
proposal=min(ei,key=lambda c:(-ei[c],c))
assert isclose(sum(posterior),1) and proposal=='C'
assert posterior[0]>.7 and ei['C']>ei['B']
print('posterior', [round(p,6) for p in posterior])
print('expected improvement', {c:round(v,6) for c,v in ei.items()}, 'next',proposal)
```

Expected output

```text
posterior [0.731059, 0.268941]
expected improvement {'B': 0.0, 'C': 0.026894} next C
```

> [!TIP]
> **Exercise.** Set best_observed to .15 while preserving the posterior. Which proposal has positive expected improvement?

<details><summary><strong>Worked solution</strong></summary>

Only C has positive EI. H2 assigns C value .1, improving by .05 with posterior probability about .268941. B has latent values .4 or .2, both worse than .15.

</details>

### Fresh retry

If the two hypotheses give identical observations at A, how does this one observation change their equal prior odds?

<details><summary><strong>Retry solution</strong></summary>

It leaves them equal because their likelihoods agree. It may still change other parts of a richer model.

</details>

**Readiness check.** Continue when your changed calculation agrees, you can explain its assumptions, and you can name which information was supplied, fitted or reserved. If your result differs, inspect the declared formula and units before using the retry.

[Bayesian search context and resource allocation](https://arxiv.org/abs/1603.06560)

<a id="halving"></a>

## Allocate successive-halving and Hyperband budgets

<!-- advanced-depth-case: halving -->

A fidelity is a cheaper approximation to the final objective, such as fewer training epochs. Successive halving evaluates many candidates at low resource, keeps a fraction and increases resource for survivors. It can eliminate a slow starter. Hyperband runs several such brackets to trade the number of initial configurations against their starting resource.

For maximum resource R = 9 and reduction eta = 3, s_max = floor(log_eta R) = 2 and B = (s_max+1)R = 27. Bracket s starts with n = ceil((B/R) eta^s/(s+1)) configurations and resource r = R eta^(−s). Each rung uses floor(n eta^(−i)) configurations at resource r eta^i. The table counts a fresh evaluation's total resource at each rung. Continuation from saved checkpoints would have a different incremental-work total. This is the schedule itself, with no claimed fit or performance advantage.

### Run the worked example

```python
from math import ceil, floor
eta,R,smax=3,9,2
B=(smax+1)*R
brackets=[]
for s in range(smax,-1,-1):
    n=ceil((B/R)*(eta**s)/(s+1));r=R/(eta**s)
    rungs=[(floor(n/(eta**i)),int(r*eta**i)) for i in range(s+1)]
    brackets.append(rungs)
assert brackets==[[(9,1),(3,3),(1,9)],[(5,3),(1,9)],[(3,9)]]
print('brackets',brackets)
print('fresh-fit budgets',[sum(n*r for n,r in b) for b in brackets])
early={'fast':.2,'slow':.8};late={'fast':.4,'slow':.1}
survivor=min(early,key=early.get)
assert survivor=='fast' and min(late,key=late.get)=='slow'
print('early survivor',survivor,'final best',min(late,key=late.get))
```

Expected output

```text
brackets [[(9, 1), (3, 3), (1, 9)], [(5, 3), (1, 9)], [(3, 9)]]
fresh-fit budgets [27, 24, 27]
early survivor fast final best slow
```

> [!TIP]
> **Exercise.** With eta = 2, four candidates and rungs at resource one, two and four, write the survivor counts. Under fresh fits, count the total resource.

<details><summary><strong>Worked solution</strong></summary>

Counts are four, two and one. Total resource is 4×1 + 2×2 + 1×4 = 12. Checkpoint continuation changes paid incremental work, not the declared final fidelity.

</details>

### Fresh retry

If an epoch-one loss is a poor predictor of epoch-nine loss, what should a budget designer inspect?

<details><summary><strong>Retry solution</strong></summary>

Inspect rank stability and slow-starting learning curves on development tasks, increase starting fidelity or compare other brackets, and evaluate the whole selection procedure independently.

</details>

**Readiness check.** Continue when your changed calculation agrees, you can explain its assumptions, and you can name which information was supplied, fitted or reserved. If your result differs, inspect the declared formula and units before using the retry.

[Hyperband algorithm and brackets](https://arxiv.org/abs/1603.06560) · [Successive-halving interfaces](https://scikit-learn.org/1.6/modules/grid_search.html)

<a id="population"></a>

## Copy a good training state and explore its rate

<!-- advanced-depth-case: population -->

Population-based training maintains concurrent model states and settings. Periodic exploitation replaces a weak member with a stronger member's checkpoint. Exploration perturbs settings, yielding a training-time schedule. Copying only the learning rate leaves the weak parameters behind and changes that procedure. Copy optimizer and scheduler state when the actual optimizer requires them.

Two scalar models here fit (w−3)². A population step selects the lower loss, copies its scalar state to the worse member and perturbs that member's rate. This synchronous teaching variant exposes state inheritance. The original population-based training method is asynchronous and uses a fixed total compute budget. Our two-member example illustrates the mechanism and requires no distributed training system.

### Run the worked example

```python
from copy import deepcopy
from math import isclose
members=[{'w':0.,'rate':.1},{'w':0.,'rate':.4}]
for m in members:
    m['w']-=m['rate']*2*(m['w']-3)
best=min(range(2),key=lambda i:(members[i]['w']-3)**2)
loser=1-best
members[loser]=deepcopy(members[best])
members[loser]['rate']*=.5
assert best==1 and isclose(members[loser]['w'],2.4)
assert isclose(members[loser]['rate'],.2)
for m in members:m['w']-=m['rate']*2*(m['w']-3)
assert isclose(members[0]['w'],2.64) and isclose(members[1]['w'],2.88)
print('best copied from',best)
print('next weights',[round(m['w'],3) for m in members])
```

Expected output

```text
best copied from 1
next weights [2.64, 2.88]
```

> [!TIP]
> **Exercise.** Copy the best checkpoint w = 2.4 but set the explored rate to .1. Compute one next update. What happens if only the rate is copied to a weak w = .6?

<details><summary><strong>Worked solution</strong></summary>

Inherited state moves to 2.52. The weak state with the same .1 rate moves to 1.08. Hyperparameter copying alone does not reproduce checkpoint inheritance.

</details>

### Fresh retry

Can performance on the development cohort that repeatedly selects population members be reported as untouched final evaluation?

<details><summary><strong>Retry solution</strong></summary>

No. The population has adapted to those outcomes. Reserve separate final evidence for the entire selection procedure.

</details>

**Readiness check.** Continue when your changed calculation agrees, you can explain its assumptions, and you can name which information was supplied, fitted or reserved. If your result differs, inspect the declared formula and units before using the retry.

[Population-based training paper](https://arxiv.org/abs/1711.09846)

<a id="architecture"></a>

## Search two tiny neural architectures under a parameter budget

<!-- advanced-depth-case: architecture -->

AutoML can search preprocessing, estimator families and settings under a common data and resource contract. Neural architecture search searches network structure. Here the architecture candidates have one ReLU unit h1(x)=max(x,0), or two units h1(x) and h2(x)=max(−x,0). Their hidden weights are fixed by design. Only output weights are fitted on training examples [−1,0,1] with target |x|. Fitting each head by least squares gives a transparent constrained architecture search.

Development inputs [−2,2] choose between these candidates. Width two represents the target on both sides, while width one loses the negative side. This limited search neither trains hidden weights nor implements a general AutoML framework. The data roles, architecture menu and output-weight budget are fixed before development scoring. A final evaluation would use fresh data after this choice.

### Run the worked example

```python
training=[(-1.,1.),(0.,0.),(1.,1.)]
development=[(-2.,2.),(2.,2.)]
def fit(width):
    features=[lambda x:max(x,0),lambda x:max(-x,0)][:width]
    # These two columns have zero cross-product on this fixture.
    weights=[sum(f(x)*y for x,y in training)/sum(f(x)**2 for x,y in training)
             for f in features]
    return lambda x:sum(w*f(x) for w,f in zip(weights,features))
errors={w:sum(abs(fit(w)(x)-y) for x,y in development)/len(development)
        for w in [1,2]}
chosen=min(errors,key=lambda w:(errors[w],w))
assert errors=={1:1.,2:0.} and chosen==2
print('development MAE',errors,'chosen width',chosen)
budget=1
eligible=[w for w in errors if w<=budget]
assert min(eligible,key=errors.get)==1
print('one-output-weight budget',eligible)
```

Expected output

```text
development MAE {1: 1.0, 2: 0.0} chosen width 2
one-output-weight budget [1]
```

> [!TIP]
> **Exercise.** The budget permits two output weights and a fresh evaluation input is −3 with target three. Predict both architectures and their absolute errors without refitting.

<details><summary><strong>Worked solution</strong></summary>

Width one predicts zero with error three. Width two predicts three with error zero. This single fresh case checks the stated function and supplies weak population evidence.

</details>

### Fresh retry

If every candidate is rejected by a zero-parameter budget, may the search silently deploy width one?

<details><summary><strong>Retry solution</strong></summary>

No. Report that the eligible set is empty and revisit the requirement with its owner.

</details>

**Readiness check.** Continue when your changed calculation agrees, you can explain its assumptions, and you can name which information was supplied, fitted or reserved. If your result differs, inspect the declared formula and units before using the retry.

[Scikit-learn search boundaries](https://scikit-learn.org/1.6/modules/grid_search.html) · [Neural architecture search survey](https://arxiv.org/abs/1808.05377)

<a id="hmm"></a>

## Sum and decode paths in a categorical Hidden Markov Model

<!-- advanced-depth-case: hmm -->

A Hidden Markov Model defines an initial hidden-state distribution, a transition distribution and an emission distribution. For a state path, multiply its initial probability, each transition probability and each observed symbol's probability conditioned on its state. Summing all paths gives the observation likelihood. The highest-probability path gives joint MAP sequence decoding. Choosing each state's marginal maximum can produce a different path.

Two hidden machine conditions, H and C, emit symbols A and B. All model probabilities here are supplied, so this is inference under a known model. Training would estimate them on permitted training sequences. Enumeration is exponential in sequence length. Forward recursion computes the likelihood efficiently; Viterbi computes the best path with dynamic programming. Use log space and stable normalization for long sequences.

### Run the worked example

```python
from itertools import product
from math import isclose
initial={'H':.6,'C':.4}
transition={'H':{'H':.7,'C':.3},'C':{'H':.4,'C':.6}}
emission={'H':{'A':.8,'B':.2},'C':{'A':.1,'B':.9}}
def infer(observations):
    weights={}
    for path in product(initial,repeat=len(observations)):
        p=initial[path[0]]*emission[path[0]][observations[0]]
        for t in range(1,len(path)):
            p*=transition[path[t-1]][path[t]]*emission[path[t]][observations[t]]
        weights[path]=p
    likelihood=sum(weights.values())
    return likelihood,max(weights,key=weights.get),{k:v/likelihood for k,v in weights.items()}
likelihood,path,posterior=infer(['A','B'])
assert isclose(likelihood,.2216) and path==('H','C')
assert isclose(sum(posterior.values()),1)
print('likelihood',round(likelihood,4),'MAP path',''.join(path))
```

Expected output

```text
likelihood 0.2216 MAP path HC
```

> [!TIP]
> **Exercise.** Change the observed sequence to A,A. Enumerate the H,H and H,C terms, the total likelihood and the MAP path.

<details><summary><strong>Worked solution</strong></summary>

H,H contributes .6×.8×.7×.8 = .2688. H,C contributes .6×.8×.3×.1 = .0144. C,H contributes .0128 and C,C .0024. Total .2984, with H,H as the MAP path.

</details>

### Fresh retry

Does the likelihood .2984 equal the posterior probability of H,H?

<details><summary><strong>Retry solution</strong></summary>

No. The posterior is .2688/.2984, approximately .900804. The likelihood sums all paths before conditioning on the observations.

</details>

**Readiness check.** Continue when your changed calculation agrees, you can explain its assumptions, and you can name which information was supplied, fitted or reserved. If your result differs, inspect the declared formula and units before using the retry.

[HMM model and inference tutorial](https://hmmlearn.readthedocs.io/en/stable/tutorial.html)

<a id="crf"></a>

## Normalize a linear-chain conditional model over label sequences

<!-- advanced-depth-case: crf -->

A linear-chain CRF models P(labels | observed input) using a globally normalized score. Our score adds a feature for matching each observed hint and a feature for label agreement across an edge. Exponentiate every path score and divide by a partition function that sums all label paths for this input. Input features can overlap because the model does not factorize a generative input distribution.

For observations with local hints [0,1], label-match weight one and same-label edge weight .5, the preferred sequence is 0,1. Increasing the edge weight can favor equal labels despite a local mismatch. Enumeration exposes the partition function on four paths. Real chain inference uses dynamic programming. Fitting CRF weights requires labeled training sequences and regularized conditional likelihood; this case supplies weights to isolate inference.

### Run the worked example

```python
from itertools import product
from math import exp,isclose
def conditional(hints,edge):
    scores={path:sum(int(a==b) for a,b in zip(path,hints))+edge*int(path[0]==path[1])
            for path in product([0,1],repeat=2)}
    z=sum(exp(s) for s in scores.values())
    probabilities={path:exp(s)/z for path,s in scores.items()}
    return scores,probabilities
scores,probabilities=conditional([0,1],.5)
assert scores[(0,1)]==2 and max(scores,key=scores.get)==(0,1)
assert isclose(sum(probabilities.values()),1)
print('path probabilities',{''.join(map(str,p)):round(v,6) for p,v in probabilities.items()})
```

Expected output

```text
path probabilities {'00': 0.258274, '01': 0.425822, '10': 0.057629, '11': 0.258274}
```

> [!TIP]
> **Exercise.** Set the same-label edge weight to two. Which paths have the highest score, and what deterministic tie rule would you declare?

<details><summary><strong>Worked solution</strong></summary>

00 and 11 each score three. 01 scores two and 10 zero. Declare a tie rule such as lexicographically smallest path before evaluation, which chooses 00.

</details>

### Fresh retry

Why is a normalized per-position softmax not automatically this CRF?

<details><summary><strong>Retry solution</strong></summary>

It does not include this globally normalized interaction over full label paths. A CRF partition function depends on the allowed sequences and their joint scores.

</details>

**Readiness check.** Continue when your changed calculation agrees, you can explain its assumptions, and you can name which information was supplied, fitted or reserved. If your result differs, inspect the declared formula and units before using the retry.

[Sutton and McCallum CRF tutorial](https://arxiv.org/abs/1011.4088)

<a id="normalizing-flow"></a>

## Transform a density with an invertible map

<!-- advanced-depth-case: normalizing-flow -->

A normalizing flow transforms a tractable base density through an invertible map and accounts for the Jacobian determinant. With z standard normal and x = a z + b, a nonzero, inverse z = (x−b)/a and log p_X(x) = log p_Z(z) − log |a|. Forgetting the determinant gives the wrong density scale even when sample transformation works.

The scalar affine map has exact inverse and determinant. Learned multi-layer flows compose these quantities. Each layer must satisfy its invertibility and density-evaluation contract. This example verifies the density formula and a round trip, rather than claiming that an arbitrary neural decoder has an available inverse.

### Run the worked example

```python
from math import log,pi,isclose
def flow_log_density(x,a,b):
    if a==0:raise ValueError('invertibility requires nonzero scale')
    z=(x-b)/a
    return -.5*z*z-.5*log(2*pi)-log(abs(a))
a,b,z=2.,1.,.5
x=a*z+b
assert isclose((x-b)/a,z)
assert isclose(flow_log_density(1,2,1)-flow_log_density(0,1,0),-log(2))
print('round trip',z,x,(x-b)/a)
print('log density at center',round(flow_log_density(1,2,1),6))
```

Expected output

```text
round trip 0.5 2.0 0.5
log density at center -1.612086
```

> [!TIP]
> **Exercise.** Use a = −2 and b = 1 at x = 1. Does a reversed orientation change the center density relative to a = 2?

<details><summary><strong>Worked solution</strong></summary>

No. The absolute determinant is two in either case. The inverse center remains zero and the log density is approximately −1.612086.

</details>

### Fresh retry

Can the same likelihood formula be applied at a = 0?

<details><summary><strong>Retry solution</strong></summary>

The invertible-map formula fails because there is no inverse and its determinant is zero. The code rejects that case.

</details>

**Readiness check.** Continue when your changed calculation agrees, you can explain its assumptions, and you can name which information was supplied, fitted or reserved. If your result differs, inspect the declared formula and units before using the retry.

[Normalizing-flow change-of-variable derivation](https://arxiv.org/abs/1505.05770)

<a id="flow-score"></a>

## Compare a score, a denoising target and a flow velocity

<!-- advanced-depth-case: flow-score -->

A score is the gradient of log density with respect to the noisy observation. For a known Gaussian N(mu,variance), it equals −(x−mu)/variance. Under additive Gaussian corruption x_t = x0+sigma×epsilon, a score associated with the conditional noisy density is −epsilon/sigma. Noise prediction, clean-signal prediction and score parameterizations need their exact schedule conversion. Knowing the clean x0 makes this conditional calculation easy; a learned unconditional score must average appropriately over unknown data.

Flow matching instead trains a vector field to follow a chosen probability path. For paired points x0 and x1 and linear path x_t=(1−t)x0+t x1, the conditional target velocity is x1−x0. A constant fitted field for this one pair transports x0 exactly to x1 under Euler integration. A one-pair conditional target is not a learned population flow. The code compares definitions before scaling to data and training.

### Run the worked example

```python
from math import isclose
clean,sigma,epsilon=2.,.5,-1.
noisy=clean+sigma*epsilon
conditional_score=-(noisy-clean)/(sigma*sigma)
assert isclose(conditional_score,-epsilon/sigma)
start,end=0.,2.
velocity=end-start
position=start
for _ in range(10):position+=.1*velocity
assert isclose(position,end)
print('noisy score',noisy,conditional_score)
print('flow velocity final',velocity,round(position,6))
```

Expected output

```text
noisy score 1.5 2.0
flow velocity final 2.0 2.0
```

> [!TIP]
> **Exercise.** Let clean = 3, sigma = 2 and epsilon = .5. Compute the noisy value and conditional score. For flow endpoints −1 and two, compute the target velocity and the path at t = .25.

<details><summary><strong>Worked solution</strong></summary>

The noisy value is four and the conditional score is −.25. The velocity is three and the path location is −.25.

</details>

### Fresh retry

Can the conditional score be evaluated on a new noisy image when its clean target is unavailable?

<details><summary><strong>Retry solution</strong></summary>

The displayed formula needs the clean target. A trained score or noise model estimates the needed population quantity from observed noisy inputs under its training objective.

</details>

**Readiness check.** Continue when your changed calculation agrees, you can explain its assumptions, and you can name which information was supplied, fitted or reserved. If your result differs, inspect the declared formula and units before using the retry.

[Flow matching probability paths](https://arxiv.org/abs/2210.02747) · [Denoising diffusion objectives](https://arxiv.org/abs/2006.11239)

<a id="gan"></a>

## Check discriminator and generator update directions

<!-- advanced-depth-case: gan -->

A GAN trains a discriminator to distinguish observed data from generated examples and a generator to change that distribution. With discriminator D(x)=sigmoid(w×x+b), a real point one and generated point theta, minimize discriminator loss −log D(1) − log(1−D(theta)). Its derivative with respect to w is (D(1)−1)×1 + D(theta)×theta. The non-saturating generator loss −log D(theta) has derivative (D(theta)−1)×w while discriminator parameters are held fixed.

Alternating objectives require keeping the appropriate parameter set frozen in each update. This scalar fixed-real example tests those derivatives against central differences and takes one step. A useful generative system additionally needs diverse data, fitting, held-out evaluation and mode-collapse checks. One improved loss on a point does not establish a good generator.

### Run the worked example

```python
from math import exp,log,isclose
def sigmoid(x):return 1/(1+exp(-x))
def disc_loss(w,b,theta):return -log(sigmoid(w+b))-log(1-sigmoid(w*theta+b))
def gen_loss(w,b,theta):return -log(sigmoid(w*theta+b))
w,b,theta=1.,0.,0.
dw=(sigmoid(w+b)-1)+sigmoid(w*theta+b)*theta
dtheta=(sigmoid(w*theta+b)-1)*w
h=1e-5
assert isclose(dw,(disc_loss(w+h,b,theta)-disc_loss(w-h,b,theta))/(2*h),abs_tol=1e-8)
assert isclose(dtheta,(gen_loss(w,b,theta+h)-gen_loss(w,b,theta-h))/(2*h),abs_tol=1e-8)
new_theta=theta-.1*dtheta
assert new_theta>theta and gen_loss(w,b,new_theta)<gen_loss(w,b,theta)
print('discriminator gradient',round(dw,6),'generator gradient',round(dtheta,6))
print('generator parameter after step',new_theta)
```

Expected output

```text
discriminator gradient -0.268941 generator gradient -0.5
generator parameter after step 0.05
```

> [!TIP]
> **Exercise.** Hold discriminator w = −1, b = 0 and theta = 0. Compute the generator gradient and a .1-rate update. Why can a poor discriminator guide the generator in an unhelpful real-data direction?

<details><summary><strong>Worked solution</strong></summary>

The derivative is +.5, so theta becomes −.05. It improves this discriminator’s score while moving away from the real point one. The alternating training process and discriminator quality matter.

</details>

### Fresh retry

Would changing w during the central-difference calculation for theta check the stated generator partial derivative?

<details><summary><strong>Retry solution</strong></summary>

No. A partial derivative holds the other parameters fixed. Joint changes check a different directional derivative.

</details>

**Readiness check.** Continue when your changed calculation agrees, you can explain its assumptions, and you can name which information was supplied, fitted or reserved. If your result differs, inspect the declared formula and units before using the retry.

[Original GAN objectives](https://arxiv.org/abs/1406.2661)

[Subject inventory](subject-inventory.md) · [Depth review](advanced-depth-review.md) · [Chapter directory](chapters.md)


## Connection to the shared call project

For each specialized miniature, first list its required measurements. Decide which exist before a call and which would require a separately collected dataset and a revised input contract.

From the course folder, run `python projects/pre-call/course_cases.py metadata`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
