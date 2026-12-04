# Submit two capstones and a specialization exercise

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Supporting material</strong></p>

**Before you run the example.** Which files let someone reproduce the score you submit for a capstone? Use [the data in lesson 39.3](03-required-capstones/README.md#lesson-39-3-step-4) and [its worked reasoning](03-required-capstones/README.md#lesson-39-3-step-5) to make a prediction. After the lab, [trace the application response](03-required-capstones/README.md#lesson-39-3-step-7) and [try the lesson exercise](03-required-capstones/README.md#lesson-39-3-practice).

<!-- reader-cue: review -->

> [!IMPORTANT]
> 🟪 🔍 **Review evidence.** Read completed checks together with their stated limits. Follow the linked evidence before treating a requirement as accepted.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

## Classical decision project

Act as the dispatcher for the [pre-call project](../projects/pre-call/model.md). Use only features available before deciding to call. From the course folder run the commands below. Submit the split contract, constant baseline, training configuration, calibration and policy choices, the frozen evaluation results, and one error investigation. A reviewer should be able to trace a single decision from input to cost. Explain how your chosen threshold would change if staff time doubled.

```powershell
python projects/pre-call/contract.py
python projects/pre-call/evaluate.py
python projects/pre-call/audit.py
```

## Local production and monitoring

Serve the same frozen weights and exercise invalid inputs and recovery. Then run the separate delayed-label fixture and reconcile unique requests, rejects, duplicate inputs and unmatched outcomes. Document which system generated each result. The monitoring fixture uses a deterministic length rule. Evidence from this fixture alone cannot establish the fitted service's accuracy.

```powershell
python projects/pre-call/check_service.py
python projects/operations/run.py
```

**Worked monitoring answer.** On January 11 the operations example has four labelled predictions out of six, with zero observed errors. On January 12 it has five labels and one error. One prediction still awaits an outcome. [Ledger walkthrough and retry](../projects/operations/README.md) · [Service contract and recovery evidence](../projects/pre-call/serving.md).

### Observe the fitted model as labels arrive

Run `python projects/pre-call/score.py --request projects/pre-call/data/sample-request.json` for one decision and `python projects/pre-call/monitor.py` for the HTTP batch. The second command replays three requests in a 96-call cohort. On April 16 five calls have occurred and none has a mature label. On May 2 all 96 calls have occurred, but only 35 have labels. On May 12 all 96 have labels. Compare the Brier score of 0.223 on the early 35 and 0.215 on the final 96. Explain why the two numbers alone cannot establish that the model improved. [Recorded snapshots](../projects/pre-call/evidence/monitor-report.json).

**Worked answer.** The artifact digest stays fixed and the population with observable outcomes changes. Preserve the cutoff, numerator, denominator and model digest when presenting either score.

## Transfer

Take the [forecasting backtest](../19-time-series-analysis-and-forecasting/backtest.py). Freeze a new evaluation horizon, compare the naive and seasonal forecasts over the same origins, and report paired errors and one failure. Submit the changed fixture and command with your interpretation. Repeating the original single-horizon score omits evidence about the new horizon.

## Score your submission

Award 0 for absent evidence, 1 for an explanation without a repeatable demonstration, or 2 for an explanation plus evidence that another person can replay. Score each item separately.

| Criterion | Evidence to inspect |
|---|---|
| Decision and baseline | Named action, unit of cost and point of comparison |
| Data boundary | Feature availability and disjoint training and evaluation rows |
| Reproducibility | Inputs, command, dependency versions, output |
| Error analysis | One traced error and one changed-input transfer case |
| Recovery | Observed rejection, rollback or explicit fallback and checked outcome |

As a practice threshold, require 8/10 and a resolved leakage and recovery review. For example, scores of 2, 2, 2, 1 and 0 total 7. Hold that submission, run the recovery drill, and attach its observed result. A recovery score of 2 then gives 9/10. Use the curriculum's [assessment specifications](../docs/reference/curriculum.md) for the full review.


## Core readiness

Score each curriculum criterion from 0 to 2. Award 0 for missing or incorrect work, 1 for partial or prompted work and 2 for an independent correct answer. The five criteria are selecting the right input or context, performing the task, explaining the output, handling a likely fault and transferring to new inputs. Require at least 8/10 and a pass on every critical validity check. For the pre-call project these include the pre-decision feature cutoff and a locked final test set. Reassess after a delay with a different input, recording any hint needed.

For the recovery criterion, run the [durable HTTP ledger and process-interruption exercise](../projects/pre-call/ledger.md). Submit the count of recovered commits, rejected conflicting replays and mature outcomes.


## Connection to the shared call project

Include the constant baseline, the fitted model's larger final probability error and the equal contact actions in your capstone evidence. This separates a successful implementation from a claim of improved accuracy.

From the course folder, run `python projects/pre-call/course_cases.py compare`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
