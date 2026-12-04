<!-- node-id: 7.2.1; role: section -->
# Prove replay safety

**By the end of this unit, you can remove one replay of an event while retaining distinct opportunities.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.2 Removing Duplicates](README.md#define-one-observation-before-deduplicating) → 7.2.1 Exact Duplicates

**Build on the parent lesson.** [7.2 · Removing Duplicates](README.md#define-one-observation-before-deduplicating) introduces how to decide whether two similar records represent one event or two.

**Before you start.** A cleaning rule checks what a value means. A learned replacement is a number calculated from accepted training values. [Revisit 6.2 · Understanding Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it).

<!-- unit-reading-map -->

**In this unit**

[1. Prove replay safety](#lesson-7-2-1-part-1) · [2. Work it out · Remove one replay of an event while retaining distinct opportunities](#lesson-7-2-1-part-2) · [3. Model and app · What would happen if an exact replay entered training twice?](#lesson-7-2-1-part-3) · [Practice and answers](#lesson-7-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 11 of 33 in this chapter**
> 📍 Course step 113 of 579 · Current lesson 7.2.1
>
> **[Next → 7.2.2 Use a similarity match as a review candidate](02-near-duplicates.md#use-a-similarity-match-as-a-review-candidate)**
>
> [← Previous · 7.2 Define one observation before deduplicating](README.md#define-one-observation-before-deduplicating)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-2-1)

<!-- learning-navigation: end 7.2.1 top -->

</details>

<a id="lesson-7-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 7.2.1 / Steps 1–3 · Prove replay safety</strong></p>

<a id="lesson-7-2-1-step-1"></a>

## 1. Introduction: build intuition

What would happen if an exact replay entered training twice?

Require a repeated identical event to have the same net effect as processing it once.

<a id="lesson-7-2-1-step-2"></a>

## 2. What it is and why it matters

An importer tracks event ID and payload. The same record can arrive twice after a network retry. A second run over the same file must leave the canonical set unchanged. A conflicting payload for the same ID requires source review or a versioned correction policy.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Apply fixed domain checks as soon as the field is understood. Learn numerical replacements from the training records after splitting.

Test replay safety when a source can resend a file or retry a delivery.

<a id="lesson-7-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 7.2.1 / Steps 4–5 · Work it out · Remove one replay of an event while retaining distinct opportunities</strong></p>

<a id="lesson-7-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| malformed-1 | yesterday | blank | phone | 2025-01-11 |
| malformed-2 | 2025-01-01 | -3 | phone | 2025-01-11 |

The first event appears twice with the same ID. The last two records violate different field rules.

![The audit reconciles all incoming records](../../assets/figures/pre-call/intake.png)

*The audit reconciles all incoming records.*

<a id="lesson-7-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Copy a call row without changing its event ID or contents. Use this case to remove one replay of an event while retaining distinct opportunities.

**Worked reasoning.** Counting both deliveries would count one opportunity twice. Keep one accepted event and record the replay.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.2.1.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>[(&#x27;P1&#x27;, 2), (&#x27;P2&#x27;, 2)]</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

![First load: P1,P2; Replay: P1; Final: P1,P2](../../assets/figures/07-data-cleaning-and-preprocessing/02-removing-duplicates/figures/7-2-1.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/02-removing-duplicates/examples/7-2-1.py`. [Open the script](examples/7-2-1.py).

```python
first = {('P1',2),('P2',2)}
replay = {('P1',2)}
print(sorted(first | replay))
print(len(first | replay)==len(first))
```

Expected output

```text
[('P1', 2), ('P2', 2)]
True
```

<details markdown="1"><summary>Shared project comparison · intake</summary>

**Hand check on the call records.** Keep one copy of the replay. Put the unparseable date and negative count in the rejection report. Reconcile all 388 source rows as 384 accepted + 2 replays + 2 rejected.

From the course folder run `python projects/pre-call/course_cases.py intake`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (intake)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `disposition` = `{"accepted": 384, "duplicate": 2, "quarantine": 2}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from collections import Counter
    from contract import clean
    from orientation import read_calls
    accepted, audit, rejected = clean(read_calls())
    print(len(accepted), Counter(row["status"] for row in audit), len(rejected))

</details>

<a id="lesson-7-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 7.2.1 / Steps 6–7 · Model and app · What would happen if an exact replay entered training twice?</strong></p>

<a id="lesson-7-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

Its outcome would receive extra weight. The recorded duplicate disposition prevents that.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Require a repeated identical event to have the same net effect as processing it once.

The form submits one new opportunity. Offline deduplication uses event IDs in the source file; the scoring form needs only its two inputs.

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

<a id="quiz-7-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Load P3 twice with identical quantity and P4 once. How many accepted IDs and replay notices?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-2-1.md) · [Fresh retry](practice/7-2-1.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-7-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Require a repeated identical event to have the same net effect as processing it once.

**Check your understanding.** What would happen if an exact replay entered training twice?

**Try it.** Ingest the same valid call twice. What should the accepted-event count and the audit show?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-2-1)

**You’re ready to continue when you can remove one replay of an event while retaining distinct opportunities** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.2.2 · Near-Duplicates](02-near-duplicates.md#use-a-similarity-match-as-a-review-candidate). There you will investigate a possible near-duplicate before combining records.

<!-- learning-navigation: start 7.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 11 of 33 in this chapter**
> 📍 Course step 113 of 579 · Current lesson 7.2.1
>
> **[Next → 7.2.2 Use a similarity match as a review candidate](02-near-duplicates.md#use-a-similarity-match-as-a-review-candidate)**
>
> [← Previous · 7.2 Define one observation before deduplicating](README.md#define-one-observation-before-deduplicating)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-2-1)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/02-removing-duplicates/figures/7-2-1.png)

<!-- learning-navigation: end 7.2.1 bottom -->
