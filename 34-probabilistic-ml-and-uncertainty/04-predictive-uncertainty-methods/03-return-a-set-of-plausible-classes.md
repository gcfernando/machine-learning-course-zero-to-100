<!-- node-id: 34.4.3; role: section -->
# Return a Set of Plausible Classes

**By the end of this unit, you can explain a set-valued prediction to the client.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [34 Probabilistic ML and Uncertainty](../README.md#probabilistic-ml-and-uncertainty) → [34.4 Predictive Uncertainty Methods](README.md#predictive-uncertainty-methods) → 34.4.3 Return a Set of Plausible Classes

**Build on the parent lesson.** [34.4 · Predictive Uncertainty Methods](README.md#predictive-uncertainty-methods) introduces how to check what evidence supports an uncertainty estimate on an unfamiliar input.

**Before you start.** A probability is a chance under a stated model. A distribution assigns chances across possible outcomes. An interval needs a named quantity and interpretation. [Revisit 3.4 · Bayesian Statistics](../../03-probability-and-statistics/04-bayesian-statistics/README.md#update-an-uncertain-success-rate).

<!-- unit-reading-map -->

**In this unit**

[1. Return a Set of Plausible Classes](#lesson-34-4-3-part-1) · [2. Work it out · Explain a set-valued prediction to the client](#lesson-34-4-3-part-2) · [3. Model and app · What contract would the browser need for a set of plausible subscription labels?](#lesson-34-4-3-part-3) · [Practice and answers](#lesson-34-4-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 34.4.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 13 of 13 in this chapter**
> 📍 Course step 529 of 579 · Current lesson 34.4.3
>
> **[Next → 35 Survival and Time-to-Event Analysis](../../35-survival-and-time-to-event-analysis/README.md#survival-and-time-to-event-analysis)**
>
> [← Previous · 34.4.2 Model-Based Approaches](02-model-based-approaches.md#model-based-approaches)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-4-3)

<!-- learning-navigation: end 34.4.3 top -->

</details>

<a id="lesson-34-4-3-part-1"></a>

<p class="lesson-band"><strong>Section 34.4.3 / Steps 1–3 · Return a Set of Plausible Classes</strong></p>

<a id="lesson-34-4-3-step-1"></a>

## 1. Introduction: build intuition

If a binary prediction set contains both yes and no, both remain plausible under that set rule. Which plausible labels survive the conformal cutoff?

A prediction set for a call could contain both binary labels.

<a id="lesson-34-4-3-step-2"></a>

## 2. What it is and why it matters

Use scores 1-p for each proposed label with a cutoff of 0.7 obtained on separate calibration rows. A label with probability at least 0.3 is retained, subject to floating-point tolerance at the boundary. Prediction sets may contain zero, one or several classes.

**In the shared project.** A probability expresses uncertainty about an event. An interval can describe uncertainty about a quantity estimated from a sample. Its meaning depends on what was sampled and how the interval was constructed.

<a id="lesson-34-4-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Describe uncertainty when a single point prediction hides variation. Check the assumptions behind any claimed coverage.

Return a prediction set when several classes can remain plausible at the chosen coverage level.

<a id="lesson-34-4-3-part-2"></a>

<p class="lesson-band"><strong>Section 34.4.3 / Steps 4–5 · Work it out · Explain a set-valued prediction to the client</strong></p>

<a id="lesson-34-4-3-step-4"></a>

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

![probabilities = [0.55, 0.35, 0.1] gives [0, 1].](../../assets/figures/34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/figures/34-4-3.png)

Follow the input into the calculation. Report membership of the true label and the full distribution of set sizes on an untouched evaluation cohort.

<a id="lesson-34-4-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If a binary prediction set contains both yes and no, both remain plausible under that set rule. Use this case to explain a set-valued prediction to the client.

**Worked reasoning.** The set does not rank them or assign each probability one half.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 34.4.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>probabilities</code> | <code>[0.55, 0.35, 0.1]</code> |
| Terminal · final line | <code>[0, 1]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/examples/34-4-3.py`. [Open the script](examples/34-4-3.py).

```python
probabilities = [0.55, 0.35, 0.1]
print([i for i,p in enumerate(probabilities) if 1-p<=0.7+1e-12])
```

Expected output

```text
[0, 1]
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

<a id="lesson-34-4-3-part-3"></a>

<p class="lesson-band"><strong>Section 34.4.3 / Steps 6–7 · Model and app · What contract would the browser need for a set of plausible subscription labels?</strong></p>

<a id="lesson-34-4-3-step-6"></a>

## 6. Show how to apply the concept to a model

A prediction set for a call could contain both binary labels. Serving such a set would require defining coverage and expanding the response schema.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-34-4-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Serving such a set would require defining coverage and expanding the response schema.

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

<a id="quiz-34-4-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `probabilities` to `[0.8, 0.15, 0.05]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-4-3.md) · [Fresh retry](practice/34-4-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-34-4-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A prediction set for a call could contain both binary labels. Serving such a set would require defining coverage and expanding the response schema.

**Check your understanding.** What contract would the browser need for a set of plausible subscription labels?

**Try it.** A binary prediction set contains both subscription outcomes. How should the client interpret it?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-34-4-3)

**You’re ready to continue when you can explain a set-valued prediction to the client** on the closing exercise and explain how you checked your answer.

**Next unit.** [35 · Survival and Time-to-Event Analysis](../../35-survival-and-time-to-event-analysis/README.md#survival-and-time-to-event-analysis). There you will identify what a seven-day subscription flag leaves unknown about time to an event.

<!-- learning-navigation: start 34.4.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 13 of 13 in this chapter**
> 📍 Course step 529 of 579 · Current lesson 34.4.3
>
> **[Next → 35 Survival and Time-to-Event Analysis](../../35-survival-and-time-to-event-analysis/README.md#survival-and-time-to-event-analysis)**
>
> [← Previous · 34.4.2 Model-Based Approaches](02-model-based-approaches.md#model-based-approaches)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-4-3)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/figures/34-4-3.png)

<!-- learning-navigation: end 34.4.3 bottom -->
