<!-- node-id: 30.2.1; role: section -->
# Titanic Dataset

**By the end of this unit, you can check a passenger feature against the time at which a prediction would be made.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [30 Practice Datasets](../README.md#practice-datasets) → [30.2 Tabular Classification Datasets](README.md#tabular-classification-datasets) → 30.2.1 Titanic Dataset

**Build on the parent lesson.** [30.2 · Tabular Classification Datasets](README.md#tabular-classification-datasets) introduces how to compare accuracy with positive-class recall on an imbalanced task.

**Before you start.** A dataset’s unit is what one row represents. Its target is what the exercise asks you to predict. Both can change when switching domains. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Titanic Dataset](#lesson-30-2-1-part-1) · [2. Work it out · Check a passenger feature against the time at which a prediction would be made](#lesson-30-2-1-part-2) · [3. Model and app · Why might two distinct rows need to be kept together in a passenger or call split?](#lesson-30-2-1-part-3) · [Practice and answers](#lesson-30-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 30.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 5 of 22 in this chapter**
> 📍 Course step 469 of 579 · Current lesson 30.2.1
>
> **[Next → 30.2.2 UCI Adult Income Dataset](02-uci-adult-income-dataset.md#uci-adult-income-dataset)**
>
> [← Previous · 30.2 Tabular Classification Datasets](README.md#tabular-classification-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-2-1)

<!-- learning-navigation: end 30.2.1 top -->

</details>

<a id="lesson-30-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 30.2.1 / Steps 1–3 · Titanic Dataset</strong></p>

<a id="lesson-30-2-1-step-1"></a>

## 1. Introduction: build intuition

A field completed only after the outcome may describe history accurately. Could passengers from one booking appear on both sides?

Passenger records and call events have different observational units.

<a id="lesson-30-2-1-step-2"></a>

## 2. What it is and why it matters

In a Titanic-style exercise several passengers share a ticket. If the goal is prediction for a new traveling group, use group-disjoint partitions. The historical survival label is a classification target. Inspect missing ages and cabins using training rows before imputing.

**In the shared project.** A dataset card records the origin, population, units, target, limitations and intended use of a dataset. It provides the information needed to decide whether the data answer a proposed question.

<a id="lesson-30-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a practice dataset to test a named skill. Compare performance numbers only when the data, target, units and evaluation justify that comparison.

Use the passenger exercise to test prediction-time availability before fitting on historical fields.

<a id="lesson-30-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 30.2.1 / Steps 4–5 · Work it out · Check a passenger feature against the time at which a prediction would be made</strong></p>

<a id="lesson-30-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

The same customer appears twice with equal inputs and different outcomes. The event IDs distinguish the opportunities.

![Two events share inputs and have different outcomes](../../assets/figures/pre-call/two-calls.png)

*Two events share inputs and have different outcomes.*

**Miniature example.**

![tickets = ['T1', 'T3'] gives ['T1'].](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2-1.png)

Follow the input into the calculation. The fabricated ticket IDs demonstrate a split risk. Historical passenger records do not represent today's passenger population.

<a id="lesson-30-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A field completed only after the outcome may describe history accurately. Use this case to check a passenger feature against the time at which a prediction would be made.

**Worked reasoning.** Hide it when recreating the earlier passenger decision, just as you hide the eventual call duration.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 30.2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>tickets</code> | <code>[&#x27;T1&#x27;, &#x27;T3&#x27;]</code> |
| Terminal · final line | <code>[&#x27;T1&#x27;]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 30-practice-datasets/02-tabular-classification-datasets/examples/30-2-1.py`. [Open the script](examples/30-2-1.py).

```python
tickets = ['T1', 'T3']
train={'T1','T2'}
print(sorted(train.intersection(tickets)))
```

Expected output

```text
['T1']
```

<details markdown="1"><summary>Shared project comparison · identity</summary>

**Hand check on the call records.** Compare the two dates and event IDs before removing anything. Preserve both opportunities, keep them together in the split, and score both from their identical inputs.

From the course folder run `python projects/pre-call/course_cases.py identity`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (identity)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `observed_outcomes` = `[0, 1]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    for row in train[2:4]:
        print(row["call_id"], row["customer_id"], row["prior_contacts"],
              row["channel"], row["subscribed_within_7d"])

</details>

<a id="lesson-30-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 30.2.1 / Steps 6–7 · Model and app · Why might two distinct rows need to be kept together in a passenger or call split?</strong></p>

<a id="lesson-30-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

Passenger records and call events have different observational units. Related records may still need to stay on the same side of a split.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-30-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Related records may still need to stay on the same side of a split.

Two users can send the same model inputs for separate events. Their identical scores remain valid responses even if their later answers differ.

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

<a id="quiz-30-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `tickets` to `['T2']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-2-1.md) · [Fresh retry](practice/30-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-30-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Passenger records and call events have different observational units. Related records may still need to stay on the same side of a split.

**Check your understanding.** Why might two distinct rows need to be kept together in a passenger or call split?

**Try it.** In a passenger-outcome exercise, what should determine whether a field belongs in a pre-event prediction?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-30-2-1)

**You’re ready to continue when you can check a passenger feature against the time at which a prediction would be made** on the closing exercise and explain how you checked your answer.

**Next unit.** [30.2.2 · UCI Adult Income Dataset](02-uci-adult-income-dataset.md#uci-adult-income-dataset). There you will check that a threshold belongs to the target and population where it will be used.

<!-- learning-navigation: start 30.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 5 of 22 in this chapter**
> 📍 Course step 469 of 579 · Current lesson 30.2.1
>
> **[Next → 30.2.2 UCI Adult Income Dataset](02-uci-adult-income-dataset.md#uci-adult-income-dataset)**
>
> [← Previous · 30.2 Tabular Classification Datasets](README.md#tabular-classification-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-2-1)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2-1.png)

<!-- learning-navigation: end 30.2.1 bottom -->
