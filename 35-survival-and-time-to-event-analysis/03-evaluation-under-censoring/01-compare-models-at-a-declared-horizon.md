<!-- node-id: 35.3.1; role: section -->
# Compare Models at a Declared Horizon
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [35 Survival and Time-to-Event Analysis](../README.md#survival-and-time-to-event-analysis) → [35.3 Evaluation Under Censoring](README.md#evaluation-under-censoring) → 35.3.1 Compare Models at a Declared Horizon

<!-- unit-reading-map -->

**In this unit**

[1. Compare Models at a Declared Horizon](#lesson-35-3-1-part-1) · [2. Compare Models at a Declared Horizon](#lesson-35-3-1-part-2) · [3. Why compare predicted event risks at the same horizon?](#lesson-35-3-1-part-3) · [Practice and answers](#lesson-35-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 35.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 35 · 7 of 7 in this chapter**
> 📍 Course step 536 of 579 · Current lesson 35.3.1
>
> **[Next → 36 Search and Information Retrieval](../../36-search-and-information-retrieval/README.md#search-and-information-retrieval)**
>
> [← Previous · 35.3 Evaluation Under Censoring](README.md#evaluation-under-censoring)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-35-3-1)

<!-- learning-navigation: end 35.3.1 top -->

</details>

<a id="lesson-35-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 35.3.1 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-35-3-1-step-1"></a>

## 1. Introduction: build intuition

What is a known survivor's contribution at day four?

The demo predicts one seven-day event. In the worked program, start with <code>survival</code> at <code>0.8</code>. Follow that value to the result in step 5.

<a id="lesson-35-3-1-step-2"></a>

## 2. What it is and why it matters

The Brier score compares predicted survival with observed survival status at the declared horizon. A machine followed beyond day four contributes (1-S)^2 weighted by inverse censoring survival at four. Early failures use the censoring survival just before their failure. Censoring before the horizon leaves that status unknown.

**In the shared project.** Time-to-event analysis asks how long until a defined event. Censoring means observation ends before the exact event time is known. A risk set consists of units still eligible to experience the event at a given time.

<a id="lesson-35-3-1-step-3"></a>

## 3. When and where to use it

Compare models at a predeclared horizon with an appropriate treatment of cases censored before it.

<a id="lesson-35-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 35.3.1 / Steps 4–5 · Compare Models at a Declared Horizon</strong></p>

<a id="lesson-35-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

An email after one prior contact led to two different outcomes in these rows. Probability can express that uncertainty.

**Miniature example.**

![survival = 0.8 gives 0.05.](../../assets/figures/35-survival-and-time-to-event-analysis/03-evaluation-under-censoring/figures/35-3-1.png)

Follow the input into the calculation. Sum weighted contributions and divide by the original evaluation cohort size. Evaluation requires support from the training censoring distribution.

<a id="lesson-35-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 35.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>survival</code> | <code>0.8</code> |
| Line 2 · <code>g</code> | <code>0.8</code> |
| Terminal · final line | <code>0.05</code> |

**Run the miniature calculation.**

From the course folder run `python 35-survival-and-time-to-event-analysis/03-evaluation-under-censoring/examples/35-3-1.py`. [Open the script](examples/35-3-1.py).

```python
survival = 0.8
g=0.8
print(round((1-survival)**2/g,3))
```

Expected output

```text
0.05
```

<details markdown="1"><summary>Shared project comparison · probability</summary>

**Hand check on the call records.** For this input the model returns about 0.330067. Multiply by 100 for 33.0% at one decimal place. If the answer is zero its squared probability error is about 0.108944; if one it is about 0.448811.

From the course folder run `python projects/pre-call/course_cases.py probability`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (probability)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `p` = `0.330067`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    p = run(["probability"])["probability"]["p"]
    print(round(100 * p, 1), round((p - 0) ** 2, 4), round((p - 1) ** 2, 4))

</details>

<a id="lesson-35-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 35.3.1 / Steps 6–7 · Why compare predicted event risks at the same horizon?</strong></p>

<a id="lesson-35-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

The demo predicts one seven-day event. Comparing that result with a different horizon would change the target behind the probability.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-35-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Comparing that result with a different horizon would change the target behind the probability.

The browser rounds only for display. The backend compares the unrounded probability to the saved cutoff before returning the action.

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

<a id="quiz-35-3-1"></a>

## Practical quiz

> [!TIP]
> Change `survival` to `0.4`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/35-3-1.md) · [Fresh retry](practice/35-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

## Compare fitted predictors on held-out machines

[Run the complete held-out horizon comparison](../heldout-comparison.md). It fits a training Kaplan-Meier baseline andCox model on120machines,evaluates80different machines atdays4and8,andreports IPCW Brier,concordance,dynamic AUC,group calibration andpaired uncertainty. A hand fixture checks the weighting andoriginal-cohort denominator.

<a id="lesson-35-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** The demo predicts one seven-day event. Comparing that result with a different horizon would change the target behind the probability.

**Check your understanding.** Why compare predicted event risks at the same horizon?

**Try it.** Two survival models rank customers differently at days 7 and 30. What should you fix before comparing them?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-35-3-1)

**Continue.** [36 · Search and Information Retrieval](../../36-search-and-information-retrieval/README.md#search-and-information-retrieval). A user wants the channel of a past event. Retrieving the recorded row and predicting a future outcome answer different questions.

<!-- learning-navigation: start 35.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 35 · 7 of 7 in this chapter**
> 📍 Course step 536 of 579 · Current lesson 35.3.1
>
> **[Next → 36 Search and Information Retrieval](../../36-search-and-information-retrieval/README.md#search-and-information-retrieval)**
>
> [← Previous · 35.3 Evaluation Under Censoring](README.md#evaluation-under-censoring)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-35-3-1)
> 🔎 [Open full-size figure](../../assets/figures/35-survival-and-time-to-event-analysis/03-evaluation-under-censoring/figures/35-3-1.png)

<!-- learning-navigation: end 35.3.1 bottom -->
