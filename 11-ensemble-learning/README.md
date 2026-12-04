<!-- node-id: 11; role: chapter -->
# Ensemble Learning
<!-- learning-navigation: start 11 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 1 of 12 in this chapter**
> 📍 Course step 207 of 579 · Current chapter overview 11
>
> **[Next → 11.1 Ensemble Principles](01-ensemble-principles/README.md#ensemble-principles)**
>
> [← Previous · 10.9 Choose from evidence and constraints](../10-supervised-learning/09-algorithm-selection-guide/README.md#choose-from-evidence-and-constraints)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 11 top -->

> [!NOTE]
> Combine simple predictors and find out when they share an error. Start after the supervised baselines in Chapter 10. Run each worked file and change one input for the quiz.

- [11.1 Ensemble Principles](01-ensemble-principles/README.md)
- [11.2 Bagging](02-bagging/README.md)
- [11.2.1 Bootstrap Aggregating](02-bagging/01-bootstrap-aggregating.md)
- [11.2.2 Random Forest](02-bagging/02-random-forest.md)
- [11.3 Boosting](03-boosting/README.md)
- [11.3.1 AdaBoost](03-boosting/01-adaboost.md)
- [11.3.2 Gradient Boosting Machines (GBM)](03-boosting/02-gradient-boosting-machines-gbm.md)
- [11.3.3 Modern Gradient Boosting Libraries](03-boosting/03-modern-gradient-boosting-libraries.md)
- [11.4 Stacking and Blending](04-stacking-and-blending/README.md)
- [11.4.1 Build and Verify an Out-of-Fold Stack](04-stacking-and-blending/01-build-and-verify-an-out-of-fold-stack.md)
- [11.5 Practical Considerations](05-practical-considerations/README.md)

First calculations are available for every numbered section. The [fitting lab](forest-lab.py) fits a forest, boosting model and leakage-safe two-fold stack on the same training rows. Vendor-native benchmarking and independent review remain pending.

![Compare the three error bars from zero. Shorter bars indicate smaller average absolute errors on these 40 orders.](../assets/figures/11-ensemble-learning/figures/held-out-errors.png)

Compare the three error bars from zero. Shorter bars indicate smaller average absolute errors on these 40 orders. The plotted values come from [forest-lab.py](forest-lab.py).

## Sources and review

scikit-learn 1.6.1, ensemble documentation, read 2026-12-03. It covers bagging, forests, sequential corrections, stacking and their estimator APIs. [Ensemble methods](https://scikit-learn.org/1.6/modules/ensemble.html)

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)
<!-- learning-navigation: start 11 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 1 of 12 in this chapter**
> 📍 Course step 207 of 579 · Current chapter overview 11
>
> **[Next → 11.1 Ensemble Principles](01-ensemble-principles/README.md#ensemble-principles)**
>
> [← Previous · 10.9 Choose from evidence and constraints](../10-supervised-learning/09-algorithm-selection-guide/README.md#choose-from-evidence-and-constraints)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 11 bottom -->
