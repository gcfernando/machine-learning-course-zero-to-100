<!-- node-id: 18.3.5; role: section -->
# Check a tiny batch before scaling up
<!-- learning-navigation: start 18.3.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 14 of 24 in this chapter**
> 📍 Course step 330 of 579 · Current lesson 18.3.5
>
> **[Next → 18.3.6 Prove a saved parameter set reloads correctly](06-prove-a-saved-parameter-set-reloads-correctly.md#prove-a-saved-parameter-set-reloads-correctly)**
>
> [← Previous · 18.3.4 Accumulate the same gradient under a declared reduction](04-accumulate-the-same-gradient-under-a-declared-reduction.md#accumulate-the-same-gradient-under-a-declared-reduction)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-3-5)

<!-- learning-navigation: end 18.3.5 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

Inspect loss, gradient norms and activation distributions on a tiny controlled batch. A model unable to fit a trivial batch may have a bad loss interface, optimizer state, missing gradients, a shape mismatch or insufficient capacity. Evaluation mode changes some layers, while disabled gradient recording is a separate setting. TensorBoard, MLflow and Weights & Biases can record events but cannot decide whether a split is valid.

![Check a tiny batch before scaling up. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.5.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/03-training-deep-networks/examples/18.3.5.py` using the CPU environment in the chapter README. The [full example](examples/18.3.5.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
torch.manual_seed(7)
model=torch.nn.Linear(1,1)
x=torch.tensor([[-1.],[0.],[1.]])
y=2*x+1
optimizer=torch.optim.SGD(model.parameters(),lr=.1)
values=[]
for epoch in range(60):
    optimizer.zero_grad()
    prediction=model(x)
    assert prediction.shape==y.shape
    loss=((prediction-y)**2).mean()
    if epoch in [0,59]:values.append(loss.item())
    loss.backward()
    assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters())
    optimizer.step()
labels=['Tiny-batch initial MSE','Tiny-batch final MSE']
print([round(float(v),6) for v in values])
```

Expected output

```text
[5.05133, 0.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-3-5"></a>

## Practical quiz

> [!TIP]
> Explain what to inspect if a binary target tensor has shape (3,) but model logits have shape (3,1). Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.3.5.md) · [Fresh retry](practice/18.3.5.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 18.3.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 14 of 24 in this chapter**
> 📍 Course step 330 of 579 · Current lesson 18.3.5
>
> **[Next → 18.3.6 Prove a saved parameter set reloads correctly](06-prove-a-saved-parameter-set-reloads-correctly.md#prove-a-saved-parameter-set-reloads-correctly)**
>
> [← Previous · 18.3.4 Accumulate the same gradient under a declared reduction](04-accumulate-the-same-gradient-under-a-declared-reduction.md#accumulate-the-same-gradient-under-a-declared-reduction)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-3-5)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.5.png)

<!-- learning-navigation: end 18.3.5 bottom -->
