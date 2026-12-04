<!-- node-id: 18.1; role: topic -->
# Read a weighted input

**By the end of this unit, you can calculate a neuron’s weighted input before its activation.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → 18.1 Neural Network Fundamentals

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 18.1.1 | Section | [Compose two layers with an activation](01-compose-two-layers-with-an-activation.md#compose-two-layers-with-an-activation) |
| 18.1.2 | Section | [Compare activations at a stated input](02-compare-activations-at-a-stated-input.md#compare-activations-at-a-stated-input) |
| 18.1.3 | Section | [Follow a gradient through a computation graph](03-follow-a-gradient-through-a-computation-graph.md#follow-a-gradient-through-a-computation-graph) |
| 18.1.4 | Section | [Match logits and targets to the loss interface](04-match-logits-and-targets-to-the-loss-interface.md#match-logits-and-targets-to-the-loss-interface) |
| 18.1.5 | Section | [Check one update three ways](05-check-one-update-three-ways.md#check-one-update-three-ways) |

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18 · Deep Learning](../README.md#deep-learning) introduces how to explain what a neural network can and cannot learn from the available call inputs.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Read a weighted input](#lesson-18-1-part-1) · [2. Work it out · Calculate a neuron’s weighted input before its activation](#lesson-18-1-part-2) · [3. Model and app · Which numeric value is actually multiplied by the fitted count weight?](#lesson-18-1-part-3) · [Practice and answers](#lesson-18-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 2 of 24 in this chapter**
> 📍 Course step 318 of 579 · Current lesson 18.1
>
> **[Next → 18.1.1 Compose two layers with an activation](01-compose-two-layers-with-an-activation.md#compose-two-layers-with-an-activation)**
>
> [← Previous · 18 Deep learning](../README.md#deep-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-1)

<!-- learning-navigation: end 18.1 top -->

</details>

<a id="lesson-18-1-part-1"></a>

<p class="lesson-band"><strong>Topic 18.1 / Steps 1–3 · Read a weighted input</strong></p>

<a id="lesson-18-1-step-1"></a>

## 1. Introduction: build intuition

Treat a weight as a multiplier and a bias as a fixed addition. Which numeric value is actually multiplied by the fitted count weight?

A weighted input multiplies a fitted weight by a number in the model's training units.

<a id="lesson-18-1-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

A neuron combines weighted inputs and a bias before an activation. With input three, weight two and bias one, its preactivation is seven. A network composes these transformations. Parameters must be fitted using the permitted training data, and the layer's shape must agree with the input contract.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Trace a weighted sum before adding nonlinear activations, layers or learning rules.

<a id="lesson-18-1-part-2"></a>

<p class="lesson-band"><strong>Topic 18.1 / Steps 4–5 · Work it out · Calculate a neuron’s weighted input before its activation</strong></p>

<a id="lesson-18-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-05-0 | 5 | email | 1 |

One earlier contact and five earlier contacts have the same unit. Their numerical distance depends on the scale chosen for analysis.

**Miniature example.**

![Read a weighted input. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Treat a weight as a multiplier and a bias as a fixed addition. Use this case to calculate a neuron’s weighted input before its activation.

**Worked reasoning.** Input two, weight three and bias one give seven before applying the next rule.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>x</code> | <code>[3]</code> |
| Line 4 · <code>weight</code> | <code>[2]</code> |
| Line 7 · <code>values</code> | <code>[7]</code> |
| Terminal · final line | <code>[7.0]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/01-neural-network-fundamentals/examples/18.1.py` using the CPU environment in the chapter README. The [full example](examples/18.1.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
x=torch.tensor([3.])
weight=torch.tensor([2.])
bias=torch.tensor([1.])
output=x*weight+bias
values=output.tolist()
labels=['Weighted input plus bias']
print([round(float(v),6) for v in values])
```

Expected output

```text
[7.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

**Artificial neurons.** With inputs (1,2), weights (3,1) and bias −1, the weighted sum is 4. A ReLU activation returns 4. Changing the first input to −2 gives a weighted sum of −5 and an output of zero.

<details markdown="1"><summary>Shared project comparison · scale</summary>

**Hand check on the call records.** For count 1 subtract the saved mean 2.625, then divide by the saved scale 1.653595: about −0.982708. Separately, a min–max transformation fitted on 0 to 5 would turn the constructed probe 6 into 6/5 = 1.2.

From the course folder run `python projects/pre-call/course_cases.py scale`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (scale)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `standardized_one` = `-0.982708`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scale = run(["scale"])["scale"]
    print(round((1 - scale["saved_mean"]) / scale["saved_scale"], 6))

</details>

<a id="lesson-18-1-part-3"></a>

<p class="lesson-band"><strong>Topic 18.1 / Steps 6–7 · Model and app · Which numeric value is actually multiplied by the fitted count weight?</strong></p>

<a id="lesson-18-1-step-6"></a>

## 6. Show how to apply the concept to a model

A weighted input multiplies a fitted weight by a number in the model's training units. The count enters after standardization.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The count enters after standardization.

The user enters a whole contact count. The backend performs the saved subtraction and division once. Sending a pre-scaled decimal breaches the raw-input contract.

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

<a id="quiz-18-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use input four with the same weight and bias. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.1.md) · [Fresh retry](practice/18.1.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [18.1.1 Compose two layers with an activation](01-compose-two-layers-with-an-activation.md)
- [18.1.2 Compare activations at a stated input](02-compare-activations-at-a-stated-input.md)
- [18.1.3 Follow a gradient through a computation graph](03-follow-a-gradient-through-a-computation-graph.md)
- [18.1.4 Match logits and targets to the loss interface](04-match-logits-and-targets-to-the-loss-interface.md)
- [18.1.5 Check one update three ways](05-check-one-update-three-ways.md)

<a id="lesson-18-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A weighted input multiplies a fitted weight by a number in the model's training units. The count enters after standardization.

**Check your understanding.** Which numeric value is actually multiplied by the fitted count weight?

**Try it.** In a miniature neuron, a count input of 3 has weight 0.5 and bias −1. What value enters the activation?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-1)

**You’re ready to continue when you can calculate a neuron’s weighted input before its activation** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.1.1 · From Perceptrons to Multilayer Networks](01-compose-two-layers-with-an-activation.md#compose-two-layers-with-an-activation). There you will trace one value through two layers and a nonlinear activation.

<!-- learning-navigation: start 18.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 2 of 24 in this chapter**
> 📍 Course step 318 of 579 · Current lesson 18.1
>
> **[Next → 18.1.1 Compose two layers with an activation](01-compose-two-layers-with-an-activation.md#compose-two-layers-with-an-activation)**
>
> [← Previous · 18 Deep learning](../README.md#deep-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-1)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.png)

<!-- learning-navigation: end 18.1 bottom -->
