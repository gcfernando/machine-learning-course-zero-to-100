<!-- node-id: 8.3.3; role: section -->
# Give domain features units and a cutoff

**By the end of this unit, you can define a historical count with a precise unit and time window.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → [8.3 Feature Construction](README.md#build-a-feature-that-exists-at-prediction-time) → 8.3.3 Domain-Driven Features

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8.3 · Feature Construction](README.md#build-a-feature-that-exists-at-prediction-time) introduces how to construct a derived input using only information available before contact.

**Before you start.** A feature is an input to a model. A transformation expresses that input in a form the model can use. [Revisit 7 · Data Cleaning and Preprocessing](../../07-data-cleaning-and-preprocessing/README.md#data-cleaning-and-preprocessing).

<!-- unit-reading-map -->

**In this unit**

[1. Give domain features units and a cutoff](#lesson-8-3-3-part-1) · [2. Work it out · Define a historical count with a precise unit and time window](#lesson-8-3-3-part-2) · [3. Model and app · What would “previous contacts in seven days” require beyond the supplied count?](#lesson-8-3-3-part-3) · [Practice and answers](#lesson-8-3-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 18 of 31 in this chapter**
> 📍 Course step 153 of 579 · Current lesson 8.3.3
>
> **[Next → 8.3.4 Bound automated feature generation](04-bound-automated-feature-generation.md#bound-automated-feature-generation)**
>
> [← Previous · 8.3.2 Inspect polynomial terms and interactions](02-inspect-polynomial-terms-and-interactions.md#inspect-polynomial-terms-and-interactions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-3-3)

<!-- learning-navigation: end 8.3.3 top -->

</details>

<a id="lesson-8-3-3-part-1"></a>

<p class="lesson-band"><strong>Section 8.3.3 / Steps 1–3 · Give domain features units and a cutoff</strong></p>

<a id="lesson-8-3-3-step-1"></a>

## 1. Introduction: build intuition

A call exactly after the decision cannot contribute to “earlier contacts.” Write the beginning and end of the lookback window and say whether each boundary is included. When is an aggregate permitted?

Give a history-derived feature an explicit unit and cutoff.

<a id="lesson-8-3-3-step-2"></a>

## 2. What it is and why it matters

Suppose purchase events have event day, availability day and amount. At prediction day five, a purchase on day four that arrives in the database on day six is still unknown. Use only records with both event and availability at or before the cutoff. The mean amount and its recency can then be reproduced from the historical view.

Other domain features include age at the prediction date, family size, price per area with its denominator unit, text length, point-of-interest distance and counts in a prior window. Validate coordinate systems for distances. Sentiment or pretrained text embeddings can introduce model versions and bias. A zero denominator, missing history or stale source needs an explicit contract.

**In the shared project.** Feature engineering builds useful inputs out of available measurements. Feature selection chooses which to keep. A transformation learned using later rows gives the model information it would not have had.

<a id="lesson-8-3-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Transform information that exists at prediction time. If the raw observation is unavailable or invalid, address that before choosing a numerical representation.

Design domain features with measurable units, a defined event identity and an explicit historical cutoff.

<a id="lesson-8-3-3-part-2"></a>

<p class="lesson-band"><strong>Section 8.3.3 / Steps 4–5 · Work it out · Define a historical count with a precise unit and time window</strong></p>

<a id="lesson-8-3-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

**Miniature example.**

![Input query → 5. Fitting and representation → Give domain features units and a cutoff. Checked result → 1 10.0.](../../assets/figures/08-feature-engineering-and-feature-selection/03-feature-construction/figures/8-3-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-3-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** How would you define a historical count with a precise unit and time window?

**Worked reasoning.** A call exactly after the decision cannot contribute to “earlier contacts.” Write the beginning and end of the lookback window and say whether each boundary is included.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.3.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>query</code> | <code>5</code> |
| Line 3 · <code>records</code> | <code>[[1, 1, 10], [4, 6, 30], [7, 7, 50]]</code> |
| Line 5 · <code>mean</code> | <code>10</code> |
| Terminal · final line | <code>4</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-3-3.py) contains

```python
query = 5
# event day, available day, amount in currency units
records=[(1,1,10),(4,6,30),(7,7,50)]
known=[r for r in records if r[0]<=query and r[1]<=query]
mean=sum(r[2] for r in known)/len(known) if known else None
print(len(known),mean)
print(query-max(r[0] for r in known) if known else None)
assert all(r[1]<=query for r in known)
```

Run

```text
python 08-feature-engineering-and-feature-selection/03-feature-construction/examples/8-3-3.py
```

Expected output

```text
1 10.0
4
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Availability time prevents a late-arriving record from leaking into an earlier feature. Recency is measured in days. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · timing</summary>

**Hand check on the call records.** Start at January 1. Its seven-day outcome is recorded on January 11. At prediction time pass only earlier contact count and planned channel, then join the eventual answer using the event ID.

From the course folder run `python projects/pre-call/course_cases.py timing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `outcome_available_after_days` = `10`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from datetime import datetime
    row = train[0]
    start = datetime.fromisoformat(row["prediction_time_utc"])
    available = datetime.fromisoformat(row["label_available_at_utc"])
    print((available - start).days)

</details>

<a id="lesson-8-3-3-part-3"></a>

<p class="lesson-band"><strong>Section 8.3.3 / Steps 6–7 · Model and app · What would “previous contacts in seven days” require beyond the supplied count?</strong></p>

<a id="lesson-8-3-3-step-6"></a>

## 6. Show how to apply the concept to a model

A dated contact history available as of prediction. The existing field alone does not establish that window.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-3-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Give a history-derived feature an explicit unit and cutoff.

Submit the request before contact begins. The browser has no field for eventual duration or subscription, and the backend rejects extra fields.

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

<a id="quiz-8-3-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 6`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-3-3.md) · [Fresh retry](practice/8-3-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-8-3-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Give a history-derived feature an explicit unit and cutoff.

**Check your understanding.** What would “previous contacts in seven days” require beyond the supplied count?

**Try it.** Specify a feature called contacts in the previous seven days. What unit and cutoff must its definition include?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-3-3)

**You’re ready to continue when you can define a historical count with a precise unit and time window** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.3.4 · Automated Feature Engineering](04-bound-automated-feature-generation.md#bound-automated-feature-generation). There you will screen an automatically proposed feature for future information.

<!-- learning-navigation: start 8.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 18 of 31 in this chapter**
> 📍 Course step 153 of 579 · Current lesson 8.3.3
>
> **[Next → 8.3.4 Bound automated feature generation](04-bound-automated-feature-generation.md#bound-automated-feature-generation)**
>
> [← Previous · 8.3.2 Inspect polynomial terms and interactions](02-inspect-polynomial-terms-and-interactions.md#inspect-polynomial-terms-and-interactions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-3-3)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/03-feature-construction/figures/8-3-3.png)

<!-- learning-navigation: end 8.3.3 bottom -->
