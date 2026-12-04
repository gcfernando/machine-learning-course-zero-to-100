<!-- node-id: 18.4; role: topic -->
# Slide one shared filter across a signal

**By the end of this unit, you can apply one short convolution filter at consecutive positions.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → 18.4 Convolutional Neural Networks (CNNs)

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18 · Deep Learning](../README.md#deep-learning) introduces how to explain what a neural network can and cannot learn from the available call inputs.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Slide one shared filter across a signal](#lesson-18-4-part-1) · [2. Work it out · Apply one short convolution filter at consecutive positions](#lesson-18-4-part-2) · [3. Model and app · Which property of a signal is missing from two named tabular features?](#lesson-18-4-part-3) · [Practice and answers](#lesson-18-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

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

</details>

<a id="lesson-18-4-part-1"></a>

<p class="lesson-band"><strong>Topic 18.4 / Steps 1–3 · Slide one shared filter across a signal</strong></p>

<a id="lesson-18-4-step-1"></a>

## 1. Introduction: build intuition

On [2, 5, 6], subtract the left value from the right within each adjacent pair. Which property of a signal is missing from two named tabular features?

A convolution needs meaningful neighboring positions.

<a id="lesson-18-4-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

A convolutional layer reuses a local kernel across positions. Framework Conv operations commonly compute cross-correlation with the stored kernel. Stride and padding determine output length; stacking layers changes the receptive field. Pooling summarizes regions. Parameter sharing supports translation equivariance under appropriate boundary and stride assumptions. LeNet, AlexNet, VGG, Inception, ResNet, DenseNet, MobileNet, EfficientNet and ConvNeXt make different tradeoffs in depth, connections and efficiency. One-, two- and three-dimensional variants serve sequences, images and volumes.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Use convolution on ordered signals or grids with meaningful local neighborhoods.

<a id="lesson-18-4-part-2"></a>

<p class="lesson-band"><strong>Topic 18.4 / Steps 4–5 · Work it out · Apply one short convolution filter at consecutive positions</strong></p>

<a id="lesson-18-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![Slide one shared filter across a signal. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/04-convolutional-neural-networks-cnns/figures/18.4.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** On [2, 5, 6], subtract the left value from the right within each adjacent pair. Use this case to apply one short convolution filter at consecutive positions.

**Worked reasoning.** The outputs three and one describe two local changes.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>signal</code> | <code>[[[1, 2, 3, 4]]]</code> |
| Line 4 · <code>kernel</code> | <code>[[[1, 0, -1]]]</code> |
| Line 6 · <code>values</code> | <code>[-2, -2]</code> |
| Terminal · final line | <code>[-2.0, -2.0]</code> |

</details>

**Run the miniature calculation.**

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

<details markdown="1"><summary>Shared project comparison · metadata</summary>

**Hand check on the call records.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from orientation import inputs
    row = train[2]
    print(sorted(row))
    print(inputs(row))

</details>

<a id="lesson-18-4-part-3"></a>

<p class="lesson-band"><strong>Topic 18.4 / Steps 6–7 · Model and app · Which property of a signal is missing from two named tabular features?</strong></p>

<a id="lesson-18-4-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

A convolution needs meaningful neighboring positions. Two named tabular features supply neither a waveform nor an image grid.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Two named tabular features supply neither a waveform nor an image grid.

The two form inputs cannot carry a document, recording, image or later outcome. A technique requiring additional observations needs its own data and contract before it could enter this flow.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 1,
      "channel": "email"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.3300667101918393,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-18-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use signal [2,4,6,8] with the same cross-correlation kernel and no padding. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.4.md) · [Fresh retry](practice/18.4.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-18-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A convolution needs meaningful neighboring positions. Two named tabular features supply neither a waveform nor an image grid.

**Check your understanding.** Which property of a signal is missing from two named tabular features?

**Try it.** For the sequence [1, 2, 4], apply the two-position filter [−1, 1] without padding. What do the outputs describe?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-4)

**You’re ready to continue when you can apply one short convolution filter at consecutive positions** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.5 · Sequence Models](../05-sequence-models/README.md#carry-a-state-through-ordered-inputs). There you will order observations before using a sequence model.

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
