# 🔬 Compare classical methods through their contracts

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Work the example and check the result</strong></p>

**Before you run the example.** What evidence would distinguish a useful grouping from one that just looks tidy? Use [the data in lesson 12](../12-unsupervised-learning/README.md#lesson-12-step-4) and [its worked reasoning](../12-unsupervised-learning/README.md#lesson-12-step-5) to make a prediction. After the lab, [trace the application response](../12-unsupervised-learning/README.md#lesson-12-step-7) and [try the lesson exercise](../12-unsupervised-learning/README.md#lesson-12-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

> [!NOTE]
> Read the [clustering](../12-unsupervised-learning/01-clustering/README.md), [decomposition](../12-unsupervised-learning/02-dimensionality-reduction/README.md) and [optimizer](../14-model-training-and-optimization/02-optimization-algorithms/README.md) introductions first. These small CPU cases make several methods' operations concrete. Use the existing scientific Python dependencies. The fixtures are synthetic and have no external acquisition step.

Each Python block is standalone. Save it to a personal file and run it using the core interpreter. Predict the result before running, then attempt the changed-input question. `python tools/check_method_depth.py` replays each case and its solution checks.

<a id="method-clusters"></a>

## Compare partitions from seven fitted clustering methods

<!-- method-case: clusters -->

Eight scalar observations form two declared groups of four. Mini-batch K-Means updates centers using sampled batches. HDBSCAN groups through a density hierarchy, OPTICS uses a reachability ordering and Mean Shift follows density modes. Spectral clustering operates through an affinity graph. Affinity propagation chooses exemplars influenced by preference. BIRCH compresses subcluster summaries before a final partition. Here settings are frozen before fitting.

An integer cluster ID has no class ordering. Adjusted Rand agreement compares pair co-membership and is unchanged when IDs are permuted. The declared generator groups provide a check for this fixture. A different number of groups can be a meaningful failure of the chosen configuration. Compare counts and noise before interpreting agreement.

```python
import numpy as np
from sklearn.cluster import (MiniBatchKMeans, HDBSCAN, OPTICS, MeanShift,
                             SpectralClustering, AffinityPropagation, Birch)
from sklearn.metrics import adjusted_rand_score
X = np.array([0., .1, .2, .3, 5., 5.1, 5.2, 5.3]).reshape(-1, 1)
reference = [0]*4+[1]*4
models = {
    "mini-batch": MiniBatchKMeans(n_clusters=2, random_state=17, n_init=3, batch_size=4),
    "HDBSCAN": HDBSCAN(min_cluster_size=3, min_samples=2),
    "OPTICS": OPTICS(min_samples=3, max_eps=.5, cluster_method="dbscan", eps=.5),
    "Mean Shift": MeanShift(bandwidth=.5, bin_seeding=False),
    "spectral": SpectralClustering(n_clusters=2, affinity="rbf", gamma=1,
                                    random_state=17, n_init=10),
    "affinity": AffinityPropagation(damping=.9, preference=-10, random_state=17),
    "BIRCH": Birch(n_clusters=2, threshold=.2),
}
for name, model in models.items():
    labels = model.fit_predict(X)
    groups = len(set(labels)-{-1})
    noise = int(np.sum(labels == -1))
    agreement = adjusted_rand_score(reference, labels)
    assert len(labels) == len(X) and np.isfinite(agreement)
    print(name, groups, noise, round(agreement, 6))
```

Expected output

```text
mini-batch 2 0 1.0
HDBSCAN 2 0 1.0
OPTICS 2 0 1.0
Mean Shift 2 0 1.0
spectral 2 0 1.0
affinity 4 0 0.449438
BIRCH 2 0 1.0
```

> [!TIP]
> **Exercise.** Append a singleton at 20. Under the fixed HDBSCAN and OPTICS settings, predict its noise label and the number of dense groups. Explain why refitting on this changed sample differs from predicting one new observation using the old fitted object.

<details><summary><strong>Worked solution</strong></summary>

Both density methods mark the singleton −1 and retain two dense groups. The singleton has too few close neighbors to satisfy these settings. The operation reruns the clustering using nine observations and can change existing memberships. A fitted object's future-data interface must be checked separately. Neither noise nor a low agreement score justifies deleting a real record automatically.

</details>

The observed affinity result retains four exemplars. Tuning preference would be another development choice and needs a new declared evaluation. These eight observations cannot establish a universally best clustering method. [scikit-learn clustering interfaces and assumptions](https://scikit-learn.org/1.6/modules/clustering.html)

<a id="method-decomposition"></a>

## Compare fitted decomposition contracts

<!-- method-case: decomposition -->

PCA selects orthogonal directions by fitting variance, while Incremental PCA processes batches and Sparse PCA penalizes loading complexity. Kernel PCA uses a nonlinear kernel. ICA seeks separate statistically independent sources under its assumptions. Factor analysis models shared variation plus feature-specific noise. NMF constrains both factors to be nonnegative. Their outputs have different meanings even when they have the same shape.

This lab fits each transform on a permitted training array, then transforms a separate query. The ICA case mixes two independently generated non-Gaussian sources into two measured channels. Full-component reconstruction checks the fitted map's algebra. It does not prove that the recovered components equal identifiable physical sources. NMF has its own nonnegative fixture.

```python
import numpy as np
from sklearn.decomposition import (PCA, IncrementalPCA, SparsePCA, KernelPCA,
                                    FastICA, FactorAnalysis, NMF)
rng = np.random.default_rng(23)
sources = np.column_stack([rng.laplace(size=400), rng.uniform(-2, 2, size=400)])
X = sources @ np.array([[1., 2.], [2., 1.]])
query = np.array([[1., 2.], [2., 1.]])
models = {
    "PCA": PCA(n_components=1),
    "incremental": IncrementalPCA(n_components=1, batch_size=40),
    "sparse": SparsePCA(n_components=1, alpha=.05, random_state=23),
    "kernel": KernelPCA(n_components=1, kernel="rbf", gamma=.1),
    "ICA": FastICA(n_components=2, whiten="unit-variance", random_state=23,
                   max_iter=1000, tol=1e-6),
    "factor": FactorAnalysis(n_components=1, random_state=23),
}
for name, model in models.items():
    model.fit(X)
    transformed = model.transform(query)
    assert transformed.shape == (2, 2 if name == "ICA" else 1)
    assert np.isfinite(transformed).all()
    if name == "ICA":
        reconstructed = model.inverse_transform(model.transform(X))
        assert np.allclose(reconstructed, X, atol=1e-10)
    print(name, "shape", list(transformed.shape), "finite", True)
positive = np.array([[1., 2.], [2., 1.], [3., 1.], [1., 3.]])
nmf = NMF(n_components=2, init="nndsvda", random_state=23,
          max_iter=2000, tol=1e-7)
weights = nmf.fit_transform(positive)
assert (weights >= 0).all() and (nmf.components_ >= 0).all()
assert np.max(np.abs(weights @ nmf.components_-positive)) < 1e-4
print("NMF nonnegative reconstruction", True)
```

Expected output

```text
PCA shape [2, 1] finite True
incremental shape [2, 1] finite True
sparse shape [2, 1] finite True
kernel shape [2, 1] finite True
ICA shape [2, 2] finite True
factor shape [2, 1] finite True
NMF nonnegative reconstruction True
```

> [!TIP]
> **Exercise.** Fit a one-component PCA on the three two-dimensional training rows [−1,0], [0,0], [1,0]. Transform and reconstruct a fresh query [0,2]. Calculate squared reconstruction error. Explain what happens if a negative entry is supplied to the NMF fit above.

<details><summary><strong>Worked solution</strong></summary>

The fitted variance direction is horizontal. The query projects to component zero and reconstructs [0,0]. Squared Euclidean error is four. NMF rejects negative input because that violates its representation contract. Centering arbitrary nonnegative data can produce negative entries, so a PCA preprocessing recipe cannot be copied into an NMF pipeline without checking its domain.

</details>

Input scaling, fitting partitions, component number and reconstruction units need explicit choices. Kernel and sparse loadings need their own interpretation. [scikit-learn decomposition guide](https://scikit-learn.org/1.6/modules/decomposition.html)

<a id="method-adaptive"></a>

## Trace seven optimizer conventions

<!-- method-case: adaptive -->

Use a scalar parameter initially one, learning rate .1, supplied gradients +1 then −1 and zero initial state. Momentum stores a running direction. Nesterov uses its look-ahead convention. AdaGrad accumulates squared gradients; RMSProp exponentially averages them. Adam bias-corrects its first and second moment estimates. AdamW applies decay separately to the parameter. These prescribed gradients isolate state updates from any model or data split.

The code declares every coefficient, epsilon placement and decay order. Its AdamW decay occurs before the adaptive subtraction. Its RMSProp is uncentered. Library defaults can differ, so use the same explicit settings when comparing. The fixed gradient sequence can increase a separate objective and carries no convergence claim.

```python
from math import sqrt

def trace(method, gradients=(1., -1.)):
    weight, velocity, total_square, first, second = 1., 0., 0., 0., 0.
    history = []
    for step, gradient in enumerate(gradients, 1):
        if method in {"momentum", "Nesterov"}:
            velocity = .9*velocity + gradient
            direction = gradient+.9*velocity if method == "Nesterov" else velocity
        elif method == "AdaGrad":
            total_square += gradient**2
            direction = gradient/(sqrt(total_square)+1e-10)
        elif method == "RMSProp":
            total_square = .9*total_square+.1*gradient**2
            direction = gradient/(sqrt(total_square)+1e-8)
        elif method in {"Adam", "AdamW"}:
            first = .9*first+.1*gradient
            second = .99*second+.01*gradient**2
            direction = (first/(1-.9**step))/(sqrt(second/(1-.99**step))+1e-8)
            if method == "AdamW":
                weight *= 1-.1*.1
        elif method == "SGD":
            direction = gradient
        else:
            raise ValueError("unknown optimizer")
        weight -= .1*direction
        history.append(weight)
    return history

for method in ["SGD", "momentum", "Nesterov", "AdaGrad", "RMSProp", "Adam", "AdamW"]:
    print(method, [round(x, 6) for x in trace(method)])
```

Expected output

```text
SGD [0.9, 1.0]
momentum [0.9, 0.91]
Nesterov [0.81, 0.919]
AdaGrad [0.9, 0.970711]
RMSProp [0.683772, 0.913188]
Adam [0.9, 0.905263]
AdamW [0.89, 0.886363]
```

> [!TIP]
> **Exercise.** Use two zero gradients. Which methods keep the weight one? Give AdamW's weights after each step. Then explain why this example does not select an optimizer for a real task.

<details><summary><strong>Worked solution</strong></summary>

SGD, momentum, Nesterov, AdaGrad, RMSProp and Adam keep weight one from zero initial state. AdamW decays to .99, then .9801. Real comparisons need the same allowed training rows, declared update budget and valid development metric, with relevant learning rates selected under the same resource constraints. Comparing optimizer names at arbitrary defaults does not answer that question.

</details>

The checker compares these manually expanded updates against the installed PyTorch implementation with identical explicit parameters. [PyTorch optimizer documentation](https://docs.pytorch.org/docs/2.6/optim.html)

<a id="method-resampling"></a>

## Trace a synthetic minority interpolation

<!-- method-case: resampling -->

SMOTE generates a numerical point on the line between a minority training point and a selected minority neighbor. For points [0,2] and [4,6], interpolation fraction .25 gives [1,3]. Choose neighbors and scaling within the permitted fitting partition. A generated point is an assumption about plausible labeled inputs, so inspect overlapping classes and task constraints. Keep real development and test observations under their original sampling design.

```python
import numpy as np

def interpolate(point, neighbor, fraction):
    if not 0 <= fraction <= 1:
        raise ValueError("fraction must lie in [0,1]")
    return point+fraction*(neighbor-point)

point = np.array([0.,2.]); neighbor = np.array([4.,6.])
synthetic = interpolate(point, neighbor, .25)
assert np.allclose(synthetic, [1.,3.])
print("synthetic minority point", synthetic.tolist())
```

Expected output

```text
synthetic minority point [1.0, 3.0]
```

> [!TIP]
> **Exercise.** Change the fraction to .75. A feature records an unordered color as Red=0 and Blue=1. Explain why averaging those codes as if they were measured coordinates is unsuitable. Which inputs may determine the neighbors?

<details><summary><strong>Worked solution</strong></summary>

The numerical point is [3,5]. An interpolated color code .75 has no defined category meaning. SMOTENC adds a separate policy for categorical features in mixed data. Borderline variants change which starting examples are considered. Fit neighbor geometry and generate points inside training folds. Variant-specific neighbor selection and complete sampler execution require their own checks. This case verifies the common interpolation operation.

</details>

[imbalanced-learn mathematical formulation and variants](https://imbalanced-learn.org/stable/over_sampling.html#mathematical-formulation)

<a id="method-weighted-risk"></a>

## Fit a class-weighted objective and a cost-sensitive rule

<!-- method-case: weighted-risk -->

Nine negative and one positive training outcome give prevalence .1. With no informative features, unweighted logistic regression estimates that frequency. Balanced class weights allocate total weight five to each class, moving the fitted weighted frequency to .5. This changes the fitting objective. Check probability calibration later on representative observations.

A cost-sensitive constant classifier can instead select an action by minimizing its declared training decision cost. Missing the one positive costs eighteen and a false alert costs one. Predicting zero for all rows costs eighteen; predicting one costs nine. The chosen rule is always alert. These are training choices on synthetic records and have no held-out utility claim.

```python
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.utils.class_weight import compute_class_weight

def probabilities(labels):
    X = np.zeros((len(labels),1))
    values = []
    for weight in [None, "balanced"]:
        model = LogisticRegression(class_weight=weight, tol=1e-12,
                                   max_iter=1000).fit(X,labels)
        values.append(float(model.predict_proba([[0.]])[0,1]))
    return values

labels = np.array([0]*9+[1])
weights = compute_class_weight("balanced", classes=np.array([0,1]), y=labels)
assert np.allclose(weights, [10/18,5])
plain, balanced = probabilities(labels)
assert np.allclose([plain, balanced], [.1,.5], atol=1e-6)
cost = {0: int(sum(labels))*18, 1: int(sum(labels == 0))}
chosen = min(cost, key=lambda rule:(cost[rule],rule))
print("fitted frequencies", round(plain,6), round(balanced,6))
print("training cost", cost, "chosen constant", chosen)
```

Expected output

```text
fitted frequencies 0.1 0.5
training cost {0: 18, 1: 9} chosen constant 1
```

> [!TIP]
> **Exercise.** Use four negatives and two positives. Predict the plain and balanced constant probabilities. Separately use six negatives, two positives, false-alert cost one and miss cost four. Calculate both constant-rule costs and choose the lower one. Explain where the cost table should come from before the final test.

<details><summary><strong>Worked solution</strong></summary>

The first training table gives probabilities one third and one half. In the second, always-negative costs eight and always-positive costs six, so choose always-positive. The action owner sets the consequences and capacity using the intended decision setting. Opening final outcomes to choose favorable costs would use evaluation information for development.

</details>

The balanced formula divides sample count by the product of class count and each class frequency. [scikit-learn class weights](https://scikit-learn.org/1.6/modules/generated/sklearn.utils.class_weight.compute_class_weight.html)

<a id="method-neighbors"></a>

## Predict a numerical response from neighbors

<!-- method-case: neighbors -->

For one feature, training inputs zero,two,four have response times one,five,nine minutes. A two-neighbor regressor returns the mean response of its nearest stored inputs. Query three has neighbors two and four and prediction seven minutes. The feature unit and scaling define the distance. A class vote uses a different response contract.

```python
import numpy as np
from sklearn.neighbors import KNeighborsRegressor
X = np.array([[0.],[2.],[4.]])
y = np.array([1.,5.,9.])
model = KNeighborsRegressor(n_neighbors=2, weights="uniform").fit(X,y)
distances, indices = model.kneighbors([[3.]])
result = float(model.predict([[3.]])[0])
assert set(indices[0]) == {1,2}
assert np.allclose(distances,[1.,1.]) and np.isclose(result,7.)
print("neighbor response mean", result, "minutes")
```

Expected output

```text
neighbor response mean 7.0 minutes
```

> [!TIP]
> **Exercise.** Keep training and k fixed and query input one. Identify both neighbors and calculate the prediction. Does this stored-example model learn an extrapolating linear trend from the apparent pattern?

<details><summary><strong>Worked solution</strong></summary>

Inputs zero and two have responses one and five, giving three minutes. The regressor stores observations and aggregates locally. Queries outside the training range still use stored neighbors. They do not automatically continue the line two times input plus one. Tune the neighbor count and distance policy on valid development rows.

</details>

[scikit-learn nearest-neighbor regression](https://scikit-learn.org/1.6/modules/neighbors.html#nearest-neighbors-regression)

[Foundation depth workshop](foundation-depth-workshop.md) · [Subject inventory](subject-inventory.md) · [Chapter directory](chapters.md)


## Connection to the shared call project

Evaluate nine candidate rules on the same held-out customers within the first cohort. Use the later cohorts only for the separately defined calibration, policy and final evaluation.

From the course folder, run `python projects/pre-call/course_cases.py candidates`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
