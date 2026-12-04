<!-- node-id: 30.2.3; role: section -->
# Bank Marketing Dataset

**By the end of this unit, you can decide which marketing fields are available before the operator places a call.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [30 Practice Datasets](../README.md#practice-datasets) → [30.2 Tabular Classification Datasets](README.md#tabular-classification-datasets) → 30.2.3 Bank Marketing Dataset

**Build on the parent lesson.** [30.2 · Tabular Classification Datasets](README.md#tabular-classification-datasets) introduces how to compare accuracy with positive-class recall on an imbalanced task.

**Before you start.** A dataset’s unit is what one row represents. Its target is what the exercise asks you to predict. Both can change when switching domains. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Bank Marketing Dataset](#lesson-30-2-3-part-1) · [2. Work it out · Decide which marketing fields are available before the operator places a call](#lesson-30-2-3-part-2) · [3. Model and app · Why exclude call duration from the synthetic bank-marketing exercise?](#lesson-30-2-3-part-3) · [Practice and answers](#lesson-30-2-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 30.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 7 of 22 in this chapter**
> 📍 Course step 471 of 579 · Current lesson 30.2.3
>
> **[Next → 30.2.4 Heart Disease Dataset](04-heart-disease-dataset.md#heart-disease-dataset)**
>
> [← Previous · 30.2.2 UCI Adult Income Dataset](02-uci-adult-income-dataset.md#uci-adult-income-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-2-3)

<!-- learning-navigation: end 30.2.3 top -->

</details>

<a id="lesson-30-2-3-part-1"></a>

<p class="lesson-band"><strong>Section 30.2.3 / Steps 1–3 · Bank Marketing Dataset</strong></p>

<a id="lesson-30-2-3-step-1"></a>

## 1. Introduction: build intuition

Call duration becomes known only after the call. Which field leaks the outcome of a call?

The shared calls are generated locally.

<a id="lesson-30-2-3-step-2"></a>

## 2. What it is and why it matters

The UCI Bank Marketing duration field describes the call that has already occurred. A pre-call decision cannot use it. Identify the prediction cutoff and retain only features known by then. Use the linked local capstone for a full synthetic analogue with delayed labels.

**In the shared project.** A dataset card records the origin, population, units, target, limitations and intended use of a dataset. It provides the information needed to decide whether the data answer a proposed question.

<a id="lesson-30-2-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a practice dataset to test a named skill. Compare performance numbers only when the data, target, units and evaluation justify that comparison.

Use the marketing exercise to audit whether a variable exists before an operator decides to call.

<a id="lesson-30-2-3-part-2"></a>

<p class="lesson-band"><strong>Section 30.2.3 / Steps 4–5 · Work it out · Decide which marketing fields are available before the operator places a call</strong></p>

<a id="lesson-30-2-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

**Miniature example.**

![fields = ['prior_contacts', 'duration'] gives ['prior_contacts'].](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2-3.png)

Follow the input into the calculation. Column names in the synthetic teaching contract differ from UCI. Compare definitions and availability before transferring preprocessing.

<a id="lesson-30-2-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Call duration becomes known only after the call. Use this case to decide which marketing fields are available before the operator places a call.

**Worked reasoning.** A model trained to use it may look accurate on a historical file while lacking that input when the operator needs a score.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 30.2.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>fields</code> | <code>[&#x27;prior_contacts&#x27;, &#x27;duration&#x27;]</code> |
| Terminal · final line | <code>[&#x27;prior_contacts&#x27;]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 30-practice-datasets/02-tabular-classification-datasets/examples/30-2-3.py`. [Open the script](examples/30-2-3.py).

```python
fields = ['prior_contacts', 'duration']
print([f for f in fields if f in {'prior_contacts','channel'}])
```

Expected output

```text
['prior_contacts']
```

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

<a id="lesson-30-2-3-part-3"></a>

<p class="lesson-band"><strong>Section 30.2.3 / Steps 6–7 · Model and app · Why exclude call duration from the synthetic bank-marketing exercise?</strong></p>

<a id="lesson-30-2-3-step-6"></a>

## 6. Show how to apply the concept to a model

The shared calls are generated locally. Like the bank-marketing teaching example, duration illustrates why a post-contact field cannot support a pre-contact prediction.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-30-2-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Like the bank-marketing teaching example, duration illustrates why a post-contact field cannot support a pre-contact prediction.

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

<a id="quiz-30-2-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `fields` to `['channel']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-2-3.md) · [Fresh retry](practice/30-2-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-30-2-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** The shared calls are generated locally. Like the bank-marketing teaching example, duration illustrates why a post-contact field cannot support a pre-contact prediction.

**Check your understanding.** Why exclude call duration from the synthetic bank-marketing exercise?

**Try it.** A marketing file includes the duration of a completed call. Why might it be unsuitable for a pre-call prediction despite its predictive value?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-30-2-3)

**You’re ready to continue when you can decide which marketing fields are available before the operator places a call** on the closing exercise and explain how you checked your answer.

**Next unit.** [30.2.4 · Heart Disease Dataset](04-heart-disease-dataset.md#heart-disease-dataset). There you will state the limits of a classroom classification result.

<!-- learning-navigation: start 30.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 7 of 22 in this chapter**
> 📍 Course step 471 of 579 · Current lesson 30.2.3
>
> **[Next → 30.2.4 Heart Disease Dataset](04-heart-disease-dataset.md#heart-disease-dataset)**
>
> [← Previous · 30.2.2 UCI Adult Income Dataset](02-uci-adult-income-dataset.md#uci-adult-income-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-2-3)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2-3.png)

<!-- learning-navigation: end 30.2.3 bottom -->
