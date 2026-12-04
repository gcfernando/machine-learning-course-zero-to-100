# 🔎 Independent review of Chapters 30, 34, 35, 38 and 39

<!-- reader-cue: review -->

> [!IMPORTANT]
> 🟪 🔍 **Review evidence.** Read completed checks together with their stated limits. Follow the linked evidence before treating a requirement as accepted.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

On 2026-12-03, the mathematics agent reviewed five chapters written by the lead agent. The reviewer examined dataset provenance, train/test boundaries, probability assumptions, censoring, conformal ranks, capstone evidence and representative navigation. This was an independent AI expert review. [Course-wide accessibility and beginner review](accessibility-release-review.md)

## What the reviewer reproduced

The reviewer replayed 168 worked examples, quiz cases and retries. Four additional lab runs covered the bundled Iris data, probabilistic uncertainty, the fleet survival fit and an ablation study with eight paired seeds. All 172 checks passed. The reviewer also checked local links and visually inspected 15 figures. [Run record](../evidence/specialization-cross-review/runs.json) · [Figure sheet](../evidence/specialization-cross-review/representative-figures.png)

| Defect | Correction and check |
|---|---|
| Conformal prediction used inconsistent label-vector widths. | All evaluation rows now use the same four labels. Assertions check the width and probability sums before calculating set sizes and coverage. |
| A lower or tied risk score for a known earlier failure returned “unknown.” | The concordance example now distinguishes discordant, tied and genuinely unknown order. The reviewer exercised each branch. |
| Abstaining on every case caused division by zero. | The exercise reports undefined risk as `None` at zero coverage. The remaining cutoffs retain their original results. |

## Interpreting the results

The Iris preprocessing pipeline fits on training rows. The pre-call example excludes call duration from a pre-call decision. The conformal lessons state the exchangeability assumption and distinguish marginal coverage from a guarantee for one group. The research comparison keeps rows and seeds paired. The capstone distinguishes changing label coverage from changing performance under a fixed artifact.

The [held-out survival comparison](../35-survival-and-time-to-event-analysis/heldout-comparison.md) subsequently closed a gap in censoring-aware evaluation. It fits on 120 machines, then compares predictions on 80 disjoint machines at days 4 and 8. Separate IPCW Brier implementations agree within `1e-12` and reproduce the supplied hand calculation. The bootstrap holds the fitted predictors fixed.

The dataset pages use small teaching fixtures for most external datasets. This review did not verify acquisition and licensing of every third-party dataset, generalization to real fleets or learners' independent transfer to a new capstone. [Latest release decision](continuation-review.md)
