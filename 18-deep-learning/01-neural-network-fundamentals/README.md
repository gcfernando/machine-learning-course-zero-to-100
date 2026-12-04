<!-- node-id: 18.1; role: topic -->
# Read a weighted input
<!-- learning-navigation: start 18.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 2 of 24 in this chapter**
> 📍 Course step 318 of 579 · Current lesson 18.1
>
> **[Next → 18.1.1 Compose two layers with an activation](01-compose-two-layers-with-an-activation.md#compose-two-layers-with-an-activation)**
>
> [← Previous · 18 Deep learning](../README.md#deep-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-1)

<!-- learning-navigation: end 18.1 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

A neuron combines weighted inputs and a bias before an activation. With input three, weight two and bias one, its preactivation is seven. A network composes these transformations. Parameters must be fitted using the permitted training data, and the layer's shape must agree with the input contract.

![Read a weighted input. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/01-neural-network-fundamentals/examples/18.1.py` using the CPU environment in the chapter README. The [full example](examples/18.1.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
x=torch.tensor([3.])
weight=torch.tensor([2.])
bias=torch.tensor([1.])
output=x*weight+bias
values=output.tolist()
labels=['Weighted input plus bias']
print([round(float(v),6) for v in values])
```

Expected output

```text
[7.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

**Artificial neurons.** With inputs (1,2), weights (3,1) and bias −1, the weighted sum is 4. A ReLU activation returns 4. Changing the first input to −2 gives a weighted sum of −5 and an output of zero.

<a id="quiz-18-1"></a>

## Practical quiz

> [!TIP]
> Use input four with the same weight and bias. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.1.md) · [Fresh retry](practice/18.1.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [18.1.1 Compose two layers with an activation](01-compose-two-layers-with-an-activation.md)
- [18.1.2 Compare activations at a stated input](02-compare-activations-at-a-stated-input.md)
- [18.1.3 Follow a gradient through a computation graph](03-follow-a-gradient-through-a-computation-graph.md)
- [18.1.4 Match logits and targets to the loss interface](04-match-logits-and-targets-to-the-loss-interface.md)
- [18.1.5 Check one update three ways](05-check-one-update-three-ways.md)
<!-- learning-navigation: start 18.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 2 of 24 in this chapter**
> 📍 Course step 318 of 579 · Current lesson 18.1
>
> **[Next → 18.1.1 Compose two layers with an activation](01-compose-two-layers-with-an-activation.md#compose-two-layers-with-an-activation)**
>
> [← Previous · 18 Deep learning](../README.md#deep-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-1)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.png)

<!-- learning-navigation: end 18.1 bottom -->
