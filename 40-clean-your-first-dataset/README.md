<!-- node-id: 40; role: chapter -->
# Clean your first dataset

**By the end of this unit, you can account for every input record when cleaning a messy dataset.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 40.1 | Topic | [Read the raw order files](01-read-the-raw-order-files/README.md#read-the-raw-order-files) |
| 40.2 | Topic | [Clean the training file](02-clean-the-training-file/README.md#clean-the-training-file) |
| 40.3 | Topic | [Use the same rules on later orders](03-use-the-same-rules-on-later-orders/README.md#use-the-same-rules-on-later-orders) |
| 40.4 | Topic | [Try one without copying the walkthrough](04-try-one-without-copying-the-walkthrough/README.md#try-one-without-copying-the-walkthrough) |

[Companion files, figures and worked solutions](../docs/companion-files/40.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** Raw records are the values as delivered. A cleaning contract records what to accept, transform or quarantine and any replacements learned from training. [Revisit 7.1.1 · Identifying Missing Values](../07-data-cleaning-and-preprocessing/01-handling-missing-values/01-identifying-missing-values.md#which-tokens-carry-missing-information).

<!-- unit-reading-map -->

**In this unit**

[1. Clean your first dataset](#lesson-40-part-1) · [2. Work it out · Account for every input record when cleaning a messy dataset](#lesson-40-part-2) · [3. Model and app · How can you demonstrate that every raw record was accounted for?](#lesson-40-part-3) · [Practice and answers](#lesson-40-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 40 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 40 · 1 of 12 in this chapter**
> 📍 Course step 568 of 579 · Current chapter overview 40
>
> **[Next → 40.1 Read the raw order files](01-read-the-raw-order-files/README.md#read-the-raw-order-files)**
>
> [← Previous · 39.4.1 Demonstrate Transfer in a Chosen Domain](../39-mastery-assessments-and-capstones/04-specialization-projects/01-demonstrate-transfer-in-a-chosen-domain.md#demonstrate-transfer-in-a-chosen-domain)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 40 top -->

</details>

<a id="lesson-40-part-1"></a>

<p class="lesson-band"><strong>Chapter 40 / Steps 1–3 · Clean your first dataset</strong></p>

<a id="lesson-40-step-1"></a>

## 1. Introduction: build intuition

At the end of the raw file you find four suspicious rows. Some repeat earlier events and some are impossible. They need different treatment.

Could removing every row with an empty count pass a check that looks only for invalid text?

<a id="lesson-40-step-2"></a>

## 2. What it is and why it matters

A duplicate is another delivery of the same event. A rejected record fails a stated rule. An unknown value can still be valid. A cleaning report should let you trace each incoming row to its outcome.

**Chapter guide and learning sequence**

[Home](../README.md)

Prerequisites are the first Python run, reading a row and keeping later evaluation records separate. Allow two hours. You will account for every report, save a training replacement, and reuse it on stock data.

- [Read the raw order files](01-read-the-raw-order-files/README.md)
- [Clean the training file](02-clean-the-training-file/README.md)
- [Use the same rules on later orders](03-use-the-same-rules-on-later-orders/README.md)
- [Try one without copying the walkthrough](04-try-one-without-copying-the-walkthrough/README.md)

Complete the stock quiz and explain where every row went before proceeding.

[Current gap audit](evidence/gap-audit.md) ? [Executable audit](verify.py)

<a id="lesson-40-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Preserve a raw copy and an audit trail. Reuse learned quantities on later records unless intentionally training a new version.

Use the cleaning workflow when every accepted, repeated or invalid source row must be accounted for.

Treat cleaning as an accounting exercise.

Clean the raw event stream before allocating accepted customers to cohorts. Including a replay would give that outcome extra weight during fitting or evaluation.

<a id="lesson-40-part-2"></a>

<p class="lesson-band"><strong>Chapter 40 / Steps 4–5 · Work it out · Account for every input record when cleaning a messy dataset</strong></p>

<a id="lesson-40-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| malformed-1 | yesterday | blank | phone | 2025-01-11 |
| malformed-2 | 2025-01-01 | -3 | phone | 2025-01-11 |

The first event appears twice with the same ID. The last two records violate different field rules.

![The audit reconciles all incoming records](../assets/figures/pre-call/intake.png)

*The audit reconciles all incoming records.*

<a id="lesson-40-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** In a small example with six inputs, four accepted, one replay and one invalid record account for all six. Use this case to account for every input record when cleaning a messy dataset.

**Worked reasoning.** Apply the same reconciliation to the full file.

**Work it through on paper.** It could, while silently discarding valid unknowns. Reconcile accepted, duplicate and quarantined counts against all 388 source rows, then inspect how the fitted replacement handles an accepted blank.

**Manual calculation or check.** Keep one copy of the replay. Put the unparseable date and negative count in the rejection report. Reconcile all 388 source rows as 384 accepted + 2 replays + 2 rejected.

From the course folder run `python projects/pre-call/course_cases.py intake`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (intake)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `disposition` = `{"accepted": 384, "duplicate": 2, "quarantine": 2}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from collections import Counter
    from contract import clean
    from orientation import read_calls
    accepted, audit, rejected = clean(read_calls())
    print(len(accepted), Counter(row["status"] for row in audit), len(rejected))

<a id="lesson-40-part-3"></a>

<p class="lesson-band"><strong>Chapter 40 / Steps 6–7 · Model and app · How can you demonstrate that every raw record was accounted for?</strong></p>

<a id="lesson-40-step-6"></a>

## 6. Show how to apply the concept to a model

Clean the raw event stream before allocating accepted customers to cohorts. Including a replay would give that outcome extra weight during fitting or evaluation.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-40-step-7"></a>

## 7. Show the complete client-application-to-model flow

Each incoming record needs a destination that a learner can trace.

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

The client displays **29.5%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-40-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Treat cleaning as an accounting exercise. Each incoming record needs a destination that a learner can trace.

**Check your understanding.** How can you demonstrate that every raw record was accounted for?

**Try it.** The importer reads 388 raw rows, retaining 384, flagging two replays and quarantining two invalid records. What does reconciliation establish?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-40)

**You’re ready to continue when you can account for every input record when cleaning a messy dataset** on the closing exercise and explain how you checked your answer.

**Next unit.** [40.1 · Read the Raw Order Files](01-read-the-raw-order-files/README.md#read-the-raw-order-files). There you will read a raw order table without changing its identifiers or missing values.

<!-- learning-navigation: start 40 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 40 · 1 of 12 in this chapter**
> 📍 Course step 568 of 579 · Current chapter overview 40
>
> **[Next → 40.1 Read the raw order files](01-read-the-raw-order-files/README.md#read-the-raw-order-files)**
>
> [← Previous · 39.4.1 Demonstrate Transfer in a Chosen Domain](../39-mastery-assessments-and-capstones/04-specialization-projects/01-demonstrate-transfer-in-a-chosen-domain.md#demonstrate-transfer-in-a-chosen-domain)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-40) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 40 bottom -->
