<!-- node-id: 14.4.1; role: section -->
# Choose a candidate under a fixed metric
<!-- learning-navigation: start 14.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 16 of 20 in this chapter**
> 📍 Course step 271 of 579 · Current lesson 14.4.1
>
> **[Next → 14.4.2 Sample a scale and preserve the final test](02-sample-a-scale-and-preserve-the-final-test.md#sample-a-scale-and-preserve-the-final-test)**
>
> [← Previous · 14.4 Count the comparisons in a search budget](README.md#count-the-comparisons-in-a-search-budget)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-4-1)

<!-- learning-navigation: end 14.4.1 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

Write the candidate list, fit budget, metric direction and tie rule before viewing results. Learning curves can guide a new development experiment. A Bayesian optimizer's surrogate may use a Gaussian process or a TPE density model. Those algorithms propose trials and still rely on valid evaluation. Early resource allocation can discard slow-starting candidates, so compare under a justified budget.

![Choose a candidate under a fixed metric. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/04-hyperparameter-optimization/figures/14.4.1.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/04-hyperparameter-optimization/examples/14.4.1.py`. The [complete script](examples/14.4.1.py) also writes the displayed plot. Its calculation is

```python
candidates={'A':.8,'B':.6,'C':.7}
selected=min(candidates,key=candidates.get)
print('selected',selected)
values=list(candidates.values())
labels=list(candidates)
print([round(float(v),6) for v in values])
```

Expected output

```text
selected B
[0.8, 0.6, 0.7]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<a id="quiz-14-4-1"></a>

## Practical quiz

> [!TIP]
> Given errors A=0.5, B=0.5, C=0.6, select by lowest error then alphabetic ID. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.4.1.md) · [Fresh retry](practice/14.4.1.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 14.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 16 of 20 in this chapter**
> 📍 Course step 271 of 579 · Current lesson 14.4.1
>
> **[Next → 14.4.2 Sample a scale and preserve the final test](02-sample-a-scale-and-preserve-the-final-test.md#sample-a-scale-and-preserve-the-final-test)**
>
> [← Previous · 14.4 Count the comparisons in a search budget](README.md#count-the-comparisons-in-a-search-budget)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-4-1)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/04-hyperparameter-optimization/figures/14.4.1.png)

<!-- learning-navigation: end 14.4.1 bottom -->
