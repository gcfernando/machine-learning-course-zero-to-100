<!-- node-id: 30.2; role: topic -->
# Tabular Classification Datasets

**By the end of this unit, you can compare accuracy with positive-class recall on an imbalanced task.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [30 Practice Datasets](../README.md#practice-datasets) → 30.2 Tabular Classification Datasets

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 30.2.1 | Section | [Titanic Dataset](01-titanic-dataset.md#titanic-dataset) |
| 30.2.2 | Section | [UCI Adult Income Dataset](02-uci-adult-income-dataset.md#uci-adult-income-dataset) |
| 30.2.3 | Section | [Bank Marketing Dataset](03-bank-marketing-dataset.md#bank-marketing-dataset) |
| 30.2.4 | Section | [Heart Disease Dataset](04-heart-disease-dataset.md#heart-disease-dataset) |
| 30.2.5 | Section | [Iris Dataset](05-iris-dataset.md#iris-dataset) |

**Build on the parent lesson.** [30 · Practice Datasets](../README.md#practice-datasets) introduces how to check whether a second dataset supports the same prediction question.

**Before you start.** A dataset’s unit is what one row represents. Its target is what the exercise asks you to predict. Both can change when switching domains. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Tabular Classification Datasets](#lesson-30-2-part-1) · [2. Work it out · Compare accuracy with positive-class recall on an imbalanced task](#lesson-30-2-part-2) · [3. Model and app · What does the class labeled one mean here?](#lesson-30-2-part-3) · [Practice and answers](#lesson-30-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 30.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 4 of 22 in this chapter**
> 📍 Course step 468 of 579 · Current lesson 30.2
>
> **[Next → 30.2.1 Titanic Dataset](01-titanic-dataset.md#titanic-dataset)**
>
> [← Previous · 30.1.1 Specify and Verify a Dataset Card](../01-how-to-use-these-datasets/01-specify-and-verify-a-dataset-card.md#specify-and-verify-a-dataset-card)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-2)

<!-- learning-navigation: end 30.2 top -->

</details>

<a id="lesson-30-2-part-1"></a>

<p class="lesson-band"><strong>Topic 30.2 / Steps 1–3 · Tabular Classification Datasets</strong></p>

<a id="lesson-30-2-step-1"></a>

## 1. Introduction: build intuition

For one yes among ten cases, always predicting no gets nine correct. Is accuracy enough when a class is rare?

Tabular classification needs an agreed class definition.

<a id="lesson-30-2-step-2"></a>

## 2. What it is and why it matters

On a synthetic case-management table a constant negative classifier can be highly accurate while missing every positive. Count the class supports before choosing a score. Log the costs of misses and false alarms and preserve an evaluation cohort.

**In the shared project.** A dataset card records the origin, population, units, target, limitations and intended use of a dataset. It provides the information needed to decide whether the data answer a proposed question.

<a id="lesson-30-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a practice dataset to test a named skill. Compare performance numbers only when the data, target, units and evaluation justify that comparison.

Select classification metrics by class prevalence and the operational cost of each type of mistake.

<a id="lesson-30-2-part-2"></a>

<p class="lesson-band"><strong>Topic 30.2 / Steps 4–5 · Work it out · Compare accuracy with positive-class recall on an imbalanced task</strong></p>

<a id="lesson-30-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

One customer contributes a first and a second opportunity. Hiding an outcome for practice must leave it distinct from a recorded zero.

**Miniature example.**

![classes = [0, 0, 0, 1] gives 0.75.](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2.png)

Follow the input into the calculation. An evaluation cohort without positives cannot estimate sensitivity for the positive class.

<a id="lesson-30-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For one yes among ten cases, always predicting no gets nine correct. Use this case to compare accuracy with positive-class recall on an imbalanced task.

**Worked reasoning.** It finds none of the positives, giving zero positive recall.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 30.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>classes</code> | <code>[0, 0, 0, 1]</code> |
| Terminal · final line | <code>0.75</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 30-practice-datasets/02-tabular-classification-datasets/examples/30-2.py`. [Open the script](examples/30-2.py).

```python
classes = [0, 0, 0, 1]
print(classes.count(0)/len(classes))
```

Expected output

```text
0.75
```

<details markdown="1"><summary>Shared project comparison · labels</summary>

**Hand check on the call records.** For this constructed experiment reveal the first of each customer's two labels. This leaves 48 visible and 48 hidden labels, with all 96 input rows still present. Fourteen of the visible outcomes are positive.

From the course folder run `python projects/pre-call/course_cases.py labels`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (labels)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `visible_labels` = `48`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    visible = [r for r in train if r["call_id"].endswith("-0")]
    print(len(visible), len(train) - len(visible))
    print(sum(r["subscribed_within_7d"] for r in visible))

</details>

<a id="lesson-30-2-part-3"></a>

<p class="lesson-band"><strong>Topic 30.2 / Steps 6–7 · Model and app · What does the class labeled one mean here?</strong></p>

<a id="lesson-30-2-step-6"></a>

## 6. Show how to apply the concept to a model

Tabular classification needs an agreed class definition. Here one means subscription within seven days of a particular opportunity.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-30-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Here one means subscription within seven days of a particular opportunity.

The form accepts predictors only. The actual seven-day outcome is recorded later and cannot be supplied as a substitute for an input.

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

<a id="quiz-30-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `classes` to `[0, 1, 1, 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-2.md) · [Fresh retry](practice/30-2.md). Move on when you can justify your output on a new case.

- [30.2.1 Titanic Dataset](01-titanic-dataset.md)
- [30.2.2 UCI Adult Income Dataset](02-uci-adult-income-dataset.md)
- [30.2.3 Bank Marketing Dataset](03-bank-marketing-dataset.md)
- [30.2.4 Heart Disease Dataset](04-heart-disease-dataset.md)
- [30.2.5 Iris Dataset](05-iris-dataset.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-30-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Tabular classification needs an agreed class definition. Here one means subscription within seven days of a particular opportunity.

**Check your understanding.** What does the class labeled one mean here?

**Try it.** For a constructed dataset with one positive among 100 cases, what accuracy and positive recall does an always-negative classifier obtain?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-30-2)

**You’re ready to continue when you can compare accuracy with positive-class recall on an imbalanced task** on the closing exercise and explain how you checked your answer.

**Next unit.** [30.2.1 · Titanic Dataset](01-titanic-dataset.md#titanic-dataset). There you will check a passenger feature against the time at which a prediction would be made.

<!-- learning-navigation: start 30.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 4 of 22 in this chapter**
> 📍 Course step 468 of 579 · Current lesson 30.2
>
> **[Next → 30.2.1 Titanic Dataset](01-titanic-dataset.md#titanic-dataset)**
>
> [← Previous · 30.1.1 Specify and Verify a Dataset Card](../01-how-to-use-these-datasets/01-specify-and-verify-a-dataset-card.md#specify-and-verify-a-dataset-card)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-2)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2.png)

<!-- learning-navigation: end 30.2 bottom -->
