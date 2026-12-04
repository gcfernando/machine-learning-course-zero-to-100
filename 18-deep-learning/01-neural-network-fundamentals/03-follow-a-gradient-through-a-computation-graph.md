<!-- node-id: 18.1.3; role: section -->
# Follow a gradient through a computation graph

**By the end of this unit, you can trace how a small change propagates forward and how derivatives multiply backward.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → [18.1 Neural Network Fundamentals](README.md#read-a-weighted-input) → 18.1.3 Forward Propagation and Backpropagation

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18.1 · Neural Network Fundamentals](README.md#read-a-weighted-input) introduces how to calculate a neuron’s weighted input before its activation.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Follow a gradient through a computation graph](#lesson-18-1-3-part-1) · [2. Work it out · Trace how a small change propagates forward and how derivatives multiply backward](#lesson-18-1-3-part-2) · [3. Model and app · How might a flat activation affect an earlier weight update?](#lesson-18-1-3-part-3) · [Practice and answers](#lesson-18-1-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 5 of 24 in this chapter**
> 📍 Course step 321 of 579 · Current lesson 18.1.3
>
> **[Next → 18.1.4 Match logits and targets to the loss interface](04-match-logits-and-targets-to-the-loss-interface.md#match-logits-and-targets-to-the-loss-interface)**
>
> [← Previous · 18.1.2 Compare activations at a stated input](02-compare-activations-at-a-stated-input.md#compare-activations-at-a-stated-input)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-1-3)

<!-- learning-navigation: end 18.1.3 top -->

</details>

<a id="lesson-18-1-3-part-1"></a>

<p class="lesson-band"><strong>Section 18.1.3 / Steps 1–3 · Follow a gradient through a computation graph</strong></p>

<a id="lesson-18-1-3-step-1"></a>

## 1. Introduction: build intuition

If a first stage doubles an input and the next triples it, a small input change is multiplied by six. How might a flat activation affect an earlier weight update?

Follow the dependence of loss on an upstream weight.

<a id="lesson-18-1-3-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

Backpropagation applies the chain rule in reverse through stored operations. It accumulates the effect of a parameter wherever that parameter was used. Reverse-mode automatic differentiation computes these derivatives mechanically; PyTorch autograd, TensorFlow GradientTape and JAX grad expose related interfaces under their own execution models.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-1-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Trace gradients when several dependent operations connect an input weight to a training loss.

<a id="lesson-18-1-3-part-2"></a>

<p class="lesson-band"><strong>Section 18.1.3 / Steps 4–5 · Work it out · Trace how a small change propagates forward and how derivatives multiply backward</strong></p>

<a id="lesson-18-1-3-step-4"></a>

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

![Follow a gradient through a computation graph. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.3.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-1-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If a first stage doubles an input and the next triples it, a small input change is multiplied by six. Use this case to trace how a small change propagates forward and how derivatives multiply backward.

**Worked reasoning.** For nonlinear stages, use each stage’s local slope at the current value.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.1.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>weight</code> | <code>2</code> |
| Line 4 · <code>prediction</code> | <code>6</code> |
| Line 7 · <code>values</code> | <code>[1, 6]</code> |
| Terminal · final line | <code>[1.0, 6.0]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/01-neural-network-fundamentals/examples/18.1.3.py` using the CPU environment in the chapter README. The [full example](examples/18.1.3.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
weight=torch.tensor(2.,dtype=torch.float64,requires_grad=True)
prediction=3*weight
loss=(prediction-5)**2
loss.backward()
values=[loss.item(),weight.grad.item()]
labels=['Squared loss','Gradient with respect to weight']
print([round(float(v),6) for v in values])
```

Expected output

```text
[1.0, 6.0]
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

<a id="lesson-18-1-3-part-3"></a>

<p class="lesson-band"><strong>Section 18.1.3 / Steps 6–7 · Model and app · How might a flat activation affect an earlier weight update?</strong></p>

<a id="lesson-18-1-3-step-6"></a>

## 6. Show how to apply the concept to a model

Follow the dependence of loss on an upstream weight. A flat activation can block the update even when the probability is wrong.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-1-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

A flat activation can block the update even when the probability is wrong.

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

<a id="quiz-18-1-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use input two, weight two and target three. Compute the squared loss and weight gradient. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.1.3.md) · [Fresh retry](practice/18.1.3.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-18-1-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Follow the dependence of loss on an upstream weight. A flat activation can block the update even when the probability is wrong.

**Check your understanding.** How might a flat activation affect an earlier weight update?

**Try it.** For a miniature graph h = 2w and L = h², find the derivative of L with respect to w at w = 1.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-1-3)

**You’re ready to continue when you can trace how a small change propagates forward and how derivatives multiply backward** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.1.4 · Output Layers and Losses](04-match-logits-and-targets-to-the-loss-interface.md#match-logits-and-targets-to-the-loss-interface). There you will match a binary model’s output representation to its loss function.

<!-- learning-navigation: start 18.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 5 of 24 in this chapter**
> 📍 Course step 321 of 579 · Current lesson 18.1.3
>
> **[Next → 18.1.4 Match logits and targets to the loss interface](04-match-logits-and-targets-to-the-loss-interface.md#match-logits-and-targets-to-the-loss-interface)**
>
> [← Previous · 18.1.2 Compare activations at a stated input](02-compare-activations-at-a-stated-input.md#compare-activations-at-a-stated-input)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-1-3)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.3.png)

<!-- learning-navigation: end 18.1.3 bottom -->
