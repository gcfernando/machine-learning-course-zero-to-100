# EDA sources and original fixtures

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

Sources accessed 2026-12-03. The chapter uses an original synthetic parcel fixture described in data-contract.json. All figures are generated from the recorded training inputs or explicitly declared small arrays. No third-party figure or external dataset is reused.

| Source | Claims and lessons supported |
|---|---|
| [pandas 2.2 describe](https://pandas.pydata.org/pandas-docs/version/2.2/reference/api/pandas.DataFrame.describe.html) | Summary statistics and missing-value exclusions in 6.1 and 6.3 |
| [Seaborn 0.13 distribution guide](https://seaborn.pydata.org/tutorial/distributions.html) | Histogram bins, KDE bandwidth and plotting interpretation in 6.3 and 6.4 |
| [statsmodels proportion intervals](https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.proportion_confint.html) | The Wilson interval convention in 6.1.1; the served page identifies 0.15.0, while the formula is implemented directly and checked numerically |
| [scikit-learn 1.6 decomposition](https://scikit-learn.org/1.6/modules/decomposition.html) | PCA inputs and representation limits in 6.5 |
| [Original course curriculum](../docs/reference/curriculum.md#6-exploratory-data-analysis-eda) | The numbered subject scope and source correction table |

The library default dtype is distinct from a variable's statistical meaning. This distinction governs the proposed actions in 6.2. Detailed learned preprocessing and specialized models are taught in later chapters. Automated profiling tools are introduced as optional interfaces. The chapter uses explicit pandas checks as its executable CPU alternative.
