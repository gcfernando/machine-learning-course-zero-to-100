<!-- node-id: 18.5.1; role: section -->
# Inspect a gated recurrent unit's shape

**By the end of this unit, you can count the hidden state values needed for a batch of sequences.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → [18.5 Sequence Models](README.md#carry-a-state-through-ordered-inputs) → 18.5.1 Recurrent Neural Networks (RNNs)

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18.5 · Sequence Models](README.md#carry-a-state-through-ordered-inputs) introduces how to order observations before using a sequence model.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Inspect a gated recurrent unit's shape](#lesson-18-5-1-part-1) · [2. Work it out · Count the hidden state values needed for a batch of sequences](#lesson-18-5-1-part-2) · [3. Model and app · What distinguishes a batch axis from a sequence axis?](#lesson-18-5-1-part-3) · [Practice and answers](#lesson-18-5-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 18 of 24 in this chapter**
> 📍 Course step 334 of 579 · Current lesson 18.5.1
>
> **[Next → 18.5.2 Mask future positions before attention](02-mask-future-positions-before-attention.md#mask-future-positions-before-attention)**
>
> [← Previous · 18.5 Carry a state through ordered inputs](README.md#carry-a-state-through-ordered-inputs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-5-1)

<!-- learning-navigation: end 18.5.1 top -->

</details>

<a id="lesson-18-5-1-part-1"></a>

<p class="lesson-band"><strong>Section 18.5.1 / Steps 1–3 · Inspect a gated recurrent unit&#x27;s shape</strong></p>

<a id="lesson-18-5-1-step-1"></a>

## 1. Introduction: build intuition

Three customer sequences with a hidden state of width two each need six numbers for one state per sequence. What distinguishes a batch axis from a sequence axis?

Declare the batch, sequence and hidden-state dimensions.

<a id="lesson-18-5-1-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

RNNs reuse state-transition parameters across time. Long chains can attenuate or amplify gradients. LSTM adds a cell state and gates; GRU uses a different gating structure. A bidirectional model sees future positions and is unsuitable for a strictly pre-event prediction unless those positions are already available. Stacked layers add depth across representations.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-5-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Check batch, time, direction and hidden dimensions before connecting recurrent outputs to a prediction head.

<a id="lesson-18-5-1-part-2"></a>

<p class="lesson-band"><strong>Section 18.5.1 / Steps 4–5 · Work it out · Count the hidden state values needed for a batch of sequences</strong></p>

<a id="lesson-18-5-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Four channel names occupy just two distinct positions when written as indicators. Equal positions do not imply equal outcomes.

![Two distinct events coincide in feature space](../../assets/figures/pre-call/two-calls.png)

*Two distinct events coincide in feature space.*

**Miniature example.**

![Inspect a gated recurrent unit's shape. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/05-sequence-models/figures/18.5.1.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-5-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Three customer sequences with a hidden state of width two each need six numbers for one state per sequence. Use this case to count the hidden state values needed for a batch of sequences.

**Worked reasoning.** Time steps and state width play different roles.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.5.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 5 · <code>sequence</code> | <code>[[[1], [2], [3]]]</code> |
| Line 6 · <code>state</code> | <code>[[[-0.0536232, -0.0523387]]]</code> |
| Line 8 · <code>values</code> | <code>[1, 3, 2]</code> |
| Terminal · final line | <code>[1.0, 3.0, 2.0]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/05-sequence-models/examples/18.5.1.py` using the CPU environment in the chapter README. The [full example](examples/18.5.1.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
torch.manual_seed(7)
layer=torch.nn.GRU(input_size=1,hidden_size=2,batch_first=True)
sequence=torch.tensor([[[1.],[2.],[3.]]])
output,state=layer(sequence)
assert output.shape==(1,3,2) and state.shape==(1,1,2)
values=[output.shape[0],output.shape[1],output.shape[2]]
labels=['Batch size','Time steps','Hidden width']
print([round(float(v),6) for v in values])
```

Expected output

```text
[1.0, 3.0, 2.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<details markdown="1"><summary>Shared project comparison · representation</summary>

**Hand check on the call records.** Write a row per call in email, phone order: (0,1), (0,1), (1,0), (1,0). Count four rows, two columns and two distinct row values. Each column has squared length two.

From the course folder run `python projects/pre-call/course_cases.py representation`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (representation)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `shape` = `[4, 2]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    channels = ("email", "phone")
    encoded = [tuple(int(r["channel"] == c) for c in channels) for r in train[:4]]
    print(encoded, len(set(encoded)))

</details>

<a id="lesson-18-5-1-part-3"></a>

<p class="lesson-band"><strong>Section 18.5.1 / Steps 6–7 · Model and app · What distinguishes a batch axis from a sequence axis?</strong></p>

<a id="lesson-18-5-1-step-6"></a>

## 6. Show how to apply the concept to a model

Declare the batch, sequence and hidden-state dimensions. Independent calls in an ordinary batch are not a sequence for one customer.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-5-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Independent calls in an ordinary batch are not a sequence for one customer.

The browser submits a raw count and a name. The model's numeric array is constructed on the server in saved order, so the user need not know which position denotes email.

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

<a id="quiz-18-5-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> For batch size two, sequence length five and hidden width four, state output shape for a batch-first single-direction GRU. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.5.1.md) · [Fresh retry](practice/18.5.1.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-18-5-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Declare the batch, sequence and hidden-state dimensions. Independent calls in an ordinary batch are not a sequence for one customer.

**Check your understanding.** What distinguishes a batch axis from a sequence axis?

**Try it.** A recurrent unit has hidden width 5. With four customer sequences in a batch, how many hidden values describe their states at one layer and time?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-5-1)

**You’re ready to continue when you can count the hidden state values needed for a batch of sequences** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.5.2 · Attention and Transformers](02-mask-future-positions-before-attention.md#mask-future-positions-before-attention). There you will check what an attention mechanism may see at prediction time.

<!-- learning-navigation: start 18.5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 18 of 24 in this chapter**
> 📍 Course step 334 of 579 · Current lesson 18.5.1
>
> **[Next → 18.5.2 Mask future positions before attention](02-mask-future-positions-before-attention.md#mask-future-positions-before-attention)**
>
> [← Previous · 18.5 Carry a state through ordered inputs](README.md#carry-a-state-through-ordered-inputs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-5-1)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/05-sequence-models/figures/18.5.1.png)

<!-- learning-navigation: end 18.5.1 bottom -->
