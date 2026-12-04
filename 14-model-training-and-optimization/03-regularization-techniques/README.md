<!-- node-id: 14.3; role: topic -->
# Choose which complexity you constrain
<!-- learning-navigation: start 14.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 11 of 20 in this chapter**
> 📍 Course step 266 of 579 · Current lesson 14.3
>
> **[Next → 14.3.1 Compare coupled and decoupled adaptive decay](01-compare-coupled-and-decoupled-adaptive-decay.md#compare-coupled-and-decoupled-adaptive-decay)**
>
> [← Previous · 14.2.4 Check finite values and clip a gradient deliberately](../02-optimization-algorithms/04-check-finite-values-and-clip-a-gradient-deliberately.md#check-finite-values-and-clip-a-gradient-deliberately)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-3)

<!-- learning-navigation: end 14.3 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

A regularizer changes the fitted solution or training procedure to control complexity. Its effect must be checked on permitted development examples. A smaller training error alone does not demonstrate a better deployment rule. Penalties, early stopping and model constraints operate in different places.

![Choose which complexity you constrain. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/03-regularization-techniques/figures/14.3.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/03-regularization-techniques/examples/14.3.py`. The [complete script](examples/14.3.py) also writes the displayed plot. Its calculation is

```python
training=[1.0,.6,.3]
validation=[1.1,.8,1.0]
values=validation
labels=['Simple','Moderate','Complex']
print([round(float(v),6) for v in values])
```

Expected output

```text
[1.1, 0.8, 1.0]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<a id="quiz-14-3"></a>

## Practical quiz

> [!TIP]
> Training errors [0.8,0.4,0.2] accompany validation [1.0,0.7,0.9]. Which candidate has best declared validation error? Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.3.md) · [Fresh retry](practice/14.3.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [14.3.1 Compare coupled and decoupled adaptive decay](01-compare-coupled-and-decoupled-adaptive-decay.md)
- [14.3.2 Save a checkpoint using development performance](02-save-a-checkpoint-using-development-performance.md)
- [14.3.3 Constrain a tree before comparing errors](03-constrain-a-tree-before-comparing-errors.md)

> [!TIP]
> [Compare penalty objectives, dropout, smoothing, pruning and saved checkpoints](../../docs/advanced-depth-workshop.md#penalties).
<!-- learning-navigation: start 14.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 11 of 20 in this chapter**
> 📍 Course step 266 of 579 · Current lesson 14.3
>
> **[Next → 14.3.1 Compare coupled and decoupled adaptive decay](01-compare-coupled-and-decoupled-adaptive-decay.md#compare-coupled-and-decoupled-adaptive-decay)**
>
> [← Previous · 14.2.4 Check finite values and clip a gradient deliberately](../02-optimization-algorithms/04-check-finite-values-and-clip-a-gradient-deliberately.md#check-finite-values-and-clip-a-gradient-deliberately)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-3)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/03-regularization-techniques/figures/14.3.png)

<!-- learning-navigation: end 14.3 bottom -->
