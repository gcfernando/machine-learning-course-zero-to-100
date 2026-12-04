<!-- node-id: 18.1.4; role: section -->
# Match logits and targets to the loss interface

**By the end of this unit, you can match a binary model’s output representation to its loss function.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → [18.1 Neural Network Fundamentals](README.md#read-a-weighted-input) → 18.1.4 Output Layers and Losses

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18.1 · Neural Network Fundamentals](README.md#read-a-weighted-input) introduces how to calculate a neuron’s weighted input before its activation.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Match logits and targets to the loss interface](#lesson-18-1-4-part-1) · [2. Work it out · Match a binary model’s output representation to its loss function](#lesson-18-1-4-part-2) · [3. Model and app · What mismatch can arise between a binary loss and its input scores?](#lesson-18-1-4-part-3) · [Practice and answers](#lesson-18-1-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.1.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 6 of 24 in this chapter**
> 📍 Course step 322 of 579 · Current lesson 18.1.4
>
> **[Next → 18.1.5 Check one update three ways](05-check-one-update-three-ways.md#check-one-update-three-ways)**
>
> [← Previous · 18.1.3 Follow a gradient through a computation graph](03-follow-a-gradient-through-a-computation-graph.md#follow-a-gradient-through-a-computation-graph)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-1-4)

<!-- learning-navigation: end 18.1.4 top -->

</details>

<a id="lesson-18-1-4-part-1"></a>

<p class="lesson-band"><strong>Section 18.1.4 / Steps 1–3 · Match logits and targets to the loss interface</strong></p>

<a id="lesson-18-1-4-step-1"></a>

## 1. Introduction: build intuition

A raw score of zero becomes probability one half after a sigmoid. What mismatch can arise between a binary loss and its input scores?

Binary subscription is one event, so declare whether the loss receives a raw score or a probability before passing it the target.

<a id="lesson-18-1-4-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

A logit is a raw real score. BCEWithLogitsLoss combines the stable binary sigmoid/log-loss calculation and expects floating targets aligned with the logits. CrossEntropyLoss expects raw multiclass logits and usually integer class indices for a single label. Apply sigmoid or softmax when interpreting probabilities, while preserving the loss interface. A real-valued regression output can use MSE.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-1-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Match the output representation and target dtype to the declared loss before diagnosing convergence.

<a id="lesson-18-1-4-part-2"></a>

<p class="lesson-band"><strong>Section 18.1.4 / Steps 4–5 · Work it out · Match a binary model’s output representation to its loss function</strong></p>

<a id="lesson-18-1-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

One customer contributes a first and a second opportunity. Hiding an outcome for practice must leave it distinct from a recorded zero.

**Miniature example.**

![Match logits and targets to the loss interface. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.4.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-1-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A raw score of zero becomes probability one half after a sigmoid. Use this case to match a binary model’s output representation to its loss function.

**Worked reasoning.** If the loss already applies that transformation, pass the raw score to it once.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.1.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>binary</code> | <code>0.693147</code> |
| Line 4 · <code>multiclass</code> | <code>0.693147</code> |
| Line 5 · <code>values</code> | <code>[0.693147, 0.693147]</code> |
| Terminal · final line | <code>[0.693147, 0.693147]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/01-neural-network-fundamentals/examples/18.1.4.py` using the CPU environment in the chapter README. The [full example](examples/18.1.4.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
binary=torch.nn.BCEWithLogitsLoss()(torch.tensor([[0.]]),torch.tensor([[1.]]))
multiclass=torch.nn.CrossEntropyLoss()(torch.tensor([[0.,0.]]),torch.tensor([1],dtype=torch.long))
values=[binary.item(),multiclass.item()]
labels=['Binary logit zero, target one','Two equal class logits, class one']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.693147, 0.693147]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<details markdown="1"><summary>Shared project comparison · labels</summary>

**Hand check on the call records.** For this constructed experiment reveal the first of each customer's two labels. This leaves 48 visible and 48 hidden labels, with all 96 input rows still present. Fourteen of the visible outcomes are positive.

From the course folder run `python projects/pre-call/course_cases.py labels`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (labels)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `visible_labels` = `48`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    visible = [r for r in train if r["call_id"].endswith("-0")]
    print(len(visible), len(train) - len(visible))
    print(sum(r["subscribed_within_7d"] for r in visible))

</details>

<a id="lesson-18-1-4-part-3"></a>

<p class="lesson-band"><strong>Section 18.1.4 / Steps 6–7 · Model and app · What mismatch can arise between a binary loss and its input scores?</strong></p>

<a id="lesson-18-1-4-step-6"></a>

## 6. Show how to apply the concept to a model

Binary subscription is one event, so declare whether the loss receives a raw score or a probability before passing it the target.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-1-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Binary subscription is one event, so declare whether the loss receives a raw score or a probability before passing it the target.

The form accepts predictors only. The actual seven-day outcome is recorded later and cannot be supplied as a substitute for an input.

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

<a id="quiz-18-1-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> For two equal class logits [2,2] and true class zero, compute softmax probabilities and cross-entropy. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.1.4.md) · [Fresh retry](practice/18.1.4.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-18-1-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Binary subscription is one event, so declare whether the loss receives a raw score or a probability before passing it the target.

**Check your understanding.** What mismatch can arise between a binary loss and its input scores?

**Try it.** A binary loss accepts raw logits and applies the sigmoid internally. Should its input already be a sigmoid probability?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-1-4)

**You’re ready to continue when you can match a binary model’s output representation to its loss function** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.1.5 · Trace One Forward and Backward Step](05-check-one-update-three-ways.md#check-one-update-three-ways). There you will check a one-weight training update by hand.

<!-- learning-navigation: start 18.1.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 6 of 24 in this chapter**
> 📍 Course step 322 of 579 · Current lesson 18.1.4
>
> **[Next → 18.1.5 Check one update three ways](05-check-one-update-three-ways.md#check-one-update-three-ways)**
>
> [← Previous · 18.1.3 Follow a gradient through a computation graph](03-follow-a-gradient-through-a-computation-graph.md#follow-a-gradient-through-a-computation-graph)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-1-4)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.4.png)

<!-- learning-navigation: end 18.1.4 bottom -->
