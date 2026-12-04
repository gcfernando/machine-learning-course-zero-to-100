<!-- node-id: 15; role: chapter -->
# Model Evaluation, Selection, and Comparison
<!-- learning-navigation: start 15 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 1 of 22 in this chapter**
> 📍 Course step 276 of 579 · Current chapter overview 15
>
> **[Next → 15.1 Classification Metrics](01-classification-metrics/README.md#classification-metrics)**
>
> [← Previous · 14.5.1 Check a gradient and its update before tuning](../14-model-training-and-optimization/05-training-workflow-and-diagnostics/01-check-a-gradient-and-its-update-before-tuning.md#check-a-gradient-and-its-update-before-tuning)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 15 top -->

> [!NOTE]
> Use outcomes, predictions and actions as separate columns. In every calculation name the positive class, denominator and unit. Start after Chapter 09 on splits and Chapter 10 on baselines.

- [15.1 Classification Metrics](01-classification-metrics/README.md)
- [15.1.1 Confusion-Matrix-Based Metrics](01-classification-metrics/01-confusion-matrix-based-metrics.md)
- [15.1.2 Threshold-Independent Metrics](01-classification-metrics/02-threshold-independent-metrics.md)
- [15.1.3 Probability Calibration](01-classification-metrics/03-probability-calibration.md)
- [15.1.4 Decision Thresholds](01-classification-metrics/04-decision-thresholds.md)
- [15.1.5 Measure Calibration and Choose a Decision](01-classification-metrics/05-measure-calibration-and-choose-a-decision.md)
- [15.1.6 Evaluate a Policy That Sends Some Cases to People](01-classification-metrics/06-evaluate-a-policy-that-sends-some-cases-to-people.md)
- [15.2 Regression Metrics](02-regression-metrics/README.md)
- [15.2.1 Check Regression Metric Edge Cases](02-regression-metrics/01-check-regression-metric-edge-cases.md)
- [15.3 Metrics for Other Tasks](03-metrics-for-other-tasks/README.md)
- [15.3.1 Measure Mistakes on Ordered Ratings](03-metrics-for-other-tasks/01-measure-mistakes-on-ordered-ratings.md)
- [15.4 Visualization for Model Evaluation](04-visualization-for-model-evaluation/README.md)
- [15.5 Error Analysis](05-error-analysis/README.md)
- [15.6 Model Selection and Comparison](06-model-selection-and-comparison/README.md)
- [15.6.1 Selection Principles](06-model-selection-and-comparison/01-selection-principles.md)
- [15.6.2 Statistical Comparison](06-model-selection-and-comparison/02-statistical-comparison.md)
- [15.6.3 Information Criteria (Statistical Models)](06-model-selection-and-comparison/03-information-criteria-statistical-models.md)
- [15.6.4 Compare Paired Results and Practical Effects](06-model-selection-and-comparison/04-compare-paired-results-and-practical-effects.md)
- [15.7 Robustness and Reliability Testing](07-robustness-and-reliability-testing/README.md)
- [15.8 Offline vs. Online Evaluation](08-offline-vs-online-evaluation/README.md)
- [15.8.1 Check Which Outcomes You Can Observe](08-offline-vs-online-evaluation/01-check-which-outcomes-you-can-observe.md)

[Run the complete metric audit](../projects/pre-call/audit.py) and [read the decision report](../projects/pre-call/model.md). The project covers AP vs trapezoidal PR area, nonfinite R squared, review capacity, weighting and selectively observed outcomes. Further distributional, slice-uncertainty and deployment trials remain pending.

## Sources and review

scikit-learn 1.6.1, [model evaluation](https://scikit-learn.org/1.6/modules/model_evaluation.html), read 2026-12-03. Supports definitions and edge conventions. The lab records exact runtime behavior.

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)

> [!TIP]
> [Work through binary, probability and regression metric contracts](metric-contract-lab.md).
<!-- learning-navigation: start 15 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 1 of 22 in this chapter**
> 📍 Course step 276 of 579 · Current chapter overview 15
>
> **[Next → 15.1 Classification Metrics](01-classification-metrics/README.md#classification-metrics)**
>
> [← Previous · 14.5.1 Check a gradient and its update before tuning](../14-model-training-and-optimization/05-training-workflow-and-diagnostics/01-check-a-gradient-and-its-update-before-tuning.md#check-a-gradient-and-its-update-before-tuning)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 15 bottom -->
