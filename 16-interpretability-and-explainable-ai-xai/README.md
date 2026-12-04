<!-- node-id: 16; role: chapter -->
# Interpretability and explainable AI

**By the end of this unit, you can distinguish an explanation of a model score from a claim about a real-world cause.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 16.1 | Topic | [State what an explanation is allowed to explain](01-foundations/README.md#state-what-an-explanation-is-allowed-to-explain) |
| 16.2 | Topic | [Read coefficients on the scale they were fitted](02-interpretable-models/README.md#read-coefficients-on-the-scale-they-were-fitted) |
| 16.3 | Topic | [Ask what a global perturbation changes](03-global-methods/README.md#ask-what-a-global-perturbation-changes) |
| 16.4 | Topic | [Compute a local attribution and its baseline](04-local-methods/README.md#compute-a-local-attribution-and-its-baseline) |
| 16.5 | Topic | [Check a gradient attribution against its output difference](05-deep-learning/README.md#check-a-gradient-attribution-against-its-output-difference) |
| 16.6 | Topic | [Test the limits before communicating an explanation](06-limitations-and-practice/README.md#test-the-limits-before-communicating-an-explanation) |

[Companion files, figures and worked solutions](../docs/companion-files/16.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** An explanation describes how a particular model uses information. A causal effect would describe what changes in the world after an intervention. [Revisit 15.5 · Error Analysis](../15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis).

<!-- unit-reading-map -->

**In this unit**

[1. Interpretability and explainable AI](#lesson-16-part-1) · [2. Work it out · Distinguish an explanation of a model score from a claim about a real-world cause](#lesson-16-part-2) · [3. Model and app · Which output would you name before explaining the 33% display?](#lesson-16-part-3) · [Practice and answers](#lesson-16-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 16 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 16 · 1 of 8 in this chapter**
> 📍 Course step 298 of 579 · Current chapter overview 16
>
> **[Next → 16.1 State what an explanation is allowed to explain](01-foundations/README.md#state-what-an-explanation-is-allowed-to-explain)**
>
> [← Previous · 15.8.1 Check Which Outcomes You Can Observe](../15-model-evaluation-selection-and-comparison/08-offline-vs-online-evaluation/01-check-which-outcomes-you-can-observe.md#check-which-outcomes-you-can-observe)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 16 top -->

</details>

<a id="lesson-16-part-1"></a>

<p class="lesson-band"><strong>Chapter 16 / Steps 1–3 · Interpretability and explainable AI</strong></p>

<a id="lesson-16-step-1"></a>

## 1. Introduction: build intuition

Someone sees 33.0% on the screen and asks why. First decide whether they mean the model's arithmetic, its decision or the customer's eventual behavior.

The form gives one estimate for email and another for phone. What can changing only the channel show?

<a id="lesson-16-step-2"></a>

## 2. What it is and why it matters

An explanation connects the model's output to inputs, a reference value or its fitted parameters. The interpretation depends on the output scale, comparison and assumptions.

**Chapter guide and learning sequence**

> [!NOTE]
> What does an explanation establish about a model's prediction? This chapter checks scope, coefficients, global perturbations, local attributions, gradient paths and stability. The examples identify the fitted or declared model, output scale and background before interpreting a number. Their arithmetic is inspectable on CPU without installing SHAP or a deep-learning runtime.

Complete probability/action costs in 4.4.5 and held-out importance in 8.5.4 first. The analytic gradient example is a bridge to fuller neural-network treatment in Chapter 18. An attribution's completeness is a calculation property; practical explanations also need faithfulness, plausibility and stability checks. Read the source record for bounded methods and unverified extensions.

- [16.1 ? State what an explanation is allowed to explain](01-foundations/README.md)
- [16.2 ? Read coefficients on the scale they were fitted](02-interpretable-models/README.md)
- [16.3 ? Ask what a global perturbation changes](03-global-methods/README.md)
- [16.4 ? Compute a local attribution and its baseline](04-local-methods/README.md)
- [16.5 ? Check a gradient attribution against its output difference](05-deep-learning/README.md)
- [16.6 ? Test the limits before communicating an explanation](06-limitations-and-practice/README.md)

## Chapter checkpoint

For one model prediction, publish the input, schema, output scale, model version, explanation method, background and attributions. Verify whether they reconstruct the modeled output difference. Change the background and inspect the effect. Compare seed variation when two features are correlated. State one non-causal interpretation and one question the explanation cannot answer.

Use the separate fresh retries in 16.4 and 16.6.1 if you cannot yet explain the baseline or additivity check. A complete report can reproduce the values and identify the assumptions that make the explanation meaningful. Follow the normal navigation when you are ready.

[Continue to responsible AI](../17-responsible-ai-fairness-privacy-and-security/README.md) · [Home](../README.md) · [All chapters](../docs/chapters.md) · [Sources](sources.md) · [Review evidence](evidence/review.md)

<a id="lesson-16-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use explanations to inspect the fitted rule. Use a separate causal design before recommending an intervention based on that explanation.

Explain a frozen model output for a stated audience and distinguish it from a claim about a real intervention.

A caller asks why the browser shows a percentage.

Train a logistic classifier for the binary event. Calibrate its numerical score on later customers. Evaluate the resulting probabilities before interpreting the contact threshold.

<a id="lesson-16-part-2"></a>

<p class="lesson-band"><strong>Chapter 16 / Steps 4–5 · Work it out · Distinguish an explanation of a model score from a claim about a real-world cause</strong></p>

<a id="lesson-16-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

An email after one prior contact led to two different outcomes in these rows. Probability can express that uncertainty.

<a id="lesson-16-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Change an input on a copied request and observe the score change. Use this case to distinguish an explanation of a model score from a claim about a real-world cause.

**Worked reasoning.** That comparison describes the model’s response. It does not show what would happen if someone intervened in a customer’s life.

**Work it through on paper.** Hold the earlier-contact count and saved model version fixed. A difference compares two predictions made by the model. Estimating what switching the real channel would cause requires different evidence.

**Manual calculation or check.** For this input the model returns about 0.330067. Multiply by 100 for 33.0% at one decimal place. If the answer is zero its squared probability error is about 0.108944; if one it is about 0.448811.

From the course folder run `python projects/pre-call/course_cases.py probability`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (probability)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `p` = `0.330067`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    p = run(["probability"])["probability"]["p"]
    print(round(100 * p, 1), round((p - 0) ** 2, 4), round((p - 1) ** 2, 4))

<a id="lesson-16-part-3"></a>

<p class="lesson-band"><strong>Chapter 16 / Steps 6–7 · Model and app · Which output would you name before explaining the 33% display?</strong></p>

<a id="lesson-16-step-6"></a>

## 6. Show how to apply the concept to a model

Train a logistic classifier for the binary event. Calibrate its numerical score on later customers. Evaluate the resulting probabilities before interpreting the contact threshold.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-16-step-7"></a>

## 7. Show the complete client-application-to-model flow

Start by naming the output, the saved model and the reference request.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-16-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A caller asks why the browser shows a percentage. Start by naming the output, the saved model and the reference request.

**Check your understanding.** Which output would you name before explaining the 33% display?

**Try it.** The model assigns a lower probability after increasing prior_contacts. Does this explain what would happen if someone actually contacted the customer more often?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-16)

**You’re ready to continue when you can distinguish an explanation of a model score from a claim about a real-world cause** on the closing exercise and explain how you checked your answer.

**Next unit.** [16.1 · Foundations](01-foundations/README.md#state-what-an-explanation-is-allowed-to-explain). There you will explain a contact recommendation by tracing both the score and the policy.

<!-- learning-navigation: start 16 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 16 · 1 of 8 in this chapter**
> 📍 Course step 298 of 579 · Current chapter overview 16
>
> **[Next → 16.1 State what an explanation is allowed to explain](01-foundations/README.md#state-what-an-explanation-is-allowed-to-explain)**
>
> [← Previous · 15.8.1 Check Which Outcomes You Can Observe](../15-model-evaluation-selection-and-comparison/08-offline-vs-online-evaluation/01-check-which-outcomes-you-can-observe.md#check-which-outcomes-you-can-observe)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 16 bottom -->
