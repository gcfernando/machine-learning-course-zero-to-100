<!-- node-id: 18.2; role: topic -->
# Read a batch and its device
<!-- learning-navigation: start 18.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 8 of 24 in this chapter**
> 📍 Course step 324 of 579 · Current lesson 18.2
>
> **[Next → 18.3 Observe loss under repeated updates](../03-training-deep-networks/README.md#observe-loss-under-repeated-updates)**
>
> [← Previous · 18.1.5 Check one update three ways](../01-neural-network-fundamentals/05-check-one-update-three-ways.md#check-one-update-three-ways)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-2)

<!-- learning-navigation: end 18.2 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

A tensor has values, shape, dtype and device. An nn.Module registers parameters and submodules. Dataset represents examples and DataLoader batches them. Framework execution models differ: TensorFlow/Keras exposes Sequential and Functional model APIs; Keras 3 can use different backends. JAX grad, jit and vmap transform functions, with Flax supplying neural modules. Lightning organizes PyTorch training. The CPU fixture checks the same batch idea without an accelerator.

![Read a batch and its device. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/02-deep-learning-frameworks/figures/18.2.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/02-deep-learning-frameworks/examples/18.2.py` using the CPU environment in the chapter README. The [full example](examples/18.2.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
from torch.utils.data import TensorDataset,DataLoader
x=torch.tensor([[1.],[2.],[3.],[4.]])
y=2*x+1
loader=DataLoader(TensorDataset(x,y),batch_size=2,shuffle=False)
values=[]
for features,targets in loader:
    assert features.shape==targets.shape==(2,1)
    values.append(float(targets.sum()))
print('device',x.device.type,'dtype',str(x.dtype))
labels=['First target batch sum','Second target batch sum']
print([round(float(v),6) for v in values])
```

Expected output

```text
device cpu dtype torch.float32
[8.0, 16.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-2"></a>

## Practical quiz

> [!TIP]
> Use inputs [0,1,2,3] with the same target rule and batch size. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.2.md) · [Fresh retry](practice/18.2.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 18.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 8 of 24 in this chapter**
> 📍 Course step 324 of 579 · Current lesson 18.2
>
> **[Next → 18.3 Observe loss under repeated updates](../03-training-deep-networks/README.md#observe-loss-under-repeated-updates)**
>
> [← Previous · 18.1.5 Check one update three ways](../01-neural-network-fundamentals/05-check-one-update-three-ways.md#check-one-update-three-ways)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-2)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/02-deep-learning-frameworks/figures/18.2.png)

<!-- learning-navigation: end 18.2 bottom -->
