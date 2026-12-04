<!-- node-id: 7; role: chapter -->
# Data cleaning and preprocessing

**By the end of this unit, you can choose how to handle a replay, a missing count and an invalid count.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 7.1 | Topic | [Was the shelf empty or unmeasured?](01-handling-missing-values/README.md#was-the-shelf-empty-or-unmeasured) |
| 7.2 | Topic | [Define one observation before deduplicating](02-removing-duplicates/README.md#define-one-observation-before-deduplicating) |
| 7.3 | Topic | [Normalize units before comparing values](03-fixing-inconsistent-data/README.md#normalize-units-before-comparing-values) |
| 7.4 | Topic | [Handling outliers](04-handling-outliers/README.md#handling-outliers) |
| 7.5 | Topic | [Give each field a contract](05-cleaning-specific-data-types/README.md#give-each-field-a-contract) |
| 7.6 | Topic | [Count the rare class before resampling](06-handling-imbalanced-data/README.md#count-the-rare-class-before-resampling) |

[Companion files, figures and worked solutions](../docs/companion-files/07.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A cleaning rule checks what a value means. A learned replacement is a number calculated from accepted training values. [Revisit 6.2 · Understanding Data Types](../06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it).

<!-- unit-reading-map -->

**In this unit**

[1. Data cleaning and preprocessing](#lesson-7-part-1) · [2. Work it out · Choose how to handle a replay, a missing count and an invalid count](#lesson-7-part-2) · [3. Model and app · Which cleaning action depends on training statistics?](#lesson-7-part-3) · [Practice and answers](#lesson-7-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 1 of 33 in this chapter**
> 📍 Course step 103 of 579 · Current chapter overview 7
>
> **[Next → 7.1 Was the shelf empty or unmeasured?](01-handling-missing-values/README.md#was-the-shelf-empty-or-unmeasured)**
>
> [← Previous · 6.6 Turn a profile into a reproducible question log](../06-exploratory-data-analysis-eda/06-eda-tooling/README.md#turn-a-profile-into-a-reproducible-question-log)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 7 top -->

</details>

<a id="lesson-7-part-1"></a>

<p class="lesson-band"><strong>Chapter 7 / Steps 1–3 · Data cleaning and preprocessing</strong></p>

<a id="lesson-7-step-1"></a>

## 1. Introduction: build intuition

One caller enters zero previous contacts and another leaves the box blank. They have told the service different things.

Two lines repeat earlier events and two more contain invalid values. How do you reconcile the incoming 388 rows?

<a id="lesson-7-step-2"></a>

## 2. What it is and why it matters

Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

**Chapter guide and learning sequence**

> [!NOTE]
> What should a service do when an importer sends a blank, two matching records or an unusual measurement? Use the saved source contract to decide what to keep, flag or quarantine. Begin after the first order example and the training/evaluation split. Work with the raw value, its unit and the time it became available. All introductory examples use tiny synthetic inputs.

- [7.1 Handling Missing Values](01-handling-missing-values/README.md)
- [7.2 Removing Duplicates](02-removing-duplicates/README.md)
- [7.3 Fixing Inconsistent Data](03-fixing-inconsistent-data/README.md)
- [7.4 Handling Outliers](04-handling-outliers/README.md)
- [7.5 Cleaning Specific Data Types](05-cleaning-specific-data-types/README.md)
- [7.6 Handling Imbalanced Data](06-handling-imbalanced-data/README.md)

After the topic quizzes, [run the order and stock cleaning project](../40-clean-your-first-dataset/README.md). Use its later file to show the stored replacement remains unchanged. [Sources and scope review](review.md) · [Home](../README.md)

<a id="lesson-7-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Apply fixed domain checks as soon as the field is understood. Learn numerical replacements from the training records after splitting.

Apply deterministic intake rules before fitting preprocessing. Preserve the source rows and the reasons for any rejection.

Handle each defect according to the field contract before learning any replacement from data.

Clean the raw event stream before allocating accepted customers to cohorts. Including a replay would give that outcome extra weight during fitting or evaluation.

<a id="lesson-7-part-2"></a>

<p class="lesson-band"><strong>Chapter 7 / Steps 4–5 · Work it out · Choose how to handle a replay, a missing count and an invalid count</strong></p>

<a id="lesson-7-step-4"></a>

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

<a id="lesson-7-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Would dropping every imperfect row fix all three?

**Worked reasoning.** A replay needs deduplication, a permitted blank can be retained, and an impossible count needs its own recorded disposition.

**Work it through on paper.** Account for 384 accepted rows, two replayed deliveries and two quarantined rows. The total is 388. An accepted row can still have an unknown contact count.

**Manual calculation or check.** Keep one copy of the replay. Put the unparseable date and negative count in the rejection report. Reconcile all 388 source rows as 384 accepted + 2 replays + 2 rejected.

From the course folder run `python projects/pre-call/course_cases.py intake`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (intake)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `disposition` = `{"accepted": 384, "duplicate": 2, "quarantine": 2}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from collections import Counter
    from contract import clean
    from orientation import read_calls
    accepted, audit, rejected = clean(read_calls())
    print(len(accepted), Counter(row["status"] for row in audit), len(rejected))

<a id="lesson-7-part-3"></a>

<p class="lesson-band"><strong>Chapter 7 / Steps 6–7 · Model and app · Which cleaning action depends on training statistics?</strong></p>

<a id="lesson-7-step-6"></a>

## 6. Show how to apply the concept to a model

Clean the raw event stream before allocating accepted customers to cohorts. Including a replay would give that outcome extra weight during fitting or evaluation.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-step-7"></a>

## 7. Show the complete client-application-to-model flow

Handle each defect according to the field contract before learning any replacement from data.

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

<a id="lesson-7-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Handle each defect according to the field contract before learning any replacement from data.

**Check your understanding.** Which cleaning action depends on training statistics?

**Try it.** An incoming file contains a replay, a blank count and a negative count. Which can still reach preprocessing?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-7)

**You’re ready to continue when you can choose how to handle a replay, a missing count and an invalid count** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.1 · Handling Missing Values](01-handling-missing-values/README.md#was-the-shelf-empty-or-unmeasured). There you will preserve the distinction between an unknown count and a measured zero.

<!-- learning-navigation: start 7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 1 of 33 in this chapter**
> 📍 Course step 103 of 579 · Current chapter overview 7
>
> **[Next → 7.1 Was the shelf empty or unmeasured?](01-handling-missing-values/README.md#was-the-shelf-empty-or-unmeasured)**
>
> [← Previous · 6.6 Turn a profile into a reproducible question log](../06-exploratory-data-analysis-eda/06-eda-tooling/README.md#turn-a-profile-into-a-reproducible-question-log)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 7 bottom -->
