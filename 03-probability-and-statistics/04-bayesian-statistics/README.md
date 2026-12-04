<!-- node-id: 3.4; role: topic -->
# Update an uncertain success rate

**By the end of this unit, you can update a simple prior distribution with binary observations.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [3 Probability and Statistics](../README.md#probability-and-statistics) → 3.4 Bayesian Statistics

**Build on the parent lesson.** [3 · Probability and Statistics](../README.md#probability-and-statistics) introduces how to distinguish a fraction observed in a few calls from a prediction for future calls.

**Before you start.** A prior describes uncertainty before seeing these records. A posterior describes uncertainty after updating with the observed evidence. [Revisit 3.1 · Probability Theory](../01-probability-theory/README.md#count-possible-outcomes).

<!-- unit-reading-map -->

**In this unit**

[1. Update an uncertain success rate](#lesson-3-4-part-1) · [2. Work it out · Update a simple prior distribution with binary observations](#lesson-3-4-part-2) · [3. Model and app · Starting from Beta(1,1), what follows two yes and two no outcomes under a common Bernoulli rate?](#lesson-3-4-part-3) · [Practice and answers](#lesson-3-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 16 of 18 in this chapter**
> 📍 Course step 62 of 579 · Current lesson 3.4
>
> **[Next → 3.5 Compare like with like](../05-causal-inference-optional-advanced/README.md#compare-like-with-like)**
>
> [← Previous · 3.3.6 Find where experiment records disappear](../03-inferential-statistics/06-check-that-an-a-b-test-ran-as-planned.md#find-where-experiment-records-disappear)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-4)

<!-- learning-navigation: end 3.4 top -->

</details>

<a id="lesson-3-4-part-1"></a>

<p class="lesson-band"><strong>Topic 3.4 / Steps 1–3 · Update an uncertain success rate</strong></p>

<a id="lesson-3-4-step-1"></a>

## 1. Introduction: build intuition

A Beta distribution keeps two parameters for the two outcomes. Starting from Beta(1,1), what follows two yes and two no outcomes under a common Bernoulli rate?

A prior expresses uncertainty before labels arrive.

<a id="lesson-3-4-step-2"></a>

## 2. What it is and why it matters

Before observing outcomes choose a beta prior with shape values 1 and 1. It puts equal density across possible success probabilities from zero to one. Record three successes and one failure. In this beta-binomial model, add successes to the first shape and failures to the second. The posterior mean is 4 divided by 6. The prior strength matters especially when observations are scarce. This interpretation assumes a stable success probability and conditionally independent trials.

**In the shared project.** Probability is a number from zero to one describing how likely an event is under stated conditions. Statistics uses observations to estimate unknown quantities and describe how uncertain those estimates are.

<a id="lesson-3-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Update a stated prior when new evidence arrives. Check the assumptions if the new observations come from a different population.

Use a prior and observed counts when expressing uncertainty about a rate. Examine how strongly the prior drives a small sample.

<a id="lesson-3-4-part-2"></a>

<p class="lesson-band"><strong>Topic 3.4 / Steps 4–5 · Work it out · Update a simple prior distribution with binary observations</strong></p>

<a id="lesson-3-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Two subscriptions appear among four opportunities, and the same customer contributes two rows.

<a id="lesson-3-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A Beta distribution keeps two parameters for the two outcomes. Use this case to update a simple prior distribution with binary observations.

**Worked reasoning.** Starting at (1,1), one yes increments the first parameter and one no increments the second, giving (2,2).

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 3.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>successes</code> | <code>3</code> |
| Line 1 · <code>failures</code> | <code>1</code> |
| Line 2 · <code>b</code> | <code>2</code> |
| Terminal · final line | <code>0.667</code> |

</details>

**Run the miniature calculation.**

![Update prior shapes. Before: (1, 1); Data: 3 yes, 1 no; After: (4, 2). Posterior mean = 4 / (4 + 2).](../../assets/figures/03-probability-and-statistics/04-bayesian-statistics/figures/3-4.png)

From the course folder, run `python 03-probability-and-statistics/04-bayesian-statistics/examples/3-4.py`. [Open the script](examples/3-4.py).

```python
successes, failures = 3, 1
a, b = 1+successes, 1+failures
print(a,b)
print(round(a/(a+b),3))
```

Expected output

```text
4 2
0.667
```

<details markdown="1"><summary>Shared project comparison · frequency</summary>

**Hand check on the call records.** Add the outcome flags: 1 + 0 + 0 + 1 = 2. Divide by four calls to get 0.5. Extending the same count to all training calls gives 28/96, about 0.292.

From the course folder run `python projects/pre-call/course_cases.py frequency`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (frequency)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `share` = `0.5`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    flags = [row["subscribed_within_7d"] for row in train[:4]]
    print(sum(flags), len(flags), sum(flags) / len(flags))

</details>

<a id="lesson-3-4-part-3"></a>

<p class="lesson-band"><strong>Topic 3.4 / Steps 6–7 · Model and app · Starting from Beta(1,1), what follows two yes and two no outcomes under a common Bernoulli rate?</strong></p>

<a id="lesson-3-4-step-6"></a>

## 6. Show how to apply the concept to a model

Add two to each shape to get Beta(3,3), with mean one half. This calculation assumes a common rate and conditionally independent observations.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-3-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Updating a beta prior gives a transparent miniature for a binary rate.

The displayed estimate is for the entered count and channel. To show a sample proportion instead you would need to define which historical calls belong in its denominator.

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

<a id="quiz-3-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Start with beta(2,2). Observe four failures and no successes. Give the posterior and mean. Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Posterior mean = 4 / (4 + 2). Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-4.md) · [Fresh retry](practice/3-4.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md)

[Advanced worked lab and additional exercises](../labs/README.md)

[Posterior credible intervals and an optimized variational approximation](../../docs/foundation-depth-workshop.md#foundation-credible)

<a id="lesson-3-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A prior expresses uncertainty before labels arrive. Updating a beta prior gives a transparent miniature for a binary rate.

**Check your understanding.** Starting from Beta(1,1), what follows two yes and two no outcomes under a common Bernoulli rate?

**Try it.** Start with an illustrative Beta(1,1) prior for a subscription chance. Add two positive and two negative calls. What is the posterior mean?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-3-4)

**You’re ready to continue when you can update a simple prior distribution with binary observations** on the closing exercise and explain how you checked your answer.

**Next unit.** [3.5 · Causal Inference (Optional / Advanced)](../05-causal-inference-optional-advanced/README.md#compare-like-with-like). There you will identify a pre-existing difference that can distort a channel comparison.

<!-- learning-navigation: start 3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 16 of 18 in this chapter**
> 📍 Course step 62 of 579 · Current lesson 3.4
>
> **[Next → 3.5 Compare like with like](../05-causal-inference-optional-advanced/README.md#compare-like-with-like)**
>
> [← Previous · 3.3.6 Find where experiment records disappear](../03-inferential-statistics/06-check-that-an-a-b-test-ran-as-planned.md#find-where-experiment-records-disappear)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-4)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/04-bayesian-statistics/figures/3-4.png)

<!-- learning-navigation: end 3.4 bottom -->
