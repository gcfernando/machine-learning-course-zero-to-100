<!-- node-id: 18.3.1; role: section -->
# Set initialization scale from layer widths
<!-- learning-navigation: start 18.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 10 of 24 in this chapter**
> 📍 Course step 326 of 579 · Current lesson 18.3.1
>
> **[Next → 18.3.2 Name the dimensions used for normalization](02-name-the-dimensions-used-for-normalization.md#name-the-dimensions-used-for-normalization)**
>
> [← Previous · 18.3 Observe loss under repeated updates](README.md#observe-loss-under-repeated-updates)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-3-1)

<!-- learning-navigation: end 18.3.1 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

Glorot/Xavier scale balances incoming and outgoing widths under its assumptions. He/Kaiming scale accounts for rectifying activations using an appropriate fan convention. These rules help preserve signal scales under approximate independence assumptions, but do not validate a complete deep network.

![Set initialization scale from layer widths. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.1.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/03-training-deep-networks/examples/18.3.1.py` using the CPU environment in the chapter README. The [full example](examples/18.3.1.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
fan_in=4;fan_out=4
values=[2/(fan_in+fan_out),2/fan_in]
labels=['Glorot normal variance','He normal variance']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.25, 0.5]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-3-1"></a>

## Practical quiz

> [!TIP]
> Use fan_in eight and fan_out eight. Compute both proposed variances. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.3.1.md) · [Fresh retry](practice/18.3.1.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 18.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 10 of 24 in this chapter**
> 📍 Course step 326 of 579 · Current lesson 18.3.1
>
> **[Next → 18.3.2 Name the dimensions used for normalization](02-name-the-dimensions-used-for-normalization.md#name-the-dimensions-used-for-normalization)**
>
> [← Previous · 18.3 Observe loss under repeated updates](README.md#observe-loss-under-repeated-updates)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-3-1)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.1.png)

<!-- learning-navigation: end 18.3.1 bottom -->
