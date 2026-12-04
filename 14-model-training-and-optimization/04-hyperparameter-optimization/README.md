<!-- node-id: 14.4; role: topic -->
# Count the comparisons in a search budget
<!-- learning-navigation: start 14.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 15 of 20 in this chapter**
> 📍 Course step 270 of 579 · Current lesson 14.4
>
> **[Next → 14.4.1 Choose a candidate under a fixed metric](01-choose-a-candidate-under-a-fixed-metric.md#choose-a-candidate-under-a-fixed-metric)**
>
> [← Previous · 14.3.3 Constrain a tree before comparing errors](../03-regularization-techniques/03-constrain-a-tree-before-comparing-errors.md#constrain-a-tree-before-comparing-errors)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-4)

<!-- learning-navigation: end 14.4 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

Hyperparameters control model structure or training choices. A grid tries declared combinations; random search samples from declared distributions. Bayesian search uses prior evaluations to propose candidates. Successive halving, Hyperband and ASHA allocate budget progressively, while population-based and evolutionary methods mutate or replace candidates. All choices need fitting, evaluation and logging boundaries.

![Count the comparisons in a search budget. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/04-hyperparameter-optimization/figures/14.4.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/04-hyperparameter-optimization/examples/14.4.py`. The [complete script](examples/14.4.py) also writes the displayed plot. Its calculation is

```python
values=[3,6,12]
labels=['Three one-dimensional settings','Two by three grid','Two by three by two grid']
print([round(float(v),6) for v in values])
```

Expected output

```text
[3.0, 6.0, 12.0]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<a id="quiz-14-4"></a>

## Practical quiz

> [!TIP]
> A grid has three alpha choices, two depths and two seeds. How many fits before folds? Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.4.md) · [Fresh retry](practice/14.4.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [14.4.1 Choose a candidate under a fixed metric](01-choose-a-candidate-under-a-fixed-metric.md)
- [14.4.2 Sample a scale and preserve the final test](02-sample-a-scale-and-preserve-the-final-test.md)
- [14.4.3 Audit an automated selection result](03-audit-an-automated-selection-result.md)

> [!TIP]
> [Work through Bayesian search, successive halving, Hyperband, population-based training and a tiny architecture search](../../docs/advanced-depth-workshop.md#search-spaces).
<!-- learning-navigation: start 14.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 15 of 20 in this chapter**
> 📍 Course step 270 of 579 · Current lesson 14.4
>
> **[Next → 14.4.1 Choose a candidate under a fixed metric](01-choose-a-candidate-under-a-fixed-metric.md#choose-a-candidate-under-a-fixed-metric)**
>
> [← Previous · 14.3.3 Constrain a tree before comparing errors](../03-regularization-techniques/03-constrain-a-tree-before-comparing-errors.md#constrain-a-tree-before-comparing-errors)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-4)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/04-hyperparameter-optimization/figures/14.4.png)

<!-- learning-navigation: end 14.4 bottom -->
