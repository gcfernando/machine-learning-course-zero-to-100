<!-- node-id: 18.1.4; role: section -->
# Match logits and targets to the loss interface
<!-- learning-navigation: start 18.1.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 6 of 24 in this chapter**
> 📍 Course step 322 of 579 · Current lesson 18.1.4
>
> **[Next → 18.1.5 Check one update three ways](05-check-one-update-three-ways.md#check-one-update-three-ways)**
>
> [← Previous · 18.1.3 Follow a gradient through a computation graph](03-follow-a-gradient-through-a-computation-graph.md#follow-a-gradient-through-a-computation-graph)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-1-4)

<!-- learning-navigation: end 18.1.4 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

A logit is a raw real score. BCEWithLogitsLoss combines the stable binary sigmoid/log-loss calculation and expects floating targets aligned with the logits. CrossEntropyLoss expects raw multiclass logits and usually integer class indices for a single label. Apply sigmoid or softmax when interpreting probabilities, while preserving the loss interface. A real-valued regression output can use MSE.

![Match logits and targets to the loss interface. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.4.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/01-neural-network-fundamentals/examples/18.1.4.py` using the CPU environment in the chapter README. The [full example](examples/18.1.4.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
binary=torch.nn.BCEWithLogitsLoss()(torch.tensor([[0.]]),torch.tensor([[1.]]))
multiclass=torch.nn.CrossEntropyLoss()(torch.tensor([[0.,0.]]),torch.tensor([1],dtype=torch.long))
values=[binary.item(),multiclass.item()]
labels=['Binary logit zero, target one','Two equal class logits, class one']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.693147, 0.693147]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-1-4"></a>

## Practical quiz

> [!TIP]
> For two equal class logits [2,2] and true class zero, compute softmax probabilities and cross-entropy. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.1.4.md) · [Fresh retry](practice/18.1.4.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 18.1.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 6 of 24 in this chapter**
> 📍 Course step 322 of 579 · Current lesson 18.1.4
>
> **[Next → 18.1.5 Check one update three ways](05-check-one-update-three-ways.md#check-one-update-three-ways)**
>
> [← Previous · 18.1.3 Follow a gradient through a computation graph](03-follow-a-gradient-through-a-computation-graph.md#follow-a-gradient-through-a-computation-graph)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-1-4)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.4.png)

<!-- learning-navigation: end 18.1.4 bottom -->
