<!-- node-id: 14.1.1; role: section -->
# Compare regression losses on the same residuals
<!-- learning-navigation: start 14.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 3 of 20 in this chapter**
> 📍 Course step 258 of 579 · Current lesson 14.1.1
>
> **[Next → 14.1.2 Read a probability loss before thresholding](02-read-a-probability-loss-before-thresholding.md#read-a-probability-loss-before-thresholding)**
>
> [← Previous · 14.1 Choose what an error costs](README.md#choose-what-an-error-costs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-1-1)

<!-- learning-navigation: end 14.1.1 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

MSE squares a residual and is sensitive to its magnitude. MAE has constant slope away from zero and a nondifferentiable point at zero. Huber uses a quadratic part near zero and linear tails. Pinball loss uses asymmetric slopes to estimate a declared conditional quantile. Count and positive-response deviance losses require matching domains and link assumptions.

![Compare regression losses on the same residuals. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/01-loss-functions/figures/14.1.1.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/01-loss-functions/examples/14.1.1.py`. The [complete script](examples/14.1.1.py) also writes the displayed plot. Its calculation is

```python
import numpy as np
error=np.array([1.,3.])
delta=1.
huber=np.where(abs(error)<=delta,.5*error**2,delta*(abs(error)-.5*delta))
values=[float(np.mean(error**2)),float(np.mean(abs(error))),float(np.mean(huber))]
labels=['MSE','MAE','Huber delta 1']
print([round(float(v),6) for v in values])
```

Expected output

```text
[5.0, 2.0, 1.5]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<a id="quiz-14-1-1"></a>

## Practical quiz

> [!TIP]
> Use residuals [2,4], with Huber delta one. Compute all three means. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.1.1.md) · [Fresh retry](practice/14.1.1.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 14.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 3 of 20 in this chapter**
> 📍 Course step 258 of 579 · Current lesson 14.1.1
>
> **[Next → 14.1.2 Read a probability loss before thresholding](02-read-a-probability-loss-before-thresholding.md#read-a-probability-loss-before-thresholding)**
>
> [← Previous · 14.1 Choose what an error costs](README.md#choose-what-an-error-costs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-1-1)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/01-loss-functions/figures/14.1.1.png)

<!-- learning-navigation: end 14.1.1 bottom -->
