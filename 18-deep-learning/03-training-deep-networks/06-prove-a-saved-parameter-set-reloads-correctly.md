<!-- node-id: 18.3.6; role: section -->
# Prove a saved parameter set reloads correctly

**By the end of this unit, you can verify a reloaded neural model from the original user fields.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → [18.3 Training Deep Networks](README.md#observe-loss-under-repeated-updates) → 18.3.6 Debug, Checkpoint and Reload a Training Run

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18.3 · Training Deep Networks](README.md#observe-loss-under-repeated-updates) introduces how to compare training and held-out losses to judge whether improvement transfers.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Prove a saved parameter set reloads correctly](#lesson-18-3-6-part-1) · [2. Work it out · Verify a reloaded neural model from the original user fields](#lesson-18-3-6-part-2) · [3. Model and app · Why verify probabilities instead of checking only reloaded dimensions?](#lesson-18-3-6-part-3) · [Practice and answers](#lesson-18-3-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.3.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 15 of 24 in this chapter**
> 📍 Course step 331 of 579 · Current lesson 18.3.6
>
> **[Next → 18.4 Slide one shared filter across a signal](../04-convolutional-neural-networks-cnns/README.md#slide-one-shared-filter-across-a-signal)**
>
> [← Previous · 18.3.5 Check a tiny batch before scaling up](05-check-a-tiny-batch-before-scaling-up.md#check-a-tiny-batch-before-scaling-up)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-3-6)

<!-- learning-navigation: end 18.3.6 top -->

</details>

<a id="lesson-18-3-6-part-1"></a>

<p class="lesson-band"><strong>Section 18.3.6 / Steps 1–3 · Prove a saved parameter set reloads correctly</strong></p>

<a id="lesson-18-3-6-step-1"></a>

## 1. Introduction: build intuition

Score a raw call before saving and again after reloading. Why verify probabilities instead of checking only reloaded dimensions?

Compare the actual probabilities before and after reload.

<a id="lesson-18-3-6-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

A checkpoint needs the parameters, architecture/version contract and any optimizer or scheduler state required for resumption. For inference parity, use the same preprocessing, dtype and evaluation settings. The supporting CPU run trains, chooses a development checkpoint, saves numeric JSON under a trusted digest and proves exact prediction equality after reloading.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-3-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Reload the entire saved prediction path when deployment must reproduce a trained neural candidate.

<a id="lesson-18-3-6-part-2"></a>

<p class="lesson-band"><strong>Section 18.3.6 / Steps 4–5 · Work it out · Verify a reloaded neural model from the original user fields</strong></p>

<a id="lesson-18-3-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![Prove a saved parameter set reloads correctly. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.6.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-3-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Score a raw call before saving and again after reloading. Use this case to verify a reloaded neural model from the original user fields.

**Worked reasoning.** Starting from the raw count and channel tests both preparation and weights. Starting halfway through could miss a preprocessing error.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.3.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 15 · <code>values</code> | <code>[7, 7]</code> |
| Terminal · final line | <code>[7.0, 7.0]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/03-training-deep-networks/examples/18.3.6.py` using the CPU environment in the chapter README. The [full example](examples/18.3.6.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
from copy import deepcopy
model=torch.nn.Linear(1,1,dtype=torch.float64)
with torch.no_grad():
    model.weight.fill_(2);model.bias.fill_(1)
state=deepcopy(model.state_dict())
restored=torch.nn.Linear(1,1,dtype=torch.float64)
restored.load_state_dict(state)
model.eval();restored.eval()
with torch.no_grad():
    before=model(torch.tensor([[3.]],dtype=torch.float64))
    after=restored(torch.tensor([[3.]],dtype=torch.float64))
assert torch.equal(before,after)
values=[before.item(),after.item()]
labels=['Original prediction','Reloaded prediction']
print([round(float(v),6) for v in values])
```

Expected output

```text
[7.0, 7.0]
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

<a id="lesson-18-3-6-part-3"></a>

<p class="lesson-band"><strong>Section 18.3.6 / Steps 6–7 · Model and app · Why verify probabilities instead of checking only reloaded dimensions?</strong></p>

<a id="lesson-18-3-6-step-6"></a>

## 6. Show how to apply the concept to a model

Compare the actual probabilities before and after reload. Matching array shapes alone cannot detect swapped channel columns.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-3-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Matching array shapes alone cannot detect swapped channel columns.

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

<a id="quiz-18-3-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change only the restored bias to two after loading. Predict its output for input three and state whether parity still holds. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.3.6.md) · [Fresh retry](practice/18.3.6.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

[Run the complete CPU train/development/reload workflow](../training_run.py) · [Observed evidence](../evidence/training-run.json)

<a id="lesson-18-3-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Compare the actual probabilities before and after reload. Matching array shapes alone cannot detect swapped channel columns.

**Check your understanding.** Why verify probabilities instead of checking only reloaded dimensions?

**Try it.** Name a reload check for a neural candidate that could catch a missing preprocessing step.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-3-6)

**You’re ready to continue when you can verify a reloaded neural model from the original user fields** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.4 · Convolutional Neural Networks (CNNs)](../04-convolutional-neural-networks-cnns/README.md#slide-one-shared-filter-across-a-signal). There you will apply one short convolution filter at consecutive positions.

<!-- learning-navigation: start 18.3.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 15 of 24 in this chapter**
> 📍 Course step 331 of 579 · Current lesson 18.3.6
>
> **[Next → 18.4 Slide one shared filter across a signal](../04-convolutional-neural-networks-cnns/README.md#slide-one-shared-filter-across-a-signal)**
>
> [← Previous · 18.3.5 Check a tiny batch before scaling up](05-check-a-tiny-batch-before-scaling-up.md#check-a-tiny-batch-before-scaling-up)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-3-6)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.6.png)

<!-- learning-navigation: end 18.3.6 bottom -->
