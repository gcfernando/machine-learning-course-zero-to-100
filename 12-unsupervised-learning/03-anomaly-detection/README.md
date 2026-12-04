<!-- node-id: 12.3; role: topic -->
# Investigate an unusual observation before acting

**By the end of this unit, you can interpret an anomaly alert as an invitation to inspect a record.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → 12.3 Anomaly and Outlier Detection

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 12.3.1 | Section | [Use a covariance-aware distance with its assumptions](01-use-a-covariance-aware-distance-with-its-assumptions.md#use-a-covariance-aware-distance-with-its-assumptions) |
| 12.3.2 | Section | [Compare anomaly models under a novelty contract](02-compare-anomaly-models-under-a-novelty-contract.md#compare-anomaly-models-under-a-novelty-contract) |
| 12.3.3 | Section | [Report alert precision with its denominator](03-report-alert-precision-with-its-denominator.md#report-alert-precision-with-its-denominator) |
| 12.3.4 | Section | [Compare novelty alerts under a fixed queue budget](04-compare-novelty-alerts-under-a-fixed-queue-budget.md#compare-novelty-alerts-under-a-fixed-queue-budget) |

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12 · Unsupervised Learning](../README.md#unsupervised-learning) introduces how to select a useful question that can be studied without subscription labels.

**Before you start.** Unsupervised methods use patterns in input fields without a reference answer for every row. Distance depends on how those fields are represented. [Revisit 6.4 · Bivariate and Multivariate Analysis](../../06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause).

<!-- unit-reading-map -->

**In this unit**

[1. Investigate an unusual observation before acting](#lesson-12-3-part-1) · [2. Work it out · Interpret an anomaly alert as an invitation to inspect a record](#lesson-12-3-part-2) · [3. Model and app · Which unusual records should be accepted and which rejected?](#lesson-12-3-part-3) · [Practice and answers](#lesson-12-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 16 of 23 in this chapter**
> 📍 Course step 234 of 579 · Current lesson 12.3
>
> **[Next → 12.3.1 Use a covariance-aware distance with its assumptions](01-use-a-covariance-aware-distance-with-its-assumptions.md#use-a-covariance-aware-distance-with-its-assumptions)**
>
> [← Previous · 12.2.5 Compare a random projection with a fitted variance direction](../02-dimensionality-reduction/05-compare-a-random-projection-with-a-fitted-variance-direction.md#compare-a-random-projection-with-a-fitted-variance-direction)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-3)

<!-- learning-navigation: end 12.3 top -->

</details>

<a id="lesson-12-3-part-1"></a>

<p class="lesson-band"><strong>Topic 12.3 / Steps 1–3 · Investigate an unusual observation before acting</strong></p>

<a id="lesson-12-3-step-1"></a>

## 1. Introduction: build intuition

A count of six in an unfamiliar context is flagged. Is a distant point necessarily wrong?

Examine why a record looks unusual.

<a id="lesson-12-3-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Is a distant point necessarily wrong? A novelty detector fitted on expected normal measurements can flag a new observation outside that region. An outlier detector fits a sample that may already contain unusual records. The training setting changes the interpretation of its scores.

In the fixture train on scalar readings 10 through 18. Isolation Forest uses random splits and a declared contamination setting. New forty is outside the training range and can receive a negative decision score. A sensor fault, a legitimate pressure test or a changed process can all produce unusual data. Keep raw values and check context before correction. Fit alert policies on development and compare queue volume, known outcomes and costs.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use such methods to describe or flag patterns. If your claim is about subscribers, evaluate it separately against recorded subscription outcomes.

Investigate anomalies when the cost of unusual inputs matters and a suitable reference population exists.

<a id="lesson-12-3-part-2"></a>

<p class="lesson-band"><strong>Topic 12.3 / Steps 4–5 · Work it out · Interpret an anomaly alert as an invitation to inspect a record</strong></p>

<a id="lesson-12-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| malformed-1 | yesterday | blank | phone | 2025-01-11 |
| malformed-2 | 2025-01-01 | -3 | phone | 2025-01-11 |

The first event appears twice with the same ID. The last two records violate different field rules.

![The audit reconciles all incoming records](../../assets/figures/pre-call/intake.png)

*The audit reconciles all incoming records.*

**Miniature example.**

![Input or setting - 40. Method - Investigate an unusual observation before acting. Checked result - -0.0204.](../../assets/figures/12-unsupervised-learning/03-anomaly-detection/figures/12-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A count of six in an unfamiliar context is flagged. Use this case to interpret an anomaly alert as an invitation to inspect a record.

**Worked reasoning.** Look up the event and its source. The alert alone cannot establish that the call record is incorrect.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>40</code> |
| Terminal · final line | <code>-1</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-3.py) contains

```python
from sklearn.ensemble import IsolationForest
query = 40
model=IsolationForest(random_state=7,contamination=.2).fit([[10],[12],[14],[16],[18]])
print(round(float(model.decision_function([[query]])[0]),4))
print(int(model.predict([[query]])[0]))
```

Run

```text
python 12-unsupervised-learning/03-anomaly-detection/examples/12-3.py
```

Expected output

```text
-0.0204
-1
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

A negative decision value flags model-defined novelty. It is not a confirmed fault label. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · intake</summary>

**Hand check on the call records.** Keep one copy of the replay. Put the unparseable date and negative count in the rejection report. Reconcile all 388 source rows as 384 accepted + 2 replays + 2 rejected.

From the course folder run `python projects/pre-call/course_cases.py intake`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (intake)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `disposition` = `{"accepted": 384, "duplicate": 2, "quarantine": 2}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from collections import Counter
    from contract import clean
    from orientation import read_calls
    accepted, audit, rejected = clean(read_calls())
    print(len(accepted), Counter(row["status"] for row in audit), len(rejected))

</details>

<a id="lesson-12-3-part-3"></a>

<p class="lesson-band"><strong>Topic 12.3 / Steps 6–7 · Model and app · Which unusual records should be accepted and which rejected?</strong></p>

<a id="lesson-12-3-step-6"></a>

## 6. Show how to apply the concept to a model

Examine why a record looks unusual. A missing count is allowed, whereas a negative count violates the event contract.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

A missing count is allowed, whereas a negative count violates the event contract.

The form submits one new opportunity. Offline deduplication uses event IDs in the source file; the scoring form needs only its two inputs.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": null,
      "channel": "phone"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.29489906679966865,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **29.5%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-12-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 14`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-3.md) · [Fresh retry](practice/12-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

## Sections

- [12.3.1 — Use a covariance-aware distance with its assumptions](01-use-a-covariance-aware-distance-with-its-assumptions.md)
- [12.3.2 — Compare anomaly models under a novelty contract](02-compare-anomaly-models-under-a-novelty-contract.md)
- [12.3.3 — Report alert precision with its denominator](03-report-alert-precision-with-its-denominator.md)
- [12.3.4 — Compare novelty alerts under a fixed queue budget](04-compare-novelty-alerts-under-a-fixed-queue-budget.md)

<a id="lesson-12-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Examine why a record looks unusual. A missing count is allowed, whereas a negative count violates the event contract.

**Check your understanding.** Which unusual records should be accepted and which rejected?

**Try it.** A detector flags an email opportunity with six earlier contacts. Name one action you can take without assuming it is erroneous.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-3)

**You’re ready to continue when you can interpret an anomaly alert as an invitation to inspect a record** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.3.1 · Statistical Methods](01-use-a-covariance-aware-distance-with-its-assumptions.md#use-a-covariance-aware-distance-with-its-assumptions). There you will explain why a joint anomaly score can depend on correlated measurements.

<!-- learning-navigation: start 12.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 16 of 23 in this chapter**
> 📍 Course step 234 of 579 · Current lesson 12.3
>
> **[Next → 12.3.1 Use a covariance-aware distance with its assumptions](01-use-a-covariance-aware-distance-with-its-assumptions.md#use-a-covariance-aware-distance-with-its-assumptions)**
>
> [← Previous · 12.2.5 Compare a random projection with a fitted variance direction](../02-dimensionality-reduction/05-compare-a-random-projection-with-a-fitted-variance-direction.md#compare-a-random-projection-with-a-fitted-variance-direction)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-3)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/03-anomaly-detection/figures/12-3.png)

<!-- learning-navigation: end 12.3 bottom -->
