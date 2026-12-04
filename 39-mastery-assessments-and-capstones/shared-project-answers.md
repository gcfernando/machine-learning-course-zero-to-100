# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-39"></a>

## 39 · Mastery Assessments and Capstones

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What should a new reader be able to do with a completed capstone? | A capstone reader should be able to recreate a result, explain it and challenge it with a fresh request. |
| Practice | A learner submits a screenshot but no request or model version. What minimal evidence would let you check mastery of the application flow? | Ask for the raw request, saved release, resulting response and an explanation of validation, preprocessing and display. Replaying a fresh case checks transfer. |

**Project check.** The output includes `same_result` = `true`.

[Return to the lesson](README.md#mastery-assessments-and-capstones)

<a id="answer-39-1"></a>

## 39.1 · Readiness and Spaced Review

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why is explaining identical predictions and different outcomes a good review check? | Explain why equal input pairs yield equal scores and different observed outcomes. Revisit that distinction after a delay. |
| Practice | How would you check next week whether you can still distinguish a blank count from zero? | Predict both raw requests and their preprocessing behavior before opening the solution, then run them and explain any discrepancy. |

**Project check.** The output includes `observed_outcomes` = `[0, 1]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-readiness-and-spaced-review/solutions/39-1.md).

[Return to the lesson](01-readiness-and-spaced-review/README.md#readiness-and-spaced-review)

<a id="answer-39-1-1"></a>

## 39.1.1 · Show Progress at Each Stage

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which observable result shows more learning than a count of pages visited? | Track progress using a reproducible result and a fresh probe rather than counting pages opened. |
| Practice | You can run the call demo but cannot trace how 0.33 becomes 33%. Which checkpoint evidence would show progress? | Write the manual conversion, identify the response field and client formatting step, then repeat with a different probability without copying. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-readiness-and-spaced-review/solutions/39-1-1.md).

[Return to the lesson](01-readiness-and-spaced-review/01-show-progress-at-each-stage.md#show-progress-at-each-stage)

<a id="answer-39-2"></a>

## 39.2 · Reference Lessons

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can a slide or lesson connect a probability with a real request and action? | Show a concrete request, convert its probability to a percentage and explain the role of the threshold. |
| Practice | What feature of the sample lesson would tell you its out-of-range exercise tests the intended concept? | The practice uses a new raw input, retains the same fitted bounds, and asks for both its transformed value and the application’s response to it. |

**Project check.** The output includes `p` = `0.330067`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-reference-lessons/solutions/39-2.md).

[Return to the lesson](02-reference-lessons/README.md#reference-lessons)

<a id="answer-39-2-1"></a>

## 39.2.1 · Demonstrate Intuition, Manual Work, Code and Transfer

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How would you demonstrate manual reasoning, code and transfer using a missing count? | Predict a blank count's replacement by hand, run the saved scorer and transfer the rule to a different known input. |
| Practice | Demonstrate transfer for the saved min–max range 0 to 5 using a constructed count of 8. | Explain the ruler, calculate (8 − 0)/(5 − 0) = 1.6, check the unchanged fitted endpoints and distinguish the alternative transform from the deployed subscription model. |

**Project check.** The output includes `stored_replacement` = `3.0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-reference-lessons/solutions/39-2-1.md).

[Return to the lesson](02-reference-lessons/01-demonstrate-intuition-manual-work-code-and-transfer.md#demonstrate-intuition-manual-work-code-and-transfer)

<a id="answer-39-3"></a>

## 39.3 · Required Capstones

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can a carefully reported negative comparison count as a successful capstone? | A capstone can earn credit for reporting that a strong-looking model lost to the baseline on the chosen metric. |
| Practice | Which two capstone artifacts let a reviewer evaluate both model quality and service behavior? | Provide frozen-model evaluation on held-out customers and an end-to-end request/response replay including a failure case. Each supports a different claim. |

**Project check.** The output includes `model_brier` = `0.215159`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-required-capstones/solutions/39-3.md).

[Return to the lesson](03-required-capstones/README.md#required-capstones)

<a id="answer-39-3-1"></a>

## 39.3.1 · Classical ML and Decision-Making

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why report utility and probability error separately? | Utility combines actions and costs, while Brier error uses the full probability. Two forecasts can fall above the same cutoff yet be different distances from the actual outcome. |
| Practice | The model has better probability error but produces the same recommendations as the baseline. How would you present that result? | Report both the probability metric and policy outcomes with the same cutoff and cohort. The probability comparison improved while the observed actions tied. |

**Interpretation.** Compute utility under the explicit reward table and compare it with probability error. Agreement on actions can hide a worse score.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-required-capstones/solutions/39-3-1.md).

[Return to the lesson](03-required-capstones/01-classical-ml-and-decision-making.md#classical-ml-and-decision-making)

<a id="answer-39-3-2"></a>

## 39.3.2 · Local Production and Monitoring

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which fields make it possible to review the error of a past prediction? | Reconstruct a production-style monitoring record using a prediction time, model version and later outcome. The local demo exercises only part of that workflow. |
| Practice | After a simulated service outage, what would demonstrate that monitoring and recovery worked? | Show the failed-request signal, explicit client error, recovery to the approved version, and a successful replay of a known request. |

**Project check.** The output includes `outcome_available_after_days` = `10`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-required-capstones/solutions/39-3-2.md).

[Return to the lesson](03-required-capstones/02-local-production-and-monitoring.md#local-production-and-monitoring)

<a id="answer-39-4"></a>

## 39.4 · Specialization Projects

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which observations and evaluation units must a new specialization supply? | A specialization project must document its new source of observations and its evaluation unit before adding a new modality. |
| Practice | For a speech specialization, what must replace the tabular fixture while preserving the original project’s evaluation discipline? | Use permitted recordings with sampling metadata and reference labels. Preserve source-group separation, a baseline, reproducible preprocessing and clearly scoped claims. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-specialization-projects/solutions/39-4.md).

[Return to the lesson](04-specialization-projects/README.md#specialization-projects)

<a id="answer-39-4-1"></a>

## 39.4.1 · Demonstrate Transfer in a Chosen Domain

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How could the idea of group-disjoint evaluation transfer to images, speech or text? | Show what transfers from grouped call evaluation and what must change when the new domain groups by speaker, document or scene. |
| Practice | In a transfer experiment, the new method ties the domain baseline on all three checked cases. What should the capstone conclude? | Report a tie on those cases, their scope and the small sample size. Show how the comparison was reproduced and what further data would test a broader claim. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-specialization-projects/solutions/39-4-1.md).

[Return to the lesson](04-specialization-projects/01-demonstrate-transfer-in-a-chosen-domain.md#demonstrate-transfer-in-a-chosen-domain)
