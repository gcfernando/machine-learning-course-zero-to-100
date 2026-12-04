<!-- node-id: 5.1.2; role: section -->
# Choose a task, target and observation unit
<!-- learning-navigation: start 5.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 4 of 16 in this chapter**
> 📍 Course step 80 of 579 · Current lesson 5.1.2
>
> **[Next → 5.1.3 Connect model errors to decision costs](03-connect-model-errors-to-decision-costs.md#connect-model-errors-to-decision-costs)**
>
> [← Previous · 5.1.1 Understand the use case and its baseline](01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-1-2)

<!-- learning-navigation: end 5.1.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

What exactly does one prediction describe? Here it describes one submitted order, not one customer. A customer can submit several orders. The label is one if the delivered date is more than one day after the promised date. Fix whether cancelled orders are excluded, separately labeled or handled by another decision before collecting examples.

Classification predicts a category; regression predicts a number such as minutes late. Forecasting predicts values for future times. Ranking orders candidates, clustering groups similar observations without given labels, and generation creates an output such as text. Choose the form that serves the decision. A delivery label defined from a later event belongs in evaluation and fitting targets; it is unavailable as an input at submission.

![Unit: one submitted order. Promise day 2. Delivered day 4. Target = 1 (more than one day late).](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.1.2.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/01-problem-definition/examples/5.1.2.py`.

```python
records = [("A", 2, 3), ("B", 2, 4), ("C", 3, 3)]
labels = [(order, int(delivered > promised + 1)) for order, promised, delivered in records]
print(labels)
```

Expected output

```text
[('A', 0), ('B', 1), ('C', 0)]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-5-1-2"></a>

## Practical quiz

> [!TIP]
> Order D is promised on day five and delivered on day six. Label it under the same definition and explain the boundary. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.1.2.md) · [Fresh retry](practice/5.1.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 5.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 4 of 16 in this chapter**
> 📍 Course step 80 of 579 · Current lesson 5.1.2
>
> **[Next → 5.1.3 Connect model errors to decision costs](03-connect-model-errors-to-decision-costs.md#connect-model-errors-to-decision-costs)**
>
> [← Previous · 5.1.1 Understand the use case and its baseline](01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-1-2)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.2.png)

<!-- learning-navigation: end 5.1.2 bottom -->
