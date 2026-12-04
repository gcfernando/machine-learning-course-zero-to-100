<!-- node-id: 18.3.4; role: section -->
# Accumulate the same gradient under a declared reduction
<!-- learning-navigation: start 18.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 13 of 24 in this chapter**
> 📍 Course step 329 of 579 · Current lesson 18.3.4
>
> **[Next → 18.3.5 Check a tiny batch before scaling up](05-check-a-tiny-batch-before-scaling-up.md#check-a-tiny-batch-before-scaling-up)**
>
> [← Previous · 18.3.3 Distinguish dropout training and evaluation](03-distinguish-dropout-training-and-evaluation.md#distinguish-dropout-training-and-evaluation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-3-4)

<!-- learning-navigation: end 18.3.4 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

To emulate a larger batch, sum micro-batch gradient contributions with the correct weights before taking one optimizer step. Mixed FP16/BF16 training changes range and precision. Loss scaling and finite-gradient checks address some underflow issues. Activation checkpointing recomputes selected intermediates to save memory. Compilation may add startup and shape constraints. Record warmup and schedule behavior with the run.

![Accumulate the same gradient under a declared reduction. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.4.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/03-training-deep-networks/examples/18.3.4.py` using the CPU environment in the chapter README. The [full example](examples/18.3.4.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
x=torch.tensor([1.,2.]);target=2*x
full=torch.tensor(0.,requires_grad=True)
((full*x-target)**2).mean().backward()
micro=torch.tensor(0.,requires_grad=True)
for value,answer in zip(x,target):
    ((micro*value-answer)**2/2).backward()
values=[full.grad.item(),micro.grad.item()]
labels=['Full-batch gradient','Accumulated micro gradients']
print([round(float(v),6) for v in values])
```

Expected output

```text
[-10.0, -10.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-3-4"></a>

## Practical quiz

> [!TIP]
> There are three equally sized micro-batches. What weight gives the same mean gradient as the full batch? Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.3.4.md) · [Fresh retry](practice/18.3.4.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 18.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 13 of 24 in this chapter**
> 📍 Course step 329 of 579 · Current lesson 18.3.4
>
> **[Next → 18.3.5 Check a tiny batch before scaling up](05-check-a-tiny-batch-before-scaling-up.md#check-a-tiny-batch-before-scaling-up)**
>
> [← Previous · 18.3.3 Distinguish dropout training and evaluation](03-distinguish-dropout-training-and-evaluation.md#distinguish-dropout-training-and-evaluation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-3-4)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.4.png)

<!-- learning-navigation: end 18.3.4 bottom -->
