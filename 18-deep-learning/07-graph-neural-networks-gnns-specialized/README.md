<!-- node-id: 18.7; role: topic -->
# Aggregate a declared neighborhood
<!-- learning-navigation: start 18.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 21 of 24 in this chapter**
> 📍 Course step 337 of 579 · Current lesson 18.7
>
> **[Next → 18.7.1 Separate graph structure from hidden labels](01-separate-graph-structure-from-hidden-labels.md#separate-graph-structure-from-hidden-labels)**
>
> [← Previous · 18.6 Inspect the information lost through a bottleneck](../06-autoencoders-and-representation-learning/README.md#inspect-the-information-lost-through-a-bottleneck)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-7)

<!-- learning-navigation: end 18.7 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

A graph represents entities as nodes and relationships as edges. Message passing combines neighbor information before updating each node. GCN, GraphSAGE and GAT differ in normalization, aggregation or attention. Node classification, link prediction and whole-graph classification have different split units. PyTorch Geometric and DGL provide graph interfaces. The CPU matrix example makes the aggregation explicit.

![Aggregate a declared neighborhood. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/07-graph-neural-networks-gnns-specialized/figures/18.7.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/07-graph-neural-networks-gnns-specialized/examples/18.7.py` using the CPU environment in the chapter README. The [full example](examples/18.7.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
adjacency=torch.tensor([[0.,1.,0.],[1.,0.,1.],[0.,1.,0.]])
features=torch.tensor([[1.],[2.],[4.]])
with_self=adjacency+torch.eye(3)
aggregation=with_self/with_self.sum(1,keepdim=True)
updated=aggregation@features
values=updated.flatten().tolist()
labels=['Node A','Node B','Node C']
print([round(float(v),6) for v in values])
```

Expected output

```text
[1.5, 2.333333, 3.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-7"></a>

## Practical quiz

> [!TIP]
> Use features [2,4,8] under the same graph and self-inclusive mean. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.7.md) · [Fresh retry](practice/18.7.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [18.7.1 Separate graph structure from hidden labels](01-separate-graph-structure-from-hidden-labels.md)
<!-- learning-navigation: start 18.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 21 of 24 in this chapter**
> 📍 Course step 337 of 579 · Current lesson 18.7
>
> **[Next → 18.7.1 Separate graph structure from hidden labels](01-separate-graph-structure-from-hidden-labels.md#separate-graph-structure-from-hidden-labels)**
>
> [← Previous · 18.6 Inspect the information lost through a bottleneck](../06-autoencoders-and-representation-learning/README.md#inspect-the-information-lost-through-a-bottleneck)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-7)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/07-graph-neural-networks-gnns-specialized/figures/18.7.png)

<!-- learning-navigation: end 18.7 bottom -->
