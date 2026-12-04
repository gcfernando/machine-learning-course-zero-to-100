<!-- node-id: 14; role: chapter -->
# Model training and optimization

**By the end of this unit, you can predict how moving a probability toward its observed answer changes training loss.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 14.1 | Topic | [Choose what an error costs](01-loss-functions/README.md#choose-what-an-error-costs) |
| 14.2 | Topic | [Take a step using the objective slope](02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope) |
| 14.3 | Topic | [Choose which complexity you constrain](03-regularization-techniques/README.md#choose-which-complexity-you-constrain) |
| 14.4 | Topic | [Count the comparisons in a search budget](04-hyperparameter-optimization/README.md#count-the-comparisons-in-a-search-budget) |
| 14.5 | Topic | [Compare training progress with development behavior](05-training-workflow-and-diagnostics/README.md#compare-training-progress-with-development-behavior) |

[Companion files, figures and worked solutions](../docs/companion-files/14.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** An update changes a model parameter. A loss quantifies prediction error. A gradient gives local directions of increase in that loss. [Revisit 2.3 · Optimization Foundations](../02-mathematical-foundations/03-optimization/README.md#optimization-choose-a-setting-by-a-declared-objective).

<!-- unit-reading-map -->

**In this unit**

[1. Model training and optimization](#lesson-14-part-1) · [2. Work it out · Predict how moving a probability toward its observed answer changes training loss](#lesson-14-part-2) · [3. Model and app · What quantity would one numerical training step try to reduce?](#lesson-14-part-3) · [Practice and answers](#lesson-14-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 14 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 1 of 20 in this chapter**
> 📍 Course step 256 of 579 · Current chapter overview 14
>
> **[Next → 14.1 Choose what an error costs](01-loss-functions/README.md#choose-what-an-error-costs)**
>
> [← Previous · 13.3.3 Compare training orders with a fixed budget](../13-semi-supervised-and-self-supervised-learning/03-related-settings/03-compare-training-orders-with-a-fixed-budget.md#compare-training-orders-with-a-fixed-budget)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 14 top -->

</details>

<a id="lesson-14-part-1"></a>

<p class="lesson-band"><strong>Chapter 14 / Steps 1–3 · Model training and optimization</strong></p>

<a id="lesson-14-step-1"></a>

## 1. Introduction: build intuition

Choose a tentative probability, see how far it is from the observed answers and try a small correction. How do you know which direction to move?

An initial probability of 0.25 meets a positive outcome. How large is its squared error?

<a id="lesson-14-step-2"></a>

## 2. What it is and why it matters

A loss measures the cost of a prediction error. An objective combines losses into the quantity training seeks to reduce. A gradient describes the direction and rate of change of that quantity as parameters change.

**Chapter guide and learning sequence**

> [!NOTE]
> What changes when a model trains, and which evidence selects its settings? Read the gradient and probability bridges in Chapters 2–3, the split contract in Chapter 9 and the fitted examples in Chapter 10. This chapter follows a tiny update by hand before introducing optimizer, regularization and search choices. Estimated study time is four to six hours including independent tasks.

## Keep three quantities distinct in your run record

The training objective supplies the updates. The development metric selects a candidate or checkpoint. Operational utility values its eventual decisions under declared costs. A decrease in one does not automatically improve the other two. Declare the input shapes, fitting partition, seed, budget, candidate space, metric direction and tie rule before selecting. Keep final-test outcomes outside those choices.

The scalar objective (weight minus three) squared supplies the first gradient examples. The schedule and penalty demonstrations freeze their inputs so that the mathematical effect can be inspected. Loss fixtures use declared residuals or probabilities. These are original synthetic educational cases. A small successful update establishes a calculation, while generalization needs an appropriate evaluation design.

## Lessons

1. [Loss functions](01-loss-functions/README.md)
2. [Optimization algorithms](02-optimization-algorithms/README.md)
3. [Regularization](03-regularization-techniques/README.md)
4. [Hyperparameter optimization](04-hyperparameter-optimization/README.md)
5. [Training workflow and diagnostics](05-training-workflow-and-diagnostics/README.md)

## Run a search with the fitting boundary enforced

The [search program](tune.py) compares a three-choice grid, three log-uniform random draws and successive halving. Each uses a Pipeline that learns scaling within its four-fold training partitions. All three are declared before any development error is inspected. Run `python 14-model-training-and-optimization/tune.py` from the course folder with NumPy 2.2.3, SciPy 1.15.1 and scikit-learn 1.6.1 installed. Its [saved report](search-run.json) records selected settings, candidate count and errors. The rows are fixed synthetic linear data. A final test is reserved outside this program.

For a fresh experiment, fix a new noise seed and prediction contract before changing the search budget. More searched candidates can overfit development evidence even when each fitting call is correct. Nested validation or a fresh final test is needed for an unbiased claim about the full selection process.

## Checkpoint

Compute and numerically check one loss gradient. Run one bounded training update and inspect its shape, sign and finite values. Compare two prespecified rates under the same budget. Explain whether training is stalled, unstable or merely overfitting development examples. Save the selected checkpoint, its configuration and input fingerprint. Use a fresh input for a retry and keep final outcomes sealed.

[Sources](sources.md) · [Verification and scope](review.md) · [Course home](../README.md)

[Trace adaptive optimizer state and compare with PyTorch](../docs/classical-method-depth-workshop.md#method-adaptive)

<a id="lesson-14-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Tune settings on development data. A decrease in training loss alone is insufficient evidence of improvement on new calls.

Optimize a declared objective using training data. Use development behavior to decide when optimization is sufficient.

Training begins with deciding what counts as an error.

Use the four-call update to understand how parameters can be learned. The released classifier uses its own logistic fitting objective; the Brier score measures probability error in evaluation.

<a id="lesson-14-part-2"></a>

<p class="lesson-band"><strong>Chapter 14 / Steps 4–5 · Work it out · Predict how moving a probability toward its observed answer changes training loss</strong></p>

<a id="lesson-14-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The four labels include two zeros and two ones. A shared probability guess incurs different errors on those outcomes.

![Four outcomes trace the error as the constant probability changes](../assets/figures/pre-call/four-call-loss.png)

*Four outcomes trace the error as the constant probability changes.*

<a id="lesson-14-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For a positive outcome, a guess of 0.2 misses by 0.8. Use this case to predict how moving a probability toward its observed answer changes training loss.

**Worked reasoning.** Raising it to 0.6 leaves a miss of 0.4. Squaring these misses preserves the improvement.

**Work it through on paper.** Subtract 0.25 from 1 to get 0.75. Its square is 0.5625. The same guess on a negative outcome costs only 0.0625. Training trades off those errors across the fitting cohort.

**Manual calculation or check.** Start at 0.25. For the two ones the squared error is 0.5625 each; for the zeros it is 0.0625 each. The mean is 0.3125. A step of 0.25 against slope −0.5 raises the guess to 0.375 and lowers the mean to 0.265625.

From the course folder run `python projects/pre-call/course_cases.py loss`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (loss)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `after` = `0.265625`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    flags = [r["subscribed_within_7d"] for r in train[:4]]
    for guess in (0.25, 0.375, 0.5):
        error = sum((guess - flag) ** 2 for flag in flags) / len(flags)
        print(guess, error)

<a id="lesson-14-part-3"></a>

<p class="lesson-band"><strong>Chapter 14 / Steps 6–7 · Model and app · What quantity would one numerical training step try to reduce?</strong></p>

<a id="lesson-14-step-6"></a>

## 6. Show how to apply the concept to a model

Use the four-call update to understand how parameters can be learned. The released classifier uses its own logistic fitting objective; the Brier score measures probability error in evaluation.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-14-step-7"></a>

## 7. Show the complete client-application-to-model flow

Squared probability error lets you check a small update with pencil and paper.

Training updates happen offline. Pressing the prediction button computes a forward score with fixed parameters and does not compute a new gradient.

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

<a id="lesson-14-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Training begins with deciding what counts as an error. Squared probability error lets you check a small update with pencil and paper.

**Check your understanding.** What quantity would one numerical training step try to reduce?

**Try it.** For a positive outcome, does moving a guessed probability from 0.25 to 0.5 increase or decrease squared error?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-14)

**You’re ready to continue when you can predict how moving a probability toward its observed answer changes training loss** on the closing exercise and explain how you checked your answer.

**Next unit.** [14.1 · Loss Functions](01-loss-functions/README.md#choose-what-an-error-costs). There you will choose a training loss that reflects which mistakes matter.

<!-- learning-navigation: start 14 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 1 of 20 in this chapter**
> 📍 Course step 256 of 579 · Current chapter overview 14
>
> **[Next → 14.1 Choose what an error costs](01-loss-functions/README.md#choose-what-an-error-costs)**
>
> [← Previous · 13.3.3 Compare training orders with a fixed budget](../13-semi-supervised-and-self-supervised-learning/03-related-settings/03-compare-training-orders-with-a-fixed-budget.md#compare-training-orders-with-a-fixed-budget)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 14 bottom -->
