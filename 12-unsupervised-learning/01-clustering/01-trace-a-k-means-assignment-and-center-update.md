<!-- node-id: 12.1.1; role: section -->
# Trace a K-Means assignment and center update

**By the end of this unit, you can assign a point to its nearest center and recompute a cluster mean.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → [12.1 Clustering](README.md#look-for-groups-without-outcome-labels) → 12.1.1 Partition-Based Clustering

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12.1 · Clustering](README.md#look-for-groups-without-outcome-labels) introduces how to group observations using chosen inputs and explain what the grouping means.

**Before you start.** Unsupervised methods use patterns in input fields without a reference answer for every row. Distance depends on how those fields are represented. [Revisit 6.4 · Bivariate and Multivariate Analysis](../../06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause).

<!-- unit-reading-map -->

**In this unit**

[1. Trace a K-Means assignment and center update](#lesson-12-1-1-part-1) · [2. Work it out · Assign a point to its nearest center and recompute a cluster mean](#lesson-12-1-1-part-2) · [3. Model and app · How could rescaling count change its nearest center?](#lesson-12-1-1-part-3) · [Practice and answers](#lesson-12-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 3 of 23 in this chapter**
> 📍 Course step 221 of 579 · Current lesson 12.1.1
>
> **[Next → 12.1.2 Inspect how a hierarchy joins nearby groups](02-inspect-how-a-hierarchy-joins-nearby-groups.md#inspect-how-a-hierarchy-joins-nearby-groups)**
>
> [← Previous · 12.1 Look for groups without outcome labels](README.md#look-for-groups-without-outcome-labels)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-1-1)

<!-- learning-navigation: end 12.1.1 top -->

</details>

<a id="lesson-12-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 12.1.1 / Steps 1–3 · Trace a K-Means assignment and center update</strong></p>

<a id="lesson-12-1-1-step-1"></a>

## 1. Introduction: build intuition

For centers zero and six, a count of one lies closer to zero. How does a center move?

Compute distances after fixing the feature scale.

<a id="lesson-12-1-1-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

How does a center move? Start centers at zero and ten for measurements 0,2,8,10. Assign each point to the nearer center. Zero and two join the first center; eight and ten join the second. Averaging each assigned group moves the centers to one and nine. Repeating assignment and mean updates is Lloyd’s algorithm. The objective is within-cluster squared Euclidean distance, called inertia.

K-Means++ chooses spread-out initial centers. Several starts reduce sensitivity to unlucky initialization without proving a global optimum. Round, similarly spread clusters are favorable; elongated or unequal-density groups can mislead. Compare an elbow in inertia and silhouette score alongside domain usefulness. MiniBatchKMeans trades precision for streaming efficiency. K-Medoids uses representative observed points; K-Modes and K-Prototypes adapt categorical/mixed similarity. Choosing k is a development decision.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use such methods to describe or flag patterns. If your claim is about subscribers, evaluate it separately against recorded subscription outcomes.

Use K-Means when distances to numerical centers are meaningful and a fixed number of groups serves the task.

<a id="lesson-12-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 12.1.1 / Steps 4–5 · Work it out · Assign a point to its nearest center and recompute a cluster mean</strong></p>

<a id="lesson-12-1-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-05-0 | 5 | email | 1 |

One earlier contact and five earlier contacts have the same unit. Their numerical distance depends on the scale chosen for analysis.

**Miniature example.**

![Input or setting - [0,2,8,10]. Method - Trace a K-Means assignment and center update. Checked result - [1.0, 9.0].](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For centers zero and six, a count of one lies closer to zero. Use this case to assign a point to its nearest center and recompute a cluster mean.

**Worked reasoning.** If its cluster contains one and three, their new mean center is two.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>[0, 2, 8, 10]</code> |
| Line 3 · <code>points</code> | <code>[0, 2, 8, 10]</code> |
| Line 6 · <code>updated</code> | <code>[1, 9]</code> |
| Terminal · final line | <code>4.0</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-1-1.py) contains

```python
import numpy as np
query = [0,2,8,10]
points=np.asarray(query,dtype=float)
centers=np.array([0.,10.])
assigned=np.argmin((points[:,None]-centers[None,:])**2,axis=1)
updated=np.array([points[assigned==i].mean() for i in [0,1]])
print(assigned.tolist())
print(updated.tolist())
print(float(np.sum((points-updated[assigned])**2)))
assert np.all(np.isfinite(updated))
```

Run

```text
python 12-unsupervised-learning/01-clustering/examples/12-1-1.py
```

Expected output

```text
[0, 0, 1, 1]
[1.0, 9.0]
4.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The mean update lowers or preserves the fixed-assignment squared-distance objective. Empty clusters need an explicit implementation policy. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · scale</summary>

**Hand check on the call records.** For count 1 subtract the saved mean 2.625, then divide by the saved scale 1.653595: about −0.982708. Separately, a min–max transformation fitted on 0 to 5 would turn the constructed probe 6 into 6/5 = 1.2.

From the course folder run `python projects/pre-call/course_cases.py scale`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (scale)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `standardized_one` = `-0.982708`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scale = run(["scale"])["scale"]
    print(round((1 - scale["saved_mean"]) / scale["saved_scale"], 6))

</details>

<a id="lesson-12-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 12.1.1 / Steps 6–7 · Model and app · How could rescaling count change its nearest center?</strong></p>

<a id="lesson-12-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

Compute distances after fixing the feature scale. Moving the count axis changes the nearest center even when no customer changes.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Moving the count axis changes the nearest center even when no customer changes.

The user enters a whole contact count. The backend performs the saved subtraction and division once. Sending a pre-scaled decimal breaches the raw-input contract.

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

<a id="quiz-12-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [0,4,8,10]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-1-1.md) · [Fresh retry](practice/12-1-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-12-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Compute distances after fixing the feature scale. Moving the count axis changes the nearest center even when no customer changes.

**Check your understanding.** How could rescaling count change its nearest center?

**Try it.** For illustrative count centers 1 and 5, assign count 2 by absolute distance. If its cluster contains counts 1 and 2, update the center.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-1-1)

**You’re ready to continue when you can assign a point to its nearest center and recompute a cluster mean** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.1.2 · Hierarchical Clustering](02-inspect-how-a-hierarchy-joins-nearby-groups.md#inspect-how-a-hierarchy-joins-nearby-groups). There you will identify the first merge in a simple hierarchical clustering.

<!-- learning-navigation: start 12.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 3 of 23 in this chapter**
> 📍 Course step 221 of 579 · Current lesson 12.1.1
>
> **[Next → 12.1.2 Inspect how a hierarchy joins nearby groups](02-inspect-how-a-hierarchy-joins-nearby-groups.md#inspect-how-a-hierarchy-joins-nearby-groups)**
>
> [← Previous · 12.1 Look for groups without outcome labels](README.md#look-for-groups-without-outcome-labels)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-1-1)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-1.png)

<!-- learning-navigation: end 12.1.1 bottom -->
