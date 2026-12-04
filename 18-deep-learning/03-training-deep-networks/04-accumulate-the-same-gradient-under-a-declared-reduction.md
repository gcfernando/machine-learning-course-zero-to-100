<!-- node-id: 18.3.4; role: section -->
# Accumulate the same gradient under a declared reduction

**By the end of this unit, you can combine unequal microbatch means into the mean for all calls.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → [18.3 Training Deep Networks](README.md#observe-loss-under-repeated-updates) → 18.3.4 Efficient Training

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18.3 · Training Deep Networks](README.md#observe-loss-under-repeated-updates) introduces how to compare training and held-out losses to judge whether improvement transfers.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Accumulate the same gradient under a declared reduction](#lesson-18-3-4-part-1) · [2. Work it out · Combine unequal microbatch means into the mean for all calls](#lesson-18-3-4-part-2) · [3. Model and app · When is averaging two batch means equal to averaging all calls?](#lesson-18-3-4-part-3) · [Practice and answers](#lesson-18-3-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 13 of 24 in this chapter**
> 📍 Course step 329 of 579 · Current lesson 18.3.4
>
> **[Next → 18.3.5 Check a tiny batch before scaling up](05-check-a-tiny-batch-before-scaling-up.md#check-a-tiny-batch-before-scaling-up)**
>
> [← Previous · 18.3.3 Distinguish dropout training and evaluation](03-distinguish-dropout-training-and-evaluation.md#distinguish-dropout-training-and-evaluation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-3-4)

<!-- learning-navigation: end 18.3.4 top -->

</details>

<a id="lesson-18-3-4-part-1"></a>

<p class="lesson-band"><strong>Section 18.3.4 / Steps 1–3 · Accumulate the same gradient under a declared reduction</strong></p>

<a id="lesson-18-3-4-step-1"></a>

## 1. Introduction: build intuition

A batch of one has mean gradient two and a batch of three has mean four. When is averaging two batch means equal to averaging all calls?

Averaging two equal-sized batch means reproduces a four-call mean.

<a id="lesson-18-3-4-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

To emulate a larger batch, sum micro-batch gradient contributions with the correct weights before taking one optimizer step. Mixed FP16/BF16 training changes range and precision. Loss scaling and finite-gradient checks address some underflow issues. Activation checkpointing recomputes selected intermediates to save memory. Compilation may add startup and shape constraints. Record warmup and schedule behavior with the run.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-3-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Use weighted gradient accumulation to approximate a larger batch when memory limits require microbatches.

<a id="lesson-18-3-4-part-2"></a>

<p class="lesson-band"><strong>Section 18.3.4 / Steps 4–5 · Work it out · Combine unequal microbatch means into the mean for all calls</strong></p>

<a id="lesson-18-3-4-step-4"></a>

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

![Accumulate the same gradient under a declared reduction. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.4.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-3-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A batch of one has mean gradient two and a batch of three has mean four. Use this case to combine unequal microbatch means into the mean for all calls.

**Worked reasoning.** Add their totals two and twelve, then divide by four to get 3.5.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.3.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>x</code> | <code>[1, 2]</code> |
| Line 3 · <code>target</code> | <code>[2, 4]</code> |
| Line 9 · <code>values</code> | <code>[-10, -10]</code> |
| Terminal · final line | <code>[-10.0, -10.0]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/03-training-deep-networks/examples/18.3.4.py` using the CPU environment in the chapter README. The [full example](examples/18.3.4.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
x=torch.tensor([1.,2.]);target=2*x
full=torch.tensor(0.,requires_grad=True)
((full*x-target)**2).mean().backward()
micro=torch.tensor(0.,requires_grad=True)
for value,answer in zip(x,target):
    ((micro*value-answer)**2/2).backward()
values=[full.grad.item(),micro.grad.item()]
labels=['Full-batch gradient','Accumulated micro gradients']
print([round(float(v),6) for v in values])
```

Expected output

```text
[-10.0, -10.0]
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

<a id="lesson-18-3-4-part-3"></a>

<p class="lesson-band"><strong>Section 18.3.4 / Steps 6–7 · Model and app · When is averaging two batch means equal to averaging all calls?</strong></p>

<a id="lesson-18-3-4-step-6"></a>

## 6. Show how to apply the concept to a model

Averaging two equal-sized batch means reproduces a four-call mean. Unequal final batches need weights proportional to their sizes.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-3-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Unequal final batches need weights proportional to their sizes.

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

<a id="quiz-18-3-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> There are three equally sized micro-batches. What weight gives the same mean gradient as the full batch? Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.3.4.md) · [Fresh retry](practice/18.3.4.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-18-3-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Averaging two equal-sized batch means reproduces a four-call mean. Unequal final batches need weights proportional to their sizes.

**Check your understanding.** When is averaging two batch means equal to averaging all calls?

**Try it.** Two microbatches contain one and three calls. How do you combine their mean gradients to recover the four-call mean?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-3-4)

**You’re ready to continue when you can combine unequal microbatch means into the mean for all calls** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.3.5 · Debugging Neural Networks](05-check-a-tiny-batch-before-scaling-up.md#check-a-tiny-batch-before-scaling-up). There you will use a tiny fitting test to diagnose a broken training setup.

<!-- learning-navigation: start 18.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 13 of 24 in this chapter**
> 📍 Course step 329 of 579 · Current lesson 18.3.4
>
> **[Next → 18.3.5 Check a tiny batch before scaling up](05-check-a-tiny-batch-before-scaling-up.md#check-a-tiny-batch-before-scaling-up)**
>
> [← Previous · 18.3.3 Distinguish dropout training and evaluation](03-distinguish-dropout-training-and-evaluation.md#distinguish-dropout-training-and-evaluation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-3-4)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.4.png)

<!-- learning-navigation: end 18.3.4 bottom -->
