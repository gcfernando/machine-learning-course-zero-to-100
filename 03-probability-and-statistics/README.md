<!-- node-id: 3; role: chapter -->
# Probability and statistics

**By the end of this unit, you can distinguish a fraction observed in a few calls from a prediction for future calls.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 3.1 | Topic | [Count possible outcomes](01-probability-theory/README.md#count-possible-outcomes) |
| 3.2 | Topic | [Choose a summary that fits the question](02-descriptive-statistics/README.md#choose-a-summary-that-fits-the-question) |
| 3.3 | Topic | [Infer from a sample](03-inferential-statistics/README.md#infer-from-a-sample) |
| 3.4 | Topic | [Update an uncertain success rate](04-bayesian-statistics/README.md#update-an-uncertain-success-rate) |
| 3.5 | Topic | [Compare like with like](05-causal-inference-optional-advanced/README.md#compare-like-with-like) |

[Companion files, figures and worked solutions](../docs/companion-files/03.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A sample is the set of observations you have. A population is the larger group you want to say something about. [Revisit 0.6 · How to Teach Someone Who Has Never Studied Math](../00-start-here-and-choose-a-learning-path/06-learn-from-zero/README.md#build-a-skill-with-a-small-example).

<!-- unit-reading-map -->

**In this unit**

[1. Probability and statistics](#lesson-3-part-1) · [2. Work it out · Distinguish a fraction observed in a few calls from a prediction for future calls](#lesson-3-part-2) · [3. Model and app · What is the population behind the first four calls’ 50%?](#lesson-3-part-3) · [Practice and answers](#lesson-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 1 of 18 in this chapter**
> 📍 Course step 47 of 579 · Current chapter overview 3
>
> **[Next → 3.1 Count possible outcomes](01-probability-theory/README.md#count-possible-outcomes)**
>
> [← Previous · 2.5.1 Check stability against a reference](../02-mathematical-foundations/05-numerical-computing/01-check-stability-against-a-reference.md#check-stability-against-a-reference)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 3 top -->

</details>

<a id="lesson-3-part-1"></a>

<p class="lesson-band"><strong>Chapter 3 / Steps 1–3 · Probability and statistics</strong></p>

<a id="lesson-3-step-1"></a>

## 1. Introduction: build intuition

A manager counts two subscriptions in four calls and wants to promise the same rate next week. What could make that promise unreliable?

Two of the four observed opportunities led to subscription. Whose frequency is one half?

<a id="lesson-3-step-2"></a>

## 2. What it is and why it matters

Probability is a number from zero to one describing how likely an event is under stated conditions. Statistics uses observations to estimate unknown quantities and describe how uncertain those estimates are.

**Chapter guide and learning sequence**

> [!NOTE]
> How much can four observed shifts tell you about the next forty? Begin with the [arithmetic and notation bridge](../33-math-bridge/README.md). Work through counting, summaries, comparisons and the assumptions that make comparisons meaningful. The examples use Python's standard library. Each includes a fresh exercise, answer and retry.

- [3.1 Probability Theory](01-probability-theory/README.md)
- [3.1.1 Fundamentals](01-probability-theory/01-fundamentals.md)
- [3.1.2 Random Variables](01-probability-theory/02-random-variables.md)
- [3.1.3 Common Probability Distributions](01-probability-theory/03-common-probability-distributions.md)
- [3.1.4 Limit Theorems](01-probability-theory/04-limit-theorems.md)
- [3.1.5 Conditional Expectation and Transformed Variables](01-probability-theory/05-conditional-expectation-and-transformed-variables.md)
- [3.2 Descriptive Statistics](02-descriptive-statistics/README.md)
- [3.3 Inferential Statistics](03-inferential-statistics/README.md)
- [3.3.1 Sampling and Estimation](03-inferential-statistics/01-sampling-and-estimation.md)
- [3.3.2 Hypothesis Testing](03-inferential-statistics/02-hypothesis-testing.md)
- [3.3.3 Experimentation and A/B Testing](03-inferential-statistics/03-experimentation-and-a-b-testing.md)
- [3.3.4 Sampling Distributions, Intervals and Resampling](03-inferential-statistics/04-sampling-distributions-intervals-and-resampling.md)
- [3.3.5 Design a Randomized Experiment](03-inferential-statistics/05-design-a-randomized-experiment.md)
- [3.3.6 Check That an A/B Test Ran as Planned](03-inferential-statistics/06-check-that-an-a-b-test-ran-as-planned.md)
- [3.4 Bayesian Statistics](04-bayesian-statistics/README.md)
- [3.5 Causal Inference (Optional / Advanced)](05-causal-inference-optional-advanced/README.md)
- [3.5.1 Identification, Estimation and Sensitivity](05-causal-inference-optional-advanced/01-identification-estimation-and-sensitivity.md)

**Chapter checkpoint.** Explain why an even A/B assignment can hide an exposure problem. Use the same two counts to explain the difference between a conditional probability and its reverse. Check the worked comparisons in §§3.3.6 and 3.1.1.

[Advanced statistics lab](labs/README.md) covers distribution choice, transformation, rank correlations, multiple testing, power, clustered resampling and adjustment for confounding. Run the advanced lab with the dependencies in the course requirements.

**Pending:** extended Bayesian modeling and observational-estimator comparisons, and independent review of the full chapter. The [full curriculum](../docs/reference/curriculum.md#3-probability-and-statistics) lists the required depth.

[Course home](../README.md)

<a id="lesson-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use observed counts to describe the sample. Generalizing to new callers also requires a reason the sample represents them.

Use a frequency to describe observed calls. To make a claim about future callers, define the population and quantify sampling uncertainty.

Start with an observed fraction before attaching uncertainty to a future estimate.

The training subscription fraction supplies the constant benchmark. Save it before opening the final labels so every later comparison uses the same reference.

<a id="lesson-3-part-2"></a>

<p class="lesson-band"><strong>Chapter 3 / Steps 4–5 · Work it out · Distinguish a fraction observed in a few calls from a prediction for future calls</strong></p>

<a id="lesson-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Two subscriptions appear among four opportunities, and the same customer contributes two rows.

<a id="lesson-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Would a second set of four calls have to contain two subscriptions?

**Worked reasoning.** The first set describes what happened there. Applying its fraction elsewhere needs an argument about how those calls were selected.

**Work it through on paper.** Divide two observed subscriptions by four opportunities. These four rows describe calls. A returning customer can contribute two rows, so a claim about people needs a different denominator.

**Manual calculation or check.** Add the outcome flags: 1 + 0 + 0 + 1 = 2. Divide by four calls to get 0.5. Extending the same count to all training calls gives 28/96, about 0.292.

From the course folder run `python projects/pre-call/course_cases.py frequency`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (frequency)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `share` = `0.5`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    flags = [row["subscribed_within_7d"] for row in train[:4]]
    print(sum(flags), len(flags), sum(flags) / len(flags))

<a id="lesson-3-part-3"></a>

<p class="lesson-band"><strong>Chapter 3 / Steps 6–7 · Model and app · What is the population behind the first four calls’ 50%?</strong></p>

<a id="lesson-3-step-6"></a>

## 6. Show how to apply the concept to a model

The training subscription fraction supplies the constant benchmark. Save it before opening the final labels so every later comparison uses the same reference.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Start with an observed fraction before attaching uncertainty to a future estimate.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Start with an observed fraction before attaching uncertainty to a future estimate.

**Check your understanding.** What is the population behind the first four calls’ 50%?

**Try it.** Two subscriptions appear in the first four calls. What extra assumption would turn 2/4 into a forecast for the next four?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-3)

**You’re ready to continue when you can distinguish a fraction observed in a few calls from a prediction for future calls** on the closing exercise and explain how you checked your answer.

**Next unit.** [3.1 · Probability Theory](01-probability-theory/README.md#count-possible-outcomes). There you will calculate a probability from equally likely recorded events.

<!-- learning-navigation: start 3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 1 of 18 in this chapter**
> 📍 Course step 47 of 579 · Current chapter overview 3
>
> **[Next → 3.1 Count possible outcomes](01-probability-theory/README.md#count-possible-outcomes)**
>
> [← Previous · 2.5.1 Check stability against a reference](../02-mathematical-foundations/05-numerical-computing/01-check-stability-against-a-reference.md#check-stability-against-a-reference)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 3 bottom -->
