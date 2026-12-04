<!-- node-id: 18.5.2; role: section -->
# Mask future positions before attention
<!-- learning-navigation: start 18.5.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 19 of 24 in this chapter**
> 📍 Course step 335 of 579 · Current lesson 18.5.2
>
> **[Next → 18.6 Inspect the information lost through a bottleneck](../06-autoencoders-and-representation-learning/README.md#inspect-the-information-lost-through-a-bottleneck)**
>
> [← Previous · 18.5.1 Inspect a gated recurrent unit's shape](01-inspect-a-gated-recurrent-unit-s-shape.md#inspect-a-gated-recurrent-units-shape)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-5-2)

<!-- learning-navigation: end 18.5.2 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

Scaled dot-product attention turns query-key similarities into weights and mixes values. Divide scores by square root of key width before softmax. A causal mask removes future keys for a decoder position. Multi-head attention gives separate subspaces. Positional encodings, including sinusoidal, learned or rotary forms, supply order information. Transformer blocks combine attention, feed-forward layers, residual paths and normalization. Encoder-only, decoder-only and encoder-decoder designs impose different visibility. Full pairwise attention has quadratic score storage in sequence length; efficient kernels such as FlashAttention reduce materialization costs while sparse/linear variants change the computation. MoE routes inputs to selected experts and state-space models supply different sequence mechanisms.

![Mask future positions before attention. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/05-sequence-models/figures/18.5.2.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/05-sequence-models/examples/18.5.2.py` using the CPU environment in the chapter README. The [full example](examples/18.5.2.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
q=torch.eye(2);k=torch.eye(2);v=torch.tensor([[2.,0.],[0.,4.]])
scores=q@k.T/(2**.5)
scores=scores.masked_fill(torch.triu(torch.ones(2,2,dtype=torch.bool),diagonal=1),float('-inf'))
weights=torch.softmax(scores,dim=-1)
output=weights@v
assert torch.allclose(weights.sum(-1),torch.ones(2))
print('attention output',output.tolist())
values=weights.flatten().tolist()
labels=['Query1/key1','Query1/key2 masked','Query2/key1','Query2/key2']
print([round(float(v),6) for v in values])
```

Expected output

```text
attention output [[2.0, 0.0], [0.6604769229888916, 2.679046154022217]]
[1.0, 0.0, 0.330238, 0.669762]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-5-2"></a>

## Practical quiz

> [!TIP]
> For the first position in this causal two-token fixture, which value can contribute? Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.5.2.md) · [Fresh retry](practice/18.5.2.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 18.5.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 19 of 24 in this chapter**
> 📍 Course step 335 of 579 · Current lesson 18.5.2
>
> **[Next → 18.6 Inspect the information lost through a bottleneck](../06-autoencoders-and-representation-learning/README.md#inspect-the-information-lost-through-a-bottleneck)**
>
> [← Previous · 18.5.1 Inspect a gated recurrent unit's shape](01-inspect-a-gated-recurrent-unit-s-shape.md#inspect-a-gated-recurrent-units-shape)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-5-2)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/05-sequence-models/figures/18.5.2.png)

<!-- learning-navigation: end 18.5.2 bottom -->
