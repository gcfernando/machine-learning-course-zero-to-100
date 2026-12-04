<!-- node-id: 11.5; role: topic -->
# Practical Considerations

**By the end of this unit, you can compare an ensemble’s predictive benefit with its cost to serve.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [11 Ensemble Learning](../README.md#ensemble-learning) → 11.5 Practical Considerations

**Build on the parent lesson.** [11 · Ensemble Learning](../README.md#ensemble-learning) introduces how to combine candidate predictions under a declared weighting rule.

**Before you start.** An ensemble combines several fitted rules. A base learner is one contributing rule. [Revisit 10.7 · Decision Trees](../../10-supervised-learning/07-decision-trees/README.md#read-a-root-split-and-its-leaves).

<!-- unit-reading-map -->

**In this unit**

[1. Practical Considerations](#lesson-11-5-part-1) · [2. Work it out · Compare an ensemble’s predictive benefit with its cost to serve](#lesson-11-5-part-2) · [3. Model and app · Which parts of an ensemble would you have to save for the browser to reproduce its result?](#lesson-11-5-part-3) · [Practice and answers](#lesson-11-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 11.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 12 of 12 in this chapter**
> 📍 Course step 218 of 579 · Current lesson 11.5
>
> **[Next → 12 Unsupervised learning](../../12-unsupervised-learning/README.md#unsupervised-learning)**
>
> [← Previous · 11.4.1 Build and Verify an Out-of-Fold Stack](../04-stacking-and-blending/01-build-and-verify-an-out-of-fold-stack.md#build-and-verify-an-out-of-fold-stack)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-11-5)

<!-- learning-navigation: end 11.5 top -->

</details>

<a id="lesson-11-5-part-1"></a>

<p class="lesson-band"><strong>Topic 11.5 / Steps 1–3 · Practical Considerations</strong></p>

<a id="lesson-11-5-step-1"></a>

## 1. Introduction: build intuition

A two-model service must evaluate both components before combining them. Does the ensemble earn its extra runtime?

An ensemble has several fitted pieces.

<a id="lesson-11-5-step-2"></a>

## 2. What it is and why it matters

A policy permits at most 12 ms for scoring. Four equal serial members at 4 ms each need 16 ms before overhead. Measure end-to-end latency and compare the ensemble with a simpler baseline on the same untouched records.

**In the shared project.** An ensemble combines multiple fitted rules. Averaging probabilities gives a combined estimate. Combining highly similar mistakes can leave much of the original error in place.

<a id="lesson-11-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use an ensemble when its members provide useful differences. Evaluate whether the improvement pays for the added computation.

Assess the ensemble’s added serving and maintenance cost before adopting a small predictive improvement.

<a id="lesson-11-5-part-2"></a>

<p class="lesson-band"><strong>Topic 11.5 / Steps 4–5 · Work it out · Compare an ensemble’s predictive benefit with its cost to serve</strong></p>

<a id="lesson-11-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![members = 4 gives 16 False.](../../assets/figures/11-ensemble-learning/05-practical-considerations/figures/11-5.png)

Follow the input into the calculation. This arithmetic assumes serial execution with no overhead. Use a latency distribution under realistic load for a deployment decision.

<a id="lesson-11-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A two-model service must evaluate both components before combining them. Use this case to compare an ensemble’s predictive benefit with its cost to serve.

**Worked reasoning.** Compare the measured change in held-out error with the measured response time under the same conditions.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 11.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>members</code> | <code>4</code> |
| Line 2 · <code>cost_ms</code> | <code>16</code> |
| Terminal · final line | <code>16 False</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 11-ensemble-learning/05-practical-considerations/examples/11-5.py`. [Open the script](examples/11-5.py).

```python
members = 4
cost_ms = members*4
print(cost_ms, cost_ms<=12)
```

Expected output

```text
16 False
```

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-11-5-part-3"></a>

<p class="lesson-band"><strong>Topic 11.5 / Steps 6–7 · Model and app · Which parts of an ensemble would you have to save for the browser to reproduce its result?</strong></p>

<a id="lesson-11-5-step-6"></a>

## 6. Show how to apply the concept to a model

An ensemble has several fitted pieces. Every component, its order and its preprocessing must survive a reload before it can replace the compact model.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-11-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Every component, its order and its preprocessing must survive a reload before it can replace the compact model.

The service verifies the saved model at startup. The version in a successful response identifies the approved artifact used for this request.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": null,
      "channel": "phone"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.29489906679966865,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **29.5%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-11-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `members` to `3`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/11-5.md) · [Fresh retry](practice/11-5.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-11-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** An ensemble has several fitted pieces. Every component, its order and its preprocessing must survive a reload before it can replace the compact model.

**Check your understanding.** Which parts of an ensemble would you have to save for the browser to reproduce its result?

**Try it.** An ensemble improves development error slightly but doubles serving time. What would you compare before changing the call app?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-11-5)

**You’re ready to continue when you can compare an ensemble’s predictive benefit with its cost to serve** on the closing exercise and explain how you checked your answer.

**Next unit.** [12 · Unsupervised Learning](../../12-unsupervised-learning/README.md#unsupervised-learning). There you will select a useful question that can be studied without subscription labels.

<!-- learning-navigation: start 11.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 12 of 12 in this chapter**
> 📍 Course step 218 of 579 · Current lesson 11.5
>
> **[Next → 12 Unsupervised learning](../../12-unsupervised-learning/README.md#unsupervised-learning)**
>
> [← Previous · 11.4.1 Build and Verify an Out-of-Fold Stack](../04-stacking-and-blending/01-build-and-verify-an-out-of-fold-stack.md#build-and-verify-an-out-of-fold-stack)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-11-5)
> 🔎 [Open full-size figure](../../assets/figures/11-ensemble-learning/05-practical-considerations/figures/11-5.png)

<!-- learning-navigation: end 11.5 bottom -->
