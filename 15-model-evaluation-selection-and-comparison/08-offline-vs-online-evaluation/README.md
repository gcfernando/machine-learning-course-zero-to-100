<!-- node-id: 15.8; role: topic -->
# Offline vs. Online Evaluation

**By the end of this unit, you can distinguish estimating historical prediction quality from testing the effect of using a policy.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → 15.8 Offline vs. Online Evaluation

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 15.8.1 | Section | [Check Which Outcomes You Can Observe](01-check-which-outcomes-you-can-observe.md#check-which-outcomes-you-can-observe) |

**Build on the parent lesson.** [15 · Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) introduces how to choose a measure that evaluates the part of a prediction system you care about.

**Before you start.** A score is a numerical prediction. A threshold turns it into an action. A metric summarizes a specified kind of success or error. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Offline vs. Online Evaluation](#lesson-15-8-part-1) · [2. Work it out · Distinguish estimating historical prediction quality from testing the effect of using a policy](#lesson-15-8-part-2) · [3. Model and app · What is missing when trying to infer intervention effects offline?](#lesson-15-8-part-3) · [Practice and answers](#lesson-15-8-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.8 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 21 of 22 in this chapter**
> 📍 Course step 296 of 579 · Current lesson 15.8
>
> **[Next → 15.8.1 Check Which Outcomes You Can Observe](01-check-which-outcomes-you-can-observe.md#check-which-outcomes-you-can-observe)**
>
> [← Previous · 15.7 Robustness and Reliability Testing](../07-robustness-and-reliability-testing/README.md#robustness-and-reliability-testing)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-8)

<!-- learning-navigation: end 15.8 top -->

</details>

<a id="lesson-15-8-part-1"></a>

<p class="lesson-band"><strong>Topic 15.8 / Steps 1–3 · Offline vs. Online Evaluation</strong></p>

<a id="lesson-15-8-step-1"></a>

## 1. Introduction: build intuition

A historical record shows what happened under the old actions. Why can an offline result disagree with a live result?

Offline data show outcomes for recorded opportunities.

<a id="lesson-15-8-step-2"></a>

## 2. What it is and why it matters

A shadow model writes predictions without affecting dispatch. An online trial assigns actions that can change observed outcomes. First verify exposure: among 100 assignments, how many actually received the intended experience?

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-8-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a metric for the specific probability, decision or user outcome being assessed. A single number rarely measures all three.

Use offline evaluation for historical predictive comparisons and controlled online evidence for deployment effects.

<a id="lesson-15-8-part-2"></a>

<p class="lesson-band"><strong>Topic 15.8 / Steps 4–5 · Work it out · Distinguish estimating historical prediction quality from testing the effect of using a policy</strong></p>

<a id="lesson-15-8-step-4"></a>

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

![exposed = 98 gives 2.](../../assets/figures/15-model-evaluation-selection-and-comparison/08-offline-vs-online-evaluation/figures/15-8.png)

Follow the input into the calculation. A missing exposure is neither a failed prediction nor proof the treatment worked.

<a id="lesson-15-8-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A historical record shows what happened under the old actions. Use this case to distinguish estimating historical prediction quality from testing the effect of using a policy.

**Worked reasoning.** A controlled comparison can test what changes when a different action policy is actually used.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 15.8.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>exposed</code> | <code>98</code> |
| Terminal · final line | <code>2</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/08-offline-vs-online-evaluation/examples/15-8.py`. [Open the script](examples/15-8.py).

```python
exposed = 98
print(100-exposed)
```

Expected output

```text
2
```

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

<a id="lesson-15-8-part-3"></a>

<p class="lesson-band"><strong>Topic 15.8 / Steps 6–7 · Model and app · What is missing when trying to infer intervention effects offline?</strong></p>

<a id="lesson-15-8-step-6"></a>

## 6. Show how to apply the concept to a model

Offline data show outcomes for recorded opportunities. The effect of changing the contact policy requires additional evidence about treatment assignment.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-8-step-7"></a>

## 7. Show the complete client-application-to-model flow

The effect of changing the contact policy requires additional evidence about treatment assignment.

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

<a id="quiz-15-8"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `exposed` to `75`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-8.md) · [Fresh retry](practice/15-8.md). Move on when you can justify your output on a new case.

- [15.8.1 Check Which Outcomes You Can Observe](01-check-which-outcomes-you-can-observe.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-15-8-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Offline data show outcomes for recorded opportunities. The effect of changing the contact policy requires additional evidence about treatment assignment.

**Check your understanding.** What is missing when trying to infer intervention effects offline?

**Try it.** Historical evaluation looks good. What additional question would a controlled deployment experiment answer?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-8)

**You’re ready to continue when you can distinguish estimating historical prediction quality from testing the effect of using a policy** on the closing exercise and explain how you checked your answer.

**Next unit.** [15.8.1 · Check Which Outcomes You Can Observe](01-check-which-outcomes-you-can-observe.md#check-which-outcomes-you-can-observe). There you will identify which outcomes a logging policy allows you to observe.

<!-- learning-navigation: start 15.8 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 21 of 22 in this chapter**
> 📍 Course step 296 of 579 · Current lesson 15.8
>
> **[Next → 15.8.1 Check Which Outcomes You Can Observe](01-check-which-outcomes-you-can-observe.md#check-which-outcomes-you-can-observe)**
>
> [← Previous · 15.7 Robustness and Reliability Testing](../07-robustness-and-reliability-testing/README.md#robustness-and-reliability-testing)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-8)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/08-offline-vs-online-evaluation/figures/15-8.png)

<!-- learning-navigation: end 15.8 bottom -->
