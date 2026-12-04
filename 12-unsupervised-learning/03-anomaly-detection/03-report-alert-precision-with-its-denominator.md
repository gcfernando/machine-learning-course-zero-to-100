<!-- node-id: 12.3.3; role: section -->
# Report alert precision with its denominator

**By the end of this unit, you can compute alert precision and identify an unanswered evaluation question.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → [12.3 Anomaly and Outlier Detection](README.md#investigate-an-unusual-observation-before-acting) → 12.3.3 Evaluating Anomaly Detectors

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12.3 · Anomaly and Outlier Detection](README.md#investigate-an-unusual-observation-before-acting) introduces how to interpret an anomaly alert as an invitation to inspect a record.

**Before you start.** Unsupervised methods use patterns in input fields without a reference answer for every row. Distance depends on how those fields are represented. [Revisit 6.4 · Bivariate and Multivariate Analysis](../../06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause).

<!-- unit-reading-map -->

**In this unit**

[1. Report alert precision with its denominator](#lesson-12-3-3-part-1) · [2. Work it out · Compute alert precision and identify an unanswered evaluation question](#lesson-12-3-3-part-2) · [3. Model and app · What denominator do you need to measure alert precision?](#lesson-12-3-3-part-3) · [Practice and answers](#lesson-12-3-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 19 of 23 in this chapter**
> 📍 Course step 237 of 579 · Current lesson 12.3.3
>
> **[Next → 12.3.4 Compare novelty alerts under a fixed queue budget](04-compare-novelty-alerts-under-a-fixed-queue-budget.md#compare-novelty-alerts-under-a-fixed-queue-budget)**
>
> [← Previous · 12.3.2 Compare anomaly models under a novelty contract](02-compare-anomaly-models-under-a-novelty-contract.md#compare-anomaly-models-under-a-novelty-contract)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-3-3)

<!-- learning-navigation: end 12.3.3 top -->

</details>

<a id="lesson-12-3-3-part-1"></a>

<p class="lesson-band"><strong>Section 12.3.3 / Steps 1–3 · Report alert precision with its denominator</strong></p>

<a id="lesson-12-3-3-step-1"></a>

## 1. Introduction: build intuition

Two confirmed anomalies among eight reviewed alerts give precision of one quarter. How many reviewed alerts were confirmed?

A queue of flagged records needs confirmed outcomes and an explicit denominator.

<a id="lesson-12-3-3-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

How many reviewed alerts were confirmed? Order four distinct evaluation cases by decreasing anomaly score: .9,.8,.6,.1. Their independently known labels are 0,1,1,0, where one means a confirmed anomaly. At an alert budget of two, the top cases contain one anomaly, giving precision one out of two. At budget three, precision is two out of three. Scores can rank cases without being calibrated probabilities.

Average precision weights precision at score thresholds by recall increments. Trapezoidal area under the precision-recall curve uses a different interpolation and can differ. Say which quantity you report. Rare anomalies and selective labels make both uncertain. If only alerted records are checked, you can assess those reviewed alerts under their observation contract, but cannot estimate overall misses without an independent audit or appropriate observation design. Delayed unknown labels must remain pending.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-3-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use such methods to describe or flag patterns. If your claim is about subscribers, evaluate it separately against recorded subscription outcomes.

Measure confirmed findings per reviewed alert when the decision is whether to staff an alert queue.

<a id="lesson-12-3-3-part-2"></a>

<p class="lesson-band"><strong>Section 12.3.3 / Steps 4–5 · Work it out · Compute alert precision and identify an unanswered evaluation question</strong></p>

<a id="lesson-12-3-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-3-00-0 | blank | phone | 0 |
| call-3-00-1 | blank | phone | 1 |
| call-3-01-0 | 1 | email | 0 |

These are later evaluation opportunities. A contact recommendation can be followed by either outcome.

**Miniature example.**

![Input or setting - 2. Method - Report alert precision with its denominator. Checked result - 1 2 0.5.](../../assets/figures/12-unsupervised-learning/03-anomaly-detection/figures/12-3-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-3-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two confirmed anomalies among eight reviewed alerts give precision of one quarter. Use this case to compute alert precision and identify an unanswered evaluation question.

**Worked reasoning.** You still need evidence about unflagged records to say how many anomalies were missed.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.3.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>query</code> | <code>2</code> |
| Line 4 · <code>scores</code> | <code>[0.9, 0.8, 0.6, 0.1]</code> |
| Line 7 · <code>recall</code> | <code>[1, 1, 0.5, 0, 0]</code> |
| Terminal · final line | <code>0.4167</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-3-3.py) contains

```python
import numpy as np
from sklearn.metrics import average_precision_score,precision_recall_curve,auc
query = 2
scores=np.array([.9,.8,.6,.1]);labels=np.array([0,1,1,0])
ordered=np.argsort(-scores,kind="stable")[:query]
print(int(labels[ordered].sum()),len(ordered),round(float(labels[ordered].mean()),4))
precision,recall,_=precision_recall_curve(labels,scores)
print(round(average_precision_score(labels,scores),4))
print(round(auc(recall,precision),4))
```

Run

```text
python 12-unsupervised-learning/03-anomaly-detection/examples/12-3-3.py
```

Expected output

```text
1 2 0.5
0.5833
0.4167
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The top-k denominator is the number of reviewed cases. AP and trapezoidal area have separate names and values. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · policy</summary>

**Hand check on the call records.** At cutoff 0.1 all 96 final calls are marked for contact. The 29 subscriptions earn 29 × 5 points and 67 non-subscriptions cost 67 × 2. The total is 145 − 134 = 11 points.

From the course folder run `python projects/pre-call/course_cases.py policy`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (policy)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `marked_for_contact` = `96`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    counts = run(["policy"])["policy"]["model"]["confusion"]
    print(5 * counts["tp"] - 2 * counts["fp"])

</details>

<a id="lesson-12-3-3-part-3"></a>

<p class="lesson-band"><strong>Section 12.3.3 / Steps 6–7 · Model and app · What denominator do you need to measure alert precision?</strong></p>

<a id="lesson-12-3-3-step-6"></a>

## 6. Show how to apply the concept to a model

A queue of flagged records needs confirmed outcomes and an explicit denominator. Counting flags alone cannot measure alert precision.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-3-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Counting flags alone cannot measure alert precision.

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

<a id="quiz-12-3-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 3`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-3-3.md) · [Fresh retry](practice/12-3-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-12-3-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A queue of flagged records needs confirmed outcomes and an explicit denominator. Counting flags alone cannot measure alert precision.

**Check your understanding.** What denominator do you need to measure alert precision?

**Try it.** Suppose a reviewer checks ten flagged calls and confirms three as anomalous. What is alert precision, and what remains unknown?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-3-3)

**You’re ready to continue when you can compute alert precision and identify an unanswered evaluation question** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.3.4 · Evaluate Novelty Detection Under an Alert Budget](04-compare-novelty-alerts-under-a-fixed-queue-budget.md#compare-novelty-alerts-under-a-fixed-queue-budget). There you will compare anomaly detectors under a fixed review budget.

<!-- learning-navigation: start 12.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 19 of 23 in this chapter**
> 📍 Course step 237 of 579 · Current lesson 12.3.3
>
> **[Next → 12.3.4 Compare novelty alerts under a fixed queue budget](04-compare-novelty-alerts-under-a-fixed-queue-budget.md#compare-novelty-alerts-under-a-fixed-queue-budget)**
>
> [← Previous · 12.3.2 Compare anomaly models under a novelty contract](02-compare-anomaly-models-under-a-novelty-contract.md#compare-anomaly-models-under-a-novelty-contract)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-3-3)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/03-anomaly-detection/figures/12-3-3.png)

<!-- learning-navigation: end 12.3.3 bottom -->
