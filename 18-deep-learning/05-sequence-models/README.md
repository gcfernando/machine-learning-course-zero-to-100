<!-- node-id: 18.5; role: topic -->
# Carry a state through ordered inputs

**By the end of this unit, you can order observations before using a sequence model.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → 18.5 Sequence Models

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 18.5.1 | Section | [Inspect a gated recurrent unit's shape](01-inspect-a-gated-recurrent-unit-s-shape.md#inspect-a-gated-recurrent-units-shape) |
| 18.5.2 | Section | [Mask future positions before attention](02-mask-future-positions-before-attention.md#mask-future-positions-before-attention) |

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18 · Deep Learning](../README.md#deep-learning) introduces how to explain what a neural network can and cannot learn from the available call inputs.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Carry a state through ordered inputs](#lesson-18-5-part-1) · [2. Work it out · Order observations before using a sequence model](#lesson-18-5-part-2) · [3. Model and app · Why sort a customer's calls before proposing a recurrent input?](#lesson-18-5-part-3) · [Practice and answers](#lesson-18-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 17 of 24 in this chapter**
> 📍 Course step 333 of 579 · Current lesson 18.5
>
> **[Next → 18.5.1 Inspect a gated recurrent unit's shape](01-inspect-a-gated-recurrent-unit-s-shape.md#inspect-a-gated-recurrent-units-shape)**
>
> [← Previous · 18.4 Slide one shared filter across a signal](../04-convolutional-neural-networks-cnns/README.md#slide-one-shared-filter-across-a-signal)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-5)

<!-- learning-navigation: end 18.5 top -->

</details>

<a id="lesson-18-5-part-1"></a>

<p class="lesson-band"><strong>Topic 18.5 / Steps 1–3 · Carry a state through ordered inputs</strong></p>

<a id="lesson-18-5-step-1"></a>

## 1. Introduction: build intuition

A customer first receives email and later phone. Why sort a customer's calls before proposing a recurrent input?

Order the customer's two calls by prediction time before proposing a recurrent input.

<a id="lesson-18-5-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

A sequence retains input order. A recurrence updates a hidden state using the current input and previous state. Backpropagation through time differentiates through these repeated uses of parameters. A sequence-to-sequence system encodes inputs and decodes outputs, with an explicit training and inference interface.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Use recurrence for ordered events where prior information can legitimately affect the next prediction.

<a id="lesson-18-5-part-2"></a>

<p class="lesson-band"><strong>Topic 18.5 / Steps 4–5 · Work it out · Order observations before using a sequence model</strong></p>

<a id="lesson-18-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

**Miniature example.**

![Carry a state through ordered inputs. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/05-sequence-models/figures/18.5.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A customer first receives email and later phone. Use this case to order observations before using a sequence model.

**Worked reasoning.** Reversing the sequence makes the model read a different history even though the same two events remain.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>inputs</code> | <code>[1, 2]</code> |
| Line 4 · <code>hidden</code> | <code>0</code> |
| Terminal · final line | <code>[0.761594, 0.983041]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/05-sequence-models/examples/18.5.py` using the CPU environment in the chapter README. The [full example](examples/18.5.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
inputs=[1.,2.]
hidden=torch.tensor(0.)
values=[]
for value in inputs:
    hidden=torch.tanh(torch.tensor(value)+.5*hidden)
    values.append(hidden.item())
labels=['State after input one','State after input two']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.761594, 0.983041]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<details markdown="1"><summary>Shared project comparison · timing</summary>

**Hand check on the call records.** Start at January 1. Its seven-day outcome is recorded on January 11. At prediction time pass only earlier contact count and planned channel, then join the eventual answer using the event ID.

From the course folder run `python projects/pre-call/course_cases.py timing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `outcome_available_after_days` = `10`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from datetime import datetime
    row = train[0]
    start = datetime.fromisoformat(row["prediction_time_utc"])
    available = datetime.fromisoformat(row["label_available_at_utc"])
    print((available - start).days)

</details>

<a id="lesson-18-5-part-3"></a>

<p class="lesson-band"><strong>Topic 18.5 / Steps 6–7 · Model and app · Why sort a customer&#x27;s calls before proposing a recurrent input?</strong></p>

<a id="lesson-18-5-step-6"></a>

## 6. Show how to apply the concept to a model

Order the customer's two calls by prediction time before proposing a recurrent input. The first call cannot see the second.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

The first call cannot see the second.

Submit the request before contact begins. The browser has no field for eventual duration or subscription, and the backend rejects extra fields.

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

<a id="quiz-18-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Reverse inputs to [2,1]. Is the final state guaranteed to be the same? Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.5.md) · [Fresh retry](practice/18.5.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [18.5.1 Inspect a gated recurrent unit's shape](01-inspect-a-gated-recurrent-unit-s-shape.md)
- [18.5.2 Mask future positions before attention](02-mask-future-positions-before-attention.md)

<a id="lesson-18-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Order the customer's two calls by prediction time before proposing a recurrent input. The first call cannot see the second.

**Check your understanding.** Why sort a customer's calls before proposing a recurrent input?

**Try it.** Why must two calls from a customer be ordered before a recurrent model processes them?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-5)

**You’re ready to continue when you can order observations before using a sequence model** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.5.1 · Recurrent Neural Networks (RNNs)](01-inspect-a-gated-recurrent-unit-s-shape.md#inspect-a-gated-recurrent-units-shape). There you will count the hidden state values needed for a batch of sequences.

<!-- learning-navigation: start 18.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 17 of 24 in this chapter**
> 📍 Course step 333 of 579 · Current lesson 18.5
>
> **[Next → 18.5.1 Inspect a gated recurrent unit's shape](01-inspect-a-gated-recurrent-unit-s-shape.md#inspect-a-gated-recurrent-units-shape)**
>
> [← Previous · 18.4 Slide one shared filter across a signal](../04-convolutional-neural-networks-cnns/README.md#slide-one-shared-filter-across-a-signal)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-5)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/05-sequence-models/figures/18.5.png)

<!-- learning-navigation: end 18.5 bottom -->
