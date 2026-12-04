# Subject transfer workshop: 19 introductory requirements

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Work the example and check the result</strong></p>

**Before you run the example.** How would you recognize the same scalar or vector in a differently named example? Use [the data in lesson 2.1.1](../02-mathematical-foundations/01-linear-algebra/01-vectors-and-matrices.md#lesson-2-1-1-step-4) and [its worked reasoning](../02-mathematical-foundations/01-linear-algebra/01-vectors-and-matrices.md#lesson-2-1-1-step-5) to make a prediction. After the lab, [trace the application response](../02-mathematical-foundations/01-linear-algebra/01-vectors-and-matrices.md#lesson-2-1-1-step-7) and [try the lesson exercise](../02-mathematical-foundations/01-linear-algebra/01-vectors-and-matrices.md#lesson-2-1-1-practice).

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
> **Additional teaching after the traceability sample.** The original [41 sampled judgments](traceability-cross-review.md) remain unchanged. This workshop adds worked examples, fresh exercises and solutions for all 19 outcomes judged introductory. Completion is evidence about these bounded tasks, not mastery of every source requirement or a replacement for the numbered lessons.

Read the linked numbered lesson first. You need the Python, arithmetic and setup bridges in Chapters 32 and 33. Every Python block below is a complete standalone program using Python’s standard library. Save one block as a personal `.py` file and run it with the same interpreter used for the course. File-writing examples use temporary directories and remove their own files. The paper-reading exercise also asks you to open the linked primary source; its program runs offline.

For each section: predict the worked output, run the program, then attempt the distinct exercise before opening its solution. Explain the units, information boundary and limitation alongside your numerical result. The section labels correspond to source-inventory groups, so their numbers are not a chapter sequence.

## Check the runnable examples

From the course root run:

```text
python tools/check_subject_transfer.py
```

The checker extracts exactly 19 Python blocks, runs each in an isolated temporary folder and compares its output with the displayed expectation. The asserts test declared properties. It also checks that each case has an exercise and solution. It cannot judge your explanation, ethical decision or paper understanding.

- [K4: Use a scalar with measurements](#transfer-k4)
- [K5: Approach a limit without evaluating the missing point](#transfer-k5)
- [K9: Select a hyperparameter using development data](#transfer-k9)
- [K12: Keep training records distinct from evaluation records](#transfer-k12)
- [K15: Extract fixed features from a raw sequence](#transfer-k15)
- [K17: Measure whether classifiers make different mistakes](#transfer-k17)
- [K18: Update K-Means centers from a mini-batch](#transfer-k18)
- [K19: Combine noisy labeling rules with abstention](#transfer-k19)
- [K23: Separate observation noise from uncertainty about a mean](#transfer-k23)
- [K25: Turn ethical concerns into an explicit review gate](#transfer-k25)
- [K26: Learn a perceptron by correcting mistakes](#transfer-k26)
- [K30: Relate audio samples, time and a frequency representation](#transfer-k30)
- [K32: Implement an environment interaction contract](#transfer-k32)
- [K33: Distinguish a joint model from a conditional classifier](#transfer-k33)
- [K35: Translate stakeholder requests into acceptance checks](#transfer-k35)
- [K37: Run a small train–approve–promote–rollback lifecycle](#transfer-k37)
- [K38: Serialize and reload a fitted numeric model safely](#transfer-k38)
- [K40: Read a larger CSV using a bounded buffer](#transfer-k40)
- [K41: Read an actual paper into a claim–method–limit record](#transfer-k41)

<a id="transfer-k4"></a>

## K4 — Use a scalar with measurements

<!-- transfer-case: K4 -->

**Source requirement:** Scalars. [Original numbered route](../02-mathematical-foundations/01-linear-algebra/01-vectors-and-matrices.md#vectors-and-matrices).

A scalar is one number, such as a price of two currency units per kilogram. A vector keeps several measurements in a declared order. Multiplying a weight vector by the scalar price produces a cost vector with the same positions. Add those costs only after confirming that all weights use kilograms and every item has the same price. A scalar has no feature axis; a one-element list still has a sequence position.

### Worked example

```python
weights_kg = [3, 7]
price_per_kg = 2
costs = [weight * price_per_kg for weight in weights_kg]
assert costs == [6, 14]
assert sum(costs) == 20
print("costs", costs, "total", sum(costs))
```

Expected output:

```text
costs [6, 14] total 20
```

> [!TIP]
> **Exercise.** Change the weights to [1, 2, 3] kg and the shared price to 4.5 currency units/kg. Predict every cost and their total. Explain why adding 4.5 directly to a weight would mix units.

<details><summary><strong>Worked solution</strong></summary>

The costs are [4.5, 9.0, 13.5], totaling 27.0 currency units. Multiplication cancels kg with the price denominator. Adding a price to a weight has no stated physical meaning.

</details>

**Scope and limits.** This example uses a common fixed price. Per-item prices require aligned vectors and a different contract.

<a id="transfer-k5"></a>

## K5 — Approach a limit without evaluating the missing point

<!-- transfer-case: K5 -->

**Source requirement:** Limits. [Original numbered route](../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values).

Consider f(x) = (x² − 1)/(x − 1). The expression is undefined at x = 1. At every other x it equals x + 1, so values from both sides approach two as x approaches one. A limit describes nearby behavior and can exist even when the original expression has no value at the point. Exact fractions let us separate this reasoning from floating-point roundoff.

### Worked example

```python
from fractions import Fraction

def ratio(x, a):
    return (x*x - a*a) / (x - a)

for h in [Fraction(1, 2), Fraction(1, 10), Fraction(1, 100)]:
    left = ratio(1-h, 1)
    right = ratio(1+h, 1)
    assert left == 2-h and right == 2+h
    print(float(h), float(left), float(right))
try:
    ratio(Fraction(1), Fraction(1))
except ZeroDivisionError:
    print("value at 1 is undefined")
else:
    raise AssertionError("the original expression has a zero denominator")
```

Expected output:

```text
0.5 1.5 2.5
0.1 1.9 2.1
0.01 1.99 2.01
value at 1 is undefined
```

> [!TIP]
> **Exercise.** Use (x² − 4)/(x − 2). With h = 1/10, calculate the left and right values around two, state the limit, and explain whether substituting x = 2 into the original expression is allowed.

<details><summary><strong>Worked solution</strong></summary>

For x ≠ 2 the expression equals x + 2. At 1.9 and 2.1 its values are 3.9 and 4.1. Both sides approach four. The original expression still divides zero by zero at x = 2; defining a new function value of four would fill that gap.

</details>

**Scope and limits.** Checking finitely many h values illustrates the claim. The algebra establishes it here; numerical agreement alone is not a general proof of a limit.

<a id="transfer-k9"></a>

## K9 — Select a hyperparameter using development data

<!-- transfer-case: K9 -->

**Source requirement:** Hyperparameters. [Original numbered route](../04-machine-learning-fundamentals/04-core-concepts/01-formal-setup.md#name-inputs-labels-and-the-candidate-family).

In nearest-neighbor regression, k controls how many stored training responses are averaged. It is a hyperparameter of the procedure. The training observations supply the predictions; development outcomes choose among the prespecified k values. Keep a final evaluation outside this choice. This example deliberately uses a tiny development set so the arithmetic is visible, not to justify a reliable production setting.

### Worked example

```python
from math import isclose
training = [(0.0, 0.0), (2.0, 2.0), (3.0, 3.0)]
development = [(1.8, 1.8)]

def predict(x, k):
    neighbors = sorted(training, key=lambda row: (abs(row[0]-x), row[0]))[:k]
    return sum(y for _, y in neighbors) / len(neighbors)

errors = {k: sum(abs(predict(x, k)-y) for x, y in development)/len(development)
          for k in [1, 3]}
chosen = min(errors, key=lambda k: (errors[k], k))
assert chosen == 3
assert isclose(errors[1], 0.2) and isclose(errors[3], 2/15)
print("k", chosen, "development MAE", round(errors[chosen], 6))
```

Expected output:

```text
k 3 development MAE 0.133333
```

> [!TIP]
> **Exercise.** Keep the training rows and candidate values fixed, but use a fresh development case (0.2, 0.2). Which k is selected? Calculate both absolute errors. Do not select k using a final test outcome.

<details><summary><strong>Worked solution</strong></summary>

k = 1 predicts zero and has error 0.2. k = 3 predicts 5/3 and has error 22/15, about 1.466667. Select k = 1 using this development case. A different development population can prefer a different setting.

</details>

**Scope and limits.** The candidate family, tie rule, training rows and development role are fixed first. A single case gives unstable selection; it is an arithmetic transfer exercise.

<a id="transfer-k12"></a>

## K12 — Keep training records distinct from evaluation records

<!-- transfer-case: K12 -->

**Source requirement:** Training datasets. [Original numbered route](../09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/02-stratify-when-class-proportions-matter.md#stratify-when-class-proportions-matter).

A training dataset supplies the information used to fit a model. Here a constant model minimizes squared training error by returning the training mean. Evaluation records measure that frozen rule on another set. A changed evaluation outcome must not silently change the fitted mean. Stable IDs make direct overlap detectable; different IDs can still contain duplicates or dependent observations.

### Worked example

```python
training = [("a", 2.0), ("b", 4.0), ("c", 6.0)]
evaluation = [("held", 100.0)]
assert {i for i, _ in training}.isdisjoint(i for i, _ in evaluation)
fitted_mean = sum(y for _, y in training) / len(training)
mae = sum(abs(fitted_mean-y) for _, y in evaluation) / len(evaluation)
assert fitted_mean == 4.0 and mae == 96.0
print("fitted", fitted_mean, "evaluation MAE", mae)
```

Expected output:

```text
fitted 4.0 evaluation MAE 96.0
```

> [!TIP]
> **Exercise.** Fit on responses [1, 5, 9] and evaluate on a separate response 100. Calculate the frozen prediction, its absolute error and the contaminated mean if 100 were incorrectly added before fitting.

<details><summary><strong>Worked solution</strong></summary>

The training mean is five and the held-out absolute error is 95. Adding the evaluation response would produce 115/4 = 28.75, a different rule that used the supposedly held-out answer. A poor test result does not authorize relabeling its role.

</details>

**Scope and limits.** This checks direct ID separation and one fitting boundary. Time, group identity, near-duplicates and repeated development choices require additional split design.

<a id="transfer-k15"></a>

## K15 — Extract fixed features from a raw sequence

<!-- transfer-case: K15 -->

**Source requirement:** Feature extraction. [Original numbered route](../08-feature-engineering-and-feature-selection/03-feature-construction/README.md#build-a-feature-that-exists-at-prediction-time).

Feature extraction converts raw input into quantities a model can use. For four equal-time signal samples, mean describes the center, RMS describes magnitude and zero crossings count sign changes. Their order and definitions are part of the schema. These fixed formulas learn no parameters; any later scaling or feature selection must be fitted using allowed training records. Two sequences can share these features while differing in details that the representation discards.

### Worked example

```python
from math import sqrt

def features(samples):
    if not samples:
        raise ValueError("a nonempty sequence is required")
    mean = sum(samples) / len(samples)
    rms = sqrt(sum(x*x for x in samples) / len(samples))
    crossings = sum(a*b < 0 for a, b in zip(samples, samples[1:]))
    return mean, rms, crossings

result = features([1, -1, 1, -1])
assert result == (0.0, 1.0, 3)
print("mean RMS crossings", result)
```

Expected output:

```text
mean RMS crossings (0.0, 1.0, 3)
```

> [!TIP]
> **Exercise.** Extract the same features from [2, 2, −2, −2]. State the output order, and explain whether these three values preserve every original sample.

<details><summary><strong>Worked solution</strong></summary>

The ordered tuple is (0.0, 2.0, 1): mean zero, RMS two and one sign change. It does not preserve the full sequence. For example, reversing this sequence keeps all three features. Retain the raw record when audit or another representation is needed.

</details>

**Scope and limits.** Zero samples do not count as crossings under the strict product rule. Other definitions must be stated. A window that reaches beyond prediction time can leak future information.

<a id="transfer-k17"></a>

## K17 — Measure whether classifiers make different mistakes

<!-- transfer-case: K17 -->

**Source requirement:** Model diversity. [Original numbered route](../11-ensemble-learning/01-ensemble-principles/README.md#ensemble-principles).

A voting ensemble helps when its members supply useful errors and disagreements. Merely giving one classifier three names adds no information. Compare predictions on the same permitted development records and count individual and ensemble errors. Disagreement can also come from poor models, so diversity alone is not a guarantee of better predictions.

### Worked example

```python
truth = [0, 0, 1, 1]
a = [0, 1, 1, 0]
b = [1, 0, 1, 1]
c = [0, 0, 0, 1]

def errors(prediction):
    return sum(p != y for p, y in zip(prediction, truth))

def vote(models):
    return [int(sum(row) > len(row)/2) for row in zip(*models)]

combined = vote([a, b, c])
cloned = vote([a, a, a])
assert [errors(m) for m in [a, b, c]] == [2, 1, 1]
assert errors(combined) == 0 and errors(cloned) == 2
print("individual", [errors(m) for m in [a, b, c]])
print("diverse vote", errors(combined), "cloned vote", errors(cloned))
```

Expected output:

```text
individual [2, 1, 1]
diverse vote 0 cloned vote 2
```

> [!TIP]
> **Exercise.** For truth [0, 1, 1], use predictions A=[1, 1, 1], B=[0, 0, 1], C=[0, 1, 0]. Count each model’s errors and the voting errors. Then replace B by a copy of A.

<details><summary><strong>Worked solution</strong></summary>

Each original model makes one error on a different case. Their majority is [0, 1, 1], with zero errors. After copying A into B, the majority becomes [1, 1, 1], making one error. These three cases illustrate error overlap, not population performance.

</details>

**Scope and limits.** Use a development or out-of-fold comparison to build the ensemble, then assess its frozen rule on fresh evaluation data. Do not optimize the vote using final-test answers.

<a id="transfer-k18"></a>

## K18 — Update K-Means centers from a mini-batch

<!-- transfer-case: K18 -->

**Source requirement:** Mini-Batch K-Means. [Original numbered route](../12-unsupervised-learning/01-clustering/01-trace-a-k-means-assignment-and-center-update.md#trace-a-k-means-assignment-and-center-update).

A mini-batch center can be maintained as an incremental mean of observations assigned to it. A cluster with count n and mean c receives x, then uses n+1 and c + (x−c)/(n+1). For this transparent variant, assignments are computed from the centers at the start of each batch. Start with one previously assigned observation at zero and one at ten, so the initial counts are one each. These counts are real summarized observations, not an unexplained initialization weight.

### Worked example

```python
from math import isclose

def mini_batch(points, centers, counts):
    assignments = [min(range(len(centers)), key=lambda j: (abs(x-centers[j]), j))
                   for x in points]
    for x, j in zip(points, assignments):
        counts[j] += 1
        centers[j] += (x-centers[j]) / counts[j]
    return centers, counts

centers, counts = [0.0, 10.0], [1, 1]
mini_batch([2.0, 8.0], centers, counts)
assert centers == [1.0, 9.0] and counts == [2, 2]
print("after batch one", centers, counts)
mini_batch([4.0, 6.0], centers, counts)
assert all(isclose(a, b) for a, b in zip(centers, [2.0, 8.0]))
assert counts == [3, 3]
print("after batch two", centers, counts)
```

Expected output:

```text
after batch one [1.0, 9.0] [2, 2]
after batch two [2.0, 8.0] [3, 3]
```

> [!TIP]
> **Exercise.** Restart from centers [1, 9] with counts [2, 2], after the first batch. Use a fresh second batch [3, 7]. Compute assignments, updated counts and both centers.

<details><summary><strong>Worked solution</strong></summary>

Three is assigned to center one and seven to center nine. Counts become [3, 3]. The centers become (2×1+3)/3 = 5/3 and (2×9+7)/3 = 25/3, approximately [1.666667, 8.333333]. Earlier observations remain in the incremental averages.

</details>

**Scope and limits.** This is an explicit mini-batch K-Means variant, not a byte-for-byte reconstruction of scikit-learn MiniBatchKMeans. Sampling order, initialization, reassignment and convergence policies differ between implementations. It does not recompute every old point’s assignment.

<a id="transfer-k19"></a>

## K19 — Combine noisy labeling rules with abstention

<!-- transfer-case: K19 -->

**Source requirement:** Weakly supervised learning. [Original numbered route](../13-semi-supervised-and-self-supervised-learning/03-related-settings/README.md#decide-which-scarce-labels-to-acquire).

Weak supervision uses imperfect label sources, such as heuristics, instead of treating every generated label as ground truth. Here one rule votes late when an urgent flag is present; another votes late when planned days are at least three, otherwise on time. An absent rule vote is None. A tie between opposite votes causes the combiner to abstain. Recording rule outputs preserves why a provisional label was produced.

### Worked example

```python
def votes(row):
    urgent_rule = 1 if row["urgent"] else None
    days_rule = int(row["planned_days"] >= 3)
    return [urgent_rule, days_rule]

def combine(rule_votes):
    present = [v for v in rule_votes if v is not None]
    if not present or 2*sum(present) == len(present):
        return None
    return int(2*sum(present) > len(present))

rows = [{"urgent": True, "planned_days": 4},
        {"urgent": True, "planned_days": 1},
        {"urgent": False, "planned_days": 1}]
weak_labels = [combine(votes(row)) for row in rows]
assert weak_labels == [1, None, 0]
print("weak labels", weak_labels)
```

Expected output:

```text
weak labels [1, None, 0]
```

> [!TIP]
> **Exercise.** Apply the rules to (urgent=False, planned_days=4) and (urgent=True, planned_days=1). Give both vote lists and combined labels. Is abstention the same as an observed on-time outcome?

<details><summary><strong>Worked solution</strong></summary>

The first votes are [None, 1], producing one. The second votes are [1, 0], producing None. Abstention means the rules did not decide; it is not evidence that the order was on time. Preserve that distinction in a later training mask.

</details>

**Scope and limits.** Correlated heuristics can repeat the same error. Majority voting supplies no calibrated probability or accuracy guarantee. Validate labels and downstream performance on an independently labeled audit set; this example trains no downstream classifier.

<a id="transfer-k23"></a>

## K23 — Separate observation noise from uncertainty about a mean

<!-- transfer-case: K23 -->

**Source requirement:** Aleatoric uncertainty. [Original numbered route](../34-probabilistic-ml-and-uncertainty/02-probabilistic-regression/01-bayesian-linear-regression.md#bayesian-linear-regression).

Suppose repeated measurements at the same known input have independent noise with known variance one. The observations [1, 3, 1, 3] center on two. The uncertainty of the estimated mean has variance σ²/n, while a future measurement also contributes its own σ². Under these assumptions predictive variance is σ² + σ²/n. More observations reduce uncertainty about the mean; they do not remove the future measurement’s noise. This aleatoric component is relative to the information and measurement model being used.

### Worked example

```python
observations = [1.0, 3.0, 1.0, 3.0]
mean = sum(observations) / len(observations)
noise_variance = 1.0  # assumed known for this exercise
for n in [4, 8]:
    mean_variance = noise_variance / n
    predictive_variance = noise_variance + mean_variance
    assert predictive_variance > noise_variance
    print("n", n, "mean variance", mean_variance,
          "predictive variance", predictive_variance)
assert mean == 2.0
```

Expected output:

```text
n 4 mean variance 0.25 predictive variance 1.25
n 8 mean variance 0.125 predictive variance 1.125
```

> [!TIP]
> **Exercise.** Use known observation-noise variance four and 16 independent observations. Calculate variance of the estimated mean and variance of a future observation. What remains as n grows?

<details><summary><strong>Worked solution</strong></summary>

The mean variance is 4/16 = 0.25 and predictive variance is 4.25. As n grows, the mean variance approaches zero but predictive variance approaches four under the unchanged measurement model.

</details>

**Scope and limits.** Independence, constant known variance and an appropriate mean model are substantive assumptions. Repeated correlated measurements provide less information. New features or better measurement can change what counts as irreducible noise.

<a id="transfer-k25"></a>

## K25 — Turn ethical concerns into an explicit review gate

<!-- transfer-case: K25 -->

**Source requirement:** Ethical Machine Learning. [Original numbered route](../17-responsible-ai-fairness-privacy-and-security/03-privacy/README.md#state-the-privacy-mechanism-and-threat-model).

A decision can satisfy a technical metric while failing a documented service obligation. In this fictional inspection process, the owner sets a two-case capacity and asks whether the rule misses eligible cases in either named group. A threshold of 0.5 selects two A cases, including an ineligible one, and misses the eligible B case. We calculate group false-negative fractions with the actual positive denominators, then require a substantive review. This chosen gate illustrates a policy; it is not a universal definition of fairness.

### Worked example

```python
rows = [("A", .8, 1), ("A", .7, 0),
        ("B", .4, 1), ("B", .2, 0)]
threshold, capacity = .5, 2
selected = [score >= threshold for _, score, _ in rows]
fnr = {}
for group in ["A", "B"]:
    positives = [(score, y) for g, score, y in rows if g == group and y == 1]
    fnr[group] = sum(score < threshold for score, _ in positives) / len(positives)
passes = sum(selected) <= capacity and all(rate <= .25 for rate in fnr.values())
assert fnr == {"A": 0.0, "B": 1.0} and not passes
print("selected", sum(selected), "FNR", fnr, "gate", passes)
```

Expected output:

```text
selected 2 FNR {'A': 0.0, 'B': 1.0} gate False
```

> [!TIP]
> **Exercise.** Lower the threshold to 0.3. Count selected cases and group false negatives. Does the revised rule meet both the group miss-rate gate and the capacity? Name one action the accountable owner must consider before adoption.

<details><summary><strong>Worked solution</strong></summary>

Three cases are selected: both A cases and the positive B case. Both false-negative fractions are zero, but the queue exceeds the capacity of two. The owner must revisit staffing, queue policy, threshold or task design with affected users and provide review/appeal arrangements. Passing one metric cannot settle that decision.

</details>

**Scope and limits.** There is only one positive per group. These toy fractions do not support population fairness claims. Real review also needs data provenance, consent/privacy, costs, accessibility, affected people and ongoing evidence.

<a id="transfer-k26"></a>

## K26 — Learn a perceptron by correcting mistakes

<!-- transfer-case: K26 -->

**Source requirement:** Perceptrons. [Original numbered route](../18-deep-learning/01-neural-network-fundamentals/01-compose-two-layers-with-an-activation.md#compose-two-layers-with-an-activation).

A classical binary perceptron predicts from a weighted sum plus bias. Here a strictly positive score predicts +1 and a zero or negative score predicts −1. On a mistake with label y, add y times the input to each weight and add y to the bias. This is the unit learning-rate rule. It changes parameters using labeled training examples. The AND task is linearly separable; a single linear perceptron cannot represent XOR.

### Worked example

```python
points = [(0, 0), (0, 1), (1, 0), (1, 1)]
labels = [-1, -1, -1, 1]
weights, bias = [0, 0], 0

def predict(point):
    return 1 if sum(w*x for w, x in zip(weights, point)) + bias > 0 else -1

for epoch in range(20):
    mistakes = 0
    for point, label in zip(points, labels):
        if predict(point) != label:
            weights = [w + label*x for w, x in zip(weights, point)]
            bias += label
            mistakes += 1
    if mistakes == 0:
        break
else:
    raise AssertionError("the declared separable fixture did not converge")
assert [predict(p) for p in points] == labels
print("AND predictions", [predict(p) for p in points])
```

Expected output:

```text
AND predictions [-1, -1, -1, 1]
```

> [!TIP]
> **Exercise.** Use weights [1, 1], bias one and the negative training example x=[1, 0], y=−1. Compute the current score/prediction and one mistake update. Use the same strict-positive tie rule after updating.

<details><summary><strong>Worked solution</strong></summary>

The original score is two, predicting +1 incorrectly. Add −1×[1, 0] to the weights to get [0, 1], and add −1 to the bias to get zero. The same point now scores zero and predicts −1 under this declared tie rule.

</details>

**Scope and limits.** The finite budget prevents an endless demonstration. Convergence depends on separability and the update convention. Training agreement is not a separate generalization check.

<a id="transfer-k30"></a>

## K30 — Relate audio samples, time and a frequency representation

<!-- transfer-case: K30 -->

**Source requirement:** Audio representation. [Original numbered route](../37-audio-and-speech-ml/02-audio-tasks/README.md#match-the-audio-task-to-its-outputs).

Eight samples at eight samples per second cover one second. A discrete Fourier transform compares the samples with sinusoidal basis functions. Bin k has frequency k times sample rate divided by sample count. We generate a one-hertz sinusoid and compute its positive-frequency magnitudes with Python’s standard complex arithmetic. The dominant interior bin has amplitude 2×|X[k]|/N under this unwindowed transform convention.

### Worked example

```python
import cmath
from math import sin, pi, isclose
rate, size = 8, 8
samples = [sin(2*pi*n/size) for n in range(size)]
spectrum = [sum(x*cmath.exp(-2j*pi*k*n/size) for n, x in enumerate(samples))
            for k in range(size//2 + 1)]
peak = max(range(1, size//2), key=lambda k: abs(spectrum[k]))
frequency = peak*rate/size
amplitude = 2*abs(spectrum[peak])/size
assert frequency == 1.0 and isclose(amplitude, 1.0)
print("duration", size/rate, "seconds; peak", frequency,
      "Hz; amplitude", round(amplitude, 6))
```

Expected output:

```text
duration 1.0 seconds; peak 1.0 Hz; amplitude 1.0
```

> [!TIP]
> **Exercise.** Keep the same eight numerical samples but interpret their sample rate as 16 samples/second. Calculate duration, bin spacing and peak frequency. Does changing the declared rate preserve the physical sound?

<details><summary><strong>Worked solution</strong></summary>

The duration becomes 8/16 = 0.5 seconds, bin spacing becomes 16/8 = 2 Hz and bin one is now 2 Hz. The amplitude remains one under the same normalization. The changed rate changes the physical interpretation; it does not create additional measured samples.

</details>

**Scope and limits.** DC and Nyquist bins use different one-sided amplitude factors. Real audio needs stated windowing, spectral leakage, channels, units and anti-alias filtering. This exact-bin sine is a representation exercise, not a speech recognizer.

<a id="transfer-k32"></a>

## K32 — Implement an environment interaction contract

<!-- transfer-case: K32 -->

**Source requirement:** Environments. [Original numbered route](../24-reinforcement-learning/07-applications-and-tools/README.md#applications-and-tools).

An environment returns the consequence of an action. This line-world has positions zero through two, actions −1/+1, a reward of one at the goal and a finite observation horizon. The agent observes position and steps remaining. Reaching the goal terminates the task; exhausting the horizon elsewhere truncates this attempt. Our explicit contract gives goal termination precedence if both happen on the same step. A reset is required before acting after either ending.

### Worked example

```python
class LineWorld:
    def __init__(self, horizon):
        if type(horizon) is not int or horizon < 1:
            raise ValueError("a positive integer horizon is required")
        self.horizon = horizon
        self.reset()

    def observe(self):
        return {"position": self.position, "steps_left": self.horizon-self.steps}

    def reset(self):
        self.position, self.steps, self.ended = 0, 0, False
        return self.observe()

    def step(self, action):
        if self.ended:
            raise RuntimeError("reset before another step")
        if type(action) is not int or action not in [-1, 1]:
            raise ValueError("action must be -1 or +1")
        self.position = max(0, min(2, self.position + action))
        self.steps += 1
        terminated = self.position == 2
        truncated = self.steps >= self.horizon and not terminated
        self.ended = terminated or truncated
        return self.observe(), int(terminated), terminated, truncated

env = LineWorld(2)
env.step(1)
_, reward, terminated, truncated = env.step(1)
assert (reward, terminated, truncated) == (1, True, False)
print("goal", reward, terminated, truncated)
env.reset()
env.step(1)
_, reward, terminated, truncated = env.step(-1)
assert (reward, terminated, truncated) == (0, False, True)
print("time limit", reward, terminated, truncated)
```

Expected output:

```text
goal 1 True False
time limit 0 False True
```

> [!TIP]
> **Exercise.** With horizon three, reset and take actions [+1, −1, +1]. State the final observation, reward and ending flags. Explain what happens if you call step once more without resetting.

<details><summary><strong>Worked solution</strong></summary>

The positions are one, zero and one. The final observation is {"position": 1, "steps_left": 0}, reward zero, terminated False and truncated True. A further step raises RuntimeError because this episode ended. Including remaining steps makes the time budget visible.

</details>

**Scope and limits.** This local simulator has a declared custom interface. Gymnasium or a real control system can use other termination conventions and need their own API checks. No policy is trained here.

<a id="transfer-k33"></a>

## K33 — Distinguish a joint model from a conditional classifier

<!-- transfer-case: K33 -->

**Source requirement:** Generative versus discriminative modeling. [Original numbered route](../23-generative-ai-and-foundation-models/01-generative-modeling-foundations/README.md#generative-modeling-foundations).

A generative categorical model can estimate a joint distribution P(x,y), often by combining P(y) with P(x|y). It can describe how input and label pairs occur. A discriminative classifier can estimate P(y|x) directly. These approaches can agree on a classification probability while representing different information. Here x is weather and y is lateness; all counts come from a fixed training table.

### Worked example

```python
from fractions import Fraction
counts = {("rain", "late"): 3, ("rain", "on_time"): 1,
          ("sun", "late"): 1, ("sun", "on_time"): 5}
total = sum(counts.values())
late_total = sum(n for (x, y), n in counts.items() if y == "late")
on_time_total = total-late_total
prior_late = Fraction(late_total, total)
rain_given_late = Fraction(counts["rain", "late"], late_total)
rain_given_on_time = Fraction(counts["rain", "on_time"], on_time_total)
joint_rain_late = prior_late*rain_given_late
joint_rain_on_time = (1-prior_late)*rain_given_on_time
bayes_late_given_rain = joint_rain_late/(joint_rain_late+joint_rain_on_time)
direct_late_given_rain = Fraction(3, 3+1)
assert bayes_late_given_rain == direct_late_given_rain == Fraction(3, 4)
print("P(rain)", joint_rain_late+joint_rain_on_time)
print("P(late|rain)", bayes_late_given_rain)
```

Expected output:

```text
P(rain) 2/5
P(late|rain) 3/4
```

> [!TIP]
> **Exercise.** Use training counts rain/late=1, rain/on_time=3, sun/late=1, sun/on_time=5. Calculate P(late), P(rain|late), P(rain,late) and P(late|rain). Can the last conditional alone tell you how often rain occurs?

<details><summary><strong>Worked solution</strong></summary>

The values are 2/10=1/5, 1/2, 1/10 and 1/4. The conditional P(late|rain) alone does not specify P(rain). Many input distributions can share the same label probabilities conditional on each input.

</details>

**Scope and limits.** This is a saturated categorical table, not a proof that generative and discriminative algorithms generally agree. Smoothing, assumptions, sampling and model restrictions affect learned estimates.

<a id="transfer-k35"></a>

## K35 — Translate stakeholder requests into acceptance checks

<!-- transfer-case: K35 -->

**Source requirement:** Requirements gathering. [Original numbered route](../25-machine-learning-system-design/04-service-requirements/README.md#specify-reliabilitycost-and-ownership).

Requirements gathering connects a stakeholder’s need to an observable criterion. The caller needs a response within 100 ms for at least 75% of valid requests; the dispatcher can review at most two cases per day; the data owner permits seven days of raw retention. Freeze the denominator, time window, inclusive boundaries and responsible owner before testing. A single combined score would hide which obligation failed.

### Worked example

```python
requirements = {"deadline_ms": 100, "minimum_fraction": .75,
                "review_capacity": 2, "maximum_retention_days": 7}
valid_latencies_ms = [80, 90, 95, 110]
reviews_today, retention_days = 3, 7
good = sum(ms <= requirements["deadline_ms"] for ms in valid_latencies_ms)
checks = {"latency": good/len(valid_latencies_ms) >= requirements["minimum_fraction"],
          "capacity": reviews_today <= requirements["review_capacity"],
          "retention": retention_days <= requirements["maximum_retention_days"]}
assert checks == {"latency": True, "capacity": False, "retention": True}
print("checks", checks, "accepted", all(checks.values()))
```

Expected output:

```text
checks {'latency': True, 'capacity': False, 'retention': True} accepted False
```

> [!TIP]
> **Exercise.** Use latencies [50, 100, 101, 110], two reviews and seven retention days. Which criteria pass? Explain whether the team should change the deadline in the record just to make the run pass.

<details><summary><strong>Worked solution</strong></summary>

Two of four valid requests meet the inclusive 100-ms boundary, a fraction of 0.5. Capacity and retention pass; latency fails. Record that failure and investigate design or negotiate an explicit revised requirement with its owner. Rewriting the frozen acceptance criterion after seeing this run does not demonstrate the original requirement.

</details>

**Scope and limits.** This is a fictional requirements exercise. Real decisions need elicitation, priority/conflict resolution, feasible measurement, affected users and documented acceptance. These retention numbers are a practice policy, not legal guidance.

<a id="transfer-k37"></a>

## K37 — Run a small train–approve–promote–rollback lifecycle

<!-- transfer-case: K37 -->

**Source requirement:** MLOps principles. [Original numbered route](../26-mlops-and-machine-learning-engineering/01-mlops-foundations/README.md#mlops-foundations).

An MLOps workflow connects a fitted artifact with its data/code identity, a quality gate, an approval record and a reversible deployment pointer. This local exercise trains a constant predictor on two records, compares it with a fixed baseline on separate development IDs, packages JSON bytes and verifies an independently stored approved digest. Promotion changes a registry pointer; rollback selects the retained previous artifact. The temporary directory is the entire simulated deployment.

### Worked example

```python
import hashlib, json, tempfile
from pathlib import Path

training = [("a", 1.0), ("b", 3.0)]
development = [("c", 2.0), ("d", 2.0)]
assert {i for i, _ in training}.isdisjoint(i for i, _ in development)
data_sha = hashlib.sha256(json.dumps(training).encode()).hexdigest()
fitted = sum(y for _, y in training)/len(training)
mae = lambda value: sum(abs(value-y) for _, y in development)/len(development)
baseline_error, candidate_error = mae(0.0), mae(fitted)
assert candidate_error <= baseline_error and candidate_error <= .5
with tempfile.TemporaryDirectory() as folder:
    store = Path(folder)
    for name, value in [("v1", 0.0), ("v2", fitted)]:
        record = {"constant": value, "data_sha": data_sha, "code_version": "mean-v1"}
        (store/(name+".json")).write_text(json.dumps(record, sort_keys=True), encoding="utf-8")
    candidate = store/"v2.json"
    approved_sha = hashlib.sha256(candidate.read_bytes()).hexdigest()
    assert hashlib.sha256(candidate.read_bytes()).hexdigest() == approved_sha
    registry = {"active": "v1", "previous": None}
    registry["previous"], registry["active"] = registry["active"], "v2"
    assert (store/(registry["active"]+".json")).is_file()
    print("promoted", registry["active"], "development MAE", candidate_error)
    registry["active"] = registry["previous"]
    assert registry["active"] == "v1"
    print("rolled back", registry["active"])
```

Expected output:

```text
promoted v2 development MAE 0.0
rolled back v1
```

> [!TIP]
> **Exercise.** A later candidate has development MAE 0.4 while the current baseline has MAE 0.2. The absolute gate still requires MAE at most 0.5, and promotion also requires no regression against the baseline. Should the pointer change? Which records would you preserve?

<details><summary><strong>Worked solution</strong></summary>

The absolute gate passes, but the no-regression gate fails because 0.4 exceeds 0.2. Leave the active pointer unchanged. Preserve candidate/data/code identities, both scores, the rejection reason and the current rollback target. Do not treat successful serialization as model acceptance.

</details>

**Scope and limits.** Digest approval is simulated in memory, and the code-version string is a declared identifier. Real systems need authenticated approvals, immutable accessible artifacts, environment capture, monitoring and tested service-level rollback. Development gating still leaves final evaluation separate.

<a id="transfer-k38"></a>

## K38 — Serialize and reload a fitted numeric model safely

<!-- transfer-case: K38 -->

**Source requirement:** Model serialization. [Original numbered route](../27-model-deployment-and-serving/02-model-packaging-and-serialization/README.md#model-packaging-and-serialization).

Fit a one-feature line from training pairs (0,1) and (1,3), then serialize its numeric slope and bias as JSON. Preserve feature identity and a schema version. Loading checks the approved bytes before interpreting fields, validates compatibility and requires finite numeric parameters. Compare predictions before and after reload. A valid checksum establishes byte identity relative to an approval record; it does not alone establish schema compatibility or correct model behavior.

### Worked example

```python
import hashlib, json, math, tempfile
from pathlib import Path

def load_model(path, approved_sha):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != approved_sha:
        raise ValueError("unapproved artifact bytes")
    model = json.loads(raw)
    if not isinstance(model, dict) or set(model) != {"schema", "feature", "slope", "bias"}:
        raise ValueError("invalid model fields")
    if type(model["schema"]) is not int or model["schema"] != 1 or model["feature"] != "items":
        raise ValueError("incompatible model contract")
    for key in ["slope", "bias"]:
        if type(model[key]) not in [int, float] or not math.isfinite(model[key]):
            raise ValueError("finite numeric parameters required")
    return model

def predict(model, x):
    return model["slope"]*x + model["bias"]

slope = (3.0-1.0)/(1.0-0.0)
model = {"schema": 1, "feature": "items", "slope": slope, "bias": 1.0}
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder)/"model.json"
    raw = json.dumps(model, sort_keys=True, allow_nan=False).encode()
    path.write_bytes(raw)
    approved = hashlib.sha256(raw).hexdigest()
    restored = load_model(path, approved)
    outputs = [predict(restored, x) for x in [0, 2, 4]]
    assert outputs == [predict(model, x) for x in [0, 2, 4]] == [1.0, 5.0, 9.0]
    print("reloaded predictions", outputs)
    path.write_bytes(raw+b" ")
    try:
        load_model(path, approved)
    except ValueError:
        print("modified bytes rejected")
    else:
        raise AssertionError("modified bytes must fail approval")
```

Expected output:

```text
reloaded predictions [1.0, 5.0, 9.0]
modified bytes rejected
```

> [!TIP]
> **Exercise.** For the original reloaded model predict input three. Next write an artifact with schema two and compute its new approved digest. Under this loader, does the new digest make schema two acceptable?

<details><summary><strong>Worked solution</strong></summary>

The prediction is 2×3+1 = seven. The newly approved bytes pass the digest comparison, but schema two fails the model-contract check. An authenticated new digest cannot make an unsupported representation compatible with this loader.

</details>

**Scope and limits.** This numeric JSON format has no pickle execution path. It represents only this one-feature model, not an arbitrary estimator. Real loaders also need resource limits, task-specific input validation and authenticated provenance.

<a id="transfer-k40"></a>

## K40 — Read a larger CSV using a bounded buffer

<!-- transfer-case: K40 -->

**Source requirement:** Large-scale data processing. [Original numbered route](../29-distributed-and-scalable-machine-learning/01-data-processing/README.md#process-data-in-bounded-chunks).

Large-scale processing starts by controlling what grows with input size. This example writes 50,000 synthetic rows directly to a temporary CSV, then reads batches of at most 1,024 rows. Each batch contributes a sum and count; the global mean uses total sum divided by total count. The algorithm retains one bounded batch plus scalar totals, instead of building a list of the whole file. No distributed engine or speedup is implied.

### Worked example

```python
import csv, tempfile
from pathlib import Path
from itertools import islice

size, batch_size = 50000, 1024
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder)/"counts.csv"
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["id", "quantity"])
        for i in range(size):
            writer.writerow([i, i % 7])
    count, total, largest_batch = 0, 0, 0
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        while True:
            batch = list(islice(reader, batch_size))
            if not batch:
                break
            largest_batch = max(largest_batch, len(batch))
            total += sum(int(row["quantity"]) for row in batch)
            count += len(batch)
            del batch
    expected = (size//7)*21 + sum(range(size % 7))
    assert count == size and total == expected == 149997
    assert largest_batch <= batch_size
    print("rows", count, "sum", total, "largest batch", largest_batch)
```

Expected output:

```text
rows 50000 sum 149997 largest batch 1024
```

> [!TIP]
> **Exercise.** Use 50,003 rows and batches of at most 1,000. Predict the total quantity and the largest batch. Which assertion needs updating, and does changing the batch size authorize averaging batch means equally?

<details><summary><strong>Worked solution</strong></summary>

There are 7,143 complete cycles of quantities zero through six, totaling 150,003, followed by zero and one. The sum is 150,004 and the largest batch is 1,000. Update the fixture-specific count/sum assertion. Keep the sum/count aggregation: a final short batch must not receive the same weight as a full batch.

</details>

**Scope and limits.** The buffer-count bound is checked; peak process bytes and throughput are not measured. CSV parser overhead, field sizes and OS caching remain relevant. Repartitioning must preserve identities, split roles and retry behavior.

<a id="transfer-k41"></a>

## K41 — Read an actual paper into a claim–method–limit record

<!-- transfer-case: K41 -->

**Source requirement:** Reading academic research papers. [Original numbered route](../38-research-and-experimental-practice/01-read-and-plan/README.md#read-and-plan).

Open Pineau et al. (2021), *Improving Reproducibility in Machine Learning Research*, and read its abstract, introduction and Section 2.1. Identify the research context, the three program components and the terminology before running this record check. The paper describes the NeurIPS 2019 reproducibility program: code policy, a community challenge and a checklist. Its adopted terminology distinguishes same/different data and analysis tools. The code below checks our reading record; it cannot establish that someone understood the paper. [JMLR paper and abstract](https://jmlr.org/papers/v22/20-303.html), [paper PDF](https://jmlr.org/papers/volume22/20-303/20-303.pdf)

Write a limitation alongside each claim. A description of a conference initiative does not by itself establish that the policy caused improvements across all machine-learning research. Keep the source’s own definitions separate from terminology used elsewhere.

### Worked example

```python
record = {"year": 2019,
          "components": {"code policy", "community challenge", "checklist"},
          "study": "conference reproducibility program"}
assert record["components"] == {"code policy", "community challenge", "checklist"}

def terminology(same_data, same_tools):
    return {(True, True): "reproducible", (False, True): "replicable",
            (True, False): "robust", (False, False): "generalisable"}[same_data, same_tools]

assert terminology(True, True) == "reproducible"
assert terminology(True, False) == "robust"
print("program components", len(record["components"]))
print("same data, changed tools:", terminology(True, False))
```

Expected output:

```text
program components 3
same data, changed tools: robust
```

> [!TIP]
> **Exercise.** Using Section 2.1’s terminology, classify a study with different data and the same analysis tools. Then assess the claim “this program proves every reproducibility policy improves all model accuracy.” Point to the paper’s actual scope rather than accepting a matching keyword.

<details><summary><strong>Worked solution</strong></summary>

The adopted label is replicable. The universal causal/accuracy claim goes beyond this conference-program report. A reading record should separate the initiative and its observations from claims requiring different populations or a causal design. Record the section and any uncertainty rather than inventing a result.

</details>

**Scope and limits.** This is one short paper-reading exercise. The learner must inspect the primary source. The offline program verifies a small structured record and terminology only; it performs no independent replication of the reported initiative.

## Keep the evidence in context

Run results establish the stated computations and file/process behaviors. A completed exercise also needs your interpretation. This companion keeps the earlier inventory and source-unit fingerprints intact; it does not retroactively label the original introductory units substantial. The lead reviewed the 19 transfer solutions, replayed their changed-input calculations and checked the paper terminology against Section 2.1. [Independent solution checks](../tools/check_transfer_solutions.py)

[Return to the traceability review](traceability-cross-review.md) · [Chapter directory](chapters.md) · [Accessibility review](accessibility-release-review.md)


## Connection to the shared call project

When moving a method to another subject, identify one observation the method requires and one combination the available sample never shows. State the resulting limit on the inference.

From the course folder, run `python projects/pre-call/course_cases.py support`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
