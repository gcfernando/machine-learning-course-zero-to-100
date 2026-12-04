<!-- node-id: 12.3.4; role: section -->
# Compare novelty alerts under a fixed queue budget

**By the end of this unit, you can compare anomaly detectors under a fixed review budget.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → [12.3 Anomaly and Outlier Detection](README.md#investigate-an-unusual-observation-before-acting) → 12.3.4 Evaluate Novelty Detection Under an Alert Budget

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12.3 · Anomaly and Outlier Detection](README.md#investigate-an-unusual-observation-before-acting) introduces how to interpret an anomaly alert as an invitation to inspect a record.

**Before you start.** Unsupervised methods use patterns in input fields without a reference answer for every row. Distance depends on how those fields are represented. [Revisit 6.4 · Bivariate and Multivariate Analysis](../../06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause).

<!-- unit-reading-map -->

**In this unit**

[1. Compare novelty alerts under a fixed queue budget](#lesson-12-3-4-part-1) · [2. Work it out · Compare anomaly detectors under a fixed review budget](#lesson-12-3-4-part-2) · [3. Model and app · How does a fixed queue budget differ from marking all calls above a threshold?](#lesson-12-3-4-part-3) · [Practice and answers](#lesson-12-3-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 20 of 23 in this chapter**
> 📍 Course step 238 of 579 · Current lesson 12.3.4
>
> **[Next → 12.4 Compute support, confidence and lift from baskets](../04-association-rules/README.md#compute-support-confidence-and-lift-from-baskets)**
>
> [← Previous · 12.3.3 Report alert precision with its denominator](03-report-alert-precision-with-its-denominator.md#report-alert-precision-with-its-denominator)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-3-4)

<!-- learning-navigation: end 12.3.4 top -->

</details>

<a id="lesson-12-3-4-part-1"></a>

<p class="lesson-band"><strong>Section 12.3.4 / Steps 1–3 · Compare novelty alerts under a fixed queue budget</strong></p>

<a id="lesson-12-3-4-step-1"></a>

## 1. Introduction: build intuition

If staff can inspect five alerts, compare the top five from each detector on the same calls. How many cases can a reviewer handle?

At a fixed queue capacity, order candidates and document ties.

<a id="lesson-12-3-4-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

How many cases can a reviewer handle? Declare a budget before examining evaluation outcomes. Fit a normal-reference covariance detector and an Isolation Forest on earlier unlabeled normal data. Score a separate batch, order by decreasing abnormality and break ties with fixed case position. Select only as many alerts as the budget permits.

This evaluation fixture includes a pending outcome. Report total queue volume, known labels among selected cases and confirmed anomalies among those known labels. Precision on known alerts can be biased if label availability depends on the event. Overall misses remain unknown for unobserved cases. Novelty detection assumes the fitting reference represents normal behavior; fitting a contaminated sample requires an outlier-setting interpretation. Compare detector assumptions and utility on development batches before freezing a final policy.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-3-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use such methods to describe or flag patterns. If your claim is about subscribers, evaluate it separately against recorded subscription outcomes.

Use a fixed review budget to compare alert rankings at equal operational cost.

<a id="lesson-12-3-4-part-2"></a>

<p class="lesson-band"><strong>Section 12.3.4 / Steps 4–5 · Work it out · Compare anomaly detectors under a fixed review budget</strong></p>

<a id="lesson-12-3-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-3-00-0 | blank | phone | 0 |
| call-3-00-1 | blank | phone | 1 |
| call-3-01-0 | 1 | email | 0 |

These are later evaluation opportunities. A contact recommendation can be followed by either outcome.

**Miniature example.**

![Input or setting - 2. Method - Compare novelty alerts under a fixed queue budget. Checked result - EllipticEnvelope [4, 1] 2 2 0.](../../assets/figures/12-unsupervised-learning/03-anomaly-detection/figures/12-3-4.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-3-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If staff can inspect five alerts, compare the top five from each detector on the same calls. Use this case to compare anomaly detectors under a fixed review budget.

**Worked reasoning.** Comparing all alerts rewards or penalizes different workloads.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.3.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 4 · <code>query</code> | <code>2</code> |
| Line 7 · <code>later</code> | <code>[[0, 0], [6, 6], [1, 1], [-0.2, 0.3], [-7, 5]]</code> |
| Terminal · final line | <code>IsolationForest [4, 1] 2 2 0</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-3-4.py) contains

```python
import numpy as np
from sklearn.covariance import EllipticEnvelope
from sklearn.ensemble import IsolationForest
query = 2
rng=np.random.default_rng(7)
training=rng.normal(size=(50,2))
later=np.array([[0,0],[6,6],[1,1],[-.2,.3],[-7,5]])
labels=[0,1,None,0,1]
models=[EllipticEnvelope(contamination=.1,random_state=0),IsolationForest(contamination=.1,random_state=0)]
for model in models:
    model.fit(training)
    scores=-model.score_samples(later)
    ordered=sorted(range(len(later)),key=lambda i:(-scores[i],i))[:query]
    known=[labels[i] for i in ordered if labels[i] is not None]
    print(type(model).__name__,ordered,len(known),sum(known),len(ordered)-len(known))
    assert len(ordered)<=query
```

Run

```text
python 12-unsupervised-learning/03-anomaly-detection/examples/12-3-4.py
```

Expected output

```text
EllipticEnvelope [4, 1] 2 2 0
IsolationForest [4, 1] 2 2 0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Queue size, known-label denominator, confirmed anomalies and pending count are separate quantities. A pending case is not a negative label. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · policy</summary>

**Hand check on the call records.** At cutoff 0.1 all 96 final calls are marked for contact. The 29 subscriptions earn 29 × 5 points and 67 non-subscriptions cost 67 × 2. The total is 145 − 134 = 11 points.

From the course folder run `python projects/pre-call/course_cases.py policy`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (policy)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `marked_for_contact` = `96`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    counts = run(["policy"])["policy"]["model"]["confusion"]
    print(5 * counts["tp"] - 2 * counts["fp"])

</details>

<a id="lesson-12-3-4-part-3"></a>

<p class="lesson-band"><strong>Section 12.3.4 / Steps 6–7 · Model and app · How does a fixed queue budget differ from marking all calls above a threshold?</strong></p>

<a id="lesson-12-3-4-step-6"></a>

## 6. Show how to apply the concept to a model

At a fixed queue capacity, order candidates and document ties. The demo threshold marks all 96 final calls and supplies no queue limit.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-3-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

The demo threshold marks all 96 final calls and supplies no queue limit.

Read both response fields. The contact flag determines the action wording; the numerical probability supplies the percentage.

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

<a id="quiz-12-3-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 3`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-3-4.md) · [Fresh retry](practice/12-3-4.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-12-3-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** At a fixed queue capacity, order candidates and document ties. The demo threshold marks all 96 final calls and supplies no queue limit.

**Check your understanding.** How does a fixed queue budget differ from marking all calls above a threshold?

**Try it.** Two detectors flag 12 and 50 calls but reviewers can inspect only ten. How would you make their comparison useful?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-3-4)

**You’re ready to continue when you can compare anomaly detectors under a fixed review budget** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.4 · Association Rule Mining](../04-association-rules/README.md#compute-support-confidence-and-lift-from-baskets). There you will calculate a conditional rule frequency using the right baskets.

<!-- learning-navigation: start 12.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 20 of 23 in this chapter**
> 📍 Course step 238 of 579 · Current lesson 12.3.4
>
> **[Next → 12.4 Compute support, confidence and lift from baskets](../04-association-rules/README.md#compute-support-confidence-and-lift-from-baskets)**
>
> [← Previous · 12.3.3 Report alert precision with its denominator](03-report-alert-precision-with-its-denominator.md#report-alert-precision-with-its-denominator)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-3-4)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/03-anomaly-detection/figures/12-3-4.png)

<!-- learning-navigation: end 12.3.4 bottom -->
