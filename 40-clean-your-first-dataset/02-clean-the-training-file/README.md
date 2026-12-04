<!-- node-id: 40.2; role: topic -->
# Clean the training file

**By the end of this unit, you can separate fixed cleaning rules from quantities learned on training records.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [40 Clean Your First Dataset](../README.md#clean-your-first-dataset) → 40.2 Clean the Training File

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 40.2.1 | Section | [Agree on rules for text counts and duplicates](01-agree-on-rules-for-text-counts-and-duplicates.md#agree-on-rules-for-text-counts-and-duplicates) |
| 40.2.2 | Section | [Learn a replacement for a blank count](02-learn-a-replacement-for-a-blank-count.md#learn-a-replacement-for-a-blank-count) |

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule)

**Build on the parent lesson.** [40 · Clean Your First Dataset](../README.md#clean-your-first-dataset) introduces how to account for every input record when cleaning a messy dataset.

**Before you start.** Raw records are the values as delivered. A cleaning contract records what to accept, transform or quarantine and any replacements learned from training. [Revisit 7.1.1 · Identifying Missing Values](../../07-data-cleaning-and-preprocessing/01-handling-missing-values/01-identifying-missing-values.md#which-tokens-carry-missing-information).

<!-- unit-reading-map -->

**In this unit**

[1. Clean the training file](#lesson-40-2-part-1) · [2. Work it out · Separate fixed cleaning rules from quantities learned on training records](#lesson-40-2-part-2) · [3. Model and app · When should the missing-count replacement be learned?](#lesson-40-2-part-3) · [Practice and answers](#lesson-40-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 40.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 4 of 12 in this chapter**
> 📍 Course step 571 of 579 · Current lesson 40.2
>
> **[Next → 40.2.1 Agree on rules for text counts and duplicates](01-agree-on-rules-for-text-counts-and-duplicates.md#agree-on-rules-for-text-counts-and-duplicates)**
>
> [← Previous · 40.1.1 See what each row represents](../01-read-the-raw-order-files/01-see-what-each-row-represents.md#see-what-each-row-represents)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-40.2)

<!-- learning-navigation: end 40.2 top -->

</details>

<a id="lesson-40-2-part-1"></a>

<p class="lesson-band"><strong>Topic 40.2 / Steps 1–3 · Clean the training file</strong></p>

<a id="lesson-40-2-step-1"></a>

## 1. Introduction: build intuition

When should the missing-count replacement be learned?

Use explicit field rules first and then learn replacements on training rows.

<a id="lesson-40-2-step-2"></a>

## 2. What it is and why it matters

What decision should you make about these records?

Account for every report. Keep five usable orders, record one exact duplicate and quarantine one invalid count. Quarantine means putting a row aside for investigation. Five plus one plus one equals seven.

**In the shared project.** A duplicate is another delivery of the same event. A rejected record fails a stated rule. An unknown value can still be valid. A cleaning report should let you trace each incoming row to its outcome.

<a id="lesson-40-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Preserve a raw copy and an audit trail. Reuse learned quantities on later records unless intentionally training a new version.

Fit data-dependent cleaning values only after deterministic validation of the training file.

<a id="lesson-40-2-part-2"></a>

<p class="lesson-band"><strong>Topic 40.2 / Steps 4–5 · Work it out · Separate fixed cleaning rules from quantities learned on training records</strong></p>

<a id="lesson-40-2-step-4"></a>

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

![Clean the training file. Clean orders equals 5; Exact duplicate equals 1; Invalid count equals 1.](../../assets/figures/40-clean-your-first-dataset/02-clean-the-training-file/figures/40.2.png)

Read each labeled card separately. The printed values describe the worked records; the card sizes do not encode quantities. Keep missingness and flags distinct from recorded item counts.

<a id="lesson-40-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A negative-count rejection follows a fixed rule. Use this case to separate fixed cleaning rules from quantities learned on training records.

**Worked reasoning.** A median replacement depends on the accepted training data. Save that learned number for later records.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 40.2.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · final line | <code>7</code> |

</details>

**Run the miniature calculation.**

## Run the matching example

Work in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.

```python
print(5 + 1 + 1)
```

```powershell
python examples/cleaning/40.2.py
```

Expected output

```text
7
```

Square brackets select a field or list position. Quotes mark text. print shows a value. Imports make named Python tools available. A with block closes the opened file when its indented lines finish. If Python cannot find a file, check that your working folder contains data/cleaning and rerun the exact command.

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

<a id="lesson-40-2-part-3"></a>

<p class="lesson-band"><strong>Topic 40.2 / Steps 6–7 · Model and app · When should the missing-count replacement be learned?</strong></p>

<a id="lesson-40-2-step-6"></a>

## 6. Show how to apply the concept to a model

Use explicit field rules first and then learn replacements on training rows. Mixing the order can distort the median.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-40-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Mixing the order can distort the median.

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

<a id="quiz-40.2"></a>
**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A batch has 8 reports, 1 exact duplicate and 2 invalid reports. Calculate the accepted count and explain where the other reports went.

Attempt this before opening the answer. Show the result and explain the decision in one sentence.

<details><summary><strong>Optional hint</strong></summary>

Trace each raw row once. Decide its status before calculating a replacement.

</details>

[Worked answer](solutions/40.2.md) · [Fresh retry](practice/40.2.md)

You are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.

Sources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record](../../docs/cleaning-sources.md).

## Sections

- [40.2.1](01-agree-on-rules-for-text-counts-and-duplicates.md)
- [40.2.2](02-learn-a-replacement-for-a-blank-count.md)

<a id="lesson-40-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Use explicit field rules first and then learn replacements on training rows. Mixing the order can distort the median.

**Check your understanding.** When should the missing-count replacement be learned?

**Try it.** Which training-cleaning decisions need to be recorded for reuse on later stock records?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-40-2)

**You’re ready to continue when you can separate fixed cleaning rules from quantities learned on training records** on the closing exercise and explain how you checked your answer.

**Next unit.** [40.2.1 · Agree on Rules for Text, Counts, and Duplicates](01-agree-on-rules-for-text-counts-and-duplicates.md#agree-on-rules-for-text-counts-and-duplicates). There you will assign a disposition to a malformed count, an empty count and a replay.

<!-- learning-navigation: start 40.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 4 of 12 in this chapter**
> 📍 Course step 571 of 579 · Current lesson 40.2
>
> **[Next → 40.2.1 Agree on rules for text counts and duplicates](01-agree-on-rules-for-text-counts-and-duplicates.md#agree-on-rules-for-text-counts-and-duplicates)**
>
> [← Previous · 40.1.1 See what each row represents](../01-read-the-raw-order-files/01-see-what-each-row-represents.md#see-what-each-row-represents)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-40.2)
> 🔎 [Open full-size figure](../../assets/figures/40-clean-your-first-dataset/02-clean-the-training-file/figures/40.2.png)

<!-- learning-navigation: end 40.2 bottom -->
