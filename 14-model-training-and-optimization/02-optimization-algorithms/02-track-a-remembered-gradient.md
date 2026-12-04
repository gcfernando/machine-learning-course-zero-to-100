<!-- node-id: 14.2.2; role: section -->
# Track a remembered gradient
<!-- learning-navigation: start 14.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 8 of 20 in this chapter**
> 📍 Course step 263 of 579 · Current lesson 14.2.2
>
> **[Next → 14.2.3 Declare the learning-rate schedule](03-declare-the-learning-rate-schedule.md#declare-the-learning-rate-schedule)**
>
> [← Previous · 14.2.1 Compare full and sequential gradients](01-compare-full-and-sequential-gradients.md#compare-full-and-sequential-gradients)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-2-2)

<!-- learning-navigation: end 14.2.2 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

Momentum combines current gradients with a decaying remembered direction. Nesterov evaluates at a look-ahead location under its convention. AdaGrad accumulates squared gradients, while RMSProp uses a decaying average. Adam tracks first and second moments with bias correction. AdamW applies decay as a separate step. LAMB/LARS, Lion and Shampoo introduce different trust, sign or preconditioning choices and require their own tested contracts.

![Track a remembered gradient. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/02-optimization-algorithms/figures/14.2.2.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/02-optimization-algorithms/examples/14.2.2.py`. The [complete script](examples/14.2.2.py) also writes the displayed plot. Its calculation is

```python
gradient=2.
velocity=0.
weight=3.
path=[weight]
for _ in range(2):
    velocity=.9*velocity+gradient
    weight-=.1*velocity
    path.append(weight)
values=path
labels=['Initial weight','After gradient 1','After gradient 2']
print([round(float(v),6) for v in values])
```

Expected output

```text
[3.0, 2.8, 2.42]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<a id="quiz-14-2-2"></a>

## Practical quiz

> [!TIP]
> Keep the gradients fixed at one and recompute both steps. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.2.2.md) · [Fresh retry](practice/14.2.2.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 14.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 8 of 20 in this chapter**
> 📍 Course step 263 of 579 · Current lesson 14.2.2
>
> **[Next → 14.2.3 Declare the learning-rate schedule](03-declare-the-learning-rate-schedule.md#declare-the-learning-rate-schedule)**
>
> [← Previous · 14.2.1 Compare full and sequential gradients](01-compare-full-and-sequential-gradients.md#compare-full-and-sequential-gradients)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-2-2)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/02-optimization-algorithms/figures/14.2.2.png)

<!-- learning-navigation: end 14.2.2 bottom -->
