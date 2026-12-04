<!-- node-id: 34.1.1; role: section -->
# Distinguish Probability, Intervals and Abstention

**By the end of this unit, you can distinguish a probability, an interval and a decision to defer.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [34 Probabilistic ML and Uncertainty](../README.md#probabilistic-ml-and-uncertainty) → [34.1 Uncertainty and Decisions](README.md#uncertainty-and-decisions) → 34.1.1 Distinguish Probability, Intervals and Abstention

**Build on the parent lesson.** [34.1 · Uncertainty and Decisions](README.md#uncertainty-and-decisions) introduces how to compare two possible decisions by their expected costs.

**Before you start.** A probability is a chance under a stated model. A distribution assigns chances across possible outcomes. An interval needs a named quantity and interpretation. [Revisit 3.4 · Bayesian Statistics](../../03-probability-and-statistics/04-bayesian-statistics/README.md#update-an-uncertain-success-rate).

<!-- unit-reading-map -->

**In this unit**

[1. Distinguish Probability, Intervals and Abstention](#lesson-34-1-1-part-1) · [2. Work it out · Distinguish a probability, an interval and a decision to defer](#lesson-34-1-1-part-2) · [3. Model and app · Does the training-rate interval tell you which class to return for one new call?](#lesson-34-1-1-part-3) · [Practice and answers](#lesson-34-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 34.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 3 of 13 in this chapter**
> 📍 Course step 519 of 579 · Current lesson 34.1.1
>
> **[Next → 34.2 Probabilistic Regression](../02-probabilistic-regression/README.md#probabilistic-regression)**
>
> [← Previous · 34.1 Uncertainty and Decisions](README.md#uncertainty-and-decisions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-1-1)

<!-- learning-navigation: end 34.1.1 top -->

</details>

<a id="lesson-34-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 34.1.1 / Steps 1–3 · Distinguish Probability, Intervals and Abstention</strong></p>

<a id="lesson-34-1-1-step-1"></a>

## 1. Introduction: build intuition

“One in three” estimates a chance. What happens to observed risk when the system abstains?

The resampled interval describes variation in a training rate.

<a id="lesson-34-1-1-step-2"></a>

## 2. What it is and why it matters

Order four cases by confidence. Their correctness indicators are 1,1,0,1. Retaining only a prefix trades coverage against the observed fraction of errors among accepted decisions. A predictive interval describes a future observation. A credible interval gives a posterior probability statement about an unknown quantity. Frequentist confidence describes a procedure under repeated sampling.

**In the shared project.** A probability expresses uncertainty about an event. An interval can describe uncertainty about a quantity estimated from a sample. Its meaning depends on what was sampled and how the interval was constructed.

<a id="lesson-34-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Describe uncertainty when a single point prediction hides variation. Check the assumptions behind any claimed coverage.

Keep event probabilities, uncertainty intervals and review decisions distinct in the client.

<a id="lesson-34-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 34.1.1 / Steps 4–5 · Work it out · Distinguish a probability, an interval and a decision to defer</strong></p>

<a id="lesson-34-1-1-step-4"></a>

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

![keep = 4 gives 1.0 0.25.](../../assets/figures/34-probabilistic-ml-and-uncertainty/01-uncertainty-and-decisions/figures/34-1-1.png)

Follow the input into the calculation. Risk can rise for an intermediate cutoff on a small sample. At zero accepted cases, coverage is zero and accepted-case risk is undefined, represented by None. Freeze decisions on a policy cohort and evaluate later.

<a id="lesson-34-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** “One in three” estimates a chance. Use this case to distinguish a probability, an interval and a decision to defer.

**Worked reasoning.** “Between two and four” supplies endpoints for a named quantity. “Send to review” specifies an action. Each needs its own meaning on a screen.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 34.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>keep</code> | <code>4</code> |
| Line 3 · <code>correct</code> | <code>[1, 1, 0, 1]</code> |
| Line 4 · <code>risk</code> | <code>0.25</code> |
| Terminal · final line | <code>1.0 0.25</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 34-probabilistic-ml-and-uncertainty/01-uncertainty-and-decisions/examples/34-1-1.py`. [Open the script](examples/34-1-1.py).

```python
keep = 4
assert isinstance(keep,int) and 0 <= keep <= 4
correct=[1,1,0,1][:keep]
risk = round(1-sum(correct)/keep,3) if keep else None
print(keep/4,risk)
```

Expected output

```text
1.0 0.25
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

<a id="lesson-34-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 34.1.1 / Steps 6–7 · Model and app · Does the training-rate interval tell you which class to return for one new call?</strong></p>

<a id="lesson-34-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

The resampled interval describes variation in a training rate. It does not list possible labels for one new call or decide when to abstain.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-34-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

It does not list possible labels for one new call or decide when to abstain.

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

<a id="quiz-34-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `keep` to `3`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-1-1.md) · [Fresh retry](practice/34-1-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-34-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** The resampled interval describes variation in a training rate. It does not list possible labels for one new call or decide when to abstain.

**Check your understanding.** Does the training-rate interval tell you which class to return for one new call?

**Try it.** A system returns an estimated chance, a range for a fitted parameter, and a “review” action. Which is abstention?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-34-1-1)

**You’re ready to continue when you can distinguish a probability, an interval and a decision to defer** on the closing exercise and explain how you checked your answer.

**Next unit.** [34.2 · Probabilistic Regression](../02-probabilistic-regression/README.md#probabilistic-regression). There you will describe what a predictive distribution adds to a mean prediction.

<!-- learning-navigation: start 34.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 3 of 13 in this chapter**
> 📍 Course step 519 of 579 · Current lesson 34.1.1
>
> **[Next → 34.2 Probabilistic Regression](../02-probabilistic-regression/README.md#probabilistic-regression)**
>
> [← Previous · 34.1 Uncertainty and Decisions](README.md#uncertainty-and-decisions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-1-1)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/01-uncertainty-and-decisions/figures/34-1-1.png)

<!-- learning-navigation: end 34.1.1 bottom -->
