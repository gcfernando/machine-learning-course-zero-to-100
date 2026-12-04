<!-- node-id: 30.5; role: topic -->
# Unsupervised Learning Datasets

**By the end of this unit, you can evaluate an unlabeled grouping without inventing target labels.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [30 Practice Datasets](../README.md#practice-datasets) → 30.5 Unsupervised Learning Datasets

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 30.5.1 | Section | [Customer Segmentation Dataset](01-customer-segmentation-dataset.md#customer-segmentation-dataset) |

**Build on the parent lesson.** [30 · Practice Datasets](../README.md#practice-datasets) introduces how to check whether a second dataset supports the same prediction question.

**Before you start.** A dataset’s unit is what one row represents. Its target is what the exercise asks you to predict. Both can change when switching domains. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Unsupervised Learning Datasets](#lesson-30-5-part-1) · [2. Work it out · Evaluate an unlabeled grouping without inventing target labels](#lesson-30-5-part-2) · [3. Model and app · What can you measure about inputs after hiding all outcomes?](#lesson-30-5-part-3) · [Practice and answers](#lesson-30-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 30.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 18 of 22 in this chapter**
> 📍 Course step 482 of 579 · Current lesson 30.5
>
> **[Next → 30.5.1 Customer Segmentation Dataset](01-customer-segmentation-dataset.md#customer-segmentation-dataset)**
>
> [← Previous · 30.4.2 Fashion-MNIST](../04-image-datasets/02-fashion-mnist.md#fashion-mnist)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-5)

<!-- learning-navigation: end 30.5 top -->

</details>

<a id="lesson-30-5-part-1"></a>

<p class="lesson-band"><strong>Topic 30.5 / Steps 1–3 · Unsupervised Learning Datasets</strong></p>

<a id="lesson-30-5-step-1"></a>

## 1. Introduction: build intuition

Compare whether groups persist under reasonable repeat samples and whether their observed features differ meaningfully. How do we inspect clusters without ground-truth labels?

Begin unsupervised work by hiding the target.

<a id="lesson-30-5-step-2"></a>

## 2. What it is and why it matters

A grouping algorithm returns assignments. Compute segment sizes and compare them across resamples, features and scales. A segment that is unstable may be unhelpful even when an internal score looks favorable.

**In the shared project.** A dataset card records the origin, population, units, target, limitations and intended use of a dataset. It provides the information needed to decide whether the data answer a proposed question.

<a id="lesson-30-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a practice dataset to test a named skill. Compare performance numbers only when the data, target, units and evaluation justify that comparison.

Use unlabeled data for structure when evaluation criteria can be specified without inventing target labels.

<a id="lesson-30-5-part-2"></a>

<p class="lesson-band"><strong>Topic 30.5 / Steps 4–5 · Work it out · Evaluate an unlabeled grouping without inventing target labels</strong></p>

<a id="lesson-30-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Four channel names occupy just two distinct positions when written as indicators. Equal positions do not imply equal outcomes.

![Two distinct events coincide in feature space](../../assets/figures/pre-call/two-calls.png)

*Two distinct events coincide in feature space.*

**Miniature example.**

![labels = [0, 1, 1, 0] gives [2, 2].](../../assets/figures/30-practice-datasets/05-unsupervised-learning-datasets/figures/30-5.png)

Follow the input into the calculation. Cluster numbers are arbitrary identifiers. Compare memberships or use a label-invariant measure across runs.

<a id="lesson-30-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Compare whether groups persist under reasonable repeat samples and whether their observed features differ meaningfully. Use this case to evaluate an unlabeled grouping without inventing target labels.

**Worked reasoning.** There is no verified class accuracy without class labels.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 30.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>labels</code> | <code>[0, 1, 1, 0]</code> |
| Terminal · final line | <code>[2, 2]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 30-practice-datasets/05-unsupervised-learning-datasets/examples/30-5.py`. [Open the script](examples/30-5.py).

```python
labels = [0, 1, 1, 0]
from collections import Counter
print(sorted(Counter(labels).values()))
```

Expected output

```text
[2, 2]
```

<details markdown="1"><summary>Shared project comparison · representation</summary>

**Hand check on the call records.** Write a row per call in email, phone order: (0,1), (0,1), (1,0), (1,0). Count four rows, two columns and two distinct row values. Each column has squared length two.

From the course folder run `python projects/pre-call/course_cases.py representation`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (representation)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `shape` = `[4, 2]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    channels = ("email", "phone")
    encoded = [tuple(int(r["channel"] == c) for c in channels) for r in train[:4]]
    print(encoded, len(set(encoded)))

</details>

<a id="lesson-30-5-part-3"></a>

<p class="lesson-band"><strong>Topic 30.5 / Steps 6–7 · Model and app · What can you measure about inputs after hiding all outcomes?</strong></p>

<a id="lesson-30-5-step-6"></a>

## 6. Show how to apply the concept to a model

Begin unsupervised work by hiding the target. Then describe exactly what distances or similarities between observations mean.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-30-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Then describe exactly what distances or similarities between observations mean.

The browser submits a raw count and a name. The model's numeric array is constructed on the server in saved order, so the user need not know which position denotes email.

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

<a id="quiz-30-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `labels` to `[1, 1, 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-5.md) · [Fresh retry](practice/30-5.md). Move on when you can justify your output on a new case.

- [30.5.1 Customer Segmentation Dataset](01-customer-segmentation-dataset.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-30-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Begin unsupervised work by hiding the target. Then describe exactly what distances or similarities between observations mean.

**Check your understanding.** What can you measure about inputs after hiding all outcomes?

**Try it.** A practice dataset lacks outcome labels. How could you evaluate a grouping besides measuring agreement with classes?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-30-5)

**You’re ready to continue when you can evaluate an unlabeled grouping without inventing target labels** on the closing exercise and explain how you checked your answer.

**Next unit.** [30.5.1 · Customer Segmentation Dataset](01-customer-segmentation-dataset.md#customer-segmentation-dataset). There you will describe a customer segment using observed characteristics.

<!-- learning-navigation: start 30.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 18 of 22 in this chapter**
> 📍 Course step 482 of 579 · Current lesson 30.5
>
> **[Next → 30.5.1 Customer Segmentation Dataset](01-customer-segmentation-dataset.md#customer-segmentation-dataset)**
>
> [← Previous · 30.4.2 Fashion-MNIST](../04-image-datasets/02-fashion-mnist.md#fashion-mnist)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-5)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/05-unsupervised-learning-datasets/figures/30-5.png)

<!-- learning-navigation: end 30.5 bottom -->
