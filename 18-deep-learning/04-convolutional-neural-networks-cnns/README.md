<!-- node-id: 18.4; role: topic -->
# Slide one shared filter across a signal
<!-- learning-navigation: start 18.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 16 of 24 in this chapter**
> 📍 Course step 332 of 579 · Current lesson 18.4
>
> **[Next → 18.5 Carry a state through ordered inputs](../05-sequence-models/README.md#carry-a-state-through-ordered-inputs)**
>
> [← Previous · 18.3.6 Prove a saved parameter set reloads correctly](../03-training-deep-networks/06-prove-a-saved-parameter-set-reloads-correctly.md#prove-a-saved-parameter-set-reloads-correctly)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-4)

<!-- learning-navigation: end 18.4 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

A convolutional layer reuses a local kernel across positions. Framework Conv operations commonly compute cross-correlation with the stored kernel. Stride and padding determine output length; stacking layers changes the receptive field. Pooling summarizes regions. Parameter sharing supports translation equivariance under appropriate boundary and stride assumptions. LeNet, AlexNet, VGG, Inception, ResNet, DenseNet, MobileNet, EfficientNet and ConvNeXt make different tradeoffs in depth, connections and efficiency. One-, two- and three-dimensional variants serve sequences, images and volumes.

![Slide one shared filter across a signal. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/04-convolutional-neural-networks-cnns/figures/18.4.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/04-convolutional-neural-networks-cnns/examples/18.4.py` using the CPU environment in the chapter README. The [full example](examples/18.4.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
signal=torch.tensor([[[1.,2.,3.,4.]]])
kernel=torch.tensor([[[1.,0.,-1.]]])
output=torch.nn.functional.conv1d(signal,kernel)
values=output.flatten().tolist()
labels=['Window [1,2,3]','Window [2,3,4]']
print([round(float(v),6) for v in values])
```

Expected output

```text
[-2.0, -2.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-4"></a>

## Practical quiz

> [!TIP]
> Use signal [2,4,6,8] with the same cross-correlation kernel and no padding. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.4.md) · [Fresh retry](practice/18.4.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)
<!-- learning-navigation: start 18.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 16 of 24 in this chapter**
> 📍 Course step 332 of 579 · Current lesson 18.4
>
> **[Next → 18.5 Carry a state through ordered inputs](../05-sequence-models/README.md#carry-a-state-through-ordered-inputs)**
>
> [← Previous · 18.3.6 Prove a saved parameter set reloads correctly](../03-training-deep-networks/06-prove-a-saved-parameter-set-reloads-correctly.md#prove-a-saved-parameter-set-reloads-correctly)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-4)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/04-convolutional-neural-networks-cnns/figures/18.4.png)

<!-- learning-navigation: end 18.4 bottom -->
