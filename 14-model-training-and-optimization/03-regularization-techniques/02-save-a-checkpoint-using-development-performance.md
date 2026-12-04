<!-- node-id: 14.3.2; role: section -->
# Save a checkpoint using development performance
<!-- learning-navigation: start 14.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 13 of 20 in this chapter**
> 📍 Course step 268 of 579 · Current lesson 14.3.2
>
> **[Next → 14.3.3 Constrain a tree before comparing errors](03-constrain-a-tree-before-comparing-errors.md#constrain-a-tree-before-comparing-errors)**
>
> [← Previous · 14.3.1 Compare coupled and decoupled adaptive decay](01-compare-coupled-and-decoupled-adaptive-decay.md#compare-coupled-and-decoupled-adaptive-decay)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-3-2)

<!-- learning-navigation: end 14.3.2 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

Early stopping selects a checkpoint using development evidence. Save the best state, then evaluate that state rather than the last epoch. Augmentation needs a transformation that preserves the required target. Dropout masks training activations under a declared scaling convention. Batch and layer normalization have different statistics and train/eval behavior. Mixup blends inputs and targets, CutMix replaces regions and mixes targets by area, and label smoothing/noise injection change the training task.

![Save a checkpoint using development performance. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/03-regularization-techniques/figures/14.3.2.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/03-regularization-techniques/examples/14.3.2.py`. The [complete script](examples/14.3.2.py) also writes the displayed plot. Its calculation is

```python
validation=[5.,3.,2.,2.4]
best=min(range(len(validation)),key=validation.__getitem__)
print('selected epoch',best+1)
values=validation
labels=['Epoch '+str(i+1) for i in range(len(values))]
print([round(float(v),6) for v in values])
```

Expected output

```text
selected epoch 3
[5.0, 3.0, 2.0, 2.4]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<a id="quiz-14-3-2"></a>

## Practical quiz

> [!TIP]
> Use validation losses [4,2.5,2.8,3]. Which checkpoint is saved and why is the last one different? Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.3.2.md) · [Fresh retry](practice/14.3.2.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 14.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 13 of 20 in this chapter**
> 📍 Course step 268 of 579 · Current lesson 14.3.2
>
> **[Next → 14.3.3 Constrain a tree before comparing errors](03-constrain-a-tree-before-comparing-errors.md#constrain-a-tree-before-comparing-errors)**
>
> [← Previous · 14.3.1 Compare coupled and decoupled adaptive decay](01-compare-coupled-and-decoupled-adaptive-decay.md#compare-coupled-and-decoupled-adaptive-decay)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-3-2)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/03-regularization-techniques/figures/14.3.2.png)

<!-- learning-navigation: end 14.3.2 bottom -->
