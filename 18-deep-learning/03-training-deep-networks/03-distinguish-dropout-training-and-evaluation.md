<!-- node-id: 18.3.3; role: section -->
# Distinguish dropout training and evaluation

**By the end of this unit, you can choose the proper prediction mode for a network trained with dropout.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → [18.3 Training Deep Networks](README.md#observe-loss-under-repeated-updates) → 18.3.3 Regularization in Deep Learning

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18.3 · Training Deep Networks](README.md#observe-loss-under-repeated-updates) introduces how to compare training and held-out losses to judge whether improvement transfers.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Distinguish dropout training and evaluation](#lesson-18-3-3-part-1) · [2. Work it out · Choose the proper prediction mode for a network trained with dropout](#lesson-18-3-3-part-2) · [3. Model and app · Which dropout behavior belongs in a deterministic serving path?](#lesson-18-3-3-part-3) · [Practice and answers](#lesson-18-3-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 12 of 24 in this chapter**
> 📍 Course step 328 of 579 · Current lesson 18.3.3
>
> **[Next → 18.3.4 Accumulate the same gradient under a declared reduction](04-accumulate-the-same-gradient-under-a-declared-reduction.md#accumulate-the-same-gradient-under-a-declared-reduction)**
>
> [← Previous · 18.3.2 Name the dimensions used for normalization](02-name-the-dimensions-used-for-normalization.md#name-the-dimensions-used-for-normalization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-3-3)

<!-- learning-navigation: end 18.3.3 top -->

</details>

<a id="lesson-18-3-3-part-1"></a>

<p class="lesson-band"><strong>Section 18.3.3 / Steps 1–3 · Distinguish dropout training and evaluation</strong></p>

<a id="lesson-18-3-3-step-1"></a>

## 1. Introduction: build intuition

Dropout randomly omits units during training. Which dropout behavior belongs in a deterministic serving path?

Random dropout masks belong to the stated training procedure.

<a id="lesson-18-3-3-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

In inverted dropout, a training activation is kept with probability one minus p and scaled by the reciprocal keep probability. Its expectation matches the unmasked activation under the mask model. Evaluation disables this random masking. Weight decay, augmentation and early stopping constrain training differently. Stochastic depth drops residual branches under its stated scaling rule.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-3-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Use dropout during fitting according to the training policy and evaluate ordinary deterministic predictions in evaluation mode.

<a id="lesson-18-3-3-part-2"></a>

<p class="lesson-band"><strong>Section 18.3.3 / Steps 4–5 · Work it out · Choose the proper prediction mode for a network trained with dropout</strong></p>

<a id="lesson-18-3-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![Distinguish dropout training and evaluation. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.3.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-3-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Dropout randomly omits units during training. Use this case to choose the proper prediction mode for a network trained with dropout.

**Worked reasoning.** For a standard repeatability check, switch to evaluation mode and use the same prepared request twice.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.3.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 10 · <code>values</code> | <code>[0.962, 1]</code> |
| Terminal · final line | <code>[0.962, 1.0]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/03-training-deep-networks/examples/18.3.3.py` using the CPU environment in the chapter README. The [full example](examples/18.3.3.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
torch.manual_seed(7)
layer=torch.nn.Dropout(p=.5)
x=torch.ones(1000)
layer.train()
training=layer(x)
layer.eval()
evaluation=layer(x)
values=[training.mean().item(),evaluation.mean().item()]
labels=['Observed training mean','Evaluation mean']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.962, 1.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-18-3-3-part-3"></a>

<p class="lesson-band"><strong>Section 18.3.3 / Steps 6–7 · Model and app · Which dropout behavior belongs in a deterministic serving path?</strong></p>

<a id="lesson-18-3-3-step-6"></a>

## 6. Show how to apply the concept to a model

Random dropout masks belong to the stated training procedure. A frozen serving path needs deterministic evaluation behavior.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-3-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

A frozen serving path needs deterministic evaluation behavior.

The service verifies the saved model at startup. The version in a successful response identifies the approved artifact used for this request.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": null,
      "channel": "phone"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.29489906679966865,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **29.5%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-18-3-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> For activation three with keep probability 0.5, state the possible training outputs and their expectation. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.3.3.md) · [Fresh retry](practice/18.3.3.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-18-3-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Random dropout masks belong to the stated training procedure. A frozen serving path needs deterministic evaluation behavior.

**Check your understanding.** Which dropout behavior belongs in a deterministic serving path?

**Try it.** A neural candidate uses dropout during fitting. What mode should be used when checking repeatable saved-model predictions?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-3-3)

**You’re ready to continue when you can choose the proper prediction mode for a network trained with dropout** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.3.4 · Efficient Training](04-accumulate-the-same-gradient-under-a-declared-reduction.md#accumulate-the-same-gradient-under-a-declared-reduction). There you will combine unequal microbatch means into the mean for all calls.

<!-- learning-navigation: start 18.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 12 of 24 in this chapter**
> 📍 Course step 328 of 579 · Current lesson 18.3.3
>
> **[Next → 18.3.4 Accumulate the same gradient under a declared reduction](04-accumulate-the-same-gradient-under-a-declared-reduction.md#accumulate-the-same-gradient-under-a-declared-reduction)**
>
> [← Previous · 18.3.2 Name the dimensions used for normalization](02-name-the-dimensions-used-for-normalization.md#name-the-dimensions-used-for-normalization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-3-3)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.3.png)

<!-- learning-navigation: end 18.3.3 bottom -->
