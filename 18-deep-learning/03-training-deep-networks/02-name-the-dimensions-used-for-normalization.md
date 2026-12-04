<!-- node-id: 18.3.2; role: section -->
# Name the dimensions used for normalization
<!-- learning-navigation: start 18.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 11 of 24 in this chapter**
> 📍 Course step 327 of 579 · Current lesson 18.3.2
>
> **[Next → 18.3.3 Distinguish dropout training and evaluation](03-distinguish-dropout-training-and-evaluation.md#distinguish-dropout-training-and-evaluation)**
>
> [← Previous · 18.3.1 Set initialization scale from layer widths](01-set-initialization-scale-from-layer-widths.md#set-initialization-scale-from-layer-widths)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-3-2)

<!-- learning-navigation: end 18.3.2 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

Batch normalization uses batch statistics during training and stored running statistics during evaluation under its configuration. Layer normalization uses within-example feature statistics. Group normalization partitions channels; RMSNorm scales by root mean square without subtracting the mean. Different normalization axes produce different models.

![Name the dimensions used for normalization. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.2.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/03-training-deep-networks/examples/18.3.2.py` using the CPU environment in the chapter README. The [full example](examples/18.3.2.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
x=torch.tensor([[1.,3.]])
layer=torch.nn.LayerNorm(2,elementwise_affine=False,eps=1e-5)
normalized=layer(x)
values=normalized.flatten().tolist()
labels=['Feature one after LayerNorm','Feature two after LayerNorm']
print([round(float(v),6) for v in values])
```

Expected output

```text
[-0.999995, 0.999995]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-3-2"></a>

## Practical quiz

> [!TIP]
> Normalize [2,4] by subtracting its mean and dividing by its population standard deviation, ignoring epsilon for hand calculation. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.3.2.md) · [Fresh retry](practice/18.3.2.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 18.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 11 of 24 in this chapter**
> 📍 Course step 327 of 579 · Current lesson 18.3.2
>
> **[Next → 18.3.3 Distinguish dropout training and evaluation](03-distinguish-dropout-training-and-evaluation.md#distinguish-dropout-training-and-evaluation)**
>
> [← Previous · 18.3.1 Set initialization scale from layer widths](01-set-initialization-scale-from-layer-widths.md#set-initialization-scale-from-layer-widths)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-3-2)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.2.png)

<!-- learning-navigation: end 18.3.2 bottom -->
