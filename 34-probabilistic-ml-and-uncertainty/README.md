<!-- node-id: 34; role: chapter -->
# Probabilistic ML and Uncertainty

**By the end of this unit, you can distinguish a probability for one outcome from a measure of uncertainty about a model.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 34.1 | Topic | [Uncertainty and Decisions](01-uncertainty-and-decisions/README.md#uncertainty-and-decisions) |
| 34.2 | Topic | [Probabilistic Regression](02-probabilistic-regression/README.md#probabilistic-regression) |
| 34.3 | Topic | [Probabilistic Graphical Models](03-probabilistic-graphical-models/README.md#probabilistic-graphical-models) |
| 34.4 | Topic | [Predictive Uncertainty Methods](04-predictive-uncertainty-methods/README.md#predictive-uncertainty-methods) |

[Companion files, figures and worked solutions](../docs/companion-files/34.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A probability is a chance under a stated model. A distribution assigns chances across possible outcomes. An interval needs a named quantity and interpretation. [Revisit 3.4 · Bayesian Statistics](../03-probability-and-statistics/04-bayesian-statistics/README.md#update-an-uncertain-success-rate).

<!-- unit-reading-map -->

**In this unit**

[1. Probabilistic ML and Uncertainty](#lesson-34-part-1) · [2. Work it out · Distinguish a probability for one outcome from a measure of uncertainty about a model](#lesson-34-part-2) · [3. Model and app · Which uncertainties do a displayed probability and a training-rate interval describe?](#lesson-34-part-3) · [Practice and answers](#lesson-34-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 34 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 1 of 13 in this chapter**
> 📍 Course step 517 of 579 · Current chapter overview 34
>
> **[Next → 34.1 Uncertainty and Decisions](01-uncertainty-and-decisions/README.md#uncertainty-and-decisions)**
>
> [← Previous · 33.5.1 State assumptions in a proof](../33-math-bridge/05-reasoning-proof/01-state-assumptions-in-a-proof.md#state-assumptions-in-a-proof)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 34 top -->

</details>

<a id="lesson-34-part-1"></a>

<p class="lesson-band"><strong>Chapter 34 / Steps 1–3 · Probabilistic ML and Uncertainty</strong></p>

<a id="lesson-34-step-1"></a>

## 1. Introduction: build intuition

A learner says the 33% on the screen must be the same as a 95% interval. Work out what each number could describe.

A browser displays 33%. Does that one number describe uncertainty about the estimate itself?

<a id="lesson-34-step-2"></a>

## 2. What it is and why it matters

A probability expresses uncertainty about an event. An interval can describe uncertainty about a quantity estimated from a sample. Its meaning depends on what was sampled and how the interval was constructed.

**Chapter guide and learning sequence**

> [!NOTE]
> Start with decisions under uncertainty. Then work from a one-observation posterior to hierarchical estimates, probability graphs and coverage on untouched observations.

- [34.1 Uncertainty and Decisions](01-uncertainty-and-decisions/README.md)
- [34.1.1 Distinguish Probability, Intervals and Abstention](01-uncertainty-and-decisions/01-distinguish-probability-intervals-and-abstention.md)
- [34.2 Probabilistic Regression](02-probabilistic-regression/README.md)
- [34.2.1 Bayesian Linear Regression](02-probabilistic-regression/01-bayesian-linear-regression.md)
- [34.2.2 Gaussian Process Regression](02-probabilistic-regression/02-gaussian-process-regression.md)
- [34.2.3 Share Information Across Groups With Partial Pooling](02-probabilistic-regression/03-share-information-across-groups-with-partial-pooling.md)
- [34.3 Probabilistic Graphical Models](03-probabilistic-graphical-models/README.md)
- [34.3.1 Factorization and Inference](03-probabilistic-graphical-models/01-factorization-and-inference.md)
- [34.4 Predictive Uncertainty Methods](04-predictive-uncertainty-methods/README.md)
- [34.4.1 Split Conformal Prediction](04-predictive-uncertainty-methods/01-split-conformal-prediction.md)
- [34.4.2 Model-Based Approaches](04-predictive-uncertainty-methods/02-model-based-approaches.md)
- [34.4.3 Return a Set of Plausible Classes](04-predictive-uncertainty-methods/03-return-a-set-of-plausible-classes.md)

[Fit pooled and Gaussian-process predictions and inspect coverage under shift](uncertainty.py).

## Sources and review

[Angelopoulos and Bates, conformal prediction](https://arxiv.org/abs/2107.07511) · [scikit-learn Gaussian processes](https://scikit-learn.org/stable/modules/gaussian_process.html).

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)

<a id="lesson-34-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Describe uncertainty when a single point prediction hides variation. Check the assumptions behind any claimed coverage.

Use probabilistic methods when a point prediction alone cannot answer a question about uncertainty or decisions.

A caller sees one percentage.

Resampling customer groups explores how the measured fraction varies with the selected customers. The draws are for analysis; the saved scorer uses one approved parameter set.

<a id="lesson-34-part-2"></a>

<p class="lesson-band"><strong>Chapter 34 / Steps 4–5 · Work it out · Distinguish a probability for one outcome from a measure of uncertainty about a model</strong></p>

<a id="lesson-34-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Two calls by one person can be related. There are fewer independently sampled people than call records.

<a id="lesson-34-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A chance of 0.33 describes a possible subscription. Use this case to distinguish a probability for one outcome from a measure of uncertainty about a model.

**Worked reasoning.** It is one number, not a pair of endpoints describing the uncertainty of an estimated performance metric.

**Work it through on paper.** It is a predicted chance for one input. An uncertainty interval needs a separate procedure. When resampling these records, keep a customer’s two opportunities together.

**Manual calculation or check.** Draw 48 training customers with replacement, including both calls whenever a customer is picked. A draw still contains 96 events. Repeat 1,000 times with seed 42 and take the middle 95% of the resulting rates; the endpoints round to 0.2289 and 0.3646.

From the course folder run `python projects/pre-call/course_cases.py uncertainty`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (uncertainty)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    sample = run(["uncertainty"])["uncertainty"]
    print(sample["customers"], sample["resamples"], sample["percentile_interval"])

<a id="lesson-34-part-3"></a>

<p class="lesson-band"><strong>Chapter 34 / Steps 6–7 · Model and app · Which uncertainties do a displayed probability and a training-rate interval describe?</strong></p>

<a id="lesson-34-step-6"></a>

## 6. Show how to apply the concept to a model

Resampling customer groups explores how the measured fraction varies with the selected customers. The draws are for analysis; the saved scorer uses one approved parameter set.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-34-step-7"></a>

## 7. Show the complete client-application-to-model flow

Sampling uncertainty in a group rate and uncertainty about an individual's outcome require different explanations.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-34-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A caller sees one percentage. Sampling uncertainty in a group rate and uncertainty about an individual's outcome require different explanations.

**Check your understanding.** Which uncertainties do a displayed probability and a training-rate interval describe?

**Try it.** A browser returns 0.33 for one call. Is 0.33 itself an interval describing uncertainty about model performance?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-34)

**You’re ready to continue when you can distinguish a probability for one outcome from a measure of uncertainty about a model** on the closing exercise and explain how you checked your answer.

**Next unit.** [34.1 · Uncertainty and Decisions](01-uncertainty-and-decisions/README.md#uncertainty-and-decisions). There you will compare two possible decisions by their expected costs.

<!-- learning-navigation: start 34 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 1 of 13 in this chapter**
> 📍 Course step 517 of 579 · Current chapter overview 34
>
> **[Next → 34.1 Uncertainty and Decisions](01-uncertainty-and-decisions/README.md#uncertainty-and-decisions)**
>
> [← Previous · 33.5.1 State assumptions in a proof](../33-math-bridge/05-reasoning-proof/01-state-assumptions-in-a-proof.md#state-assumptions-in-a-proof)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 34 bottom -->
