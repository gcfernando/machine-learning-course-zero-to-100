# 🧪 How well do survival predictions work on new machines?

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Supporting material</strong></p>

**Before you run the example.** At the chosen horizon, whose outcome can you already observe and whose is still unknown? Use [the data in lesson 35.3.1](03-evaluation-under-censoring/01-compare-models-at-a-declared-horizon.md#lesson-35-3-1-step-4) and [its worked reasoning](03-evaluation-under-censoring/01-compare-models-at-a-declared-horizon.md#lesson-35-3-1-step-5) to make a prediction. After the lab, [trace the application response](03-evaluation-under-censoring/01-compare-models-at-a-declared-horizon.md#lesson-35-3-1-step-7) and [try the lesson exercise](03-evaluation-under-censoring/01-compare-models-at-a-declared-horizon.md#lesson-35-3-1-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

Predict whether a machine will still be running four or eight days after it enters service. A machine that leaves observation before that day has an unknown outcome. This lab shows how to compare two frozen models while accounting for those missing outcomes.

```console
python 35-survival-and-time-to-event-analysis/heldout.py
```

[Executable experiment](heldout.py) · [Results and fingerprints](heldout-evidence/report.json) · [Training machines](heldout-evidence/training.csv) · [Evaluation machines](heldout-evidence/evaluation.csv)

## Freeze the comparison

At entry, each machine has a known maintenance-plan indicator (0 or 1). Generate 120 training machines with seed 351 and 80 separate evaluation machines with seed 352. The synthetic failure rate per day is `0.12 × exp(−0.7 × plan)`. Independent censoring has a mean time of 12 days, with observation ending at day 15 for everyone.

The training cohort contains 64 failures and 56 censored machines. Fit a Kaplan–Meier baseline that gives every machine the same prediction. Fit a Cox model that also knows the maintenance plan. Its fitted plan coefficient is −0.714, corresponding to a hazard ratio of 0.490. Freeze both fits before evaluating the 39 failures and 41 censored machines in the new cohort.

At each distinct training failure time, the risk set contains all machines that have yet to exit observation, including the failing machine. Kaplan–Meier multiplies the current survival estimate by one minus the fraction failing in that risk set. The Cox model uses those risk sets in its partial likelihood and Breslow baseline hazard. This simulation satisfies the proportional-hazards assumption. In a real fleet, investigate that assumption and whether censoring depends on the plan or failure risk.

## Weight the observable outcomes

Estimate censoring survival `G` from the training records. For a fixed horizon and a predicted survival probability `S`, use the following contributions.

| What happened by the horizon? | Contribution to total weighted squared error |
|---|---|
| A failure was observed | `S² / G(just before the failure)` |
| The machine was observed beyond the horizon | `(1 − S)² / G(horizon)` |
| Follow-up ended before or at the horizon without an observed failure | 0 |

Divide by all 80 evaluation machines. Check that the training censoring distribution has support through the horizon before dividing. Censoring that depends on measured risk factors may require a conditional estimate of `G`.

| Horizon | Baseline IPCW Brier ↓ | Cox IPCW Brier ↓ | Baseline dynamic AUC ↑ | Cox dynamic AUC ↑ |
|---|---:|---:|---:|---:|
| Day 4 | 0.229866 | 0.224358 | 0.500000 | 0.586970 |
| Day 8 | 0.267131 | 0.256902 | 0.500000 | 0.602952 |

Dynamic AUC compares cases failing by the horizon with controls observed beyond it. Harrell concordance instead compares pairs whose earlier event is an observed failure. Across 1,780 comparable pairs the baseline scores 0.500 and Cox scores 0.574, counting tied risk scores as half.

## Check calibration and uncertainty

On day 8 the Cox model predicts survival of 0.352 and 0.600 for plans 0 and 1. The corresponding held-out Kaplan–Meier estimates are 0.437 for 44 machines and 0.637 for 36 machines. Compare within each group. A single overall average could hide a discrepancy.

![The left panel compares weighted errors at days four and eight. The right panel compares each group's predicted survival against observed Kaplan–Meier survival.](../assets/figures/35-survival-and-time-to-event-analysis/heldout-evidence/comparison.png)

The Cox-minus-baseline Brier differences are −0.005509 and −0.010230. A paired bootstrap of the evaluation machines (500 replicates, seed 353) gives intervals of [−0.026672, 0.013442] and [−0.045674, 0.027667]. Both cross zero. The intervals hold both fitted models and the censoring curve fixed, so they omit uncertainty from fitting them.

## Calculate a case by hand

Four training machines exit on days 1, 2, 3 and 4. Only the day 2 exit is a censoring event for estimating `G`. Three machines are at risk before that exit, so `G` falls to 2/3. At horizon 4, four evaluation machines exit on days [1, 2, 5, 6], with failure flags [1, 0, 1, 0] and predicted survival [0.2, 0.4, 0.7, 0.8]. Their contributions are 0.04, 0, 0.135 and 0.06. The IPCW Brier score is 0.235 / 4 = **0.05875**. The script checks this hand calculation and compares separate row-wise and vectorized implementations.

**Exercise.** Change the first predicted survival from 0.2 to 0.5. What changes? **Solution.** The early failure contributes 0.25 instead of 0.04. The total becomes 0.445 and the score is **0.11125**. All four machines still count in the denominator.

**Fresh retry.** Restore the first prediction to 0.2 and change the last from 0.8 to 0.6. **Solution.** Its contribution becomes 0.4² / (2/3) = 0.24. The total is 0.415, giving **0.10375**.

[Evaluation guide](https://scikit-survival.readthedocs.io/en/stable/user_guide/evaluating-survival-models.html) · [IPCW Brier definition](https://scikit-survival.readthedocs.io/en/stable/api/generated/sksurv.metrics.brier_score.html) · [Dynamic AUC](https://scikit-survival.readthedocs.io/en/stable/api/generated/sksurv.metrics.cumulative_dynamic_auc.html) · [Return to the horizon lesson](03-evaluation-under-censoring/01-compare-models-at-a-declared-horizon.md)


## Connection to the shared call project

A label release date is an observation-system timestamp. The seven-day call label locates a subscription within a window; it does not supply the exact event time required by this survival miniature.

From the course folder, run `python projects/pre-call/course_cases.py timing`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
