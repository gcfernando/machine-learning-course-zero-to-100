<!-- node-id: 39.2.1; role: section -->
# Demonstrate Intuition, Manual Work, Code and Transfer

**By the end of this unit, you can transfer a fitted transformation to a new constructed input.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [39 Mastery Assessments and Capstones](../README.md#mastery-assessments-and-capstones) → [39.2 Reference Lessons](README.md#reference-lessons) → 39.2.1 Demonstrate Intuition, Manual Work, Code and Transfer

**Build on the parent lesson.** [39.2 · Reference Lessons](README.md#reference-lessons) introduces how to check that a reference lesson’s worked example prepares you for its practice task.

**Before you start.** A capstone brings earlier skills together. A reviewer needs a record that links a claim to the exact input, procedure and observable result. [Revisit 31.5.1 · Document Portfolio Evidence](../../31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/01-document-portfolio-evidence.md#document-portfolio-evidence).

<!-- unit-reading-map -->

**In this unit**

[1. Demonstrate Intuition, Manual Work, Code and Transfer](#lesson-39-2-1-part-1) · [2. Work it out · Transfer a fitted transformation to a new constructed input](#lesson-39-2-1-part-2) · [3. Model and app · How would you demonstrate manual reasoning, code and transfer using a missing count?](#lesson-39-2-1-part-3) · [Practice and answers](#lesson-39-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 39.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 39 · 5 of 10 in this chapter**
> 📍 Course step 562 of 579 · Current lesson 39.2.1
>
> **[Next → 39.3 Required Capstones](../03-required-capstones/README.md#required-capstones)**
>
> [← Previous · 39.2 Reference Lessons](README.md#reference-lessons)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-39-2-1)

<!-- learning-navigation: end 39.2.1 top -->

</details>

<a id="lesson-39-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 39.2.1 / Steps 1–3 · Demonstrate Intuition, Manual Work, Code and Transfer</strong></p>

<a id="lesson-39-2-1-step-1"></a>

## 1. Introduction: build intuition

For a ruler fitted from zero to five, a new value of ten maps to two. Can you transfer an explanation to new costs?

Predict a blank count's replacement by hand, run the saved scorer and transfer the rule to a different known input.

<a id="lesson-39-2-1-step-2"></a>

## 2. What it is and why it matters

A false alarm costs one staff-minute and a missed case costs four. Before programming, draw the confusion counts for a proposed decision rule. Translate counts to minutes, then change one cost and decide whether the preferred rule changes.

**In the shared project.** A capstone combines previously learned skills in one project. Evidence of mastery includes a manual calculation, a working program, a check on new input and an account of the result's limits.

<a id="lesson-39-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the capstone to demonstrate transfer to a fresh case. If the check fails, revisit the specific skill it exposed before increasing the project scope.

Check transfer on a changed input while preserving the original fitted model and declared assumptions.

<a id="lesson-39-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 39.2.1 / Steps 4–5 · Work it out · Transfer a fitted transformation to a new constructed input</strong></p>

<a id="lesson-39-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |

The first two count cells are empty. A recorded count of one appears on the third row.

![A blank and the fitted replacement give the same phone estimate](../../assets/figures/pre-call/phone-probes.png)

*A blank and the fitted replacement give the same phone estimate.*

**Miniature example.**

![miss_cost = 4 gives A 7 B 9.](../../assets/figures/39-mastery-assessments-and-capstones/02-reference-lessons/figures/39-2-1.png)

Follow the input into the calculation. Choose the lower total. With miss cost two the policies tie, so a separate operational preference can break the tie.

<a id="lesson-39-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For a ruler fitted from zero to five, a new value of ten maps to two. Use this case to transfer a fitted transformation to a new constructed input.

**Worked reasoning.** The endpoints stay fixed. A value beyond one can still be a valid original count.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 39.2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>miss_cost</code> | <code>4</code> |
| Terminal · final line | <code>A 7 B 9</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 39-mastery-assessments-and-capstones/02-reference-lessons/examples/39-2-1.py`. [Open the script](examples/39-2-1.py).

```python
miss_cost = 4
print('A',3+miss_cost,'B',1+2*miss_cost)
```

Expected output

```text
A 7 B 9
```

<details markdown="1"><summary>Shared project comparison · missing</summary>

**Hand check on the call records.** Count the known training inputs: 96 − 8 = 88. Sort those 88 and average the two middle entries, both 3. Replace an unknown count with that saved 3. Preserve a recorded zero as zero.

From the course folder run `python projects/pre-call/course_cases.py missing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (missing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `stored_replacement` = `3.0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from statistics import median
    known = [r["prior_contacts"] for r in train if r["prior_contacts"] is not None]
    print(len(known), median(known))

</details>

<a id="lesson-39-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 39.2.1 / Steps 6–7 · Model and app · How would you demonstrate manual reasoning, code and transfer using a missing count?</strong></p>

<a id="lesson-39-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

Predict a blank count's replacement by hand, run the saved scorer and transfer the rule to a different known input.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-39-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Predict a blank count's replacement by hand, run the saved scorer and transfer the rule to a different known input.

Leave the count empty in the form. It becomes JSON null and the backend substitutes the frozen training median. Typing zero deliberately tests a different request.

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

<a id="quiz-39-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `miss_cost` to `1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/39-2-1.md) · [Fresh retry](practice/39-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)


## Demonstrate the four reference skills

Use each lesson's fixture, diagram, executable example and new-input exercise. Keep the handwritten prediction and the observed result beside each other.

| Skill | Demonstration | Transfer question |
|---|---|---|
| Conceptual | [Prediction-time leakage](../../09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/README.md) | Would the feature still be available if the decision moved one day earlier? |
| Mathematical | [Solve a small prediction system](../../02-mathematical-foundations/01-linear-algebra/04-solve-a-small-prediction-system.md) | What changes if two features are nearly proportional? |
| Implementation | [Min–max scaling](../../08-feature-engineering-and-feature-selection/02-scaling-and-transformation/01-test-min-max-scaling-beyond-its-fitted-endpoints.md) and [one-hot encoding](../../08-feature-engineering-and-feature-selection/01-categorical-encoding/README.md) | Predict the output for a value above the fitted maximum and a category absent during fit. |
| Engineering | [Actual malformed HTTP request and failed model reload](../../projects/pre-call/serving.md) | Which response proves the approved artifact is still serving after the rejection? |

**Worked transfer answers.** Reject a field that arrives after the new cutoff. Nearly proportional columns make individual fitted coefficients unstable. A min–max value above the training maximum exceeds one unless clipping was enabled; the displayed one-hot encoder with ignored unknowns produces an all-zero category block. For recovery, send the same valid payload after rejecting the candidate and compare its version and prediction with the approved response.

<a id="lesson-39-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Predict a blank count's replacement by hand, run the saved scorer and transfer the rule to a different known input.

**Check your understanding.** How would you demonstrate manual reasoning, code and transfer using a missing count?

**Try it.** Demonstrate transfer for the saved min–max range 0 to 5 using a constructed count of 8.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-39-2-1)

**You’re ready to continue when you can transfer a fitted transformation to a new constructed input** on the closing exercise and explain how you checked your answer.

**Next unit.** [39.3 · Required Capstones](../03-required-capstones/README.md#required-capstones). There you will assemble capstone evidence for both predictive quality and service behavior.

<!-- learning-navigation: start 39.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 39 · 5 of 10 in this chapter**
> 📍 Course step 562 of 579 · Current lesson 39.2.1
>
> **[Next → 39.3 Required Capstones](../03-required-capstones/README.md#required-capstones)**
>
> [← Previous · 39.2 Reference Lessons](README.md#reference-lessons)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-39-2-1)
> 🔎 [Open full-size figure](../../assets/figures/39-mastery-assessments-and-capstones/02-reference-lessons/figures/39-2-1.png)

<!-- learning-navigation: end 39.2.1 bottom -->
