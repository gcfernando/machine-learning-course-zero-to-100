<!-- node-id: 18.5; role: topic -->
# Carry a state through ordered inputs
<!-- learning-navigation: start 18.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 17 of 24 in this chapter**
> 📍 Course step 333 of 579 · Current lesson 18.5
>
> **[Next → 18.5.1 Inspect a gated recurrent unit's shape](01-inspect-a-gated-recurrent-unit-s-shape.md#inspect-a-gated-recurrent-units-shape)**
>
> [← Previous · 18.4 Slide one shared filter across a signal](../04-convolutional-neural-networks-cnns/README.md#slide-one-shared-filter-across-a-signal)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-5)

<!-- learning-navigation: end 18.5 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

A sequence retains input order. A recurrence updates a hidden state using the current input and previous state. Backpropagation through time differentiates through these repeated uses of parameters. A sequence-to-sequence system encodes inputs and decodes outputs, with an explicit training and inference interface.

![Carry a state through ordered inputs. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/05-sequence-models/figures/18.5.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/05-sequence-models/examples/18.5.py` using the CPU environment in the chapter README. The [full example](examples/18.5.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
inputs=[1.,2.]
hidden=torch.tensor(0.)
values=[]
for value in inputs:
    hidden=torch.tanh(torch.tensor(value)+.5*hidden)
    values.append(hidden.item())
labels=['State after input one','State after input two']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.761594, 0.983041]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-5"></a>

## Practical quiz

> [!TIP]
> Reverse inputs to [2,1]. Is the final state guaranteed to be the same? Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.5.md) · [Fresh retry](practice/18.5.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [18.5.1 Inspect a gated recurrent unit's shape](01-inspect-a-gated-recurrent-unit-s-shape.md)
- [18.5.2 Mask future positions before attention](02-mask-future-positions-before-attention.md)
<!-- learning-navigation: start 18.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 17 of 24 in this chapter**
> 📍 Course step 333 of 579 · Current lesson 18.5
>
> **[Next → 18.5.1 Inspect a gated recurrent unit's shape](01-inspect-a-gated-recurrent-unit-s-shape.md#inspect-a-gated-recurrent-units-shape)**
>
> [← Previous · 18.4 Slide one shared filter across a signal](../04-convolutional-neural-networks-cnns/README.md#slide-one-shared-filter-across-a-signal)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-5)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/05-sequence-models/figures/18.5.png)

<!-- learning-navigation: end 18.5 bottom -->
