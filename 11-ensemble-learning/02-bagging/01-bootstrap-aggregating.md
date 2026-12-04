<!-- node-id: 11.2.1; role: section -->
# Bootstrap Aggregating

**By the end of this unit, you can identify training customers absent from a bootstrap draw.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [11 Ensemble Learning](../README.md#ensemble-learning) → [11.2 Bagging](README.md#bagging) → 11.2.1 Bootstrap Aggregating

**Build on the parent lesson.** [11.2 · Bagging](README.md#bagging) introduces how to sample related observations together when building a bagged ensemble.

**Before you start.** An ensemble combines several fitted rules. A base learner is one contributing rule. [Revisit 10.7 · Decision Trees](../../10-supervised-learning/07-decision-trees/README.md#read-a-root-split-and-its-leaves).

<!-- unit-reading-map -->

**In this unit**

[1. Bootstrap Aggregating](#lesson-11-2-1-part-1) · [2. Work it out · Identify training customers absent from a bootstrap draw](#lesson-11-2-1-part-2) · [3. Model and app · Why take both calls when a customer is picked in the group bootstrap?](#lesson-11-2-1-part-3) · [Practice and answers](#lesson-11-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 11.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 4 of 12 in this chapter**
> 📍 Course step 210 of 579 · Current lesson 11.2.1
>
> **[Next → 11.2.2 Random Forest](02-random-forest.md#random-forest)**
>
> [← Previous · 11.2 Bagging](README.md#bagging)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-11-2-1)

<!-- learning-navigation: end 11.2.1 top -->

</details>

<a id="lesson-11-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 11.2.1 / Steps 1–3 · Bootstrap Aggregating</strong></p>

<a id="lesson-11-2-1-step-1"></a>

## 1. Introduction: build intuition

Start with A, B and C. Which training records did a bootstrap draw omit?

Sampling with replacement can repeat one customer.

<a id="lesson-11-2-1-step-2"></a>

## 2. What it is and why it matters

Draw four IDs with replacement from A, B, C and D. Repeats are allowed. A fit using A,A,C,D has never seen B. Predict B with that fit to contribute an out-of-bag estimate; related observations still need a group-aware split.

**In the shared project.** An ensemble combines multiple fitted rules. Averaging probabilities gives a combined estimate. Combining highly similar mistakes can leave much of the original error in place.

<a id="lesson-11-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use an ensemble when its members provide useful differences. Evaluate whether the improvement pays for the added computation.

Bootstrap the appropriate observational unit. Repeated opportunities can make customer-level resampling preferable.

<a id="lesson-11-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 11.2.1 / Steps 4–5 · Work it out · Identify training customers absent from a bootstrap draw</strong></p>

<a id="lesson-11-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Two calls by one person can be related. There are fewer independently sampled people than call records.

**Miniature example.**

![draw = 'AACD' gives ['B'].](../../assets/figures/11-ensemble-learning/02-bagging/figures/11-2-1.png)

Follow the input into the calculation. Each omitted ID is available for that fit's out-of-bag prediction.

<a id="lesson-11-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Start with A, B and C. Use this case to identify training customers absent from a bootstrap draw.

**Worked reasoning.** Draw A, C and A with replacement. Mark each name drawn at least once. B remains available for an out-of-bag check.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 11.2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>draw</code> | <code>&#x27;AACD&#x27;</code> |
| Terminal · final line | <code>[&#x27;B&#x27;]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 11-ensemble-learning/02-bagging/examples/11-2-1.py`. [Open the script](examples/11-2-1.py).

```python
draw = 'AACD'
print(sorted(set('ABCD')-set(draw)))
```

Expected output

```text
['B']
```

<details markdown="1"><summary>Shared project comparison · uncertainty</summary>

**Hand check on the call records.** Draw 48 training customers with replacement, including both calls whenever a customer is picked. A draw still contains 96 events. Repeat 1,000 times with seed 42 and take the middle 95% of the resulting rates; the endpoints round to 0.2289 and 0.3646.

From the course folder run `python projects/pre-call/course_cases.py uncertainty`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (uncertainty)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    sample = run(["uncertainty"])["uncertainty"]
    print(sample["customers"], sample["resamples"], sample["percentile_interval"])

</details>

<a id="lesson-11-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 11.2.1 / Steps 6–7 · Model and app · Why take both calls when a customer is picked in the group bootstrap?</strong></p>

<a id="lesson-11-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

Sampling with replacement can repeat one customer. In the uncertainty experiment draw both calls together to preserve that dependency.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-11-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

In the uncertainty experiment draw both calls together to preserve that dependency.

The displayed number is a single calibrated estimate. The separate resampling interval measures uncertainty about a group rate and has no field in this response.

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

<a id="quiz-11-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `draw` to `'BBBB'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/11-2-1.md) · [Fresh retry](practice/11-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-11-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Sampling with replacement can repeat one customer. In the uncertainty experiment draw both calls together to preserve that dependency.

**Check your understanding.** Why take both calls when a customer is picked in the group bootstrap?

**Try it.** In a bootstrap draw of four training customer IDs A, A, C, D, which original ID from A through D is out of bag?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-11-2-1)

**You’re ready to continue when you can identify training customers absent from a bootstrap draw** on the closing exercise and explain how you checked your answer.

**Next unit.** [11.2.2 · Random Forest](02-random-forest.md#random-forest). There you will explain how random feature choices can diversify a forest.

<!-- learning-navigation: start 11.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 4 of 12 in this chapter**
> 📍 Course step 210 of 579 · Current lesson 11.2.1
>
> **[Next → 11.2.2 Random Forest](02-random-forest.md#random-forest)**
>
> [← Previous · 11.2 Bagging](README.md#bagging)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-11-2-1)
> 🔎 [Open full-size figure](../../assets/figures/11-ensemble-learning/02-bagging/figures/11-2-1.png)

<!-- learning-navigation: end 11.2.1 bottom -->
