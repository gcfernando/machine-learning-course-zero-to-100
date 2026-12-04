<!-- node-id: 18.3.2; role: section -->
# Name the dimensions used for normalization

**By the end of this unit, you can identify which values are summarized when normalizing along an axis.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → [18.3 Training Deep Networks](README.md#observe-loss-under-repeated-updates) → 18.3.2 Normalization Layers

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18.3 · Training Deep Networks](README.md#observe-loss-under-repeated-updates) introduces how to compare training and held-out losses to judge whether improvement transfers.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Name the dimensions used for normalization](#lesson-18-3-2-part-1) · [2. Work it out · Identify which values are summarized when normalizing along an axis](#lesson-18-3-2-part-2) · [3. Model and app · How could batch normalization make independently served calls disagree with training behavior?](#lesson-18-3-2-part-3) · [Practice and answers](#lesson-18-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 11 of 24 in this chapter**
> 📍 Course step 327 of 579 · Current lesson 18.3.2
>
> **[Next → 18.3.3 Distinguish dropout training and evaluation](03-distinguish-dropout-training-and-evaluation.md#distinguish-dropout-training-and-evaluation)**
>
> [← Previous · 18.3.1 Set initialization scale from layer widths](01-set-initialization-scale-from-layer-widths.md#set-initialization-scale-from-layer-widths)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-3-2)

<!-- learning-navigation: end 18.3.2 top -->

</details>

<a id="lesson-18-3-2-part-1"></a>

<p class="lesson-band"><strong>Section 18.3.2 / Steps 1–3 · Name the dimensions used for normalization</strong></p>

<a id="lesson-18-3-2-step-1"></a>

## 1. Introduction: build intuition

Write two calls as rows and three features as columns. How could batch normalization make independently served calls disagree with training behavior?

Normalizing across a batch can make a prediction depend on its companions.

<a id="lesson-18-3-2-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

Batch normalization uses batch statistics during training and stored running statistics during evaluation under its configuration. Layer normalization uses within-example feature statistics. Group normalization partitions channels; RMSNorm scales by root mean square without subtracting the mean. Different normalization axes produce different models.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-3-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Specify which axes define normalization statistics and how those statistics behave during inference.

<a id="lesson-18-3-2-part-2"></a>

<p class="lesson-band"><strong>Section 18.3.2 / Steps 4–5 · Work it out · Identify which values are summarized when normalizing along an axis</strong></p>

<a id="lesson-18-3-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Repeated inputs make an easy ordering check. The first two calls are phone, the next two email.

**Miniature example.**

![Name the dimensions used for normalization. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.2.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Write two calls as rows and three features as columns. Use this case to identify which values are summarized when normalizing along an axis.

**Worked reasoning.** Working down a column compares the same feature across calls. Working across a row combines different features of one call.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.3.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>x</code> | <code>[[1, 3]]</code> |
| Line 5 · <code>normalized</code> | <code>[[-0.999995, 0.999995]]</code> |
| Line 6 · <code>values</code> | <code>[-0.999995, 0.999995]</code> |
| Terminal · final line | <code>[-0.999995, 0.999995]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/03-training-deep-networks/examples/18.3.2.py` using the CPU environment in the chapter README. The [full example](examples/18.3.2.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
x=torch.tensor([[1.,3.]])
layer=torch.nn.LayerNorm(2,elementwise_affine=False,eps=1e-5)
normalized=layer(x)
values=normalized.flatten().tolist()
labels=['Feature one after LayerNorm','Feature two after LayerNorm']
print([round(float(v),6) for v in values])
```

Expected output

```text
[-0.999995, 0.999995]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<details markdown="1"><summary>Shared project comparison · batch</summary>

**Hand check on the call records.** Score the four inputs in order. Then form two chunks of two, score each and concatenate their results in the original order. Both runs yield approximately 0.294899, 0.294899, 0.330067 and 0.330067.

From the course folder run `python projects/pre-call/course_cases.py batch`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (batch)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_ordered_outputs` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    batch = run(["batch"])["batch"]
    print(batch["records"], batch["batches"], batch["same_ordered_outputs"])
    print(batch["probabilities"])

</details>

<a id="lesson-18-3-2-part-3"></a>

<p class="lesson-band"><strong>Section 18.3.2 / Steps 6–7 · Model and app · How could batch normalization make independently served calls disagree with training behavior?</strong></p>

<a id="lesson-18-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

Normalizing across a batch can make a prediction depend on its companions. Verify an individual request against the training-time serving convention.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Verify an individual request against the training-time serving convention.

The form exposes a single-request endpoint. The offline chunk experiment passes each request through the same scorer and keeps its result in event order.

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

<a id="quiz-18-3-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Normalize [2,4] by subtracting its mean and dividing by its population standard deviation, ignoring epsilon for hand calculation. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.3.2.md) · [Fresh retry](practice/18.3.2.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-18-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Normalizing across a batch can make a prediction depend on its companions. Verify an individual request against the training-time serving convention.

**Check your understanding.** How could batch normalization make independently served calls disagree with training behavior?

**Try it.** When normalizing a batch of four calls with three features each, what difference does the choice of axis make?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-3-2)

**You’re ready to continue when you can identify which values are summarized when normalizing along an axis** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.3.3 · Regularization in Deep Learning](03-distinguish-dropout-training-and-evaluation.md#distinguish-dropout-training-and-evaluation). There you will choose the proper prediction mode for a network trained with dropout.

<!-- learning-navigation: start 18.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 11 of 24 in this chapter**
> 📍 Course step 327 of 579 · Current lesson 18.3.2
>
> **[Next → 18.3.3 Distinguish dropout training and evaluation](03-distinguish-dropout-training-and-evaluation.md#distinguish-dropout-training-and-evaluation)**
>
> [← Previous · 18.3.1 Set initialization scale from layer widths](01-set-initialization-scale-from-layer-widths.md#set-initialization-scale-from-layer-widths)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-3-2)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.2.png)

<!-- learning-navigation: end 18.3.2 bottom -->
