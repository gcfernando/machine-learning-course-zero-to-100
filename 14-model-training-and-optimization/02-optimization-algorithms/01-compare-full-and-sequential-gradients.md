<!-- node-id: 14.2.1; role: section -->
# Compare full and sequential gradients
<!-- learning-navigation: start 14.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 7 of 20 in this chapter**
> 📍 Course step 262 of 579 · Current lesson 14.2.1
>
> **[Next → 14.2.2 Track a remembered gradient](02-track-a-remembered-gradient.md#track-a-remembered-gradient)**
>
> [← Previous · 14.2 Take a step using the objective slope](README.md#take-a-step-using-the-objective-slope)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-2-1)

<!-- learning-navigation: end 14.2.1 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

A full batch averages every training contribution before updating. SGD updates from one sampled example. Mini-batches average small groups. Smaller groups can add gradient noise and more frequent updates; throughput and memory depend on the hardware. This two-example fixture has targets two and four and a squared objective in a shared scalar prediction.

![Compare full and sequential gradients. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/02-optimization-algorithms/figures/14.2.1.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/02-optimization-algorithms/examples/14.2.1.py`. The [complete script](examples/14.2.1.py) also writes the displayed plot. Its calculation is

```python
targets=[2.,4.]
rate=.1
batch=0.-rate*(2*(0.-sum(targets)/len(targets)))
stochastic=0.
for target in targets:
    stochastic-=rate*2*(stochastic-target)
values=[batch,stochastic]
labels=['One full-batch update','Two sequential updates']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.6, 1.12]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<a id="quiz-14-2-1"></a>

## Practical quiz

> [!TIP]
> Use targets one and three, same rate and initial zero. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.2.1.md) · [Fresh retry](practice/14.2.1.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 14.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 7 of 20 in this chapter**
> 📍 Course step 262 of 579 · Current lesson 14.2.1
>
> **[Next → 14.2.2 Track a remembered gradient](02-track-a-remembered-gradient.md#track-a-remembered-gradient)**
>
> [← Previous · 14.2 Take a step using the objective slope](README.md#take-a-step-using-the-objective-slope)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-2-1)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/02-optimization-algorithms/figures/14.2.1.png)

<!-- learning-navigation: end 14.2.1 bottom -->
