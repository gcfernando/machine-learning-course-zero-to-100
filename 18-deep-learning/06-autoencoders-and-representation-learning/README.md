<!-- node-id: 18.6; role: topic -->
# Inspect the information lost through a bottleneck
<!-- learning-navigation: start 18.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 20 of 24 in this chapter**
> 📍 Course step 336 of 579 · Current lesson 18.6
>
> **[Next → 18.7 Aggregate a declared neighborhood](../07-graph-neural-networks-gnns-specialized/README.md#aggregate-a-declared-neighborhood)**
>
> [← Previous · 18.5.2 Mask future positions before attention](../05-sequence-models/02-mask-future-positions-before-attention.md#mask-future-positions-before-attention)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-6)

<!-- learning-navigation: end 18.6 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

An autoencoder encodes an input and reconstructs it through a bottleneck or other constraint. Undercomplete, sparse and denoising objectives impose different constraints. A VAE models a latent distribution with a reconstruction term and divergence regularizer. Siamese and triplet objectives learn distances with declared pair or triplet semantics. A low reconstruction error does not by itself prove a representation useful for the downstream task.

![Inspect the information lost through a bottleneck. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/06-autoencoders-and-representation-learning/figures/18.6.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/06-autoencoders-and-representation-learning/examples/18.6.py` using the CPU environment in the chapter README. The [full example](examples/18.6.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
x=torch.tensor([1.,3.])
latent=x.mean()
reconstruction=latent.repeat(2)
error=((x-reconstruction)**2).mean()
print('latent',latent.item(),'reconstruction',reconstruction.tolist())
values=[error.item()]
labels=['Mean squared reconstruction error']
print([round(float(v),6) for v in values])
```

Expected output

```text
latent 2.0 reconstruction [2.0, 2.0]
[1.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-6"></a>

## Practical quiz

> [!TIP]
> Compress [2,6] to its mean and reconstruct both entries from that one number. Compute error. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.6.md) · [Fresh retry](practice/18.6.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 18.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 20 of 24 in this chapter**
> 📍 Course step 336 of 579 · Current lesson 18.6
>
> **[Next → 18.7 Aggregate a declared neighborhood](../07-graph-neural-networks-gnns-specialized/README.md#aggregate-a-declared-neighborhood)**
>
> [← Previous · 18.5.2 Mask future positions before attention](../05-sequence-models/02-mask-future-positions-before-attention.md#mask-future-positions-before-attention)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-6)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/06-autoencoders-and-representation-learning/figures/18.6.png)

<!-- learning-navigation: end 18.6 bottom -->
