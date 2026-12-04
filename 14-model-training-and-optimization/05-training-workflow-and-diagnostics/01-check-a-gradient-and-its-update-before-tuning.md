<!-- node-id: 14.5.1; role: section -->
# Check a gradient and its update before tuning
<!-- learning-navigation: start 14.5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 20 of 20 in this chapter**
> 📍 Course step 275 of 579 · Current lesson 14.5.1
>
> **[Next → 15 Model Evaluation, Selection, and Comparison](../../15-model-evaluation-selection-and-comparison/README.md#model-evaluation-selection-and-comparison)**
>
> [← Previous · 14.5 Compare training progress with development behavior](README.md#compare-training-progress-with-development-behavior)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-5-1)

<!-- learning-navigation: end 14.5.1 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

A finite-difference gradient compares nearby objective values with a declared step. Shape checks prevent accidental broadcasting across rows. Seed sensitivity and small-budget rate comparisons reveal unstable procedures. Keep training loss, selection metric and operational utility in separate fields. A low differentiable loss may still produce an expensive decision at the chosen threshold.

![Check a gradient and its update before tuning. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/05-training-workflow-and-diagnostics/figures/14.5.1.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/05-training-workflow-and-diagnostics/examples/14.5.1.py`. The [complete script](examples/14.5.1.py) also writes the displayed plot. Its calculation is

```python
weight=1.;epsilon=1e-5
objective=lambda w:(w-3)**2
analytic=2*(weight-3)
numeric=(objective(weight+epsilon)-objective(weight-epsilon))/(2*epsilon)
print('gradient agreement',abs(analytic-numeric)<1e-8)
values=[abs(analytic),abs(numeric)]
labels=['Analytic gradient magnitude','Numerical gradient magnitude']
print([round(float(v),6) for v in values])
```

Expected output

```text
gradient agreement True
[4.0, 4.0]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<a id="quiz-14-5-1"></a>

## Practical quiz

> [!TIP]
> Repeat at weight two with the same objective. Compute the analytic gradient and compare the numerical one. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.5.1.md) · [Fresh retry](practice/14.5.1.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 14.5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 20 of 20 in this chapter**
> 📍 Course step 275 of 579 · Current lesson 14.5.1
>
> **[Next → 15 Model Evaluation, Selection, and Comparison](../../15-model-evaluation-selection-and-comparison/README.md#model-evaluation-selection-and-comparison)**
>
> [← Previous · 14.5 Compare training progress with development behavior](README.md#compare-training-progress-with-development-behavior)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-5-1)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/05-training-workflow-and-diagnostics/figures/14.5.1.png)

<!-- learning-navigation: end 14.5.1 bottom -->
