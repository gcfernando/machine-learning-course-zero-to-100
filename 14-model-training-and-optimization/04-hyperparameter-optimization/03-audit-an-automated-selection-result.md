<!-- node-id: 14.4.3; role: section -->
# Audit an automated selection result
<!-- learning-navigation: start 14.4.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 18 of 20 in this chapter**
> 📍 Course step 273 of 579 · Current lesson 14.4.3
>
> **[Next → 14.5 Compare training progress with development behavior](../05-training-workflow-and-diagnostics/README.md#compare-training-progress-with-development-behavior)**
>
> [← Previous · 14.4.2 Sample a scale and preserve the final test](02-sample-a-scale-and-preserve-the-final-test.md#sample-a-scale-and-preserve-the-final-test)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-4-3)

<!-- learning-navigation: end 14.4.3 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

AutoML automates candidate preparation, model selection or tuning under a budget. AutoGluon, auto-sklearn, FLAML and H2O AutoML are examples. Neural architecture search searches network designs. A successful automated score still needs the target, cutoff, fold boundaries, allowed transformations and metric checked. Audit resources, dependencies, missing data behavior and the chosen artifact before deployment.

![Audit an automated selection result. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/04-hyperparameter-optimization/figures/14.4.3.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/04-hyperparameter-optimization/examples/14.4.3.py`. The [complete script](examples/14.4.3.py) also writes the displayed plot. Its calculation is

```python
runs=[('baseline',.9,1),('candidate',.7,5),('large',.65,50)]
budget=10
allowed=[row for row in runs if row[2]<=budget]
best=min(allowed,key=lambda row:row[1])
print('selected under budget',best[0])
values=[row[2] for row in runs]
labels=[row[0] for row in runs]
print([round(float(v),6) for v in values])
```

Expected output

```text
selected under budget candidate
[1.0, 5.0, 50.0]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<a id="quiz-14-4-3"></a>

## Practical quiz

> [!TIP]
> With a budget of three time units, which logged candidate is eligible and selected? Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.4.3.md) · [Fresh retry](practice/14.4.3.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 14.4.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 18 of 20 in this chapter**
> 📍 Course step 273 of 579 · Current lesson 14.4.3
>
> **[Next → 14.5 Compare training progress with development behavior](../05-training-workflow-and-diagnostics/README.md#compare-training-progress-with-development-behavior)**
>
> [← Previous · 14.4.2 Sample a scale and preserve the final test](02-sample-a-scale-and-preserve-the-final-test.md#sample-a-scale-and-preserve-the-final-test)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-4-3)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/04-hyperparameter-optimization/figures/14.4.3.png)

<!-- learning-navigation: end 14.4.3 bottom -->
