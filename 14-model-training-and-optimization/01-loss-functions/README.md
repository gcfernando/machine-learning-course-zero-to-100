<!-- node-id: 14.1; role: topic -->
# Choose what an error costs
<!-- learning-navigation: start 14.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 2 of 20 in this chapter**
> 📍 Course step 257 of 579 · Current lesson 14.1
>
> **[Next → 14.1.1 Compare regression losses on the same residuals](01-compare-regression-losses-on-the-same-residuals.md#compare-regression-losses-on-the-same-residuals)**
>
> [← Previous · 14 Model training and optimization](../README.md#model-training-and-optimization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-1)

<!-- learning-navigation: end 14.1 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

Squared loss penalizes a large miss more strongly than absolute loss. For errors one and three, squared errors are one and nine, with mean five. Absolute errors average two. The training objective, development selection metric and decision utility can differ, so name each and its units.

![Choose what an error costs. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/01-loss-functions/figures/14.1.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/01-loss-functions/examples/14.1.py`. The [complete script](examples/14.1.py) also writes the displayed plot. Its calculation is

```python
errors=[1,3]
values=[sum(e*e for e in errors)/2,sum(abs(e) for e in errors)/2]
labels=['Mean squared error','Mean absolute error']
print([round(float(v),6) for v in values])
```

Expected output

```text
[5.0, 2.0]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

**Empirical risk.** On three training cases with losses 1, 0 and 2, the mean empirical loss is 1. Minimizing it uses observed cases; measure generalization on separately held-out rows.

<a id="quiz-14-1"></a>

## Practical quiz

> [!TIP]
> Use errors two and four. Calculate both means. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.1.md) · [Fresh retry](practice/14.1.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [14.1.1 Compare regression losses on the same residuals](01-compare-regression-losses-on-the-same-residuals.md)
- [14.1.2 Read a probability loss before thresholding](02-read-a-probability-loss-before-thresholding.md)
- [14.1.3 Keep ranking and distance objectives distinct](03-keep-ranking-and-distance-objectives-distinct.md)
<!-- learning-navigation: start 14.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 2 of 20 in this chapter**
> 📍 Course step 257 of 579 · Current lesson 14.1
>
> **[Next → 14.1.1 Compare regression losses on the same residuals](01-compare-regression-losses-on-the-same-residuals.md#compare-regression-losses-on-the-same-residuals)**
>
> [← Previous · 14 Model training and optimization](../README.md#model-training-and-optimization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-1)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/01-loss-functions/figures/14.1.png)

<!-- learning-navigation: end 14.1 bottom -->
