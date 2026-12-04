<!-- node-id: 18.1.5; role: section -->
# Check one update three ways

**By the end of this unit, you can check a one-weight training update by hand.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → [18.1 Neural Network Fundamentals](README.md#read-a-weighted-input) → 18.1.5 Trace One Forward and Backward Step

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18.1 · Neural Network Fundamentals](README.md#read-a-weighted-input) introduces how to calculate a neuron’s weighted input before its activation.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Check one update three ways](#lesson-18-1-5-part-1) · [2. Work it out · Check a one-weight training update by hand](#lesson-18-1-5-part-2) · [3. Model and app · Which three computations can check a proposed training update?](#lesson-18-1-5-part-3) · [Practice and answers](#lesson-18-1-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.1.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 7 of 24 in this chapter**
> 📍 Course step 323 of 579 · Current lesson 18.1.5
>
> **[Next → 18.2 Read a batch and its device](../02-deep-learning-frameworks/README.md#read-a-batch-and-its-device)**
>
> [← Previous · 18.1.4 Match logits and targets to the loss interface](04-match-logits-and-targets-to-the-loss-interface.md#match-logits-and-targets-to-the-loss-interface)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-1-5)

<!-- learning-navigation: end 18.1.5 top -->

</details>

<a id="lesson-18-1-5-part-1"></a>

<p class="lesson-band"><strong>Section 18.1.5 / Steps 1–3 · Check one update three ways</strong></p>

<a id="lesson-18-1-5-step-1"></a>

## 1. Introduction: build intuition

For a squared-weight loss at two, the slope is four. Which three computations can check a proposed training update?

Compare a hand derivative, a small numerical perturbation and a program update on the same initial value.

<a id="lesson-18-1-5-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

At input three, weight two and target five, prediction is six and squared error is one. The manual gradient is two times residual one times input three, giving six. Compare it with autograd and a central finite difference using float64. Rate 0.1 moves the weight to 1.4, prediction to 4.2 and squared error to 0.64.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-1-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Check a manual step against automatic differentiation and finite differences on a small, well-behaved example.

<a id="lesson-18-1-5-part-2"></a>

<p class="lesson-band"><strong>Section 18.1.5 / Steps 4–5 · Work it out · Check a one-weight training update by hand</strong></p>

<a id="lesson-18-1-5-step-4"></a>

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

![Check one update three ways. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.5.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-1-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For a squared-weight loss at two, the slope is four. Use this case to check a one-weight training update by hand.

**Worked reasoning.** With a step size of 0.1, subtract 0.4 to predict the updated weight of 1.6.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.1.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>weight</code> | <code>2</code> |
| Line 4 · <code>loss</code> | <code>1</code> |
| Line 11 · <code>values</code> | <code>[1, 0.64]</code> |
| Terminal · final line | <code>[1.0, 0.64]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/01-neural-network-fundamentals/examples/18.1.5.py` using the CPU environment in the chapter README. The [full example](examples/18.1.5.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
weight=torch.tensor(2.,dtype=torch.float64,requires_grad=True)
loss=(3*weight-5)**2
loss.backward()
eps=1e-5
objective=lambda w:(3*w-5)**2
numeric=(objective(2+eps)-objective(2-eps))/(2*eps)
assert abs(weight.grad.item()-6)<1e-12 and abs(numeric-6)<1e-8
updated=weight.detach()-.1*weight.grad
values=[loss.item(),objective(updated.item())]
labels=['Before update loss','After update loss']
print([round(float(v),6) for v in values])
```

Expected output

```text
[1.0, 0.64]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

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

<a id="lesson-18-1-5-part-3"></a>

<p class="lesson-band"><strong>Section 18.1.5 / Steps 6–7 · Model and app · Which three computations can check a proposed training update?</strong></p>

<a id="lesson-18-1-5-step-6"></a>

## 6. Show how to apply the concept to a model

Compare a hand derivative, a small numerical perturbation and a program update on the same initial value.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-1-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Compare a hand derivative, a small numerical perturbation and a program update on the same initial value.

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

<a id="quiz-18-1-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use rate 0.05 on the same initial fixture. Compute updated weight and loss. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.1.5.md) · [Fresh retry](practice/18.1.5.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-18-1-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Compare a hand derivative, a small numerical perturbation and a program update on the same initial value.

**Check your understanding.** Which three computations can check a proposed training update?

**Try it.** With scalar loss w², w = 1 and learning rate 0.1, what updated weight should manual reasoning and automatic differentiation agree on?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-1-5)

**You’re ready to continue when you can check a one-weight training update by hand** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.2 · Deep Learning Frameworks](../02-deep-learning-frameworks/README.md#read-a-batch-and-its-device). There you will write the shape of an input batch using calls as rows and features as columns.

<!-- learning-navigation: start 18.1.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 7 of 24 in this chapter**
> 📍 Course step 323 of 579 · Current lesson 18.1.5
>
> **[Next → 18.2 Read a batch and its device](../02-deep-learning-frameworks/README.md#read-a-batch-and-its-device)**
>
> [← Previous · 18.1.4 Match logits and targets to the loss interface](04-match-logits-and-targets-to-the-loss-interface.md#match-logits-and-targets-to-the-loss-interface)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-1-5)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/01-neural-network-fundamentals/figures/18.1.5.png)

<!-- learning-navigation: end 18.1.5 bottom -->
