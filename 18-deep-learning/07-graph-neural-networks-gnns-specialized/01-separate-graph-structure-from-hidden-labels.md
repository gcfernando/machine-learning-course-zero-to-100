<!-- node-id: 18.7.1; role: section -->
# Separate graph structure from hidden labels
<!-- learning-navigation: start 18.7.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 22 of 24 in this chapter**
> 📍 Course step 338 of 579 · Current lesson 18.7.1
>
> **[Next → 18.8 Freeze a feature extractor deliberately](../08-transfer-learning-and-fine-tuning/README.md#freeze-a-feature-extractor-deliberately)**
>
> [← Previous · 18.7 Aggregate a declared neighborhood](README.md#aggregate-a-declared-neighborhood)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-7-1)

<!-- learning-navigation: end 18.7.1 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

An adjacency matrix records edge weights; a combinatorial Laplacian is degree minus adjacency. Homophily associates nearby labels or attributes, while heterophily can violate a neighbor-similarity assumption. Repeated averaging can oversmooth distinct nodes. Sampling changes which neighborhoods and normalization are seen. A transductive protocol may expose unlabeled test-node features and edges under its rules. An inductive new-node evaluation must exclude prohibited future nodes, edges and labels from fitting.

![Separate graph structure from hidden labels. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/07-graph-neural-networks-gnns-specialized/figures/18.7.1.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/07-graph-neural-networks-gnns-specialized/examples/18.7.1.py` using the CPU environment in the chapter README. The [full example](examples/18.7.1.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
adjacency=torch.tensor([[0.,1.,0.],[1.,0.,1.],[0.,1.,0.]])
degree=torch.diag(adjacency.sum(1))
laplacian=degree-adjacency
assert torch.equal(laplacian.sum(1),torch.zeros(3))
train_nodes=torch.tensor([0,1])
train_graph=adjacency[train_nodes][:,train_nodes]
print('training graph shape',tuple(train_graph.shape))
values=degree.diag().tolist()
labels=['Degree A','Degree B','Degree C']
print([round(float(v),6) for v in values])
```

Expected output

```text
training graph shape (2, 2)
[1.0, 2.0, 1.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-7-1"></a>

## Practical quiz

> [!TIP]
> For a graph-level holdout, can two copies of the same original graph appear on opposite sides after augmentation? Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.7.1.md) · [Fresh retry](practice/18.7.1.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 18.7.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 22 of 24 in this chapter**
> 📍 Course step 338 of 579 · Current lesson 18.7.1
>
> **[Next → 18.8 Freeze a feature extractor deliberately](../08-transfer-learning-and-fine-tuning/README.md#freeze-a-feature-extractor-deliberately)**
>
> [← Previous · 18.7 Aggregate a declared neighborhood](README.md#aggregate-a-declared-neighborhood)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-7-1)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/07-graph-neural-networks-gnns-specialized/figures/18.7.1.png)

<!-- learning-navigation: end 18.7.1 bottom -->
