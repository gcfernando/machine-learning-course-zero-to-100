<!-- node-id: 18.3.3; role: section -->
# Distinguish dropout training and evaluation
<!-- learning-navigation: start 18.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 12 of 24 in this chapter**
> 📍 Course step 328 of 579 · Current lesson 18.3.3
>
> **[Next → 18.3.4 Accumulate the same gradient under a declared reduction](04-accumulate-the-same-gradient-under-a-declared-reduction.md#accumulate-the-same-gradient-under-a-declared-reduction)**
>
> [← Previous · 18.3.2 Name the dimensions used for normalization](02-name-the-dimensions-used-for-normalization.md#name-the-dimensions-used-for-normalization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-3-3)

<!-- learning-navigation: end 18.3.3 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

In inverted dropout, a training activation is kept with probability one minus p and scaled by the reciprocal keep probability. Its expectation matches the unmasked activation under the mask model. Evaluation disables this random masking. Weight decay, augmentation and early stopping constrain training differently. Stochastic depth drops residual branches under its stated scaling rule.

![Distinguish dropout training and evaluation. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.3.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/03-training-deep-networks/examples/18.3.3.py` using the CPU environment in the chapter README. The [full example](examples/18.3.3.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
torch.manual_seed(7)
layer=torch.nn.Dropout(p=.5)
x=torch.ones(1000)
layer.train()
training=layer(x)
layer.eval()
evaluation=layer(x)
values=[training.mean().item(),evaluation.mean().item()]
labels=['Observed training mean','Evaluation mean']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.962, 1.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-3-3"></a>

## Practical quiz

> [!TIP]
> For activation three with keep probability 0.5, state the possible training outputs and their expectation. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.3.3.md) · [Fresh retry](practice/18.3.3.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 18.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 12 of 24 in this chapter**
> 📍 Course step 328 of 579 · Current lesson 18.3.3
>
> **[Next → 18.3.4 Accumulate the same gradient under a declared reduction](04-accumulate-the-same-gradient-under-a-declared-reduction.md#accumulate-the-same-gradient-under-a-declared-reduction)**
>
> [← Previous · 18.3.2 Name the dimensions used for normalization](02-name-the-dimensions-used-for-normalization.md#name-the-dimensions-used-for-normalization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-3-3)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.3.png)

<!-- learning-navigation: end 18.3.3 bottom -->
