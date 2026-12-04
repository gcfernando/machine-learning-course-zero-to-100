<!-- node-id: 18.3; role: topic -->
# Observe loss under repeated updates

**By the end of this unit, you can compare training and held-out losses to judge whether improvement transfers.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → 18.3 Training Deep Networks

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 18.3.1 | Section | [Set initialization scale from layer widths](01-set-initialization-scale-from-layer-widths.md#set-initialization-scale-from-layer-widths) |
| 18.3.2 | Section | [Name the dimensions used for normalization](02-name-the-dimensions-used-for-normalization.md#name-the-dimensions-used-for-normalization) |
| 18.3.3 | Section | [Distinguish dropout training and evaluation](03-distinguish-dropout-training-and-evaluation.md#distinguish-dropout-training-and-evaluation) |
| 18.3.4 | Section | [Accumulate the same gradient under a declared reduction](04-accumulate-the-same-gradient-under-a-declared-reduction.md#accumulate-the-same-gradient-under-a-declared-reduction) |
| 18.3.5 | Section | [Check a tiny batch before scaling up](05-check-a-tiny-batch-before-scaling-up.md#check-a-tiny-batch-before-scaling-up) |
| 18.3.6 | Section | [Prove a saved parameter set reloads correctly](06-prove-a-saved-parameter-set-reloads-correctly.md#prove-a-saved-parameter-set-reloads-correctly) |

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18 · Deep Learning](../README.md#deep-learning) introduces how to explain what a neural network can and cannot learn from the available call inputs.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Observe loss under repeated updates](#lesson-18-3-part-1) · [2. Work it out · Compare training and held-out losses to judge whether improvement transfers](#lesson-18-3-part-2) · [3. Model and app · Why compare held-out behavior even when repeated updates reduce training loss?](#lesson-18-3-part-3) · [Practice and answers](#lesson-18-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 9 of 24 in this chapter**
> 📍 Course step 325 of 579 · Current lesson 18.3
>
> **[Next → 18.3.1 Set initialization scale from layer widths](01-set-initialization-scale-from-layer-widths.md#set-initialization-scale-from-layer-widths)**
>
> [← Previous · 18.2 Read a batch and its device](../02-deep-learning-frameworks/README.md#read-a-batch-and-its-device)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-3)

<!-- learning-navigation: end 18.3 top -->

</details>

<a id="lesson-18-3-part-1"></a>

<p class="lesson-band"><strong>Topic 18.3 / Steps 1–3 · Observe loss under repeated updates</strong></p>

<a id="lesson-18-3-step-1"></a>

## 1. Introduction: build intuition

A model can memorize its training calls. Why compare held-out behavior even when repeated updates reduce training loss?

Repeating an update reuses the newly calculated parameter.

<a id="lesson-18-3-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

Initialization, optimizer, batch order and numerical representation affect the training path. Record them before fitting. Development loss selects settings and checkpoints. Preserve final-test outcomes outside those choices.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Track training and held-out losses over repeated updates when deciding whether further fitting helps.

<a id="lesson-18-3-part-2"></a>

<p class="lesson-band"><strong>Topic 18.3 / Steps 4–5 · Work it out · Compare training and held-out losses to judge whether improvement transfers</strong></p>

<a id="lesson-18-3-step-4"></a>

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

![Observe loss under repeated updates. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A model can memorize its training calls. Use this case to compare training and held-out losses to judge whether improvement transfers.

**Worked reasoning.** Plot its loss on untouched development calls at the same checkpoints before interpreting a falling training curve.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>weight</code> | <code>0</code> |
| Terminal · final line | <code>[9.0, 5.76, 3.6864, 2.359296, 1.509949, 0.966368]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/03-training-deep-networks/examples/18.3.py` using the CPU environment in the chapter README. The [full example](examples/18.3.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
weight=0.
values=[]
for step in range(6):
    values.append((weight-3)**2)
    weight-=.1*2*(weight-3)
labels=['Step '+str(i) for i in range(len(values))]
print([round(float(v),6) for v in values])
```

Expected output

```text
[9.0, 5.76, 3.6864, 2.359296, 1.509949, 0.966368]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

**Optimizers.** Gradient descent subtracts learning rate times the gradient. From a parameter of 3 with gradient 4 and rate 0.1, the new value is 2.6. Adaptive methods also track past gradients when choosing updates.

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

<a id="lesson-18-3-part-3"></a>

<p class="lesson-band"><strong>Topic 18.3 / Steps 6–7 · Model and app · Why compare held-out behavior even when repeated updates reduce training loss?</strong></p>

<a id="lesson-18-3-step-6"></a>

## 6. Show how to apply the concept to a model

Repeating an update reuses the newly calculated parameter. Track held-out error to distinguish memorization from useful progress.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Track held-out error to distinguish memorization from useful progress.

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

<a id="quiz-18-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Starting from zero with target three, calculate the first two weights at rate 0.1. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.3.md) · [Fresh retry](practice/18.3.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [18.3.1 Set initialization scale from layer widths](01-set-initialization-scale-from-layer-widths.md)
- [18.3.2 Name the dimensions used for normalization](02-name-the-dimensions-used-for-normalization.md)
- [18.3.3 Distinguish dropout training and evaluation](03-distinguish-dropout-training-and-evaluation.md)
- [18.3.4 Accumulate the same gradient under a declared reduction](04-accumulate-the-same-gradient-under-a-declared-reduction.md)
- [18.3.5 Check a tiny batch before scaling up](05-check-a-tiny-batch-before-scaling-up.md)
- [18.3.6 Prove a saved parameter set reloads correctly](06-prove-a-saved-parameter-set-reloads-correctly.md)

<a id="lesson-18-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Repeating an update reuses the newly calculated parameter. Track held-out error to distinguish memorization from useful progress.

**Check your understanding.** Why compare held-out behavior even when repeated updates reduce training loss?

**Try it.** The training loss falls on six successive updates. Which extra curve tells you whether the learned rule is improving on new callers?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-3)

**You’re ready to continue when you can compare training and held-out losses to judge whether improvement transfers** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.3.1 · Initialization](01-set-initialization-scale-from-layer-widths.md#set-initialization-scale-from-layer-widths). There you will explain why initialization depends on the number of inputs to a layer.

<!-- learning-navigation: start 18.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 9 of 24 in this chapter**
> 📍 Course step 325 of 579 · Current lesson 18.3
>
> **[Next → 18.3.1 Set initialization scale from layer widths](01-set-initialization-scale-from-layer-widths.md#set-initialization-scale-from-layer-widths)**
>
> [← Previous · 18.2 Read a batch and its device](../02-deep-learning-frameworks/README.md#read-a-batch-and-its-device)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-3)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.png)

<!-- learning-navigation: end 18.3 bottom -->
