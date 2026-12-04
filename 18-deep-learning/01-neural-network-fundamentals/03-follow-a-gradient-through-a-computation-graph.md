<!-- node-id: 18.1.3; role: section -->
# Follow a gradient through a computation graph
<!-- learning-navigation: start 18.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 5 of 24 in this chapter**
> 📍 Course step 321 of 579 · Current lesson 18.1.3
>
> **[Next → 18.1.4 Match logits and targets to the loss interface](04-match-logits-and-targets-to-the-loss-interface.md#match-logits-and-targets-to-the-loss-interface)**
>
> [← Previous · 18.1.2 Compare activations at a stated input](02-compare-activations-at-a-stated-input.md#compare-activations-at-a-stated-input)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-1-3)

<!-- learning-navigation: end 18.1.3 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

Backpropagation applies the chain rule in reverse through stored operations. It accumulates the effect of a parameter wherever that parameter was used. Reverse-mode automatic differentiation computes these derivatives mechanically; PyTorch autograd, TensorFlow GradientTape and JAX grad expose related interfaces under their own execution models.

![Follow a gradient through a computation graph. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.3.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/01-neural-network-fundamentals/examples/18.1.3.py` using the CPU environment in the chapter README. The [full example](examples/18.1.3.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
weight=torch.tensor(2.,dtype=torch.float64,requires_grad=True)
prediction=3*weight
loss=(prediction-5)**2
loss.backward()
values=[loss.item(),weight.grad.item()]
labels=['Squared loss','Gradient with respect to weight']
print([round(float(v),6) for v in values])
```

Expected output

```text
[1.0, 6.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-1-3"></a>

## Practical quiz

> [!TIP]
> Use input two, weight two and target three. Compute the squared loss and weight gradient. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.1.3.md) · [Fresh retry](practice/18.1.3.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 18.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 5 of 24 in this chapter**
> 📍 Course step 321 of 579 · Current lesson 18.1.3
>
> **[Next → 18.1.4 Match logits and targets to the loss interface](04-match-logits-and-targets-to-the-loss-interface.md#match-logits-and-targets-to-the-loss-interface)**
>
> [← Previous · 18.1.2 Compare activations at a stated input](02-compare-activations-at-a-stated-input.md#compare-activations-at-a-stated-input)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-1-3)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.3.png)

<!-- learning-navigation: end 18.1.3 bottom -->
