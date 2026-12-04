<!-- node-id: 18.1.1; role: section -->
# Compose two layers with an activation

**By the end of this unit, you can trace one value through two layers and a nonlinear activation.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → [18.1 Neural Network Fundamentals](README.md#read-a-weighted-input) → 18.1.1 From Perceptrons to Multilayer Networks

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18.1 · Neural Network Fundamentals](README.md#read-a-weighted-input) introduces how to calculate a neuron’s weighted input before its activation.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Compose two layers with an activation](#lesson-18-1-1-part-1) · [2. Work it out · Trace one value through two layers and a nonlinear activation](#lesson-18-1-1-part-2) · [3. Model and app · What information does the second layer need from the first?](#lesson-18-1-1-part-3) · [Practice and answers](#lesson-18-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 3 of 24 in this chapter**
> 📍 Course step 319 of 579 · Current lesson 18.1.1
>
> **[Next → 18.1.2 Compare activations at a stated input](02-compare-activations-at-a-stated-input.md#compare-activations-at-a-stated-input)**
>
> [← Previous · 18.1 Read a weighted input](README.md#read-a-weighted-input)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-1-1)

<!-- learning-navigation: end 18.1.1 top -->

</details>

<a id="lesson-18-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 18.1.1 / Steps 1–3 · Compose two layers with an activation</strong></p>

<a id="lesson-18-1-1-step-1"></a>

## 1. Introduction: build intuition

Start with −3. What information does the second layer need from the first?

A hidden layer constructs a new representation from the scaled count and indicators.

<a id="lesson-18-1-1-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

A multilayer perceptron adds hidden representations between input and output. Depth counts successive transformations, while width counts units in a layer. Biological inspiration is limited; these are numerical models with explicit objectives. Approximation theorems establish existence under assumptions and do not guarantee that finite training finds a useful solution.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Compose layers when intermediate nonlinear representations serve a purpose a single linear map cannot achieve.

<a id="lesson-18-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 18.1.1 / Steps 4–5 · Work it out · Trace one value through two layers and a nonlinear activation</strong></p>

<a id="lesson-18-1-1-step-4"></a>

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

![Compose two layers with an activation. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.1.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Start with −3. Use this case to trace one value through two layers and a nonlinear activation.

**Worked reasoning.** A ReLU replaces a negative input with zero. A following rule that doubles its input and adds one now returns one.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>x</code> | <code>[[1, 2]]</code> |
| Line 4 · <code>hidden</code> | <code>[[3, 1]]</code> |
| Line 7 · <code>values</code> | <code>[4]</code> |
| Terminal · final line | <code>[4.0]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/01-neural-network-fundamentals/examples/18.1.1.py` using the CPU environment in the chapter README. The [full example](examples/18.1.1.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
x=torch.tensor([[1.,2.]])
hidden=torch.relu(x@torch.tensor([[1.,-1.],[1.,1.]]))
output=hidden@torch.ones((2,1))
print('hidden',hidden.tolist())
values=output.flatten().tolist()
labels=['Two-layer output']
print([round(float(v),6) for v in values])
```

Expected output

```text
hidden [[3.0, 1.0]]
[4.0]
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

<a id="lesson-18-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 18.1.1 / Steps 6–7 · Model and app · What information does the second layer need from the first?</strong></p>

<a id="lesson-18-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

A hidden layer constructs a new representation from the scaled count and indicators. The next layer consumes those values in a fixed order.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The next layer consumes those values in a fixed order.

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

<a id="quiz-18-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use input [2,1]. Compute hidden preactivations and ReLU output. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.1.1.md) · [Fresh retry](practice/18.1.1.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-18-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A hidden layer constructs a new representation from the scaled count and indicators. The next layer consumes those values in a fixed order.

**Check your understanding.** What information does the second layer need from the first?

**Try it.** A first layer outputs −2. A ReLU follows it and a second layer computes 3h + 1. Find the final value.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-1-1)

**You’re ready to continue when you can trace one value through two layers and a nonlinear activation** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.1.2 · Activation Functions](02-compare-activations-at-a-stated-input.md#compare-activations-at-a-stated-input). There you will compare two activation functions on the same input.

<!-- learning-navigation: start 18.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 3 of 24 in this chapter**
> 📍 Course step 319 of 579 · Current lesson 18.1.1
>
> **[Next → 18.1.2 Compare activations at a stated input](02-compare-activations-at-a-stated-input.md#compare-activations-at-a-stated-input)**
>
> [← Previous · 18.1 Read a weighted input](README.md#read-a-weighted-input)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-1-1)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.1.png)

<!-- learning-navigation: end 18.1.1 bottom -->
