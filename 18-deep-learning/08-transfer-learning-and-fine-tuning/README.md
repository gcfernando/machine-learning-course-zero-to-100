<!-- node-id: 18.8; role: topic -->
# Freeze a feature extractor deliberately

**By the end of this unit, you can verify which parameters may change during transfer learning.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → 18.8 Transfer Learning and Fine-Tuning

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18 · Deep Learning](../README.md#deep-learning) introduces how to explain what a neural network can and cannot learn from the available call inputs.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Freeze a feature extractor deliberately](#lesson-18-8-part-1) · [2. Work it out · Verify which parameters may change during transfer learning](#lesson-18-8-part-2) · [3. Model and app · What do you need to know about a supposedly frozen extractor?](#lesson-18-8-part-3) · [Practice and answers](#lesson-18-8-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.8 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 23 of 24 in this chapter**
> 📍 Course step 339 of 579 · Current lesson 18.8
>
> **[Next → 18.9 Represent a category without inventing order](../09-deep-learning-for-tabular-data-specialized/README.md#represent-a-category-without-inventing-order)**
>
> [← Previous · 18.7.1 Separate graph structure from hidden labels](../07-graph-neural-networks-gnns-specialized/01-separate-graph-structure-from-hidden-labels.md#separate-graph-structure-from-hidden-labels)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-8)

<!-- learning-navigation: end 18.8 top -->

</details>

<a id="lesson-18-8-part-1"></a>

<p class="lesson-band"><strong>Topic 18.8 / Steps 1–3 · Freeze a feature extractor deliberately</strong></p>

<a id="lesson-18-8-step-1"></a>

## 1. Introduction: build intuition

Save a copy of the frozen feature extractor before training the new head. What do you need to know about a supposedly frozen extractor?

A frozen extractor still has a training history.

<a id="lesson-18-8-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

A pretrained extractor can supply fixed features while a new head learns. Full fine-tuning updates more parameters and needs an appropriate data and compute budget. Discriminative rates assign different rates to parameter groups. Domain adaptation requires checking changes in population and labels. Parameter-efficient adapters update a limited subspace. Model hubs supply artifacts with their own version, preprocessing and license requirements. This exercise initializes a tiny local extractor and verifies freezing, without downloading a pretrained model.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-8-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Freeze a feature extractor when evaluating or reusing its learned representation under a controlled head.

<a id="lesson-18-8-part-2"></a>

<p class="lesson-band"><strong>Topic 18.8 / Steps 4–5 · Work it out · Verify which parameters may change during transfer learning</strong></p>

<a id="lesson-18-8-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![Freeze a feature extractor deliberately. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/08-transfer-learning-and-fine-tuning/figures/18.8.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-8-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Save a copy of the frozen feature extractor before training the new head. Use this case to verify which parameters may change during transfer learning.

**Worked reasoning.** Compare it afterward. The head may change; a frozen parameter should keep its value.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.8.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 6 · <code>x</code> | <code>[[3]]</code> |
| Line 7 · <code>feature</code> | <code>[[6]]</code> |
| Line 9 · <code>values</code> | <code>[6]</code> |
| Terminal · final line | <code>[6.0]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/08-transfer-learning-and-fine-tuning/examples/18.8.py` using the CPU environment in the chapter README. The [full example](examples/18.8.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
backbone=torch.nn.Linear(1,1)
with torch.no_grad():backbone.weight.fill_(2);backbone.bias.zero_()
backbone.requires_grad_(False)
x=torch.tensor([[3.]])
feature=backbone(x)
assert not any(p.requires_grad for p in backbone.parameters())
values=[feature.item()]
labels=['Frozen feature for input three']
print([round(float(v),6) for v in values])
```

Expected output

```text
[6.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

**Knowledge distillation.** A student can learn from a teacher's probability vector, such as (0.7,0.2,0.1), alongside the observed class label. Compare both models on untouched examples and measure size or latency gains on the intended runtime.

<details markdown="1"><summary>Shared project comparison · split</summary>

**Hand check on the call records.** Keep each customer's events together. Compare the latest training label, January 27, with the first calibration call, February 5. All 96 training answers are available before calibration begins.

From the course folder run `python projects/pre-call/course_cases.py split`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (split)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `sizes` = `[96, 96, 96, 96]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    split = run(["split"])["split"]
    print(list(zip(split["roles"], split["sizes"])))
    print(split["last_earliest_cohort_label"] < split["first_calibration_prediction"])

</details>

<a id="lesson-18-8-part-3"></a>

<p class="lesson-band"><strong>Topic 18.8 / Steps 6–7 · Model and app · What do you need to know about a supposedly frozen extractor?</strong></p>

<a id="lesson-18-8-step-6"></a>

## 6. Show how to apply the concept to a model

A frozen extractor still has a training history. Check which customers influenced its parameters before fitting a classifier on its outputs.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-8-step-7"></a>

## 7. Show the complete client-application-to-model flow

Check which customers influenced its parameters before fitting a classifier on its outputs.

The server loads parameters learned earlier. A new prediction request belongs to none of the fitting or calibration jobs and cannot update their constants.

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

<a id="quiz-18-8"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use input four and explain which parameters the optimizer should receive when fitting only a new head. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.8.md) · [Fresh retry](practice/18.8.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-18-8-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A frozen extractor still has a training history. Check which customers influenced its parameters before fitting a classifier on its outputs.

**Check your understanding.** What do you need to know about a supposedly frozen extractor?

**Try it.** You freeze a feature extractor and train a new subscription head. Which parameters should differ after training?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-8)

**You’re ready to continue when you can verify which parameters may change during transfer learning** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.9 · Deep Learning for Tabular Data (Specialized)](../09-deep-learning-for-tabular-data-specialized/README.md#represent-a-category-without-inventing-order). There you will distinguish a learned category representation from a fabricated numerical order.

<!-- learning-navigation: start 18.8 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 23 of 24 in this chapter**
> 📍 Course step 339 of 579 · Current lesson 18.8
>
> **[Next → 18.9 Represent a category without inventing order](../09-deep-learning-for-tabular-data-specialized/README.md#represent-a-category-without-inventing-order)**
>
> [← Previous · 18.7.1 Separate graph structure from hidden labels](../07-graph-neural-networks-gnns-specialized/01-separate-graph-structure-from-hidden-labels.md#separate-graph-structure-from-hidden-labels)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-8)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/08-transfer-learning-and-fine-tuning/figures/18.8.png)

<!-- learning-navigation: end 18.8 bottom -->
