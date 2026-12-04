<!-- node-id: 22.7; role: topic -->
# Declare an exploration probability

**By the end of this unit, you can identify when historical display choices prevent an offline policy comparison.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [22 Recommender Systems](../README.md#recommender-systems) → 22.7 Advanced Topics (Optional)

**Before you begin.** [9.3.2 · Respect group and time structure](../../09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/02-respect-group-and-time-structure.md#respect-group-and-time-structure) · [15.1.1 · Confusion-Matrix-Based Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics) · [18.5.2 · Mask future positions before attention](../../18-deep-learning/05-sequence-models/02-mask-future-positions-before-attention.md#mask-future-positions-before-attention)

**Build on the parent lesson.** [22 · Recommender Systems](../README.md#recommender-systems) introduces how to distinguish no recorded interaction from a recorded rejection.

**Before you start.** Exposure means the user had an opportunity to see an item. A recommendation ranks or selects items for such opportunities. [Revisit 15.1 · Classification Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/README.md#classification-metrics).

<!-- unit-reading-map -->

**In this unit**

[1. Declare an exploration probability](#lesson-22-7-part-1) · [2. Work it out · Identify when historical display choices prevent an offline policy comparison](#lesson-22-7-part-2) · [3. Model and app · Which number would have to be logged when exploring an alternative channel?](#lesson-22-7-part-3) · [Practice and answers](#lesson-22-7-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 22.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 22 · 9 of 9 in this chapter**
> 📍 Course step 383 of 579 · Current lesson 22.7
>
> **[Next → 23 Generative AI and Foundation Models](../../23-generative-ai-and-foundation-models/README.md#generative-ai-and-foundation-models)**
>
> [← Previous · 22.6.1 Audit an exposure-aware popularity policy](../06-evaluation/01-audit-an-exposure-aware-popularity-policy.md#audit-an-exposure-aware-popularity-policy)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-22-7)

<!-- learning-navigation: end 22.7 top -->

</details>

<a id="lesson-22-7-part-1"></a>

<p class="lesson-band"><strong>Topic 22.7 / Steps 1–3 · Declare an exploration probability</strong></p>

<a id="lesson-22-7-step-1"></a>

## 1. Introduction: build intuition

If an item was never shown, the log contains no response to showing it. Which number would have to be logged when exploring an alternative channel?

An exploration probability has to be logged when selecting a channel.

<a id="lesson-22-7-step-2"></a>

## 2. What it is and why it matters

What does the next recommendation depend on, and which of its outcomes can be checked? Read the [chapter event contract](../README.md) first.

A contextual bandit chooses actions under a logging policy and observes selected feedback. Exploration assigns some probability to alternatives so evidence can be collected. Off-policy estimates require known propensities, overlap and the needed causal assumptions. Multi-objective ranking trades engagement against longer-term outcomes under declared weights or constraints. Provider and consumer fairness can require different exposure and utility checks.

**In the shared project.** A recommender scores or orders candidate items for a user. An exposure means an item was shown. A missing interaction may mean the user never saw it.

<a id="lesson-22-7-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Evaluate recommendations against what was available and shown. A missing interaction alone cannot establish dislike.

Log exploration probabilities when later evaluation will compare actions under a different policy.

<a id="lesson-22-7-part-2"></a>

<p class="lesson-band"><strong>Topic 22.7 / Steps 4–5 · Work it out · Identify when historical display choices prevent an offline policy comparison</strong></p>

<a id="lesson-22-7-step-4"></a>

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

**Miniature example.**

![Declare an exploration probability. Each label names a score or count and its value is printed beside the bar.](../../assets/figures/22-recommender-systems/07-advanced-topics-optional/figures/22.7.png)

Read the printed quantities with the denominator and candidate set stated above. A similarity, a count, a probability and a relevance metric measure different things. A higher numerical mark does not make those quantities interchangeable.

<a id="lesson-22-7-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If an item was never shown, the log contains no response to showing it. Use this case to identify when historical display choices prevent an offline policy comparison.

**Worked reasoning.** Estimating the effect of recommending it requires additional evidence or assumptions.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 22.7.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>epsilon</code> | <code>0.2</code> |
| Line 2 · <code>actions</code> | <code>2</code> |
| Line 3 · <code>values</code> | <code>[0.9, 0.1]</code> |
| Terminal · final line | <code>[0.9, 0.1]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 22-recommender-systems/07-advanced-topics-optional/examples/22.7.py`. The [complete program](examples/22.7.py) also writes the displayed figure.

```python
epsilon=.2
actions=2
values=[1-epsilon+epsilon/actions,epsilon/actions]
labels=['Greedy action probability','Other action probability']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.9, 0.1]
```

The list preserves ranking order. A set keeps distinct item identities; an intersection counts which identities appear in both sets. The minus score in a sorting key puts larger scores first, followed by item ID for deterministic ties. A missing import means this environment needs the chapter's listed packages. Preserve identifiers, availability cutoffs and observed-feedback masks when adapting this calculation.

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

<a id="lesson-22-7-part-3"></a>

<p class="lesson-band"><strong>Topic 22.7 / Steps 6–7 · Model and app · Which number would have to be logged when exploring an alternative channel?</strong></p>

<a id="lesson-22-7-step-6"></a>

## 6. Show how to apply the concept to a model

An exploration probability has to be logged when selecting a channel. It cannot be recovered from one unobserved action's zero row count.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-22-7-step-7"></a>

## 7. Show the complete client-application-to-model flow

It cannot be recovered from one unobserved action's zero row count.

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

<a id="quiz-22-7"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use epsilon 0.4 with two actions under uniform exploration. Compute both probabilities. Attempt this before opening the answer, then run a small check and explain the result's scope.

<details><summary><strong>Optional hint</strong></summary>

Write the eligible item identities and the observed outcomes first. Count only the denominator declared by the requested metric.
</details>

[Worked answer](solutions/22.7.md) · [Fresh retry](practice/22.7.md)

You are ready when your result agrees and your interpretation respects the candidate, time and exposure boundaries. If you got stuck, revisit the figure and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-22-7-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** An exploration probability has to be logged when selecting a channel. It cannot be recovered from one unobserved action's zero row count.

**Check your understanding.** Which number would have to be logged when exploring an alternative channel?

**Try it.** A logging policy never displays one item. What problem does its zero exposure probability create for offline comparison?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-22-7)

**You’re ready to continue when you can identify when historical display choices prevent an offline policy comparison** on the closing exercise and explain how you checked your answer.

**Next unit.** [23 · Generative AI and Foundation Models](../../23-generative-ai-and-foundation-models/README.md#generative-ai-and-foundation-models). There you will verify a generated explanation against the actual prediction response.

<!-- learning-navigation: start 22.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 22 · 9 of 9 in this chapter**
> 📍 Course step 383 of 579 · Current lesson 22.7
>
> **[Next → 23 Generative AI and Foundation Models](../../23-generative-ai-and-foundation-models/README.md#generative-ai-and-foundation-models)**
>
> [← Previous · 22.6.1 Audit an exposure-aware popularity policy](../06-evaluation/01-audit-an-exposure-aware-popularity-policy.md#audit-an-exposure-aware-popularity-policy)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-22-7)
> 🔎 [Open full-size figure](../../assets/figures/22-recommender-systems/07-advanced-topics-optional/figures/22.7.png)

<!-- learning-navigation: end 22.7 bottom -->
