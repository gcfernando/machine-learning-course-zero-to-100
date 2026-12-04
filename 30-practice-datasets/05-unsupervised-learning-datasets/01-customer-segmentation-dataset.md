<!-- node-id: 30.5.1; role: section -->
# Customer Segmentation Dataset

**By the end of this unit, you can describe a customer segment using observed characteristics.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [30 Practice Datasets](../README.md#practice-datasets) → [30.5 Unsupervised Learning Datasets](README.md#unsupervised-learning-datasets) → 30.5.1 Customer Segmentation Dataset

**Build on the parent lesson.** [30.5 · Unsupervised Learning Datasets](README.md#unsupervised-learning-datasets) introduces how to evaluate an unlabeled grouping without inventing target labels.

**Before you start.** A dataset’s unit is what one row represents. Its target is what the exercise asks you to predict. Both can change when switching domains. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Customer Segmentation Dataset](#lesson-30-5-1-part-1) · [2. Work it out · Describe a customer segment using observed characteristics](#lesson-30-5-1-part-2) · [3. Model and app · Can a contact-based cluster alone establish a difference in subscriptions?](#lesson-30-5-1-part-3) · [Practice and answers](#lesson-30-5-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 30.5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 19 of 22 in this chapter**
> 📍 Course step 483 of 579 · Current lesson 30.5.1
>
> **[Next → 30.6 Data Cleaning Practice Datasets](../06-data-cleaning-practice-datasets/README.md#data-cleaning-practice-datasets)**
>
> [← Previous · 30.5 Unsupervised Learning Datasets](README.md#unsupervised-learning-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-5-1)

<!-- learning-navigation: end 30.5.1 top -->

</details>

<a id="lesson-30-5-1-part-1"></a>

<p class="lesson-band"><strong>Section 30.5.1 / Steps 1–3 · Customer Segmentation Dataset</strong></p>

<a id="lesson-30-5-1-step-1"></a>

## 1. Introduction: build intuition

Cluster 2 is an arbitrary name. What happens if spending dominates the distance?

A cluster of customers with similar contacts may be useful for exploration.

<a id="lesson-30-5-1-step-2"></a>

## 2. What it is and why it matters

For synthetic customer segments, annual spending and visit counts have different units. An unscaled Euclidean distance can be dominated by spending. Scale with training statistics and discuss which behavioral differences the resulting metric emphasizes.

**In the shared project.** A dataset card records the origin, population, units, target, limitations and intended use of a dataset. It provides the information needed to decide whether the data answer a proposed question.

<a id="lesson-30-5-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a practice dataset to test a named skill. Compare performance numbers only when the data, target, units and evaluation justify that comparison.

Interpret customer clusters through observed profiles and stability before assigning business names.

<a id="lesson-30-5-1-part-2"></a>

<p class="lesson-band"><strong>Section 30.5.1 / Steps 4–5 · Work it out · Describe a customer segment using observed characteristics</strong></p>

<a id="lesson-30-5-1-step-4"></a>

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

![spend_diff = 100 gives 1.414.](../../assets/figures/30-practice-datasets/05-unsupervised-learning-datasets/figures/30-5-1.png)

Follow the input into the calculation. A spending difference of 100 and two visits each contribute one squared unit under these assumed scales.

<a id="lesson-30-5-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Cluster 2 is an arbitrary name. Use this case to describe a customer segment using observed characteristics.

**Worked reasoning.** Check the records and their measured behavior before describing it as loyal or using it to choose actions.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 30.5.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>spend_diff</code> | <code>100</code> |
| Line 2 · <code>visit_diff</code> | <code>2</code> |
| Terminal · final line | <code>1.414</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 30-practice-datasets/05-unsupervised-learning-datasets/examples/30-5-1.py`. [Open the script](examples/30-5-1.py).

```python
spend_diff = 100
visit_diff=2
print(round(((spend_diff/100)**2+(visit_diff/2)**2)**.5,3))
```

Expected output

```text
1.414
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

<a id="lesson-30-5-1-part-3"></a>

<p class="lesson-band"><strong>Section 30.5.1 / Steps 6–7 · Model and app · Can a contact-based cluster alone establish a difference in subscriptions?</strong></p>

<a id="lesson-30-5-1-step-6"></a>

## 6. Show how to apply the concept to a model

A cluster of customers with similar contacts may be useful for exploration. Verify any claimed difference in subscriptions on labeled held-out calls.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-30-5-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Verify any claimed difference in subscriptions on labeled held-out calls.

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

<a id="quiz-30-5-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `spend_diff` to `20`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-5-1.md) · [Fresh retry](practice/30-5-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-30-5-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A cluster of customers with similar contacts may be useful for exploration. Verify any claimed difference in subscriptions on labeled held-out calls.

**Check your understanding.** Can a contact-based cluster alone establish a difference in subscriptions?

**Try it.** A segmentation labels one group “loyal” solely from a cluster number. What should you inspect before using that name?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-30-5-1)

**You’re ready to continue when you can describe a customer segment using observed characteristics** on the closing exercise and explain how you checked your answer.

**Next unit.** [30.6 · Data Cleaning Practice Datasets](../06-data-cleaning-practice-datasets/README.md#data-cleaning-practice-datasets). There you will reconcile a cleaning exercise against the starting records and logged decisions.

<!-- learning-navigation: start 30.5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 19 of 22 in this chapter**
> 📍 Course step 483 of 579 · Current lesson 30.5.1
>
> **[Next → 30.6 Data Cleaning Practice Datasets](../06-data-cleaning-practice-datasets/README.md#data-cleaning-practice-datasets)**
>
> [← Previous · 30.5 Unsupervised Learning Datasets](README.md#unsupervised-learning-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-5-1)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/05-unsupervised-learning-datasets/figures/30-5-1.png)

<!-- learning-navigation: end 30.5.1 bottom -->
