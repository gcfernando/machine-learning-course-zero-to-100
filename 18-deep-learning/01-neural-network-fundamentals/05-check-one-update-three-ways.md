<!-- node-id: 18.1.5; role: section -->
# Check one update three ways
<!-- learning-navigation: start 18.1.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 7 of 24 in this chapter**
> 📍 Course step 323 of 579 · Current lesson 18.1.5
>
> **[Next → 18.2 Read a batch and its device](../02-deep-learning-frameworks/README.md#read-a-batch-and-its-device)**
>
> [← Previous · 18.1.4 Match logits and targets to the loss interface](04-match-logits-and-targets-to-the-loss-interface.md#match-logits-and-targets-to-the-loss-interface)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-1-5)

<!-- learning-navigation: end 18.1.5 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

At input three, weight two and target five, prediction is six and squared error is one. The manual gradient is two times residual one times input three, giving six. Compare it with autograd and a central finite difference using float64. Rate 0.1 moves the weight to 1.4, prediction to 4.2 and squared error to 0.64.

![Check one update three ways. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.5.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/01-neural-network-fundamentals/examples/18.1.5.py` using the CPU environment in the chapter README. The [full example](examples/18.1.5.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
weight=torch.tensor(2.,dtype=torch.float64,requires_grad=True)
loss=(3*weight-5)**2
loss.backward()
eps=1e-5
objective=lambda w:(3*w-5)**2
numeric=(objective(2+eps)-objective(2-eps))/(2*eps)
assert abs(weight.grad.item()-6)<1e-12 and abs(numeric-6)<1e-8
updated=weight.detach()-.1*weight.grad
values=[loss.item(),objective(updated.item())]
labels=['Before update loss','After update loss']
print([round(float(v),6) for v in values])
```

Expected output

```text
[1.0, 0.64]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-1-5"></a>

## Practical quiz

> [!TIP]
> Use rate 0.05 on the same initial fixture. Compute updated weight and loss. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.1.5.md) · [Fresh retry](practice/18.1.5.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 18.1.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 7 of 24 in this chapter**
> 📍 Course step 323 of 579 · Current lesson 18.1.5
>
> **[Next → 18.2 Read a batch and its device](../02-deep-learning-frameworks/README.md#read-a-batch-and-its-device)**
>
> [← Previous · 18.1.4 Match logits and targets to the loss interface](04-match-logits-and-targets-to-the-loss-interface.md#match-logits-and-targets-to-the-loss-interface)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-1-5)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.5.png)

<!-- learning-navigation: end 18.1.5 bottom -->
