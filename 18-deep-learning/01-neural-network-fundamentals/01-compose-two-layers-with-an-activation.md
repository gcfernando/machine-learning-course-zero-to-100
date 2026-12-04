<!-- node-id: 18.1.1; role: section -->
# Compose two layers with an activation
<!-- learning-navigation: start 18.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 3 of 24 in this chapter**
> 📍 Course step 319 of 579 · Current lesson 18.1.1
>
> **[Next → 18.1.2 Compare activations at a stated input](02-compare-activations-at-a-stated-input.md#compare-activations-at-a-stated-input)**
>
> [← Previous · 18.1 Read a weighted input](README.md#read-a-weighted-input)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-1-1)

<!-- learning-navigation: end 18.1.1 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

A multilayer perceptron adds hidden representations between input and output. Depth counts successive transformations, while width counts units in a layer. Biological inspiration is limited; these are numerical models with explicit objectives. Approximation theorems establish existence under assumptions and do not guarantee that finite training finds a useful solution.

![Compose two layers with an activation. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.1.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/01-neural-network-fundamentals/examples/18.1.1.py` using the CPU environment in the chapter README. The [full example](examples/18.1.1.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
x=torch.tensor([[1.,2.]])
hidden=torch.relu(x@torch.tensor([[1.,-1.],[1.,1.]]))
output=hidden@torch.ones((2,1))
print('hidden',hidden.tolist())
values=output.flatten().tolist()
labels=['Two-layer output']
print([round(float(v),6) for v in values])
```

Expected output

```text
hidden [[3.0, 1.0]]
[4.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-1-1"></a>

## Practical quiz

> [!TIP]
> Use input [2,1]. Compute hidden preactivations and ReLU output. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.1.1.md) · [Fresh retry](practice/18.1.1.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 18.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 3 of 24 in this chapter**
> 📍 Course step 319 of 579 · Current lesson 18.1.1
>
> **[Next → 18.1.2 Compare activations at a stated input](02-compare-activations-at-a-stated-input.md#compare-activations-at-a-stated-input)**
>
> [← Previous · 18.1 Read a weighted input](README.md#read-a-weighted-input)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-1-1)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.1.png)

<!-- learning-navigation: end 18.1.1 bottom -->
