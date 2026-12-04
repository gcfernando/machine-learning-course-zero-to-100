<!-- node-id: 18.3.1; role: section -->
# Set initialization scale from layer widths

**By the end of this unit, you can explain why initialization depends on the number of inputs to a layer.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → [18.3 Training Deep Networks](README.md#observe-loss-under-repeated-updates) → 18.3.1 Initialization

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18.3 · Training Deep Networks](README.md#observe-loss-under-repeated-updates) introduces how to compare training and held-out losses to judge whether improvement transfers.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Set initialization scale from layer widths](#lesson-18-3-1-part-1) · [2. Work it out · Explain why initialization depends on the number of inputs to a layer](#lesson-18-3-1-part-2) · [3. Model and app · How does layer width enter an initialization decision?](#lesson-18-3-1-part-3) · [Practice and answers](#lesson-18-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 10 of 24 in this chapter**
> 📍 Course step 326 of 579 · Current lesson 18.3.1
>
> **[Next → 18.3.2 Name the dimensions used for normalization](02-name-the-dimensions-used-for-normalization.md#name-the-dimensions-used-for-normalization)**
>
> [← Previous · 18.3 Observe loss under repeated updates](README.md#observe-loss-under-repeated-updates)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-3-1)

<!-- learning-navigation: end 18.3.1 top -->

</details>

<a id="lesson-18-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 18.3.1 / Steps 1–3 · Set initialization scale from layer widths</strong></p>

<a id="lesson-18-3-1-step-1"></a>

## 1. Introduction: build intuition

A unit adding 100 inputs collects many more contributions than one adding two. How does layer width enter an initialization decision?

The width of a layer changes how many weighted inputs add together.

<a id="lesson-18-3-1-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

Glorot/Xavier scale balances incoming and outgoing widths under its assumptions. He/Kaiming scale accounts for rectifying activations using an appropriate fan convention. These rules help preserve signal scales under approximate independence assumptions, but do not validate a complete deep network.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Choose initial scale to control signal propagation across layers of different widths.

<a id="lesson-18-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 18.3.1 / Steps 4–5 · Work it out · Explain why initialization depends on the number of inputs to a layer</strong></p>

<a id="lesson-18-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-05-0 | 5 | email | 1 |

One earlier contact and five earlier contacts have the same unit. Their numerical distance depends on the scale chosen for analysis.

**Miniature example.**

![Set initialization scale from layer widths. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.1.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A unit adding 100 inputs collects many more contributions than one adding two. Use this case to explain why initialization depends on the number of inputs to a layer.

**Worked reasoning.** Initial weight sizes affect whether the total stays in a useful numerical range.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>fan_in</code> | <code>4</code> |
| Line 3 · <code>fan_out</code> | <code>4</code> |
| Line 4 · <code>values</code> | <code>[0.25, 0.5]</code> |
| Terminal · final line | <code>[0.25, 0.5]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/03-training-deep-networks/examples/18.3.1.py` using the CPU environment in the chapter README. The [full example](examples/18.3.1.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
fan_in=4;fan_out=4
values=[2/(fan_in+fan_out),2/fan_in]
labels=['Glorot normal variance','He normal variance']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.25, 0.5]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<details markdown="1"><summary>Shared project comparison · scale</summary>

**Hand check on the call records.** For count 1 subtract the saved mean 2.625, then divide by the saved scale 1.653595: about −0.982708. Separately, a min–max transformation fitted on 0 to 5 would turn the constructed probe 6 into 6/5 = 1.2.

From the course folder run `python projects/pre-call/course_cases.py scale`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (scale)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `standardized_one` = `-0.982708`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scale = run(["scale"])["scale"]
    print(round((1 - scale["saved_mean"]) / scale["saved_scale"], 6))

</details>

<a id="lesson-18-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 18.3.1 / Steps 6–7 · Model and app · How does layer width enter an initialization decision?</strong></p>

<a id="lesson-18-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

The width of a layer changes how many weighted inputs add together. Choose and record the initialization before comparing runs.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Choose and record the initialization before comparing runs.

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

<a id="quiz-18-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use fan_in eight and fan_out eight. Compute both proposed variances. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.3.1.md) · [Fresh retry](practice/18.3.1.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-18-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** The width of a layer changes how many weighted inputs add together. Choose and record the initialization before comparing runs.

**Check your understanding.** How does layer width enter an initialization decision?

**Try it.** Why would you consider the number of incoming units when initializing a dense layer’s weights?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-3-1)

**You’re ready to continue when you can explain why initialization depends on the number of inputs to a layer** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.3.2 · Normalization Layers](02-name-the-dimensions-used-for-normalization.md#name-the-dimensions-used-for-normalization). There you will identify which values are summarized when normalizing along an axis.

<!-- learning-navigation: start 18.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 10 of 24 in this chapter**
> 📍 Course step 326 of 579 · Current lesson 18.3.1
>
> **[Next → 18.3.2 Name the dimensions used for normalization](02-name-the-dimensions-used-for-normalization.md#name-the-dimensions-used-for-normalization)**
>
> [← Previous · 18.3 Observe loss under repeated updates](README.md#observe-loss-under-repeated-updates)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-3-1)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.1.png)

<!-- learning-navigation: end 18.3.1 bottom -->
