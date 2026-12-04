<!-- node-id: 5.1.1; role: section -->
# Understand the use case and its baseline
<!-- learning-navigation: start 5.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 3 of 16 in this chapter**
> 📍 Course step 79 of 579 · Current lesson 5.1.1
>
> **[Next → 5.1.2 Choose a task, target and observation unit](02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit)**
>
> [← Previous · 5.1 Define the decision before fitting a model](README.md#define-the-decision-before-fitting-a-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-1-1)

<!-- learning-navigation: end 5.1.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

Could a simple checklist solve the problem? The warehouse already marks large orders for inspection. Keep this rule as the baseline before training a model. A baseline can be the current process, a constant prediction or a transparent heuristic. Ask a domain expert whether inspection happens early enough to change the outcome, whether workers can handle the queue and what harm a false alarm causes.

A machine learning project needs a recurring decision, usable historical examples and an evaluation that represents the intended use. A deterministic rule can remain the final solution when it meets the stated need. Count the baseline's proposed work on the same records and within the same capacity and observation window as later candidates.

![Current rule: items >= 4. Order counts 1,4,5. Review B and C. Baseline workload 2.](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.1.1.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/01-problem-definition/examples/5.1.1.py`.

```python
orders = {"A": 1, "B": 4, "C": 5}
flagged = [key for key, items in orders.items() if items >= 4]
print(flagged)
print("work items", len(flagged))
```

Expected output

```text
['B', 'C']
work items 2
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-5-1-1"></a>

## Practical quiz

> [!TIP]
> Change the review threshold to five. Which order remains? Name one question for a dispatcher before adopting that change. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.1.1.md) · [Fresh retry](practice/5.1.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 5.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 3 of 16 in this chapter**
> 📍 Course step 79 of 579 · Current lesson 5.1.1
>
> **[Next → 5.1.2 Choose a task, target and observation unit](02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit)**
>
> [← Previous · 5.1 Define the decision before fitting a model](README.md#define-the-decision-before-fitting-a-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-1-1)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.1.png)

<!-- learning-navigation: end 5.1.1 bottom -->
