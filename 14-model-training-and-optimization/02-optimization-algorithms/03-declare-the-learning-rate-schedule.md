<!-- node-id: 14.2.3; role: section -->
# Declare the learning-rate schedule
<!-- learning-navigation: start 14.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 9 of 20 in this chapter**
> 📍 Course step 264 of 579 · Current lesson 14.2.3
>
> **[Next → 14.2.4 Check finite values and clip a gradient deliberately](04-check-finite-values-and-clip-a-gradient-deliberately.md#check-finite-values-and-clip-a-gradient-deliberately)**
>
> [← Previous · 14.2.2 Track a remembered gradient](02-track-a-remembered-gradient.md#track-a-remembered-gradient)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-2-3)

<!-- learning-navigation: end 14.2.3 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

A schedule changes the step size by a rule fixed before inspecting final outcomes. Step and exponential decay reduce the rate over time. Cosine annealing follows a smooth cycle. One-cycle raises then lowers the rate under a declared budget. Warmup starts with smaller steps and may stabilize particular large-model setups. A range test investigates training behavior on development runs and consumes those decisions as part of model selection.

![Declare the learning-rate schedule. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/02-optimization-algorithms/figures/14.2.3.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/02-optimization-algorithms/examples/14.2.3.py`. The [complete script](examples/14.2.3.py) also writes the displayed plot. Its calculation is

```python
from math import cos,pi
steps=list(range(5))
values=[.1*.5*(1+cos(pi*t/4)) for t in steps]
labels=['Step '+str(t) for t in steps]
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.1, 0.085355, 0.05, 0.014645, 0.0]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<a id="quiz-14-2-3"></a>

## Practical quiz

> [!TIP]
> Calculate the first, middle and last cosine rates for a peak of 0.2 over four intervals. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.2.3.md) · [Fresh retry](practice/14.2.3.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 14.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 9 of 20 in this chapter**
> 📍 Course step 264 of 579 · Current lesson 14.2.3
>
> **[Next → 14.2.4 Check finite values and clip a gradient deliberately](04-check-finite-values-and-clip-a-gradient-deliberately.md#check-finite-values-and-clip-a-gradient-deliberately)**
>
> [← Previous · 14.2.2 Track a remembered gradient](02-track-a-remembered-gradient.md#track-a-remembered-gradient)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-2-3)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/02-optimization-algorithms/figures/14.2.3.png)

<!-- learning-navigation: end 14.2.3 bottom -->
