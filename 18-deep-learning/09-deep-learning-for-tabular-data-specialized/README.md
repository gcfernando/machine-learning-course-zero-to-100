<!-- node-id: 18.9; role: topic -->
# Represent a category without inventing order
<!-- learning-navigation: start 18.9 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 24 of 24 in this chapter**
> 📍 Course step 340 of 579 · Current lesson 18.9
>
> **[Next → 19 Time Series Analysis and Forecasting](../../19-time-series-analysis-and-forecasting/README.md#time-series-analysis-and-forecasting)**
>
> [← Previous · 18.8 Freeze a feature extractor deliberately](../08-transfer-learning-and-fine-tuning/README.md#freeze-a-feature-extractor-deliberately)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-9)

<!-- learning-navigation: end 18.9 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

An embedding maps a category ID to a learned vector. Its ID is a lookup key, not a magnitude. MLPs can combine embeddings with numerical features. TabNet, FT-Transformer and tabular foundation models impose additional architectures or pretraining assumptions. Compare them with a strong boosted-tree baseline on identical permissible splits and resource budgets. Medium-sized table results do not establish that one family is always best.

![Represent a category without inventing order. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/09-deep-learning-for-tabular-data-specialized/figures/18.9.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/09-deep-learning-for-tabular-data-specialized/examples/18.9.py` using the CPU environment in the chapter README. The [full example](examples/18.9.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
embedding=torch.nn.Embedding(3,2)
with torch.no_grad():embedding.weight.copy_(torch.tensor([[1.,0.],[0.,1.],[0.,0.]]))
category=torch.tensor([1],dtype=torch.long)
numeric=torch.tensor([[3.]])
features=torch.cat([numeric,embedding(category)],dim=1)
print('combined shape',tuple(features.shape))
values=features.flatten().tolist()
labels=['Numerical feature','Embedding coordinate one','Embedding coordinate two']
print([round(float(v),6) for v in values])
```

Expected output

```text
combined shape (1, 3)
[3.0, 0.0, 1.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-9"></a>

## Practical quiz

> [!TIP]
> Use category zero and numerical value five. Show the combined feature vector. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.9.md) · [Fresh retry](practice/18.9.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 18.9 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 24 of 24 in this chapter**
> 📍 Course step 340 of 579 · Current lesson 18.9
>
> **[Next → 19 Time Series Analysis and Forecasting](../../19-time-series-analysis-and-forecasting/README.md#time-series-analysis-and-forecasting)**
>
> [← Previous · 18.8 Freeze a feature extractor deliberately](../08-transfer-learning-and-fine-tuning/README.md#freeze-a-feature-extractor-deliberately)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-9)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/09-deep-learning-for-tabular-data-specialized/figures/18.9.png)

<!-- learning-navigation: end 18.9 bottom -->
