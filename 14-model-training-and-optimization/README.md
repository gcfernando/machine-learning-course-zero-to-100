<!-- node-id: 14; role: chapter -->
# Model training and optimization
<!-- learning-navigation: start 14 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 1 of 20 in this chapter**
> 📍 Course step 256 of 579 · Current chapter overview 14
>
> **[Next → 14.1 Choose what an error costs](01-loss-functions/README.md#choose-what-an-error-costs)**
>
> [← Previous · 13.3.3 Compare training orders with a fixed budget](../13-semi-supervised-and-self-supervised-learning/03-related-settings/03-compare-training-orders-with-a-fixed-budget.md#compare-training-orders-with-a-fixed-budget)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 14 top -->

> [!NOTE]
> What changes when a model trains, and which evidence selects its settings? Read the gradient and probability bridges in Chapters 2–3, the split contract in Chapter 9 and the fitted examples in Chapter 10. This chapter follows a tiny update by hand before introducing optimizer, regularization and search choices. Estimated study time is four to six hours including independent tasks.

## Keep three quantities distinct in your run record

The training objective supplies the updates. The development metric selects a candidate or checkpoint. Operational utility values its eventual decisions under declared costs. A decrease in one does not automatically improve the other two. Declare the input shapes, fitting partition, seed, budget, candidate space, metric direction and tie rule before selecting. Keep final-test outcomes outside those choices.

The scalar objective (weight minus three) squared supplies the first gradient examples. The schedule and penalty demonstrations freeze their inputs so that the mathematical effect can be inspected. Loss fixtures use declared residuals or probabilities. These are original synthetic educational cases. A small successful update establishes a calculation, while generalization needs an appropriate evaluation design.

## Lessons

1. [Loss functions](01-loss-functions/README.md)
2. [Optimization algorithms](02-optimization-algorithms/README.md)
3. [Regularization](03-regularization-techniques/README.md)
4. [Hyperparameter optimization](04-hyperparameter-optimization/README.md)
5. [Training workflow and diagnostics](05-training-workflow-and-diagnostics/README.md)

## Run a search with the fitting boundary enforced

The [search program](tune.py) compares a three-choice grid, three log-uniform random draws and successive halving. Each uses a Pipeline that learns scaling within its four-fold training partitions. All three are declared before any development error is inspected. Run `python 14-model-training-and-optimization/tune.py` from the course folder with NumPy 2.2.3, SciPy 1.15.1 and scikit-learn 1.6.1 installed. Its [saved report](search-run.json) records selected settings, candidate count and errors. The rows are fixed synthetic linear data. A final test is reserved outside this program.

For a fresh experiment, fix a new noise seed and prediction contract before changing the search budget. More searched candidates can overfit development evidence even when each fitting call is correct. Nested validation or a fresh final test is needed for an unbiased claim about the full selection process.

## Checkpoint

Compute and numerically check one loss gradient. Run one bounded training update and inspect its shape, sign and finite values. Compare two prespecified rates under the same budget. Explain whether training is stalled, unstable or merely overfitting development examples. Save the selected checkpoint, its configuration and input fingerprint. Use a fresh input for a retry and keep final outcomes sealed.

[Sources](sources.md) · [Verification and scope](review.md) · [Course home](../README.md)

[Trace adaptive optimizer state and compare with PyTorch](../docs/classical-method-depth-workshop.md#method-adaptive)
<!-- learning-navigation: start 14 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 1 of 20 in this chapter**
> 📍 Course step 256 of 579 · Current chapter overview 14
>
> **[Next → 14.1 Choose what an error costs](01-loss-functions/README.md#choose-what-an-error-costs)**
>
> [← Previous · 13.3.3 Compare training orders with a fixed budget](../13-semi-supervised-and-self-supervised-learning/03-related-settings/03-compare-training-orders-with-a-fixed-budget.md#compare-training-orders-with-a-fixed-budget)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 14 bottom -->
