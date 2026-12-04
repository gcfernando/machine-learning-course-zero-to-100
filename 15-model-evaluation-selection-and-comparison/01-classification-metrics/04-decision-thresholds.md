<!-- node-id: 15.1.4; role: section -->
# Decision Thresholds
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → [15.1 Classification Metrics](README.md#classification-metrics) → 15.1.4 Decision Thresholds

<!-- unit-reading-map -->

**In this unit**

[1. Decision Thresholds](#lesson-15-1-4-part-1) · [2. Decision Thresholds](#lesson-15-1-4-part-2) · [3. When can the decision change while the number on screen stays fixed?](#lesson-15-1-4-part-3) · [Practice and answers](#lesson-15-1-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.1.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 6 of 22 in this chapter**
> 📍 Course step 281 of 579 · Current lesson 15.1.4
>
> **[Next → 15.1.5 Measure Calibration and Choose a Decision](05-measure-calibration-and-choose-a-decision.md#measure-calibration-and-choose-a-decision)**
>
> [← Previous · 15.1.3 Probability Calibration](03-probability-calibration.md#probability-calibration)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-1-4)

<!-- learning-navigation: end 15.1.4 top -->

</details>

<a id="lesson-15-1-4-part-1"></a>

<p class="lesson-band"><strong>Section 15.1.4 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-15-1-4-step-1"></a>

## 1. Introduction: build intuition

What happens at the decision boundary?

If the cutoff crosses a probability, the action can flip while the probability remains fixed. In the worked program, start with <code>threshold</code> at <code>0.5</code>. Follow that value to the result in step 5.

<a id="lesson-15-1-4-step-2"></a>

## 2. What it is and why it matters

Three risk scores are 0.2, 0.5 and 0.8. The policy sends an alert for a score at least the threshold. Ties are included, which can increase workload suddenly. Choose the rule from development data.

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-1-4-step-3"></a>

## 3. When and where to use it

Choose an action threshold when an estimate must trigger a decision under stated costs or capacity.

<a id="lesson-15-1-4-part-2"></a>

<p class="lesson-band"><strong>Section 15.1.4 / Steps 4–5 · Decision Thresholds</strong></p>

<a id="lesson-15-1-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-3-00-0 | blank | phone | 0 |
| call-3-00-1 | blank | phone | 1 |
| call-3-01-0 | 1 | email | 0 |

These are later evaluation opportunities. A contact recommendation can be followed by either outcome.

**Miniature example.**

![threshold = 0.5 gives [1, 2].](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-4.png)

Follow the input into the calculation. Positions start at zero. Inspect borderline alerts and available capacity before freezing the cutoff.

<a id="lesson-15-1-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 15.1.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>threshold</code> | <code>0.5</code> |
| Line 2 · <code>scores</code> | <code>[0.2, 0.5, 0.8]</code> |
| Terminal · final line | <code>[1, 2]</code> |

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/01-classification-metrics/examples/15-1-4.py`. [Open the script](examples/15-1-4.py).

```python
threshold = 0.5
scores=[.2,.5,.8]
print([i for i,p in enumerate(scores) if p>=threshold])
```

Expected output

```text
[1, 2]
```

<details markdown="1"><summary>Shared project comparison · policy</summary>

**Hand check on the call records.** At cutoff 0.1 all 96 final calls are marked for contact. The 29 subscriptions earn 29 × 5 points and 67 non-subscriptions cost 67 × 2. The total is 145 − 134 = 11 points.

From the course folder run `python projects/pre-call/course_cases.py policy`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (policy)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `marked_for_contact` = `96`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    counts = run(["policy"])["policy"]["model"]["confusion"]
    print(5 * counts["tp"] - 2 * counts["fp"])

</details>

<a id="lesson-15-1-4-part-3"></a>

<p class="lesson-band"><strong>Section 15.1.4 / Steps 6–7 · When can the decision change while the number on screen stays fixed?</strong></p>

<a id="lesson-15-1-4-step-6"></a>

## 6. Show how to apply the concept to a model

If the cutoff crosses a probability, the action can flip while the probability remains fixed. Write down the costs that justify a cutoff.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-1-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Write down the costs that justify a cutoff.

Read both response fields. The contact flag determines the action wording; the numerical probability supplies the percentage.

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

<a id="quiz-15-1-4"></a>

## Practical quiz

> [!TIP]
> Change `threshold` to `0.51`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-1-4.md) · [Fresh retry](practice/15-1-4.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-15-1-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** If the cutoff crosses a probability, the action can flip while the probability remains fixed. Write down the costs that justify a cutoff.

**Check your understanding.** When can the decision change while the number on screen stays fixed?

**Try it.** For probability 0.33, compare actions at thresholds 0.1 and 0.4 using the demo’s greater-than-or-equal rule.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-1-4)

**Continue.** [15.1.5 · Measure Calibration and Choose a Decision](05-measure-calibration-and-choose-a-decision.md#measure-calibration-and-choose-a-decision). Use the second cohort to calibrate probabilities and the third to choose the action threshold. Save both decisions before the final test.

<!-- learning-navigation: start 15.1.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 6 of 22 in this chapter**
> 📍 Course step 281 of 579 · Current lesson 15.1.4
>
> **[Next → 15.1.5 Measure Calibration and Choose a Decision](05-measure-calibration-and-choose-a-decision.md#measure-calibration-and-choose-a-decision)**
>
> [← Previous · 15.1.3 Probability Calibration](03-probability-calibration.md#probability-calibration)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-1-4)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-4.png)

<!-- learning-navigation: end 15.1.4 bottom -->
