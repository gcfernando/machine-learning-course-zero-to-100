<!-- node-id: 34.1; role: topic -->
# Uncertainty and Decisions

**By the end of this unit, you can compare two possible decisions by their expected costs.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [34 Probabilistic ML and Uncertainty](../README.md#probabilistic-ml-and-uncertainty) → 34.1 Uncertainty and Decisions

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 34.1.1 | Section | [Distinguish Probability, Intervals and Abstention](01-distinguish-probability-intervals-and-abstention.md#distinguish-probability-intervals-and-abstention) |

**Build on the parent lesson.** [34 · Probabilistic ML and Uncertainty](../README.md#probabilistic-ml-and-uncertainty) introduces how to distinguish a probability for one outcome from a measure of uncertainty about a model.

**Before you start.** A probability is a chance under a stated model. A distribution assigns chances across possible outcomes. An interval needs a named quantity and interpretation. [Revisit 3.4 · Bayesian Statistics](../../03-probability-and-statistics/04-bayesian-statistics/README.md#update-an-uncertain-success-rate).

<!-- unit-reading-map -->

**In this unit**

[1. Uncertainty and Decisions](#lesson-34-1-part-1) · [2. Work it out · Compare two possible decisions by their expected costs](#lesson-34-1-part-2) · [3. Model and app · How can the same probability support different actions?](#lesson-34-1-part-3) · [Practice and answers](#lesson-34-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 34.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 2 of 13 in this chapter**
> 📍 Course step 518 of 579 · Current lesson 34.1
>
> **[Next → 34.1.1 Distinguish Probability, Intervals and Abstention](01-distinguish-probability-intervals-and-abstention.md#distinguish-probability-intervals-and-abstention)**
>
> [← Previous · 34 Probabilistic ML and Uncertainty](../README.md#probabilistic-ml-and-uncertainty)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-1)

<!-- learning-navigation: end 34.1 top -->

</details>

<a id="lesson-34-1-part-1"></a>

<p class="lesson-band"><strong>Topic 34.1 / Steps 1–3 · Uncertainty and Decisions</strong></p>

<a id="lesson-34-1-step-1"></a>

## 1. Introduction: build intuition

In an illustration contact costs one and skipping a subscriber costs five. When should a sorting machine ask for help?

One calibrated probability can guide different actions under different costs.

<a id="lesson-34-1-step-2"></a>

## 2. What it is and why it matters

A prediction of 0.6 means the model assigns 60% probability to the named class. Suppose the cost of a wrong automatic decision is ten points and review costs two. For this binary decision the expected automatic error cost is ten times the probability of choosing incorrectly. Assume review always resolves the case correctly.

**In the shared project.** A probability expresses uncertainty about an event. An interval can describe uncertainty about a quantity estimated from a sample. Its meaning depends on what was sampled and how the interval was constructed.

<a id="lesson-34-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Describe uncertainty when a single point prediction hides variation. Check the assumptions behind any claimed coverage.

Combine probabilities with stated costs when choosing among actions with different consequences.

<a id="lesson-34-1-part-2"></a>

<p class="lesson-band"><strong>Topic 34.1 / Steps 4–5 · Work it out · Compare two possible decisions by their expected costs</strong></p>

<a id="lesson-34-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

An email after one prior contact led to two different outcomes in these rows. Probability can express that uncertainty.

**Miniature example.**

![p = 0.6 gives review.](../../assets/figures/34-probabilistic-ml-and-uncertainty/01-uncertainty-and-decisions/figures/34-1.png)

Follow the input into the calculation. Review capacity can limit how often an otherwise attractive referral is possible.

<a id="lesson-34-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** In an illustration contact costs one and skipping a subscriber costs five. Use this case to compare two possible decisions by their expected costs.

**Worked reasoning.** At a chance of 0.1, the expected miss cost is 0.5. Compare this with one under the stated assumptions.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 34.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>p</code> | <code>0.6</code> |
| Terminal · final line | <code>review</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 34-probabilistic-ml-and-uncertainty/01-uncertainty-and-decisions/examples/34-1.py`. [Open the script](examples/34-1.py).

```python
p = 0.6
print('review' if 10*min(p,1-p)>2 else 'automatic')
```

Expected output

```text
review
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

<a id="lesson-34-1-part-3"></a>

<p class="lesson-band"><strong>Topic 34.1 / Steps 6–7 · Model and app · How can the same probability support different actions?</strong></p>

<a id="lesson-34-1-step-6"></a>

## 6. Show how to apply the concept to a model

One calibrated probability can guide different actions under different costs. Specify the decision before judging the estimate.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-34-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Specify the decision before judging the estimate.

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

<a id="quiz-34-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `p` to `0.95`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-1.md) · [Fresh retry](practice/34-1.md). Move on when you can justify your output on a new case.

- [34.1.1 Distinguish Probability, Intervals and Abstention](01-distinguish-probability-intervals-and-abstention.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-34-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** One calibrated probability can guide different actions under different costs. Specify the decision before judging the estimate.

**Check your understanding.** How can the same probability support different actions?

**Try it.** An illustrative contact decision costs 1 unit and skipping a subscriber costs 4. At probability 0.2, compare expected costs under those assumptions.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-34-1)

**You’re ready to continue when you can compare two possible decisions by their expected costs** on the closing exercise and explain how you checked your answer.

**Next unit.** [34.1.1 · Distinguish Probability, Intervals and Abstention](01-distinguish-probability-intervals-and-abstention.md#distinguish-probability-intervals-and-abstention). There you will distinguish a probability, an interval and a decision to defer.

<!-- learning-navigation: start 34.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 2 of 13 in this chapter**
> 📍 Course step 518 of 579 · Current lesson 34.1
>
> **[Next → 34.1.1 Distinguish Probability, Intervals and Abstention](01-distinguish-probability-intervals-and-abstention.md#distinguish-probability-intervals-and-abstention)**
>
> [← Previous · 34 Probabilistic ML and Uncertainty](../README.md#probabilistic-ml-and-uncertainty)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-1)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/01-uncertainty-and-decisions/figures/34-1.png)

<!-- learning-navigation: end 34.1 bottom -->
