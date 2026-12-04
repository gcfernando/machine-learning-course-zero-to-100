<!-- node-id: 18.1.2; role: section -->
# Compare activations at a stated input

**By the end of this unit, you can compare two activation functions on the same input.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → [18.1 Neural Network Fundamentals](README.md#read-a-weighted-input) → 18.1.2 Activation Functions

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18.1 · Neural Network Fundamentals](README.md#read-a-weighted-input) introduces how to calculate a neuron’s weighted input before its activation.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Compare activations at a stated input](#lesson-18-1-2-part-1) · [2. Work it out · Compare two activation functions on the same input](#lesson-18-1-2-part-2) · [3. Model and app · Why check an activation on both sides of a bend?](#lesson-18-1-2-part-3) · [Practice and answers](#lesson-18-1-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 4 of 24 in this chapter**
> 📍 Course step 320 of 579 · Current lesson 18.1.2
>
> **[Next → 18.1.3 Follow a gradient through a computation graph](03-follow-a-gradient-through-a-computation-graph.md#follow-a-gradient-through-a-computation-graph)**
>
> [← Previous · 18.1.1 Compose two layers with an activation](01-compose-two-layers-with-an-activation.md#compose-two-layers-with-an-activation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-1-2)

<!-- learning-navigation: end 18.1.2 top -->

</details>

<a id="lesson-18-1-2-part-1"></a>

<p class="lesson-band"><strong>Section 18.1.2 / Steps 1–3 · Compare activations at a stated input</strong></p>

<a id="lesson-18-1-2-step-1"></a>

## 1. Introduction: build intuition

At input zero, ReLU takes the larger of zero and zero. Why check an activation on both sides of a bend?

A nonlinear activation changes both the output and how a training correction travels backward.

<a id="lesson-18-1-2-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

Sigmoid and tanh saturate for large-magnitude inputs and their derivatives can become small. ReLU keeps positive inputs and clips negatives at zero; a zero region can stop its local gradient. Leaky ReLU and ELU retain a negative-side response. GELU and SiLU are smooth choices used in neural systems. GLU and SwiGLU multiply value and gate branches. Softmax normalizes class scores along a declared class dimension.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-1-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Select an activation for the range and gradient behavior required at that layer.

<a id="lesson-18-1-2-part-2"></a>

<p class="lesson-band"><strong>Section 18.1.2 / Steps 4–5 · Work it out · Compare two activation functions on the same input</strong></p>

<a id="lesson-18-1-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The four labels include two zeros and two ones. A shared probability guess incurs different errors on those outcomes.

![Four outcomes trace the error as the constant probability changes](../../assets/figures/pre-call/four-call-loss.png)

*Four outcomes trace the error as the constant probability changes.*

**Miniature example.**

![Compare activations at a stated input. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.2.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-1-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** At input zero, ReLU takes the larger of zero and zero. Use this case to compare two activation functions on the same input.

**Worked reasoning.** The sigmoid gives one half. Their output ranges make them useful for different purposes.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.1.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>x</code> | <code>[1]</code> |
| Line 4 · <code>values</code> | <code>[0.731059, 0.761594, 1, 0.841345, 0.731059]</code> |
| Terminal · final line | <code>[0.731059, 0.761594, 1.0, 0.841345, 0.731059]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/01-neural-network-fundamentals/examples/18.1.2.py` using the CPU environment in the chapter README. The [full example](examples/18.1.2.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
x=torch.tensor([1.])
values=[torch.sigmoid(x).item(),torch.tanh(x).item(),torch.relu(x).item(),torch.nn.functional.gelu(x).item(),torch.nn.functional.silu(x).item()]
labels=['Sigmoid','tanh','ReLU','GELU','SiLU']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.731059, 0.761594, 1.0, 0.841345, 0.731059]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<details markdown="1"><summary>Shared project comparison · loss</summary>

**Hand check on the call records.** Start at 0.25. For the two ones the squared error is 0.5625 each; for the zeros it is 0.0625 each. The mean is 0.3125. A step of 0.25 against slope −0.5 raises the guess to 0.375 and lowers the mean to 0.265625.

From the course folder run `python projects/pre-call/course_cases.py loss`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (loss)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `after` = `0.265625`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    flags = [r["subscribed_within_7d"] for r in train[:4]]
    for guess in (0.25, 0.375, 0.5):
        error = sum((guess - flag) ** 2 for flag in flags) / len(flags)
        print(guess, error)

</details>

<a id="lesson-18-1-2-part-3"></a>

<p class="lesson-band"><strong>Section 18.1.2 / Steps 6–7 · Model and app · Why check an activation on both sides of a bend?</strong></p>

<a id="lesson-18-1-2-step-6"></a>

## 6. Show how to apply the concept to a model

A nonlinear activation changes both the output and how a training correction travels backward. Evaluate the example on each side of its bend.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-1-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Evaluate the example on each side of its bend.

Training updates happen offline. Pressing the prediction button computes a forward score with fixed parameters and does not compute a new gradient.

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

<a id="quiz-18-1-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> At input zero, calculate sigmoid, tanh and ReLU. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.1.2.md) · [Fresh retry](practice/18.1.2.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-18-1-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A nonlinear activation changes both the output and how a training correction travels backward. Evaluate the example on each side of its bend.

**Check your understanding.** Why check an activation on both sides of a bend?

**Try it.** At input zero, what do ReLU and sigmoid output, and which might represent a binary probability?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-1-2)

**You’re ready to continue when you can compare two activation functions on the same input** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.1.3 · Forward Propagation and Backpropagation](03-follow-a-gradient-through-a-computation-graph.md#follow-a-gradient-through-a-computation-graph). There you will trace how a small change propagates forward and how derivatives multiply backward.

<!-- learning-navigation: start 18.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 4 of 24 in this chapter**
> 📍 Course step 320 of 579 · Current lesson 18.1.2
>
> **[Next → 18.1.3 Follow a gradient through a computation graph](03-follow-a-gradient-through-a-computation-graph.md#follow-a-gradient-through-a-computation-graph)**
>
> [← Previous · 18.1.1 Compose two layers with an activation](01-compose-two-layers-with-an-activation.md#compose-two-layers-with-an-activation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-1-2)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.2.png)

<!-- learning-navigation: end 18.1.2 bottom -->
