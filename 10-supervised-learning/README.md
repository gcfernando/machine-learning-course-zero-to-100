<!-- node-id: 10; role: chapter -->
# Supervised learning
<!-- learning-navigation: start 10 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 10 · 1 of 23 in this chapter**
> 📍 Course step 184 of 579 · Current chapter overview 10
>
> **[Next → 10.1 Regression baseline](01-baselines/README.md#regression-baseline)**
>
> [← Previous · 9.5 Evaluate the distribution you intend to serve](../09-data-splitting-validation-strategy-and-data-leakage/05-distribution/README.md#evaluate-the-distribution-you-intend-to-serve)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 10 top -->

> [!NOTE]
> How can a rule learned from labeled examples make a useful new prediction? A regression returns a numerical response with units. A classifier returns a class or a score associated with classes. Read Chapters 1–3 and 9 first, including arrays, error summaries, fitted preprocessing and evaluation boundaries. Estimated study time is two to four sessions, with additional practice for count and structured-output specializations.

## Freeze the demonstration before looking at errors

Each lesson declares eight synthetic training rows with one feature. The ordinary regression response is two times input plus three, measured in count units. The currency lesson declares prices in SEK from expm1 of a linear score. The classification label is one for input at least four and zero otherwise. Four interleaved development input values provide a checked comparison. These fixed generated relations are software and reasoning examples, not evidence about real orders.

The code declares the estimator family and hyperparameters before fitting. Every scaler and feature expansion is inside the fitted pipeline. The supporting regularization comparison selects alpha using cross-validation within the training rows, then evaluates the selected fit on the same development rows as its competitors. The final test is reserved outside these examples. An adjustment prompted by a checked outcome requires a fresh final evaluation for claims about the changed design.

## Topic route

1. [Baselines](01-baselines/README.md)
2. [Regression](02-linear-models-for-regression/README.md)
3. [Linear classification](03-linear-models-for-classification/README.md)
4. [Instance-based learning](04-instance-based-learning/README.md)
5. [Probabilistic models](05-probabilistic-models/README.md)
6. [Support vector machines](06-support-vector-machines-svm/README.md)
7. [Decision trees](07-decision-trees/README.md)
8. [Multiple and structured classes](08-multi-class-and-multi-label-strategies/README.md)
9. [Selection under project constraints](09-algorithm-selection-guide/README.md)

## Compare the assumptions on one permitted development set

Install the [chapter requirements](requirements.txt) into the same interpreter used to run the lessons. Run `python 10-supervised-learning/advanced_checks.py` from the course root. It verifies a least-squares solution against a gradient calculation, reports coefficient intervals on a separate noisy training response, and compares regularization, robust regressors, count models, original/log-price fits and classifiers on fixed development inputs. [Recorded outputs](advanced-run.json) contain the observed values.

For count data with excess zeros, use the [four specialization experiments](../projects/data-audit/README.md#four-specialization-checks). The count experiment reports the probability of a positive event, its positive mean, zero-share predictions, positive-size errors and all-count errors on the same held-out counts. Its finite empirical positive distribution makes a bounded CPU hurdle model. The ordered-rating example distinguishes a class error from its distance and declared cost.

A noisy OLS confidence interval depends on its linear-error assumptions. A Poisson or negative-binomial mean model also needs distributional checks. The fixed-alpha negative-binomial example uses alpha one as a declared candidate; it does not estimate dispersion from these few records. A successful fit alone does not validate those assumptions.

## Chapter checkpoint

Choose a task with a clear prediction cutoff. State the target, units, fitting partition, candidate family and baseline before fitting. Learn preparation in each training fold. Compare candidates on identical permitted development rows using an error with the intended units. Explain one likely failure and one benefit that matters to the user. Freeze the final candidate and action policy before opening the final test.

[Sources](sources.md) · [Verification and remaining scope](review.md) · [Course home](../README.md)
<!-- learning-navigation: start 10 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 10 · 1 of 23 in this chapter**
> 📍 Course step 184 of 579 · Current chapter overview 10
>
> **[Next → 10.1 Regression baseline](01-baselines/README.md#regression-baseline)**
>
> [← Previous · 9.5 Evaluate the distribution you intend to serve](../09-data-splitting-validation-strategy-and-data-leakage/05-distribution/README.md#evaluate-the-distribution-you-intend-to-serve)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-10) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 10 bottom -->
