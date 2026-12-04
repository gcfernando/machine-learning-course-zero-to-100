<!-- node-id: 6; role: chapter -->
# Exploratory data analysis
<!-- learning-navigation: start 6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 1 of 10 in this chapter**
> 📍 Course step 93 of 579 · Current chapter overview 6
>
> **[Next → 6.1 Ask questions of the training records](01-goals-of-eda/README.md#ask-questions-of-the-training-records)**
>
> [← Previous · 5.2.8 Join tables while keeping one row per order](../05-problem-framing-and-data-collection/02-data-collection/08-join-tables-while-keeping-one-row-per-order.md#join-tables-while-keeping-one-row-per-order)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 6 top -->

> [!NOTE]
> Which facts about the training table should you check before fitting a rule? You will inspect distributions, missingness and associations, then record hypotheses without opening the held-out outcomes. Prerequisites are Python table operations, Chapter 5's prediction contract and Chapter 9's split concepts. Allow about four hours including exercises. The code finishes in seconds on the recorded CPU environment.

## Fix the prediction and split contract first

One row describes one submitted order. Predict whether delivery will be late using information available at submission: items, declared route distance and submission channel. late is learned after delivery. label_available states when that answer became observable. The training cohort contains twelve unique orders from twelve unique customers, submitted January 1–12, 2026. All its labels are available before the January 20 development boundary. Development has four different customers submitted January 20–23. Development labels are available before January 27. The final test has four further customers submitted January 25–28. Repeated customer identity must stay within its assigned cohort.

This deliberately simple synthetic fixture has independent identities and ordered cohorts. Every plot and decision here reads only data/train.csv. The held-out files support checks of ID overlap, count and chronology. Their feature distributions and labels remain outside this EDA. Split-construction checks implement declared constraints. Looking at outcomes to choose transformations or features changes the development process, so keep that choice in its permitted fitting partition.

The toy generator puts every late label in the phone group. It supplies a clear teaching association with no empirical claim about real customers. The blank route length has no declared replacement in this chapter. The twenty-parcel order remains in the raw table while its source is investigated.

## Lessons

1. [Ask questions of training records](01-goals-of-eda/README.md)
2. [Profile a permitted fitting cohort](01-goals-of-eda/01-profile-development-data.md)
3. [Give fields meanings](02-understanding-data-types/README.md)
4. [Statistical data types](02-understanding-data-types/01-statistical-data-types.md)
5. [Issues and preprocessing choices](02-understanding-data-types/02-issues-and-preprocessing.md)
6. [One distribution](03-univariate-analysis/README.md)
7. [Relationships](04-bivariate-and-multivariate-analysis/README.md)
8. [Specialized data](05-specialized-eda/README.md)
9. [Profiles and validation](06-eda-tooling/README.md)

## Repeat the notebook

Install this chapter's requirements into your Python environment. Open [training-profile.ipynb](training-profile.ipynb) from the course root, restart its kernel and run all cells. Each cell states the question it answers, prints its checks and saves its own figure. A final decision log lists hypotheses for development and preserves the final test. The [verification record](review.md) distinguishes executed code, visual inspection and pending independent review.

## Chapter checkpoint

Choose a fresh permitted training table. Record the row unit, prediction cutoff, available features, label timing and split before inspecting the outcomes. Create one labeled distribution plot, report its denominator and compare one group with its count and uncertainty assumption. Identify one quality question and one modeling hypothesis. Keep the final test sealed. Explain why the quality issue does or does not justify a correction. For a retry, use a different group or numerical feature and repeat the same process.

[Course home](../README.md) · [Sources](sources.md) · [Data contract](data-contract.json)
<!-- learning-navigation: start 6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 1 of 10 in this chapter**
> 📍 Course step 93 of 579 · Current chapter overview 6
>
> **[Next → 6.1 Ask questions of the training records](01-goals-of-eda/README.md#ask-questions-of-the-training-records)**
>
> [← Previous · 5.2.8 Join tables while keeping one row per order](../05-problem-framing-and-data-collection/02-data-collection/08-join-tables-while-keeping-one-row-per-order.md#join-tables-while-keeping-one-row-per-order)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 6 bottom -->
