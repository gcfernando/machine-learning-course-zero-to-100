# Survival analysis review

<!-- reader-cue: review -->

> [!IMPORTANT]
> 🟪 🔍 **Review evidence.** Read completed checks together with their stated limits. Follow the linked evidence before treating a requirement as accepted.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

The [held-out comparison](heldout-comparison.md) fits two survival predictors on the same 120 training machines. It evaluates both on 80 disjoint machines at the predeclared horizons of four and eight days. Training data supply the censoring estimates used for evaluation.

Two implementations of the inverse-probability-of-censoring-weighted Brier score agree within `1e-12`. Both reproduce 0.05875 on the four-machine hand calculation. The checks cover censoring support, disjoint IDs, risk sets, time-dependent AUC, Harrell concordance and calibration by maintenance group. A paired bootstrap holds the fitted predictors fixed. [Source, data and model fingerprints and numerical results](heldout-evidence/report.json).

The simulation supplies a known data-generating process. Real fleet validation, more flexible conditional censoring models, uncertainty from refitting and further proportional-hazards diagnostics remain open. No model was selected using the evaluation cohort.
