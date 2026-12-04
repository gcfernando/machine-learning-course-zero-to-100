# Beginner glossary

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Supporting material</strong></p>

<!-- reader-cue: glossary -->

> [!TIP]
> 🟩 📖 **Connect the terms.** Read a definition with its assumptions and example. Return to the linked lesson when you need the calculation or a practical task.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

Search for a word using Ctrl+F. Section numbers refer to the [curriculum](reference/curriculum.md).

| Word or symbol | What it means in this course | Tiny example and first lesson |
|---|---|---|
| Row | One record in a table | One order is one row. [§32.3.1](../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md) |
| Column | The same field for every row | The number of items is one column. [§32.3.1](../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md) |
| Feature | A value the model can use when it predicts | Item count is known when the order arrives. [§4.4.1](../04-machine-learning-fundamentals/04-core-concepts/01-formal-setup.md#name-inputs-labels-and-the-candidate-family) |
| Label or target | The answer you want a model to predict | Whether the order was late is learned later. [§4.4.1](../04-machine-learning-fundamentals/04-core-concepts/01-formal-setup.md#name-inputs-labels-and-the-candidate-family) |
| Prediction | The answer produced for a particular input | The rule says “late” for four items. [§32.3.1](../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md) |
| Training | Using examples to choose a rule or its values | Pick the threshold that best matches four known answers. [§32.3.2](../32-getting-started-from-zero/03-first-prediction/02-learn-a-rule.md) |
| Baseline | A simple comparison to beat or keep | Predict the usual outcome and compare a new model with it. [§10.1](../10-supervised-learning/01-baselines/README.md#regression-baseline) |
| Validation | Checking candidates during development | Try two thresholds without looking at the final test. [§9.1](../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) |
| Test or holdout | Data reserved for evaluating the final choice | Open the last group of orders after selecting the rule. [§9.1](../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job) |
| Leakage | Giving the learning or evaluation process an unfair look at information it should not use | A call’s duration is unavailable before the call. [§9.4.1](../09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/01-trace-leakage-through-data-and-identities.md#trace-leakage-through-data-and-identities) |
| Mean | Add the numbers and divide by their count | 2 and 4 average to 3. [§33.1.1](../33-math-bridge/01-arithmetic/01-compare-units.md) |
| Median | The middle value after sorting, or the average of the two middle values | The middle of 2, 4, and 40 is 4. [§40.2.2](../40-clean-your-first-dataset/02-clean-the-training-file/02-learn-a-replacement-for-a-blank-count.md) |
| Percentage | A share written out of 100 | 3 out of 4 is 75%. [§33.1.1](../33-math-bridge/01-arithmetic/01-compare-units.md) |
| Axis | A line that gives a graph its measuring scale | The horizontal axis can count minutes. [§33.2.1](../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md) |
| Shape | The size of an array along each direction | Three rows and two columns gives shape (3, 2). [§1.2.1](../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md) |
| Missing value | A value absent from the source record | A blank item count is missing. Zero can be a valid count. [§7.1.1](../07-data-cleaning-and-preprocessing/01-handling-missing-values/01-identifying-missing-values.md#which-tokens-carry-missing-information) |
| Outlier | An unusual observation relative to a stated group | 40 is unusual beside readings around 10–18; check why before changing it. [§7.4](../07-data-cleaning-and-preprocessing/04-handling-outliers/README.md) |
| False alarm | A positive prediction when the actual answer is negative | The rule says “late” and the order arrives on time. [§15.1.1](../15-model-evaluation-selection-and-comparison/01-classification-metrics/01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics) |
| Threshold | A cutoff that turns a score into an action | Review a score at or above the chosen cutoff. [§15.1.4](../15-model-evaluation-selection-and-comparison/01-classification-metrics/04-decision-thresholds.md#decision-thresholds) |
| Calibration | How well predicted probabilities match observed frequencies | Among similar predictions near 20%, check how many events occur. [§15.1.3](../15-model-evaluation-selection-and-comparison/01-classification-metrics/03-probability-calibration.md#probability-calibration) |
| Drift | A change in the data or the conditions in which the model runs | New routes produce different trip times. [§28.1.2](../28-monitoring-and-maintenance/01-monitoring-signals/02-distinguish-observable-shift-from-its-cause.md#distinguish-observable-shift-from-its-cause) |


## Connection to the shared call project

A prior contact is an earlier interaction counted before this opportunity. The target is the later seven-day subscription flag. A score of 0.33 is displayed as 33%, while the action is selected separately.

From the course folder, run `python projects/pre-call/course_cases.py probability`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
