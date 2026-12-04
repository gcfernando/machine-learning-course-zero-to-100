<!-- node-id: 14.1.3; role: section -->
# Keep ranking and distance objectives distinct
<!-- learning-navigation: start 14.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 5 of 20 in this chapter**
> 📍 Course step 260 of 579 · Current lesson 14.1.3
>
> **[Next → 14.2 Take a step using the objective slope](../02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)**
>
> [← Previous · 14.1.2 Read a probability loss before thresholding](02-read-a-probability-loss-before-thresholding.md#read-a-probability-loss-before-thresholding)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-1-3)

<!-- learning-navigation: end 14.1.3 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

A pairwise ranking loss asks whether a preferred item has a larger score. A softplus pairwise loss is log(1+exp(-difference)); a correct positive difference costs less. Listwise objectives compare whole ranked lists; LambdaRank and LambdaMART use metric-related gradient weighting. Contrastive objectives compare similar and dissimilar pairs, while a triplet loss requires a positive item closer than a negative by a margin. KL divergence compares specified probability distributions and is asymmetric.

![Keep ranking and distance objectives distinct. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/01-loss-functions/figures/14.1.3.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/01-loss-functions/examples/14.1.3.py`. The [complete script](examples/14.1.3.py) also writes the displayed plot. Its calculation is

```python
from math import log,exp
differences=[2.,-2.]
values=[log(1+exp(-d)) for d in differences]
labels=['Preferred score ahead by 2','Preferred score behind by 2']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.126928, 2.126928]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<a id="quiz-14-1-3"></a>

## Practical quiz

> [!TIP]
> Calculate the pairwise loss for differences one and minus one. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.1.3.md) · [Fresh retry](practice/14.1.3.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 14.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 5 of 20 in this chapter**
> 📍 Course step 260 of 579 · Current lesson 14.1.3
>
> **[Next → 14.2 Take a step using the objective slope](../02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)**
>
> [← Previous · 14.1.2 Read a probability loss before thresholding](02-read-a-probability-loss-before-thresholding.md#read-a-probability-loss-before-thresholding)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-1-3)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/01-loss-functions/figures/14.1.3.png)

<!-- learning-navigation: end 14.1.3 bottom -->
