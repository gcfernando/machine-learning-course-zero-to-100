<!-- node-id: 12.1; role: topic -->
# Look for groups without outcome labels

**By the end of this unit, you can group observations using chosen inputs and explain what the grouping means.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → 12.1 Clustering

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 12.1.1 | Section | [Trace a K-Means assignment and center update](01-trace-a-k-means-assignment-and-center-update.md#trace-a-k-means-assignment-and-center-update) |
| 12.1.2 | Section | [Inspect how a hierarchy joins nearby groups](02-inspect-how-a-hierarchy-joins-nearby-groups.md#inspect-how-a-hierarchy-joins-nearby-groups) |
| 12.1.3 | Section | [Keep density noise distinct from a new-data decision](03-keep-density-noise-distinct-from-a-new-data-decision.md#keep-density-noise-distinct-from-a-new-data-decision) |
| 12.1.4 | Section | [Read soft assignments from a mixture](04-read-soft-assignments-from-a-mixture.md#read-soft-assignments-from-a-mixture) |
| 12.1.5 | Section | [Choose a clustering geometry before interpreting it](05-choose-a-clustering-geometry-before-interpreting-it.md#choose-a-clustering-geometry-before-interpreting-it) |
| 12.1.6 | Section | [Measure separation and agreement without confusing them](06-measure-separation-and-agreement-without-confusing-them.md#measure-separation-and-agreement-without-confusing-them) |
| 12.1.7 | Section | [Hand-trace a responsibility and inspect stability](07-hand-trace-a-responsibility-and-inspect-stability.md#hand-trace-a-responsibility-and-inspect-stability) |

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12 · Unsupervised Learning](../README.md#unsupervised-learning) introduces how to select a useful question that can be studied without subscription labels.

**Before you start.** Unsupervised methods use patterns in input fields without a reference answer for every row. Distance depends on how those fields are represented. [Revisit 6.4 · Bivariate and Multivariate Analysis](../../06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause).

<!-- unit-reading-map -->

**In this unit**

[1. Look for groups without outcome labels](#lesson-12-1-part-1) · [2. Work it out · Group observations using chosen inputs and explain what the grouping means](#lesson-12-1-part-2) · [3. Model and app · What might clustering four channel vectors recover?](#lesson-12-1-part-3) · [Practice and answers](#lesson-12-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 2 of 23 in this chapter**
> 📍 Course step 220 of 579 · Current lesson 12.1
>
> **[Next → 12.1.1 Trace a K-Means assignment and center update](01-trace-a-k-means-assignment-and-center-update.md#trace-a-k-means-assignment-and-center-update)**
>
> [← Previous · 12 Unsupervised learning](../README.md#unsupervised-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-1)

<!-- learning-navigation: end 12.1 top -->

</details>

<a id="lesson-12-1-part-1"></a>

<p class="lesson-band"><strong>Topic 12.1 / Steps 1–3 · Look for groups without outcome labels</strong></p>

<a id="lesson-12-1-step-1"></a>

## 1. Introduction: build intuition

Two calls have equal counts and channels. What makes two records similar?

The four calls occupy only two channel positions; grouping those points can recover channel without saying anything about subscription.

<a id="lesson-12-1-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What makes two records similar? Suppose six one-dimensional measurements are 0,1,2,8,9,10. Two compact groups are plausible because the gap from two to eight is larger than the gaps inside each group. K-Means with two centers finds centers near one and nine. New query three is closer to one. The cluster identifier is a nominal tag whose number can change with initialization; interpret centers and memberships instead.

Clustering searches for similarity under a chosen representation, metric and model. It does not discover a guaranteed natural classification or causal explanation. Scale and missing-data policies must match the domain. Select settings on development data, inspect stability and ask a domain question before using a cluster for action. A group can be stable but irrelevant to the decision.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use such methods to describe or flag patterns. If your claim is about subscribers, evaluate it separately against recorded subscription outcomes.

Seek groups when the chosen representation and distance have a defensible meaning for the observations.

<a id="lesson-12-1-part-2"></a>

<p class="lesson-band"><strong>Topic 12.1 / Steps 4–5 · Work it out · Group observations using chosen inputs and explain what the grouping means</strong></p>

<a id="lesson-12-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Four channel names occupy just two distinct positions when written as indicators. Equal positions do not imply equal outcomes.

![Two distinct events coincide in feature space](../../assets/figures/pre-call/two-calls.png)

*Two distinct events coincide in feature space.*

**Miniature example.**

![Input or setting - 3. Method - Look for groups without outcome labels. Checked result - 1.0.](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two calls have equal counts and channels. Use this case to group observations using chosen inputs and explain what the grouping means.

**Worked reasoning.** A grouping based only on those inputs cannot distinguish them by their hidden subscription outcomes.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>query</code> | <code>3</code> |
| Line 5 · <code>centers</code> | <code>[9, 1]</code> |
| Line 6 · <code>assigned</code> | <code>1</code> |
| Terminal · final line | <code>1.0</code> |

</details>

**Run the miniature calculation.**

![Measurements zero, one and two lie near center one. Measurements eight, nine and ten lie near center nine.](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-measurements.png)

Circles and triangles distinguish the two fitted groups. Diamonds show their means. The horizontal axis has the same unit for every point. The vertical offset only makes the centers visible and has no measurement meaning.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-1.py) contains

```python
import numpy as np
from sklearn.cluster import KMeans
query = 3
model=KMeans(n_clusters=2,n_init=10,random_state=0).fit([[0],[1],[2],[8],[9],[10]])
centers=model.cluster_centers_.ravel()
assigned=model.predict([[query]])[0]
print(np.round(np.sort(centers),3).tolist())
print(round(float(centers[assigned]),3))
assert len(set(model.labels_))==2
```

Run

```text
python 12-unsupervised-learning/01-clustering/examples/12-1.py
```

Expected output

```text
[1.0, 9.0]
1.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The nearest center gives a model-based assignment. At a tie, implementation details can choose a group, so a consequential action needs its own declared tie policy. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · representation</summary>

**Hand check on the call records.** Write a row per call in email, phone order: (0,1), (0,1), (1,0), (1,0). Count four rows, two columns and two distinct row values. Each column has squared length two.

From the course folder run `python projects/pre-call/course_cases.py representation`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (representation)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `shape` = `[4, 2]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    channels = ("email", "phone")
    encoded = [tuple(int(r["channel"] == c) for c in channels) for r in train[:4]]
    print(encoded, len(set(encoded)))

</details>

<a id="lesson-12-1-part-3"></a>

<p class="lesson-band"><strong>Topic 12.1 / Steps 6–7 · Model and app · What might clustering four channel vectors recover?</strong></p>

<a id="lesson-12-1-step-6"></a>

## 6. Show how to apply the concept to a model

The four calls occupy only two channel positions; grouping those points can recover channel without saying anything about subscription.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The four calls occupy only two channel positions; grouping those points can recover channel without saying anything about subscription.

The browser submits a raw count and a name. The model's numeric array is constructed on the server in saved order, so the user need not know which position denotes email.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 1,
      "channel": "email"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.3300667101918393,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-12-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 7`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-1.md) · [Fresh retry](practice/12-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

## Sections

- [12.1.1 — Trace a K-Means assignment and center update](01-trace-a-k-means-assignment-and-center-update.md)
- [12.1.2 — Inspect how a hierarchy joins nearby groups](02-inspect-how-a-hierarchy-joins-nearby-groups.md)
- [12.1.3 — Keep density noise distinct from a new-data decision](03-keep-density-noise-distinct-from-a-new-data-decision.md)
- [12.1.4 — Read soft assignments from a mixture](04-read-soft-assignments-from-a-mixture.md)
- [12.1.5 — Choose a clustering geometry before interpreting it](05-choose-a-clustering-geometry-before-interpreting-it.md)
- [12.1.6 — Measure separation and agreement without confusing them](06-measure-separation-and-agreement-without-confusing-them.md)
- [12.1.7 — Hand-trace a responsibility and inspect stability](07-hand-trace-a-responsibility-and-inspect-stability.md)

<a id="lesson-12-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** The four calls occupy only two channel positions; grouping those points can recover channel without saying anything about subscription.

**Check your understanding.** What might clustering four channel vectors recover?

**Try it.** Two opportunities share count 1 and channel email but have opposite outcomes. Should their distinct outcomes force separate input-only clusters?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-1)

**You’re ready to continue when you can group observations using chosen inputs and explain what the grouping means** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.1.1 · Partition-Based Clustering](01-trace-a-k-means-assignment-and-center-update.md#trace-a-k-means-assignment-and-center-update). There you will assign a point to its nearest center and recompute a cluster mean.

<!-- learning-navigation: start 12.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 2 of 23 in this chapter**
> 📍 Course step 220 of 579 · Current lesson 12.1
>
> **[Next → 12.1.1 Trace a K-Means assignment and center update](01-trace-a-k-means-assignment-and-center-update.md#trace-a-k-means-assignment-and-center-update)**
>
> [← Previous · 12 Unsupervised learning](../README.md#unsupervised-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-1)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1.png)

<!-- learning-navigation: end 12.1 bottom -->
