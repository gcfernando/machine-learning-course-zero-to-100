# Chapter 09 sources

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / References and provenance</strong></p>

<!-- reader-cue: sources -->

> [!NOTE]
> 🟦 📚 **Source record.** Use each reference with its stated claim, version and review limits. A linked source and a tested local example provide different kinds of evidence.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

Opened 2026-12-03. All diagrams and small fixtures are original. Python 3.12.10, NumPy 2.2.3 and scikit-learn 1.6.1 were executed on Windows CPU.

| Source | Supported use |
|---|---|
| [scikit-learn 1.6 cross-validation](https://scikit-learn.org/1.6/modules/cross_validation.html) | 9.1–9.3.2 and 9.3.4. Holdout, stratification, K-fold, group and temporal validation assumptions. |
| [scikit-learn 1.6 common pitfalls](https://scikit-learn.org/1.6/common_pitfalls.html) | 9.4–9.4.3. Train-only transformations, test isolation and contamination paths. |
| [Nested versus non-nested validation](https://scikit-learn.org/1.6/auto_examples/model_selection/plot_nested_cross_validation_iris.html) | 9.3.3. Inner selection and outer evaluation. Course code shows original index partitions. |
| [TimeSeriesSplit 1.6](https://scikit-learn.org/1.6/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) | 9.3.2–9.3.4. Forward index partitions and gap. The lesson additionally checks actual label-window maturity. |
| Supplied curriculum 3.1, ??9.3.5–9.3.6 and Appendix D | Existing/new February customers, 40% raw versus24% target-weighted error and four-cohort pre-call contract. [Canonical curriculum](../docs/reference/curriculum.md) |

The weighted result requires representative sampling within each group and the stated target mix. It supplies no information for unobserved groups. The leaky target-copy and all-data-imputation outputs are explicitly invalid demonstrations, kept separate from the valid flow.
