<!-- node-id: 40.3; role: topic -->
# Use the same rules on later orders
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [40 Clean Your First Dataset](../README.md#clean-your-first-dataset) → 40.3 Use the Same Rules on Later Orders

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 40.3.1 | Section | [Apply the saved contract without fitting again](01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again) |
| 40.3.2 | Section | [Run and check one complete cleaning job](02-run-and-check-one-complete-cleaning-job.md#run-and-check-one-complete-cleaning-job) |
| 40.3.3 | Section | [Check what an importer changes](03-check-what-an-importer-changes.md#check-what-an-importer-changes) |

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule)

<!-- unit-reading-map -->

**In this unit**

[1. Use the same rules on later orders](#lesson-40-3-part-1) · [2. Use the same rules on later orders](#lesson-40-3-part-2) · [3. How can two probes test whether the fitted rules survived reuse?](#lesson-40-3-part-3) · [Practice and answers](#lesson-40-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 40.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 7 of 12 in this chapter**
> 📍 Course step 574 of 579 · Current lesson 40.3
>
> **[Next → 40.3.1 Apply the saved contract without fitting again](01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)**
>
> [← Previous · 40.2.2 Learn a replacement for a blank count](../02-clean-the-training-file/02-learn-a-replacement-for-a-blank-count.md#learn-a-replacement-for-a-blank-count)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.3)

<!-- learning-navigation: end 40.3 top -->

</details>

<a id="lesson-40-3-part-1"></a>

<p class="lesson-band"><strong>Topic 40.3 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-40-3-step-1"></a>

## 1. Introduction: build intuition

How can two probes test whether the fitted rules survived reuse?

Later inputs must pass through the same fitted rules in the same order. In the worked program, start with <code>replacement</code> at <code>4</code>. Follow that value to the result in step 5.

<a id="lesson-40-3-step-2"></a>

## 2. What it is and why it matters

What decision should you make about these records?

B001 records 100 items. Keep it and flag its size for source review. B002 has a blank count and service Drone. Fill its count with 4, encode its service as unknown, and preserve Drone in the audit. B003 has negative one and goes to quarantine. Two accepted plus one quarantined equals three.

**In the shared project.** A duplicate is another delivery of the same event. A rejected record fails a stated rule. An unknown value can still be valid. A cleaning report should let you trace each incoming row to its outcome.

<a id="lesson-40-3-step-3"></a>

## 3. When and where to use it

Reuse the declared training contract when a new order file arrives.

<a id="lesson-40-3-part-2"></a>

<p class="lesson-band"><strong>Topic 40.3 / Steps 4–5 · Use the same rules on later orders</strong></p>

<a id="lesson-40-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![B001 retains item count: 100 with Boolean high-count flag: True. B002 receives the saved replacement count: 4.](../../assets/figures/40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/figures/40.3.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

<a id="lesson-40-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 40.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>replacement</code> | <code>4</code> |
| Line 2 · <code>later</code> | <code>[100, None]</code> |
| Line 3 · <code>filled</code> | <code>[100, 4]</code> |
| Terminal · final line | <code>[100, 4]</code> |

**Run the miniature calculation.**

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
replacement = 4
later = [100, None]
filled = [replacement if count is None else count for count in later]
print(filled)
```

```powershell
python examples/cleaning/40.3.py
```

Expected output

```text
[100, 4]
```

Square brackets select a field or list position. Quotes mark text. print shows a value. Imports make named Python tools available. A with block closes the opened file when its indented lines finish. If Python cannot find a file, check that your working folder contains data/cleaning and rerun the exact command.

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-40-3-part-3"></a>

<p class="lesson-band"><strong>Topic 40.3 / Steps 6–7 · How can two probes test whether the fitted rules survived reuse?</strong></p>

<a id="lesson-40-3-step-6"></a>

## 6. Show how to apply the concept to a model

Later inputs must pass through the same fitted rules in the same order. Test one missing count and one unfamiliar channel.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-40-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Test one missing count and one unfamiliar channel.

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

<a id="quiz-40.3"></a>
## Practical quiz

> [!TIP]
> A later batch has count 80 and one blank. Training replacement is 6. Show both cleaned counts and name the high-count flag.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.3.md) · [Fresh retry](practice/40.3.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).

## Sections

- [40.3.1](01-apply-the-saved-contract-without-fitting-again.md)
- [40.3.2](02-run-and-check-one-complete-cleaning-job.md)
- [40.3.3](03-check-what-an-importer-changes.md)

<a id="lesson-40-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Later inputs must pass through the same fitted rules in the same order. Test one missing count and one unfamiliar channel.

**Check your understanding.** How can two probes test whether the fitted rules survived reuse?

**Try it.** A later stock quantity is greater than every training quantity but is a valid count. What should a reusable cleaning contract distinguish?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-40-3)

**Continue.** [40.3.1 · Apply the saved contract without fitting again](01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again). Apply the saved email and phone mapping to an unseen channel. Keep the all-zero representation and report the unfamiliar value.

<!-- learning-navigation: start 40.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 7 of 12 in this chapter**
> 📍 Course step 574 of 579 · Current lesson 40.3
>
> **[Next → 40.3.1 Apply the saved contract without fitting again](01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)**
>
> [← Previous · 40.2.2 Learn a replacement for a blank count](../02-clean-the-training-file/02-learn-a-replacement-for-a-blank-count.md#learn-a-replacement-for-a-blank-count)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.3)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/figures/40.3.png)

<!-- learning-navigation: end 40.3 bottom -->
