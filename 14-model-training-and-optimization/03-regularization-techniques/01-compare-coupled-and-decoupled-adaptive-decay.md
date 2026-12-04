<!-- node-id: 14.3.1; role: section -->
# Compare coupled and decoupled adaptive decay
<!-- learning-navigation: start 14.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 12 of 20 in this chapter**
> 📍 Course step 267 of 579 · Current lesson 14.3.1
>
> **[Next → 14.3.2 Save a checkpoint using development performance](02-save-a-checkpoint-using-development-performance.md#save-a-checkpoint-using-development-performance)**
>
> [← Previous · 14.3 Choose which complexity you constrain](README.md#choose-which-complexity-you-constrain)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-3-1)

<!-- learning-navigation: end 14.3.1 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

An L2 term contributes to the objective gradient and is therefore divided by an adaptive optimizer's preconditioner along with the data gradient. AdamW applies weight decay separately. The following one-step calculation freezes a denominator two to isolate this distinction. The penalty convention is lambda times squared weight divided by two.

![Compare coupled and decoupled adaptive decay. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/03-regularization-techniques/figures/14.3.1.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/03-regularization-techniques/examples/14.3.1.py`. The [complete script](examples/14.3.1.py) also writes the displayed plot. Its calculation is

```python
weight=2.;gradient=.5;rate=.1;decay=.1;denominator=2.
coupled=weight-rate*(gradient+decay*weight)/denominator
decoupled=weight-rate*gradient/denominator-rate*decay*weight
values=[coupled,decoupled]
labels=['L2 gradient through denominator','Separate weight decay']
print([round(float(v),6) for v in values])
```

Expected output

```text
[1.965, 1.955]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<a id="quiz-14-3-1"></a>

## Practical quiz

> [!TIP]
> Use weight four with the other settings fixed and compute both updates. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.3.1.md) · [Fresh retry](practice/14.3.1.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 14.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 12 of 20 in this chapter**
> 📍 Course step 267 of 579 · Current lesson 14.3.1
>
> **[Next → 14.3.2 Save a checkpoint using development performance](02-save-a-checkpoint-using-development-performance.md#save-a-checkpoint-using-development-performance)**
>
> [← Previous · 14.3 Choose which complexity you constrain](README.md#choose-which-complexity-you-constrain)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-3-1)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/03-regularization-techniques/figures/14.3.1.png)

<!-- learning-navigation: end 14.3.1 bottom -->
