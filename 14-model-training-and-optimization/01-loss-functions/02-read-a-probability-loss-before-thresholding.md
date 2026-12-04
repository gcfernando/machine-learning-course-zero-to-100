<!-- node-id: 14.1.2; role: section -->
# Read a probability loss before thresholding
<!-- learning-navigation: start 14.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 4 of 20 in this chapter**
> 📍 Course step 259 of 579 · Current lesson 14.1.2
>
> **[Next → 14.1.3 Keep ranking and distance objectives distinct](03-keep-ranking-and-distance-objectives-distinct.md#keep-ranking-and-distance-objectives-distinct)**
>
> [← Previous · 14.1.1 Compare regression losses on the same residuals](01-compare-regression-losses-on-the-same-residuals.md#compare-regression-losses-on-the-same-residuals)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-1-2)

<!-- learning-navigation: end 14.1.2 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

For a true event, probability 0.8 incurs negative log 0.8, while probability 0.2 incurs a larger loss. Log loss evaluates probabilities. Accuracy evaluates thresholded labels. Categorical cross-entropy uses the probability of the true class. Hinge loss uses a signed margin. Focal loss downweights easy examples through a stated exponent and weighting. Label smoothing mixes a hard class target with a declared reference distribution.

![Read a probability loss before thresholding. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/01-loss-functions/figures/14.1.2.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/01-loss-functions/examples/14.1.2.py`. The [complete script](examples/14.1.2.py) also writes the displayed plot. Its calculation is

```python
from math import log
probabilities=[.8,.2]
values=[-log(p) for p in probabilities]
labels=['True-event p=0.8','True-event p=0.2']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.223144, 1.609438]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<a id="quiz-14-1-2"></a>

## Practical quiz

> [!TIP]
> For true events with probabilities 0.9 and 0.1, calculate both log losses. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.1.2.md) · [Fresh retry](practice/14.1.2.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 14.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 4 of 20 in this chapter**
> 📍 Course step 259 of 579 · Current lesson 14.1.2
>
> **[Next → 14.1.3 Keep ranking and distance objectives distinct](03-keep-ranking-and-distance-objectives-distinct.md#keep-ranking-and-distance-objectives-distinct)**
>
> [← Previous · 14.1.1 Compare regression losses on the same residuals](01-compare-regression-losses-on-the-same-residuals.md#compare-regression-losses-on-the-same-residuals)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-1-2)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/01-loss-functions/figures/14.1.2.png)

<!-- learning-navigation: end 14.1.2 bottom -->
