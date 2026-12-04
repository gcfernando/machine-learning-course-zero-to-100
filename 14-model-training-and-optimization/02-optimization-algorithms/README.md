<!-- node-id: 14.2; role: topic -->
# Take a step using the objective slope
<!-- learning-navigation: start 14.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 6 of 20 in this chapter**
> 📍 Course step 261 of 579 · Current lesson 14.2
>
> **[Next → 14.2.1 Compare full and sequential gradients](01-compare-full-and-sequential-gradients.md#compare-full-and-sequential-gradients)**
>
> [← Previous · 14.1.3 Keep ranking and distance objectives distinct](../01-loss-functions/03-keep-ranking-and-distance-objectives-distinct.md#keep-ranking-and-distance-objectives-distinct)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-2)

<!-- learning-navigation: end 14.2 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

A parameter is a fitted value. A gradient gives the local objective slope for each parameter. For objective (w-3)^2 at w=0, the gradient is -6. Subtract learning rate 0.1 times -6 to move to 0.6. A useful optimizer reduces the declared training objective under its conditions; it does not choose the deployment action.

![Take a step using the objective slope. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/02-optimization-algorithms/figures/14.2.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/02-optimization-algorithms/examples/14.2.py`. The [complete script](examples/14.2.py) also writes the displayed plot. Its calculation is

```python
weight=0.
rate=.1
gradient=2*(weight-3)
after=weight-rate*gradient
values=[weight,after]
labels=['Before update','After one update']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.0, 0.6]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

**Convergence criteria.** A numerical optimizer may stop when successive objective improvements stay below a tolerance. A loss change of 0.00001 passes a 0.0001 change threshold but does not establish a good predictive model. Inspect stationarity and validation behavior separately.

<a id="quiz-14-2"></a>

## Practical quiz

> [!TIP]
> Use initial weight one, target three and rate 0.1. Compute gradient and updated weight. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.2.md) · [Fresh retry](practice/14.2.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [14.2.1 Compare full and sequential gradients](01-compare-full-and-sequential-gradients.md)
- [14.2.2 Track a remembered gradient](02-track-a-remembered-gradient.md)
- [14.2.3 Declare the learning-rate schedule](03-declare-the-learning-rate-schedule.md)
- [14.2.4 Check finite values and clip a gradient deliberately](04-check-finite-values-and-clip-a-gradient-deliberately.md)
<!-- learning-navigation: start 14.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 6 of 20 in this chapter**
> 📍 Course step 261 of 579 · Current lesson 14.2
>
> **[Next → 14.2.1 Compare full and sequential gradients](01-compare-full-and-sequential-gradients.md#compare-full-and-sequential-gradients)**
>
> [← Previous · 14.1.3 Keep ranking and distance objectives distinct](../01-loss-functions/03-keep-ranking-and-distance-objectives-distinct.md#keep-ranking-and-distance-objectives-distinct)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-2)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/02-optimization-algorithms/figures/14.2.png)

<!-- learning-navigation: end 14.2 bottom -->
