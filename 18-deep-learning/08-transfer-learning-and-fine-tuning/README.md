<!-- node-id: 18.8; role: topic -->
# Freeze a feature extractor deliberately
<!-- learning-navigation: start 18.8 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 23 of 24 in this chapter**
> 📍 Course step 339 of 579 · Current lesson 18.8
>
> **[Next → 18.9 Represent a category without inventing order](../09-deep-learning-for-tabular-data-specialized/README.md#represent-a-category-without-inventing-order)**
>
> [← Previous · 18.7.1 Separate graph structure from hidden labels](../07-graph-neural-networks-gnns-specialized/01-separate-graph-structure-from-hidden-labels.md#separate-graph-structure-from-hidden-labels)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-8)

<!-- learning-navigation: end 18.8 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

A pretrained extractor can supply fixed features while a new head learns. Full fine-tuning updates more parameters and needs an appropriate data and compute budget. Discriminative rates assign different rates to parameter groups. Domain adaptation requires checking changes in population and labels. Parameter-efficient adapters update a limited subspace. Model hubs supply artifacts with their own version, preprocessing and license requirements. This exercise initializes a tiny local extractor and verifies freezing, without downloading a pretrained model.

![Freeze a feature extractor deliberately. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/08-transfer-learning-and-fine-tuning/figures/18.8.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/08-transfer-learning-and-fine-tuning/examples/18.8.py` using the CPU environment in the chapter README. The [full example](examples/18.8.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
backbone=torch.nn.Linear(1,1)
with torch.no_grad():backbone.weight.fill_(2);backbone.bias.zero_()
backbone.requires_grad_(False)
x=torch.tensor([[3.]])
feature=backbone(x)
assert not any(p.requires_grad for p in backbone.parameters())
values=[feature.item()]
labels=['Frozen feature for input three']
print([round(float(v),6) for v in values])
```

Expected output

```text
[6.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

**Knowledge distillation.** A student can learn from a teacher's probability vector, such as (0.7,0.2,0.1), alongside the observed class label. Compare both models on untouched examples and measure size or latency gains on the intended runtime.

<a id="quiz-18-8"></a>

## Practical quiz

> [!TIP]
> Use input four and explain which parameters the optimizer should receive when fitting only a new head. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.8.md) · [Fresh retry](practice/18.8.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 18.8 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 23 of 24 in this chapter**
> 📍 Course step 339 of 579 · Current lesson 18.8
>
> **[Next → 18.9 Represent a category without inventing order](../09-deep-learning-for-tabular-data-specialized/README.md#represent-a-category-without-inventing-order)**
>
> [← Previous · 18.7.1 Separate graph structure from hidden labels](../07-graph-neural-networks-gnns-specialized/01-separate-graph-structure-from-hidden-labels.md#separate-graph-structure-from-hidden-labels)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-8)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/08-transfer-learning-and-fine-tuning/figures/18.8.png)

<!-- learning-navigation: end 18.8 bottom -->
