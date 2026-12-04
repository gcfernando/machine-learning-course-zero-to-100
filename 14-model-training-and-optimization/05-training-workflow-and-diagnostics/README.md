<!-- node-id: 14.5; role: topic -->
# Compare training progress with development behavior
<!-- learning-navigation: start 14.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 14 · 19 of 20 in this chapter**
> 📍 Course step 274 of 579 · Current lesson 14.5
>
> **[Next → 14.5.1 Check a gradient and its update before tuning](01-check-a-gradient-and-its-update-before-tuning.md#check-a-gradient-and-its-update-before-tuning)**
>
> [← Previous · 14.4.3 Audit an automated selection result](../04-hyperparameter-optimization/03-audit-an-automated-selection-result.md#audit-an-automated-selection-result)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-14-5)

<!-- learning-navigation: end 14.5 top -->

What changes in this small calculation, and what decision could its result support? Read the [chapter setup](../README.md) and complete the arithmetic/gradient bridges first.

A learning curve changes training-set size. A validation curve changes a hyperparameter. Both need the correct partition and a clearly stated metric. A tiny-batch overfit check can expose implementation errors, but it does not establish generalization. Record seeds, data versions, dependency versions and deterministic-operation settings with the run.

![Compare training progress with development behavior. Labels name the declared quantities and each bar prints its computed fixture value.](../../assets/figures/14-model-training-and-optimization/05-training-workflow-and-diagnostics/figures/14.5.png)

Read each bar together with its category label and printed number. This picture compares the declared fixture quantities. When a loss squares a unit, its unit changes too. A gradient, a parameter value and a probability should each be interpreted using the definitions above.

From the course folder run `python 14-model-training-and-optimization/05-training-workflow-and-diagnostics/examples/14.5.py`. The [complete script](examples/14.5.py) also writes the displayed plot. Its calculation is

```python
training=[1.,.6,.3,.1]
validation=[1.2,.9,.8,1.]
values=validation
labels=['Size 2','Size 4','Size 6','Size 8']
print([round(float(v),6) for v in values])
```

Expected output

```text
[1.2, 0.9, 0.8, 1.0]
```

The list preserves the stated order. A loop repeats the update in order, and `round` limits displayed precision. Keep full precision inside the calculation. An unknown name means a defining line or import was omitted; run the whole supplied file from the course folder. If an objective becomes nonfinite, stop and inspect input domain, shapes and arithmetic before comparing settings.

<a id="quiz-14-5"></a>

## Practical quiz

> [!TIP]
> The training error keeps falling while development error rises after size six. Name a hypothesis and one permitted check. Attempt this before opening the answer. Run a small calculation to check it, then explain the result using the stated objective and inputs.

<details><summary><strong>Optional hint</strong></summary>

Write one intermediate value before completing the next operation. Keep the order and units from the worked fixture.
</details>

[Worked answer](solutions/14.5.md) · [Fresh retry](practice/14.5.md)

You are ready when your result agrees and you can explain what was chosen from training or development. If you got stuck, revisit the worked calculation and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [14.5.1 Check a gradient and its update before tuning](01-check-a-gradient-and-its-update-before-tuning.md)

[Generate measured learning and validation curves](../labs/README.md)
<!-- learning-navigation: start 14.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 14 · 19 of 20 in this chapter**
> 📍 Course step 274 of 579 · Current lesson 14.5
>
> **[Next → 14.5.1 Check a gradient and its update before tuning](01-check-a-gradient-and-its-update-before-tuning.md#check-a-gradient-and-its-update-before-tuning)**
>
> [← Previous · 14.4.3 Audit an automated selection result](../04-hyperparameter-optimization/03-audit-an-automated-selection-result.md#audit-an-automated-selection-result)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-14) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-14-5)
> 🔎 [Open full-size figure](../../assets/figures/14-model-training-and-optimization/05-training-workflow-and-diagnostics/figures/14.5.png)

<!-- learning-navigation: end 14.5 bottom -->
