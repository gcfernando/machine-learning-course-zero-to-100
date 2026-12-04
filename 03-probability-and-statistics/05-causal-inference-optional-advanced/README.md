<!-- node-id: 3.5; role: topic -->
# Compare like with like

**By the end of this unit, you can identify a pre-existing difference that can distort a channel comparison.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [3 Probability and Statistics](../README.md#probability-and-statistics) → 3.5 Causal Inference (Optional / Advanced)

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 3.5.1 | Section | [Check identification before fitting](01-identification-estimation-and-sensitivity.md#check-identification-before-fitting) |

**Build on the parent lesson.** [3 · Probability and Statistics](../README.md#probability-and-statistics) introduces how to distinguish a fraction observed in a few calls from a prediction for future calls.

**Before you start.** A sample is the set of observations you have. A population is the larger group you want to say something about. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Compare like with like](#lesson-3-5-part-1) · [2. Work it out · Identify a pre-existing difference that can distort a channel comparison](#lesson-3-5-part-2) · [3. Model and app · Can this training group directly compare phone and email at exactly one known prior contact?](#lesson-3-5-part-3) · [Practice and answers](#lesson-3-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 3.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 17 of 18 in this chapter**
> 📍 Course step 63 of 579 · Current lesson 3.5
>
> **[Next → 3.5.1 Check identification before fitting](01-identification-estimation-and-sensitivity.md#check-identification-before-fitting)**
>
> [← Previous · 3.4 Update an uncertain success rate](../04-bayesian-statistics/README.md#update-an-uncertain-success-rate)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-5)

<!-- learning-navigation: end 3.5 top -->

</details>

<a id="lesson-3-5-part-1"></a>

<p class="lesson-band"><strong>Topic 3.5 / Steps 1–3 · Compare like with like</strong></p>

<a id="lesson-3-5-step-1"></a>

## 1. Introduction: build intuition

If frequent customers are more often phoned, would a phone-versus-email difference isolate the channel effect?

Check overlap before comparing customers with apparently similar histories across channels.

<a id="lesson-3-5-step-2"></a>

## 2. What it is and why it matters

A shift manager assigns training mainly to the harder night shift. Raw rates combine shift difficulty with training. Imagine errors per 100 trained versus untrained jobs of 10 versus 15 in daylight and 30 versus 35 at night. Standardize both treatments to the same mix of shifts. For half day and half night, trained jobs average 20 errors per 100 and untrained jobs 25. An observational comparison still needs all relevant common causes measured and comparable groups.

**In the shared project.** Probability is a number from zero to one describing how likely an event is under stated conditions. Statistics uses observations to estimate unknown quantities and describe how uncertain those estimates are.

<a id="lesson-3-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use observed counts to describe the sample. Generalizing to new callers also requires a reason the sample represents them.

Compare similar customer histories before interpreting a channel association. A descriptive table alone cannot remove unmeasured confounding.

<a id="lesson-3-5-part-2"></a>

<p class="lesson-band"><strong>Topic 3.5 / Steps 4–5 · Work it out · Identify a pre-existing difference that can distort a channel comparison</strong></p>

<a id="lesson-3-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |
| call-0-02-0 | 2 | phone | 0 |

The recorded channel describes what happened. It supplies no probability for how that contact choice was assigned.

![The zero cells identify input combinations absent from training](../../assets/figures/pre-call/observed-inputs.png)

*The zero cells identify input combinations absent from training.*

<a id="lesson-3-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If frequent customers are more often phoned, would a phone-versus-email difference isolate the channel effect?

**Worked reasoning.** First consider how earlier contact history differs between the two groups.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 3.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>trained</code> | <code>[0.1, 0.3]</code> |
| Line 2 · <code>untrained</code> | <code>[0.15, 0.35]</code> |
| Terminal · final line | <code>-5 points</code> |

</details>

**Run the miniature calculation.**

![Errors per hundred jobs. Day: 10 vs 15; Night: 30 vs 35. Change the shift mix for both groups together.](../../assets/figures/03-probability-and-statistics/05-causal-inference-optional-advanced/figures/3-5.png)

From the course folder, run `python 03-probability-and-statistics/05-causal-inference-optional-advanced/examples/3-5.py`. [Open the script](examples/3-5.py).

```python
trained = [0.10,0.30]
untrained = [0.15,0.35]
print(sum(trained)/2, sum(untrained)/2)
print(round(100*(sum(trained)/2-sum(untrained)/2)), 'points')
```

Expected output

```text
0.2 0.25
-5 points
```

<details markdown="1"><summary>Shared project comparison · support</summary>

**Hand check on the call records.** Count training calls with one prior contact and email: 14. With one prior contact and phone: zero. A comparison of outcomes between these two observed groups has an empty denominator on the phone side.

From the course folder run `python projects/pre-call/course_cases.py support`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (support)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `count1_phone` = `0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from collections import Counter
    pairs = Counter((r["prior_contacts"], r["channel"]) for r in train)
    print(pairs[1, "email"], pairs[1, "phone"])

</details>

<a id="lesson-3-5-part-3"></a>

<p class="lesson-band"><strong>Topic 3.5 / Steps 6–7 · Model and app · Can this training group directly compare phone and email at exactly one known prior contact?</strong></p>

<a id="lesson-3-5-step-6"></a>

## 6. Show how to apply the concept to a model

It has 14 email examples and zero phone examples at that count. A difference between model probes there cannot establish a causal channel effect.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-3-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Check overlap before comparing customers with apparently similar histories across channels.

A valid input can lie in an unobserved part of the training table. An unknown-channel warning checks the name only and cannot certify support for every count-channel combination.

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

<a id="quiz-3-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use a target mix of 75% day and 25% night. Report the two expected error rates. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Change the shift mix for both groups together. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-5.md) · [Fresh retry](practice/3-5.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md)

[Advanced worked lab and additional exercises](../labs/README.md)

<a id="lesson-3-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Check overlap before comparing customers with apparently similar histories across channels.

**Check your understanding.** Can this training group directly compare phone and email at exactly one known prior contact?

**Try it.** Suppose repeat customers receive phone calls more often. Why compare channel outcomes within earlier-contact groups?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-3-5)

**You’re ready to continue when you can identify a pre-existing difference that can distort a channel comparison** on the closing exercise and explain how you checked your answer.

**Next unit.** [3.5.1 · Identification, Estimation and Sensitivity](01-identification-estimation-and-sensitivity.md#check-identification-before-fitting). There you will check whether both choices are represented before interpreting a causal comparison.

<!-- learning-navigation: start 3.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 17 of 18 in this chapter**
> 📍 Course step 63 of 579 · Current lesson 3.5
>
> **[Next → 3.5.1 Check identification before fitting](01-identification-estimation-and-sensitivity.md#check-identification-before-fitting)**
>
> [← Previous · 3.4 Update an uncertain success rate](../04-bayesian-statistics/README.md#update-an-uncertain-success-rate)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-5)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/05-causal-inference-optional-advanced/figures/3-5.png)

<!-- learning-navigation: end 3.5 bottom -->
