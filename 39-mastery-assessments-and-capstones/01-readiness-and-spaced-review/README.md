<!-- node-id: 39.1; role: topic -->
# Readiness and Spaced Review

**By the end of this unit, you can check whether you can apply a learned distinction after a delay.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [39 Mastery Assessments and Capstones](../README.md#mastery-assessments-and-capstones) → 39.1 Readiness and Spaced Review

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 39.1.1 | Section | [Show Progress at Each Stage](01-show-progress-at-each-stage.md#show-progress-at-each-stage) |

**Build on the parent lesson.** [39 · Mastery Assessments and Capstones](../README.md#mastery-assessments-and-capstones) introduces how to provide evidence that another learner can use to check a claimed result.

**Before you start.** A capstone brings earlier skills together. A reviewer needs a record that links a claim to the exact input, procedure and observable result. [Revisit 31.5.1 · Document Portfolio Evidence](../../31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/01-document-portfolio-evidence.md#document-portfolio-evidence).

<!-- unit-reading-map -->

**In this unit**

[1. Readiness and Spaced Review](#lesson-39-1-part-1) · [2. Work it out · Check whether you can apply a learned distinction after a delay](#lesson-39-1-part-2) · [3. Model and app · Why is explaining identical predictions and different outcomes a good review check?](#lesson-39-1-part-3) · [Practice and answers](#lesson-39-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 39.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 39 · 2 of 10 in this chapter**
> 📍 Course step 559 of 579 · Current lesson 39.1
>
> **[Next → 39.1.1 Show Progress at Each Stage](01-show-progress-at-each-stage.md#show-progress-at-each-stage)**
>
> [← Previous · 39 Mastery Assessments and Capstones](../README.md#mastery-assessments-and-capstones)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-39-1)

<!-- learning-navigation: end 39.1 top -->

</details>

<a id="lesson-39-1-part-1"></a>

<p class="lesson-band"><strong>Topic 39.1 / Steps 1–3 · Readiness and Spaced Review</strong></p>

<a id="lesson-39-1-step-1"></a>

## 1. Introduction: build intuition

Close the lesson and explain a blank versus zero in your own words. Which skills are due for a fresh attempt?

Explain why equal input pairs yield equal scores and different observed outcomes.

<a id="lesson-39-1-step-2"></a>

## 2. What it is and why it matters

Set a review date after an unaided exercise. Move from recognition to explanation and then to a new case. A learner who needs the hint records that fact and retries with a changed fixture.

**In the shared project.** A capstone combines previously learned skills in one project. Evidence of mastery includes a manual calculation, a working program, a check on new input and an account of the result's limits.

<a id="lesson-39-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the capstone to demonstrate transfer to a fresh case. If the check fails, revisit the specific skill it exposed before increasing the project scope.

Schedule fresh attempts after a delay when assessing retention rather than immediate imitation.

<a id="lesson-39-1-part-2"></a>

<p class="lesson-band"><strong>Topic 39.1 / Steps 4–5 · Work it out · Check whether you can apply a learned distinction after a delay</strong></p>

<a id="lesson-39-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

The same customer appears twice with equal inputs and different outcomes. The event IDs distinguish the opportunities.

![Two events share inputs and have different outcomes](../../assets/figures/pre-call/two-calls.png)

*Two events share inputs and have different outcomes.*

**Miniature example.**

![today = 5 gives ['metrics', 'split'].](../../assets/figures/39-mastery-assessments-and-capstones/01-readiness-and-spaced-review/figures/39-1.png)

Follow the input into the calculation. After attempting the exercise, record what you predicted, the observed result and your corrected explanation.

<a id="lesson-39-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Close the lesson and explain a blank versus zero in your own words. Use this case to check whether you can apply a learned distinction after a delay.

**Worked reasoning.** Later try a fresh input and predict how it should be handled before opening the solution.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 39.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>today</code> | <code>5</code> |
| Line 2 · <code>due</code> | <code>{&#x27;split&#x27;: 3, &#x27;metrics&#x27;: 5, &#x27;serving&#x27;: 8}</code> |
| Terminal · final line | <code>[&#x27;metrics&#x27;, &#x27;split&#x27;]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 39-mastery-assessments-and-capstones/01-readiness-and-spaced-review/examples/39-1.py`. [Open the script](examples/39-1.py).

```python
today = 5
due={'split':3,'metrics':5,'serving':8}
print(sorted(k for k,v in due.items() if v<=today))
```

Expected output

```text
['metrics', 'split']
```

<details markdown="1"><summary>Shared project comparison · identity</summary>

**Hand check on the call records.** Compare the two dates and event IDs before removing anything. Preserve both opportunities, keep them together in the split, and score both from their identical inputs.

From the course folder run `python projects/pre-call/course_cases.py identity`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (identity)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `observed_outcomes` = `[0, 1]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    for row in train[2:4]:
        print(row["call_id"], row["customer_id"], row["prior_contacts"],
              row["channel"], row["subscribed_within_7d"])

</details>

<a id="lesson-39-1-part-3"></a>

<p class="lesson-band"><strong>Topic 39.1 / Steps 6–7 · Model and app · Why is explaining identical predictions and different outcomes a good review check?</strong></p>

<a id="lesson-39-1-step-6"></a>

## 6. Show how to apply the concept to a model

Explain why equal input pairs yield equal scores and different observed outcomes. Revisit that distinction after a delay.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-39-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Revisit that distinction after a delay.

Two users can send the same model inputs for separate events. Their identical scores remain valid responses even if their later answers differ.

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

<a id="quiz-39-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `today` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/39-1.md) · [Fresh retry](practice/39-1.md). Move on when you can justify your output on a new case.

- [39.1.1 Show Progress at Each Stage](01-show-progress-at-each-stage.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-39-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Explain why equal input pairs yield equal scores and different observed outcomes. Revisit that distinction after a delay.

**Check your understanding.** Why is explaining identical predictions and different outcomes a good review check?

**Try it.** How would you check next week whether you can still distinguish a blank count from zero?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-39-1)

**You’re ready to continue when you can check whether you can apply a learned distinction after a delay** on the closing exercise and explain how you checked your answer.

**Next unit.** [39.1.1 · Show Progress at Each Stage](01-show-progress-at-each-stage.md#show-progress-at-each-stage). There you will show progress with a small independently checkable task.

<!-- learning-navigation: start 39.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 39 · 2 of 10 in this chapter**
> 📍 Course step 559 of 579 · Current lesson 39.1
>
> **[Next → 39.1.1 Show Progress at Each Stage](01-show-progress-at-each-stage.md#show-progress-at-each-stage)**
>
> [← Previous · 39 Mastery Assessments and Capstones](../README.md#mastery-assessments-and-capstones)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-39-1)
> 🔎 [Open full-size figure](../../assets/figures/39-mastery-assessments-and-capstones/01-readiness-and-spaced-review/figures/39-1.png)

<!-- learning-navigation: end 39.1 bottom -->
