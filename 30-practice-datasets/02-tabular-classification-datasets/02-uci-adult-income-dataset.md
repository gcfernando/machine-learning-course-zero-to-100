<!-- node-id: 30.2.2; role: section -->
# UCI Adult Income Dataset

**By the end of this unit, you can check that a threshold belongs to the target and population where it will be used.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [30 Practice Datasets](../README.md#practice-datasets) → [30.2 Tabular Classification Datasets](README.md#tabular-classification-datasets) → 30.2.2 UCI Adult Income Dataset

**Build on the parent lesson.** [30.2 · Tabular Classification Datasets](README.md#tabular-classification-datasets) introduces how to compare accuracy with positive-class recall on an imbalanced task.

**Before you start.** A dataset’s unit is what one row represents. Its target is what the exercise asks you to predict. Both can change when switching domains. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. UCI Adult Income Dataset](#lesson-30-2-2-part-1) · [2. Work it out · Check that a threshold belongs to the target and population where it will be used](#lesson-30-2-2-part-2) · [3. Model and app · Why include denominators when comparing income-classification outcomes across groups?](#lesson-30-2-2-part-3) · [Practice and answers](#lesson-30-2-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 30.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 6 of 22 in this chapter**
> 📍 Course step 470 of 579 · Current lesson 30.2.2
>
> **[Next → 30.2.3 Bank Marketing Dataset](03-bank-marketing-dataset.md#bank-marketing-dataset)**
>
> [← Previous · 30.2.1 Titanic Dataset](01-titanic-dataset.md#titanic-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-2-2)

<!-- learning-navigation: end 30.2.2 top -->

</details>

<a id="lesson-30-2-2-part-1"></a>

<p class="lesson-band"><strong>Section 30.2.2 / Steps 1–3 · UCI Adult Income Dataset</strong></p>

<a id="lesson-30-2-2-step-1"></a>

## 1. Introduction: build intuition

An income-category cutoff defines a different event from seven-day subscription. Does each demographic group have enough evaluated cases?

An income category describes a particular dataset and population.

<a id="lesson-30-2-2-step-2"></a>

## 2. What it is and why it matters

In an Adult Income-style binary task, demographic slices may have distinct selection patterns and label prevalence. For a known group compute sensitivity among its actual positive cases. A denominator of zero leaves sensitivity undefined. Document sampling weights and deployment limits.

**In the shared project.** A dataset card records the origin, population, units, target, limitations and intended use of a dataset. It provides the information needed to decide whether the data answer a proposed question.

<a id="lesson-30-2-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a practice dataset to test a named skill. Compare performance numbers only when the data, target, units and evaluation justify that comparison.

Use the income exercise to define labels and populations carefully before comparing thresholds or group results.

<a id="lesson-30-2-2-part-2"></a>

<p class="lesson-band"><strong>Section 30.2.2 / Steps 4–5 · Work it out · Check that a threshold belongs to the target and population where it will be used</strong></p>

<a id="lesson-30-2-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The channel groups each contain a subscription and a non-subscription in this slice. Group size matters when comparing fractions.

**Miniature example.**

![counts = [3, 1] gives 0.75.](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2-2.png)

Follow the input into the calculation. These are fictional confusion counts. Estimating a disparity requires actual denominators, uncertainty and a defensible decision context.

<a id="lesson-30-2-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** An income-category cutoff defines a different event from seven-day subscription. Use this case to check that a threshold belongs to the target and population where it will be used.

**Worked reasoning.** Reestablish the target, costs and evaluation population before choosing a cutoff for the calls.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 30.2.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>counts</code> | <code>[3, 1]</code> |
| Line 2 · <code>tp</code> | <code>3</code> |
| Line 2 · <code>fn</code> | <code>1</code> |
| Terminal · final line | <code>0.75</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 30-practice-datasets/02-tabular-classification-datasets/examples/30-2-2.py`. [Open the script](examples/30-2-2.py).

```python
counts = [3, 1]
tp,fn=counts
print(tp/(tp+fn) if tp+fn else 'undefined')
```

Expected output

```text
0.75
```

<details markdown="1"><summary>Shared project comparison · groups</summary>

**Hand check on the call records.** On the full training cohort divide 15 subscriptions by 48 email calls and 13 by 48 phone calls. The rates are 31.25% and about 27.08%. The difference is about 4.17 percentage points.

From the course folder run `python projects/pre-call/course_cases.py groups`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (groups)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    for channel in ("email", "phone"):
        rows = [r for r in train if r["channel"] == channel]
        positives = sum(r["subscribed_within_7d"] for r in rows)
        print(channel, positives, len(rows), positives / len(rows))

</details>

<a id="lesson-30-2-2-part-3"></a>

<p class="lesson-band"><strong>Section 30.2.2 / Steps 6–7 · Model and app · Why include denominators when comparing income-classification outcomes across groups?</strong></p>

<a id="lesson-30-2-2-step-6"></a>

## 6. Show how to apply the concept to a model

An income category describes a particular dataset and population. Examine group denominators before comparing a classifier across people.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-30-2-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Examine group denominators before comparing a classifier across people.

The backend predicts for one call. Group rates belong in an evaluation report with denominators; the client should not label the current customer's outcome as a group fact.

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

<a id="quiz-30-2-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `counts` to `[1, 3]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-2-2.md) · [Fresh retry](practice/30-2-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-30-2-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** An income category describes a particular dataset and population. Examine group denominators before comparing a classifier across people.

**Check your understanding.** Why include denominators when comparing income-classification outcomes across groups?

**Try it.** How would you avoid silently transferring an income-classification threshold to the subscription app?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-30-2-2)

**You’re ready to continue when you can check that a threshold belongs to the target and population where it will be used** on the closing exercise and explain how you checked your answer.

**Next unit.** [30.2.3 · Bank Marketing Dataset](03-bank-marketing-dataset.md#bank-marketing-dataset). There you will decide which marketing fields are available before the operator places a call.

<!-- learning-navigation: start 30.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 6 of 22 in this chapter**
> 📍 Course step 470 of 579 · Current lesson 30.2.2
>
> **[Next → 30.2.3 Bank Marketing Dataset](03-bank-marketing-dataset.md#bank-marketing-dataset)**
>
> [← Previous · 30.2.1 Titanic Dataset](01-titanic-dataset.md#titanic-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-2-2)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2-2.png)

<!-- learning-navigation: end 30.2.2 bottom -->
