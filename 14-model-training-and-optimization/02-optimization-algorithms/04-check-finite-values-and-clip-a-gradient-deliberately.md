<!-- node-id: 14.2.4; role: section -->
# Check finite values and clip a gradient deliberately
<!-- learning-navigation: start 14.2.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 10 of 20 in this chapter**
> 📍 Course step 265 of 579 · Current lesson 14.2.4
>
> **[Next → 14.3 Choose which complexity you constrain](../03-regularization-techniques/README.md#choose-which-complexity-you-constrain)**
>
> [← Previous · 14.2.3 Declare the learning-rate schedule](03-declare-the-learning-rate-schedule.md#declare-the-learning-rate-schedule)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-2-4)

<!-- learning-navigation: end 14.2.4 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

Large gradients can make unstable updates. Small derivatives multiplied through many layers can vanish. Gradient clipping limits a norm or component and changes the update, so record the convention. Poorly conditioned objectives have different curvature scales by direction; a learning rate stable in one direction may overshoot another. Plateaus and saddle points require diagnostics beyond a scalar loss. Mixed precision saves memory but can underflow or overflow, so inspect finite losses, gradients and scaling.

![Check finite values and clip a gradient deliberately. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/02-optimization-algorithms/figures/14.2.4.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/02-optimization-algorithms/examples/14.2.4.py`. The [complete script](examples/14.2.4.py) also writes the displayed plot. Its calculation is

```python
import numpy as np
gradient=np.array([3.,4.])
norm=float(np.linalg.norm(gradient))
clipped=gradient*min(1.,2./norm)
values=[norm,float(np.linalg.norm(clipped))]
labels=['Original gradient norm','Clipped norm at limit 2']
print([round(float(v),6) for v in values])
```

Expected output

```text
[5.0, 2.0]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<a id="quiz-14-2-4"></a>

## Practical quiz

> [!TIP]
> Clip gradient [6,8] to norm five. Show the resulting vector. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.2.4.md) · [Fresh retry](practice/14.2.4.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 14.2.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 10 of 20 in this chapter**
> 📍 Course step 265 of 579 · Current lesson 14.2.4
>
> **[Next → 14.3 Choose which complexity you constrain](../03-regularization-techniques/README.md#choose-which-complexity-you-constrain)**
>
> [← Previous · 14.2.3 Declare the learning-rate schedule](03-declare-the-learning-rate-schedule.md#declare-the-learning-rate-schedule)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-2-4)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/02-optimization-algorithms/figures/14.2.4.png)

<!-- learning-navigation: end 14.2.4 bottom -->
