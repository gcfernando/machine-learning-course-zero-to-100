<!-- node-id: 18.1.2; role: section -->
# Compare activations at a stated input
<!-- learning-navigation: start 18.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 4 of 24 in this chapter**
> 📍 Course step 320 of 579 · Current lesson 18.1.2
>
> **[Next → 18.1.3 Follow a gradient through a computation graph](03-follow-a-gradient-through-a-computation-graph.md#follow-a-gradient-through-a-computation-graph)**
>
> [← Previous · 18.1.1 Compose two layers with an activation](01-compose-two-layers-with-an-activation.md#compose-two-layers-with-an-activation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-1-2)

<!-- learning-navigation: end 18.1.2 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

Sigmoid and tanh saturate for large-magnitude inputs and their derivatives can become small. ReLU keeps positive inputs and clips negatives at zero; a zero region can stop its local gradient. Leaky ReLU and ELU retain a negative-side response. GELU and SiLU are smooth choices used in neural systems. GLU and SwiGLU multiply value and gate branches. Softmax normalizes class scores along a declared class dimension.

![Compare activations at a stated input. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.2.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/01-neural-network-fundamentals/examples/18.1.2.py` using the CPU environment in the chapter README. The [full example](examples/18.1.2.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
x=torch.tensor([1.])
values=[torch.sigmoid(x).item(),torch.tanh(x).item(),torch.relu(x).item(),torch.nn.functional.gelu(x).item(),torch.nn.functional.silu(x).item()]
labels=['Sigmoid','tanh','ReLU','GELU','SiLU']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.731059, 0.761594, 1.0, 0.841345, 0.731059]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-1-2"></a>

## Practical quiz

> [!TIP]
> At input zero, calculate sigmoid, tanh and ReLU. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.1.2.md) · [Fresh retry](practice/18.1.2.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 18.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 4 of 24 in this chapter**
> 📍 Course step 320 of 579 · Current lesson 18.1.2
>
> **[Next → 18.1.3 Follow a gradient through a computation graph](03-follow-a-gradient-through-a-computation-graph.md#follow-a-gradient-through-a-computation-graph)**
>
> [← Previous · 18.1.1 Compose two layers with an activation](01-compose-two-layers-with-an-activation.md#compose-two-layers-with-an-activation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-1-2)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.2.png)

<!-- learning-navigation: end 18.1.2 bottom -->
