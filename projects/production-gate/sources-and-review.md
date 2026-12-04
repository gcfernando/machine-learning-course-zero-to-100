# Production pilot sources and review

<!-- reader-cue: sources -->

> [!NOTE]
> 🟦 📚 **Source record.** Use each reference with its stated claim, version and review limits. A linked source and a tested local example provide different kinds of evidence.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../../docs/course-route.md)**
>
> - [🏠 Course home](../../README.md)

<!-- /reader-cue -->

Accessed 2026-12-03 by the production collaborator. This log covers supporting project artifacts only.

| ID | Source and version | Verified support | Owning lessons |
|---|---|---|---|
| PROD-S1 | Scikit-learn authors, 1.6.1, [Common pitfalls](https://scikit-learn.org/1.6/common_pitfalls.html) | Fit preprocessing on training data and reuse transformations, pipeline boundaries | 26.4.1, 39.3.2 |
| PROD-S2 | Scikit-learn authors, 1.6.1, [Model persistence](https://scikit-learn.org/1.6/model_persistence.html) | Pickle-based loading needs trusted origins and matching package versions | 26.4.1, 39.3.2 |
| PROD-S3 | Scikit-learn authors, 1.6.1, [Probability calibration](https://scikit-learn.org/1.6/modules/calibration.html) | Calibration requires data independent from estimator training | 39.3.1 future work |
| PROD-S4 | Supplied curriculum version 3.1 Appendix D.2 | Raw count, four cohorts, cutoff and maturity requirements | 39.3.1, 39.3.2 |

All code, prose and plots are original course work. The bar plot is computed from `evidence/run.json`. No source artwork is reused. Documentation pages were read with the web tool. Source-specific explanatory claims stay below 200 words per documentation source.

The production collaborator performed Python author checks and named technical, graph and page review passes. These roles shared one agent instance. The lead receives the artifacts for integration and independent rerunning. No human learner test took place in this project review.

The rendered PNG was visually inspected. Bars, hatch marks, units, labels, cutoff and numeric endpoints are legible with no clipping. Markdown rendered page and narrow-screen checks remain pending. CLI runs for 6 and 1 items produced the published quiz and retry values. The negative-input CLI run failed with the documented ValueError. Assertions in `gate.py` check invalid inputs, parity, artifact mismatch and digest rejection. `contract.py` passed its exact counts, split and maturity assertions. Full capstone acceptance remains pending.
