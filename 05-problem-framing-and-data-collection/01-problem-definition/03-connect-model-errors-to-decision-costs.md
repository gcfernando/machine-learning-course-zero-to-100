<!-- node-id: 5.1.3; role: section -->
# Connect model errors to decision costs
<!-- learning-navigation: start 5.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 5 of 16 in this chapter**
> 📍 Course step 81 of 579 · Current lesson 5.1.3
>
> **[Next → 5.1.4 Make constraints measurable](04-make-constraints-measurable.md#make-constraints-measurable)**
>
> [← Previous · 5.1.2 Choose a task, target and observation unit](02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-1-3)

<!-- learning-navigation: end 5.1.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which mistakes consume the budget? Predicting a delay for an on-time order is a false positive, costing an unnecessary two-unit inspection. Missing a truly delayed order costs eight units. These are declared educational costs, not measured business effects. Two systems with the same accuracy can have different costs. Specify the positive outcome, denominators, capacity and minimum acceptable improvement before comparing them.

Accuracy counts correct labels; RMSE measures numeric error in the target's units; F1 combines precision and recall and depends on a chosen threshold. Ranking AUC evaluates score ordering. A business metric such as money saved or customer waiting time additionally depends on which actions help. Validate that link using suitable operational evidence. Keep a final test separate from metric, threshold and cost-policy selection.

![Truth 0,1,1,0. Predictions 1,0,1,0. FP 1; FN 1. Cost 2 + 8 = 10.](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.1.3.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/01-problem-definition/examples/5.1.3.py`.

```python
truth = [0, 1, 1, 0]
predicted = [1, 0, 1, 0]
false_positive = sum(y == 0 and p == 1 for y, p in zip(truth, predicted))
false_negative = sum(y == 1 and p == 0 for y, p in zip(truth, predicted))
print(false_positive, false_negative)
print("cost units", 2*false_positive + 8*false_negative)
```

Expected output

```text
1 1
cost units 10
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-5-1-3"></a>

## Practical quiz

> [!TIP]
> Use predictions [0,0,1,0]. Compute accuracy and decision cost. Explain the differing improvements. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.1.3.md) · [Fresh retry](practice/5.1.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 5.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 5 of 16 in this chapter**
> 📍 Course step 81 of 579 · Current lesson 5.1.3
>
> **[Next → 5.1.4 Make constraints measurable](04-make-constraints-measurable.md#make-constraints-measurable)**
>
> [← Previous · 5.1.2 Choose a task, target and observation unit](02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-1-3)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.3.png)

<!-- learning-navigation: end 5.1.3 bottom -->
