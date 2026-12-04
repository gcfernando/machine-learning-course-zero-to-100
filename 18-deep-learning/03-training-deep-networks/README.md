<!-- node-id: 18.3; role: topic -->
# Observe loss under repeated updates
<!-- learning-navigation: start 18.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 9 of 24 in this chapter**
> 📍 Course step 325 of 579 · Current lesson 18.3
>
> **[Next → 18.3.1 Set initialization scale from layer widths](01-set-initialization-scale-from-layer-widths.md#set-initialization-scale-from-layer-widths)**
>
> [← Previous · 18.2 Read a batch and its device](../02-deep-learning-frameworks/README.md#read-a-batch-and-its-device)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-3)

<!-- learning-navigation: end 18.3 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

Initialization, optimizer, batch order and numerical representation affect the training path. Record them before fitting. Development loss selects settings and checkpoints. Preserve final-test outcomes outside those choices.

![Observe loss under repeated updates. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/03-training-deep-networks/examples/18.3.py` using the CPU environment in the chapter README. The [full example](examples/18.3.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
weight=0.
values=[]
for step in range(6):
    values.append((weight-3)**2)
    weight-=.1*2*(weight-3)
labels=['Step '+str(i) for i in range(len(values))]
print([round(float(v),6) for v in values])
```

Expected output

```text
[9.0, 5.76, 3.6864, 2.359296, 1.509949, 0.966368]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

**Optimizers.** Gradient descent subtracts learning rate times the gradient. From a parameter of 3 with gradient 4 and rate 0.1, the new value is 2.6. Adaptive methods also track past gradients when choosing updates.

<a id="quiz-18-3"></a>

## Practical quiz

> [!TIP]
> Starting from zero with target three, calculate the first two weights at rate 0.1. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.3.md) · [Fresh retry](practice/18.3.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [18.3.1 Set initialization scale from layer widths](01-set-initialization-scale-from-layer-widths.md)
- [18.3.2 Name the dimensions used for normalization](02-name-the-dimensions-used-for-normalization.md)
- [18.3.3 Distinguish dropout training and evaluation](03-distinguish-dropout-training-and-evaluation.md)
- [18.3.4 Accumulate the same gradient under a declared reduction](04-accumulate-the-same-gradient-under-a-declared-reduction.md)
- [18.3.5 Check a tiny batch before scaling up](05-check-a-tiny-batch-before-scaling-up.md)
- [18.3.6 Prove a saved parameter set reloads correctly](06-prove-a-saved-parameter-set-reloads-correctly.md)
<!-- learning-navigation: start 18.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 9 of 24 in this chapter**
> 📍 Course step 325 of 579 · Current lesson 18.3
>
> **[Next → 18.3.1 Set initialization scale from layer widths](01-set-initialization-scale-from-layer-widths.md#set-initialization-scale-from-layer-widths)**
>
> [← Previous · 18.2 Read a batch and its device](../02-deep-learning-frameworks/README.md#read-a-batch-and-its-device)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-3)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.png)

<!-- learning-navigation: end 18.3 bottom -->
