<!-- node-id: 5.1; role: topic -->
# Define the decision before fitting a model
<!-- learning-navigation: start 5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 2 of 16 in this chapter**
> 📍 Course step 78 of 579 · Current lesson 5.1
>
> **[Next → 5.1.1 Understand the use case and its baseline](01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline)**
>
> [← Previous · 5 Problem framing and data collection](../README.md#problem-framing-and-data-collection)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-1)

<!-- learning-navigation: end 5.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

Who will act on a delay prediction? A dispatcher can call at most two customers before departure. The useful output is an ordered queue of orders likely to need attention. Record who decides, what they can change and when. A score has value only through a permitted action and its consequences. Calling everyone would violate the capacity limit even if it found every delayed order.

Our fictional project predicts whether an order arrives more than one day after its promise. Item count is known when the order is submitted. Actual delivery time is learned later. Begin with the current process as a comparison. We will separate describing a risk from proving that a call prevents a delay.

![Decision owner: dispatcher. Capacity: 2 calls. Scores A .2, B .8, C .5. Queue B, C.](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.1.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/01-problem-definition/examples/5.1.py`.

```python
scores = [("A", .2), ("B", .8), ("C", .5)]
capacity = 2
queue = sorted(scores, key=lambda row: (-row[1], row[0]))[:capacity]
print([order for order, score in queue])
```

Expected output

```text
['B', 'C']
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

**Experimentation.** Freeze the comparison before collecting outcomes. If a new dispatch rule is tested on all busy Mondays and the old rule on quiet Tuesdays, weekday and rule are confounded. Randomize comparable units when feasible.

<a id="quiz-5-1"></a>

## Practical quiz

> [!TIP]
> Capacity falls to one. Select the order and explain what operational assumption changed. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.1.md) · [Fresh retry](practice/5.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [5.1.1 Understand the use case and its baseline](01-understand-the-use-case-and-its-baseline.md)
- [5.1.2 Choose a task, target and observation unit](02-choose-a-task-target-and-observation-unit.md)
- [5.1.3 Connect model errors to decision costs](03-connect-model-errors-to-decision-costs.md)
- [5.1.4 Make constraints measurable](04-make-constraints-measurable.md)
- [5.1.5 Draw the prediction and label timeline](05-draw-the-prediction-and-label-timeline.md)
<!-- learning-navigation: start 5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 2 of 16 in this chapter**
> 📍 Course step 78 of 579 · Current lesson 5.1
>
> **[Next → 5.1.1 Understand the use case and its baseline](01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline)**
>
> [← Previous · 5 Problem framing and data collection](../README.md#problem-framing-and-data-collection)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-1)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.png)

<!-- learning-navigation: end 5.1 bottom -->
