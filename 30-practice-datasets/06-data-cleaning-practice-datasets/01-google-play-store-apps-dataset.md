<!-- node-id: 30.6.1; role: section -->
# Google Play Store Apps Dataset

**By the end of this unit, you can parse a formatted count while retaining what the source actually promises.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [30 Practice Datasets](../README.md#practice-datasets) → [30.6 Data Cleaning Practice Datasets](README.md#data-cleaning-practice-datasets) → 30.6.1 Google Play Store Apps Dataset

**Build on the parent lesson.** [30.6 · Data Cleaning Practice Datasets](README.md#data-cleaning-practice-datasets) introduces how to reconcile a cleaning exercise against the starting records and logged decisions.

**Before you start.** A dataset’s unit is what one row represents. Its target is what the exercise asks you to predict. Both can change when switching domains. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Google Play Store Apps Dataset](#lesson-30-6-1-part-1) · [2. Work it out · Parse a formatted count while retaining what the source actually promises](#lesson-30-6-1-part-2) · [3. Model and app · Why check for missing values before turning strings into numbers?](#lesson-30-6-1-part-3) · [Practice and answers](#lesson-30-6-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 30.6.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 21 of 22 in this chapter**
> 📍 Course step 485 of 579 · Current lesson 30.6.1
>
> **[Next → 30.7 Additional Datasets by Domain](../07-additional-datasets-by-domain/README.md#additional-datasets-by-domain)**
>
> [← Previous · 30.6 Data Cleaning Practice Datasets](README.md#data-cleaning-practice-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-6-1)

<!-- learning-navigation: end 30.6.1 top -->

</details>

<a id="lesson-30-6-1-part-1"></a>

<p class="lesson-band"><strong>Section 30.6.1 / Steps 1–3 · Google Play Store Apps Dataset</strong></p>

<a id="lesson-30-6-1-step-1"></a>

## 1. Introduction: build intuition

An illustrative value “500+” is a lower bound. What does a store's install count actually denote?

Distinguish an absent value from a recorded zero before converting either app-store fields or contact counts to numbers.

<a id="lesson-30-6-1-step-2"></a>

## 2. What it is and why it matters

A Play Store-style install string such as 1,000+ specifies a lower bound. Keep that qualifier as a flag when converting the numeric part. Parse price currencies, app versions, review dates and missing size fields with separate contracts.

**In the shared project.** A dataset card records the origin, population, units, target, limitations and intended use of a dataset. It provides the information needed to decide whether the data answer a proposed question.

<a id="lesson-30-6-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a practice dataset to test a named skill. Compare performance numbers only when the data, target, units and evaluation justify that comparison.

Inspect units and qualifiers in store metadata before converting display strings into exact measurements.

<a id="lesson-30-6-1-part-2"></a>

<p class="lesson-band"><strong>Section 30.6.1 / Steps 4–5 · Work it out · Parse a formatted count while retaining what the source actually promises</strong></p>

<a id="lesson-30-6-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |

The first two count cells are empty. A recorded count of one appears on the third row.

![A blank and the fitted replacement give the same phone estimate](../../assets/figures/pre-call/phone-probes.png)

*A blank and the fitted replacement give the same phone estimate.*

**Miniature example.**

![installs = '1,000+' gives 1000 True.](../../assets/figures/30-practice-datasets/06-data-cleaning-practice-datasets/figures/30-6-1.png)

Follow the input into the calculation. The plus flag distinguishes a bucketed lower bound from an exact observed count. The toy parser assumes valid forms.

<a id="lesson-30-6-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** An illustrative value “500+” is a lower bound. Use this case to parse a formatted count while retaining what the source actually promises.

**Worked reasoning.** Keep that meaning when storing a numerical representation instead of silently turning it into an exact observation.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 30.6.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>installs</code> | <code>&#x27;1,000+&#x27;</code> |
| Terminal · final line | <code>1000 True</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 30-practice-datasets/06-data-cleaning-practice-datasets/examples/30-6-1.py`. [Open the script](examples/30-6-1.py).

```python
installs = '1,000+'
print(int(installs.rstrip('+').replace(',','')),installs.endswith('+'))
```

Expected output

```text
1000 True
```

<details markdown="1"><summary>Shared project comparison · missing</summary>

**Hand check on the call records.** Count the known training inputs: 96 − 8 = 88. Sort those 88 and average the two middle entries, both 3. Replace an unknown count with that saved 3. Preserve a recorded zero as zero.

From the course folder run `python projects/pre-call/course_cases.py missing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (missing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `stored_replacement` = `3.0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from statistics import median
    known = [r["prior_contacts"] for r in train if r["prior_contacts"] is not None]
    print(len(known), median(known))

</details>

<a id="lesson-30-6-1-part-3"></a>

<p class="lesson-band"><strong>Section 30.6.1 / Steps 6–7 · Model and app · Why check for missing values before turning strings into numbers?</strong></p>

<a id="lesson-30-6-1-step-6"></a>

## 6. Show how to apply the concept to a model

Distinguish an absent value from a recorded zero before converting either app-store fields or contact counts to numbers.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-30-6-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Distinguish an absent value from a recorded zero before converting either app-store fields or contact counts to numbers.

Leave the count empty in the form. It becomes JSON null and the backend substitutes the frozen training median. Typing zero deliberately tests a different request.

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

<a id="quiz-30-6-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `installs` to `'50+'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-6-1.md) · [Fresh retry](practice/30-6-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-30-6-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Distinguish an absent value from a recorded zero before converting either app-store fields or contact counts to numbers.

**Check your understanding.** Why check for missing values before turning strings into numbers?

**Try it.** An app-store practice field contains the text “1,000+” installs. Is converting it directly to the exact count 1,000 justified?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-30-6-1)

**You’re ready to continue when you can parse a formatted count while retaining what the source actually promises** on the closing exercise and explain how you checked your answer.

**Next unit.** [30.7 · Additional Datasets by Domain](../07-additional-datasets-by-domain/README.md#additional-datasets-by-domain). There you will specify new inputs and outputs before transferring the project to another domain.

<!-- learning-navigation: start 30.6.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 21 of 22 in this chapter**
> 📍 Course step 485 of 579 · Current lesson 30.6.1
>
> **[Next → 30.7 Additional Datasets by Domain](../07-additional-datasets-by-domain/README.md#additional-datasets-by-domain)**
>
> [← Previous · 30.6 Data Cleaning Practice Datasets](README.md#data-cleaning-practice-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-6-1)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/06-data-cleaning-practice-datasets/figures/30-6-1.png)

<!-- learning-navigation: end 30.6.1 bottom -->
