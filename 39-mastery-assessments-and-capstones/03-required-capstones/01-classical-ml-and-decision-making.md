<!-- node-id: 39.3.1; role: section -->
# Classical ML and Decision-Making

**By the end of this unit, you can report probability improvement separately from a change in decisions.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [39 Mastery Assessments and Capstones](../README.md#mastery-assessments-and-capstones) → [39.3 Required Capstones](README.md#required-capstones) → 39.3.1 Classical ML and Decision-Making

**Build on the parent lesson.** [39.3 · Required Capstones](README.md#required-capstones) introduces how to assemble capstone evidence for both predictive quality and service behavior.

**Before you start.** A capstone brings earlier skills together. A reviewer needs a record that links a claim to the exact input, procedure and observable result. [Revisit 31.5.1 · Document Portfolio Evidence](../../31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/01-document-portfolio-evidence.md#document-portfolio-evidence).

<!-- unit-reading-map -->

**In this unit**

[1. Classical ML and Decision-Making](#lesson-39-3-1-part-1) · [2. Work it out · Report probability improvement separately from a change in decisions](#lesson-39-3-1-part-2) · [3. Model and app · Why report utility and probability error separately?](#lesson-39-3-1-part-3) · [Practice and answers](#lesson-39-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 39.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 39 · 7 of 10 in this chapter**
> 📍 Course step 564 of 579 · Current lesson 39.3.1
>
> **[Next → 39.3.2 Local Production and Monitoring](02-local-production-and-monitoring.md#local-production-and-monitoring)**
>
> [← Previous · 39.3 Required Capstones](README.md#required-capstones)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-39-3-1)

<!-- learning-navigation: end 39.3.1 top -->

</details>

<a id="lesson-39-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 39.3.1 / Steps 1–3 · Classical ML and Decision-Making</strong></p>

<a id="lesson-39-3-1-step-1"></a>

## 1. Introduction: build intuition

If two probabilities stay on the same side of the cutoff, the action is unchanged. Does the decision model beat its baseline?

Compute utility under the explicit reward table and compare it with probability error.

<a id="lesson-39-3-1-step-2"></a>

## 2. What it is and why it matters

Evaluate both policies on the same held-out cases using a predeclared cost. Lower total cost is preferable in this exercise. Report the paired difference, its units, the split boundary and possible sensitivity to assumptions.

**In the shared project.** A capstone combines previously learned skills in one project. Evidence of mastery includes a manual calculation, a working program, a check on new input and an account of the result's limits.

<a id="lesson-39-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the capstone to demonstrate transfer to a fresh case. If the check fails, revisit the specific skill it exposed before increasing the project scope.

Evaluate classification probabilities and resulting policy decisions separately in a decision capstone.

<a id="lesson-39-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 39.3.1 / Steps 4–5 · Work it out · Report probability improvement separately from a change in decisions</strong></p>

<a id="lesson-39-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-3-00-0 | blank | phone | 0 |
| call-3-00-1 | blank | phone | 1 |
| call-3-01-0 | 1 | email | 0 |

These are later evaluation opportunities. A contact recommendation can be followed by either outcome.

**Miniature example.**

![model_cost = 13 gives 5 minutes saved.](../../assets/figures/39-mastery-assessments-and-capstones/03-required-capstones/figures/39-3-1.png)

Follow the input into the calculation. A negative saving favors the baseline. The project includes the artifact and assumptions required to investigate the difference.

<a id="lesson-39-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If two probabilities stay on the same side of the cutoff, the action is unchanged. Use this case to report probability improvement separately from a change in decisions.

**Worked reasoning.** Evaluate probability error and decision outcomes separately.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 39.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>model_cost</code> | <code>13</code> |
| Line 2 · <code>baseline</code> | <code>18</code> |
| Terminal · final line | <code>5 minutes saved</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 39-mastery-assessments-and-capstones/03-required-capstones/examples/39-3-1.py`. [Open the script](examples/39-3-1.py).

```python
model_cost = 13
baseline=18
print(baseline-model_cost,'minutes saved')
```

Expected output

```text
5 minutes saved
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

<a id="lesson-39-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 39.3.1 / Steps 6–7 · Model and app · Why report utility and probability error separately?</strong></p>

<a id="lesson-39-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

Utility combines actions and costs, while Brier error uses the full probability. Two forecasts can fall above the same cutoff yet be different distances from the actual outcome.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-39-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Agreement on actions can hide a worse score.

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

<a id="quiz-39-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `model_cost` to `18`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/39-3-1.md) · [Fresh retry](practice/39-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-39-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Compute utility under the explicit reward table and compare it with probability error. Agreement on actions can hide a worse score.

**Check your understanding.** Why report utility and probability error separately?

**Try it.** The model has better probability error but produces the same recommendations as the baseline. How would you present that result?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-39-3-1)

**You’re ready to continue when you can report probability improvement separately from a change in decisions** on the closing exercise and explain how you checked your answer.

**Next unit.** [39.3.2 · Local Production and Monitoring](02-local-production-and-monitoring.md#local-production-and-monitoring). There you will demonstrate detection and recovery from a simulated service failure.

<!-- learning-navigation: start 39.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 39 · 7 of 10 in this chapter**
> 📍 Course step 564 of 579 · Current lesson 39.3.1
>
> **[Next → 39.3.2 Local Production and Monitoring](02-local-production-and-monitoring.md#local-production-and-monitoring)**
>
> [← Previous · 39.3 Required Capstones](README.md#required-capstones)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-39-3-1)
> 🔎 [Open full-size figure](../../assets/figures/39-mastery-assessments-and-capstones/03-required-capstones/figures/39-3-1.png)

<!-- learning-navigation: end 39.3.1 bottom -->
