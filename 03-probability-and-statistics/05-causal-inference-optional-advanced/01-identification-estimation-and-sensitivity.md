<!-- node-id: 3.5.1; role: section -->
# Check identification before fitting

**By the end of this unit, you can check whether both choices are represented before interpreting a causal comparison.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [3 Probability and Statistics](../README.md#probability-and-statistics) → [3.5 Causal Inference (Optional / Advanced)](README.md#compare-like-with-like) → 3.5.1 Identification, Estimation and Sensitivity

**Build on the parent lesson.** [3.5 · Causal Inference (Optional / Advanced)](README.md#compare-like-with-like) introduces how to identify a pre-existing difference that can distort a channel comparison.

**Before you start.** A sample is the set of observations you have. A population is the larger group you want to say something about. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Check identification before fitting](#lesson-3-5-1-part-1) · [2. Work it out · Check whether both choices are represented before interpreting a causal comparison](#lesson-3-5-1-part-2) · [3. Model and app · Does a perfectly reproducible prediction identify what would happen if you changed the channel?](#lesson-3-5-1-part-3) · [Practice and answers](#lesson-3-5-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 3.5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 18 of 18 in this chapter**
> 📍 Course step 64 of 579 · Current lesson 3.5.1
>
> **[Next → 4 Machine learning fundamentals](../../04-machine-learning-fundamentals/README.md#machine-learning-fundamentals)**
>
> [← Previous · 3.5 Compare like with like](README.md#compare-like-with-like)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-5-1)

<!-- learning-navigation: end 3.5.1 top -->

</details>

<a id="lesson-3-5-1-part-1"></a>

<p class="lesson-band"><strong>Section 3.5.1 / Steps 1–3 · Check identification before fitting</strong></p>

<a id="lesson-3-5-1-step-1"></a>

## 1. Introduction: build intuition

If every customer with a particular history received phone, where is the comparable email outcome?

Identify the intervention, eligible population and common support before fitting a causal effect model.

<a id="lesson-3-5-1-step-2"></a>

## 2. What it is and why it matters

Suppose all four daytime shifts receive training and none of four night shifts do. Shift affects the outcome as well as treatment assignment. Conditioning on shift leaves no within-shift comparison. Even an extremely flexible fitted model must extrapolate to say what an untrained daytime shift would have done. Draw arrows from shift to training and from shift to outcome. A plausible additional arrow goes from training to outcome; the observed records alone cannot identify its effect.

**In the shared project.** Probability is a number from zero to one describing how likely an event is under stated conditions. Statistics uses observations to estimate unknown quantities and describe how uncertain those estimates are.

<a id="lesson-3-5-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use observed counts to describe the sample. Generalizing to new callers also requires a reason the sample represents them.

Check support and assignment assumptions before fitting a causal comparison. Unsupported alternatives require additional data or a narrower claim.

<a id="lesson-3-5-1-part-2"></a>

<p class="lesson-band"><strong>Section 3.5.1 / Steps 4–5 · Work it out · Check whether both choices are represented before interpreting a causal comparison</strong></p>

<a id="lesson-3-5-1-step-4"></a>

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

<a id="lesson-3-5-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If every customer with a particular history received phone, where is the comparable email outcome?

**Worked reasoning.** There is no observed comparison in that group. A model would need additional assumptions to fill the gap.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 3.5.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>groups</code> | <code>{&#x27;day&#x27;: [1, 1, 1, 1], &#x27;night&#x27;: [0, 0, 0, 0]}</code> |
| Terminal · final line | <code>night False</code> |

</details>

**Run the miniature calculation.**

![Training assignment within each shift. Day: 1 1 1 1; Night: 0 0 0 0. Neither shift contains both treatment states.](../../assets/figures/03-probability-and-statistics/05-causal-inference-optional-advanced/figures/3-5-1.png)

From the course folder, run `python 03-probability-and-statistics/05-causal-inference-optional-advanced/examples/3-5-1.py`. [Open the script](examples/3-5-1.py).

```python
groups = {'day':[1,1,1,1], 'night':[0,0,0,0]}
for shift,assignments in groups.items():
    print(shift, len(set(assignments))==2)
```

Expected output

```text
day False
night False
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

<a id="lesson-3-5-1-part-3"></a>

<p class="lesson-band"><strong>Section 3.5.1 / Steps 6–7 · Model and app · Does a perfectly reproducible prediction identify what would happen if you changed the channel?</strong></p>

<a id="lesson-3-5-1-step-6"></a>

## 6. Show how to apply the concept to a model

No. Deterministic scoring checks computation. Identifying an intervention effect also requires assumptions about assignment and unobserved alternatives.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-3-5-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Identify the intervention, eligible population and common support before fitting a causal effect model.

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

<a id="quiz-3-5-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Add one trained night shift only. Which comparison becomes possible? Which still lacks overlap? Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Neither shift contains both treatment states. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-5-1.md) · [Fresh retry](practice/3-5-1.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

[Advanced worked lab and additional exercises](../labs/README.md)

<a id="lesson-3-5-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Identify the intervention, eligible population and common support before fitting a causal effect model.

**Check your understanding.** Does a perfectly reproducible prediction identify what would happen if you changed the channel?

**Try it.** For a particular count, the training table only contains email. Can its records alone establish the effect of switching such callers to phone?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-3-5-1)

**You’re ready to continue when you can check whether both choices are represented before interpreting a causal comparison** on the closing exercise and explain how you checked your answer.

**Next unit.** [4 · Machine Learning Fundamentals](../../04-machine-learning-fundamentals/README.md#machine-learning-fundamentals). There you will compare a learned prediction rule against a simple baseline on fresh calls.

<!-- learning-navigation: start 3.5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 18 of 18 in this chapter**
> 📍 Course step 64 of 579 · Current lesson 3.5.1
>
> **[Next → 4 Machine learning fundamentals](../../04-machine-learning-fundamentals/README.md#machine-learning-fundamentals)**
>
> [← Previous · 3.5 Compare like with like](README.md#compare-like-with-like)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-5-1)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/05-causal-inference-optional-advanced/figures/3-5-1.png)

<!-- learning-navigation: end 3.5.1 bottom -->
