<!-- node-id: 18.3.6; role: section -->
# Prove a saved parameter set reloads correctly
<!-- learning-navigation: start 18.3.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 15 of 24 in this chapter**
> 📍 Course step 331 of 579 · Current lesson 18.3.6
>
> **[Next → 18.4 Slide one shared filter across a signal](../04-convolutional-neural-networks-cnns/README.md#slide-one-shared-filter-across-a-signal)**
>
> [← Previous · 18.3.5 Check a tiny batch before scaling up](05-check-a-tiny-batch-before-scaling-up.md#check-a-tiny-batch-before-scaling-up)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-3-6)

<!-- learning-navigation: end 18.3.6 top -->

What does this tiny neural calculation change? Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

A checkpoint needs the parameters, architecture/version contract and any optimizer or scheduler state required for resumption. For inference parity, use the same preprocessing, dtype and evaluation settings. The supporting CPU run trains, chooses a development checkpoint, saves numeric JSON under a trusted digest and proves exact prediction equality after reloading.

![Prove a saved parameter set reloads correctly. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.6.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

From the course folder run `python 18-deep-learning/03-training-deep-networks/examples/18.3.6.py` using the CPU environment in the chapter README. The [full example](examples/18.3.6.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
from copy import deepcopy
model=torch.nn.Linear(1,1,dtype=torch.float64)
with torch.no_grad():
    model.weight.fill_(2);model.bias.fill_(1)
state=deepcopy(model.state_dict())
restored=torch.nn.Linear(1,1,dtype=torch.float64)
restored.load_state_dict(state)
model.eval();restored.eval()
with torch.no_grad():
    before=model(torch.tensor([[3.]],dtype=torch.float64))
    after=restored(torch.tensor([[3.]],dtype=torch.float64))
assert torch.equal(before,after)
values=[before.item(),after.item()]
labels=['Original prediction','Reloaded prediction']
print([round(float(v),6) for v in values])
```

Expected output

```text
[7.0, 7.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<a id="quiz-18-3-6"></a>

## Practical quiz

> [!TIP]
> Change only the restored bias to two after loading. Predict its output for input three and state whether parity still holds. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.3.6.md) · [Fresh retry](practice/18.3.6.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

[Run the complete CPU train/development/reload workflow](../training_run.py) · [Observed evidence](../evidence/training-run.json)
<!-- learning-navigation: start 18.3.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 15 of 24 in this chapter**
> 📍 Course step 331 of 579 · Current lesson 18.3.6
>
> **[Next → 18.4 Slide one shared filter across a signal](../04-convolutional-neural-networks-cnns/README.md#slide-one-shared-filter-across-a-signal)**
>
> [← Previous · 18.3.5 Check a tiny batch before scaling up](05-check-a-tiny-batch-before-scaling-up.md#check-a-tiny-batch-before-scaling-up)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-3-6)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.6.png)

<!-- learning-navigation: end 18.3.6 bottom -->
