<!-- node-id: 39.3.2; role: section -->
# Local Production and Monitoring

**By the end of this unit, you can demonstrate detection and recovery from a simulated service failure.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [39 Mastery Assessments and Capstones](../README.md#mastery-assessments-and-capstones) → [39.3 Required Capstones](README.md#required-capstones) → 39.3.2 Local Production and Monitoring

**Build on the parent lesson.** [39.3 · Required Capstones](README.md#required-capstones) introduces how to assemble capstone evidence for both predictive quality and service behavior.

**Before you start.** A capstone brings earlier skills together. A reviewer needs a record that links a claim to the exact input, procedure and observable result. [Revisit 31.5.1 · Document Portfolio Evidence](../../31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/01-document-portfolio-evidence.md#document-portfolio-evidence).

<!-- unit-reading-map -->

**In this unit**

[1. Local Production and Monitoring](#lesson-39-3-2-part-1) · [2. Work it out · Demonstrate detection and recovery from a simulated service failure](#lesson-39-3-2-part-2) · [3. Model and app · Which fields make it possible to review the error of a past prediction?](#lesson-39-3-2-part-3) · [Practice and answers](#lesson-39-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 39.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 39 · 8 of 10 in this chapter**
> 📍 Course step 565 of 579 · Current lesson 39.3.2
>
> **[Next → 39.4 Specialization Projects](../04-specialization-projects/README.md#specialization-projects)**
>
> [← Previous · 39.3.1 Classical ML and Decision-Making](01-classical-ml-and-decision-making.md#classical-ml-and-decision-making)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-39-3-2)

<!-- learning-navigation: end 39.3.2 top -->

</details>

<a id="lesson-39-3-2-part-1"></a>

<p class="lesson-band"><strong>Section 39.3.2 / Steps 1–3 · Local Production and Monitoring</strong></p>

<a id="lesson-39-3-2-step-1"></a>

## 1. Introduction: build intuition

Record the failing probe and alert, then restore the approved version and replay the same probe. How many predictions have observable outcomes yet?

Reconstruct a production-style monitoring record using a prediction time, model version and later outcome.

<a id="lesson-39-3-2-step-2"></a>

## 2. What it is and why it matters

Delayed labels must be joined by stable prediction ID with an as-of cutoff. Counting unmatched rows as incorrect confounds lag with model quality. Report both outcome coverage and performance on eligible rows.

**In the shared project.** A capstone combines previously learned skills in one project. Evidence of mastery includes a manual calculation, a working program, a check on new input and an account of the result's limits.

<a id="lesson-39-3-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the capstone to demonstrate transfer to a fresh case. If the check fails, revisit the specific skill it exposed before increasing the project scope.

Test one valid request, one failure and a verified recovery in a local serving capstone.

<a id="lesson-39-3-2-part-2"></a>

<p class="lesson-band"><strong>Section 39.3.2 / Steps 4–5 · Work it out · Demonstrate detection and recovery from a simulated service failure</strong></p>

<a id="lesson-39-3-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

**Miniature example.**

![cutoff = 4 gives 2 of 4.](../../assets/figures/39-mastery-assessments-and-capstones/03-required-capstones/figures/39-3-2.png)

Follow the input into the calculation. In the operational project rerun the batch and show why duplicate predictions do not inflate coverage.

<a id="lesson-39-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Record the failing probe and alert, then restore the approved version and replay the same probe. Use this case to demonstrate detection and recovery from a simulated service failure.

**Worked reasoning.** A clear error followed by the expected result demonstrates both stages.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 39.3.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>cutoff</code> | <code>4</code> |
| Line 2 · <code>label_day</code> | <code>[2, 4, 7, None]</code> |
| Terminal · final line | <code>2 of 4</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 39-mastery-assessments-and-capstones/03-required-capstones/examples/39-3-2.py`. [Open the script](examples/39-3-2.py).

```python
cutoff = 4
label_day=[2,4,7,None]
print(sum(d is not None and d<=cutoff for d in label_day),'of',len(label_day))
```

Expected output

```text
2 of 4
```

<details markdown="1"><summary>Shared project comparison · timing</summary>

**Hand check on the call records.** Start at January 1. Its seven-day outcome is recorded on January 11. At prediction time pass only earlier contact count and planned channel, then join the eventual answer using the event ID.

From the course folder run `python projects/pre-call/course_cases.py timing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `outcome_available_after_days` = `10`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from datetime import datetime
    row = train[0]
    start = datetime.fromisoformat(row["prediction_time_utc"])
    available = datetime.fromisoformat(row["label_available_at_utc"])
    print((available - start).days)

</details>

<a id="lesson-39-3-2-part-3"></a>

<p class="lesson-band"><strong>Section 39.3.2 / Steps 6–7 · Model and app · Which fields make it possible to review the error of a past prediction?</strong></p>

<a id="lesson-39-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

Reconstruct a production-style monitoring record using a prediction time, model version and later outcome. The local demo exercises only part of that workflow.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-39-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

The local demo exercises only part of that workflow.

Submit the request before contact begins. The browser has no field for eventual duration or subscription, and the backend rejects extra fields.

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

<a id="quiz-39-3-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `cutoff` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/39-3-2.md) · [Fresh retry](practice/39-3-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-39-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Reconstruct a production-style monitoring record using a prediction time, model version and later outcome. The local demo exercises only part of that workflow.

**Check your understanding.** Which fields make it possible to review the error of a past prediction?

**Try it.** After a simulated service outage, what would demonstrate that monitoring and recovery worked?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-39-3-2)

**You’re ready to continue when you can demonstrate detection and recovery from a simulated service failure** on the closing exercise and explain how you checked your answer.

**Next unit.** [39.4 · Specialization Projects](../04-specialization-projects/README.md#specialization-projects). There you will identify what changes and what stays comparable in a domain capstone.

<!-- learning-navigation: start 39.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 39 · 8 of 10 in this chapter**
> 📍 Course step 565 of 579 · Current lesson 39.3.2
>
> **[Next → 39.4 Specialization Projects](../04-specialization-projects/README.md#specialization-projects)**
>
> [← Previous · 39.3.1 Classical ML and Decision-Making](01-classical-ml-and-decision-making.md#classical-ml-and-decision-making)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-39-3-2)
> 🔎 [Open full-size figure](../../assets/figures/39-mastery-assessments-and-capstones/03-required-capstones/figures/39-3-2.png)

<!-- learning-navigation: end 39.3.2 bottom -->
