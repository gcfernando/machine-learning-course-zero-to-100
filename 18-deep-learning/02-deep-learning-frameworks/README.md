<!-- node-id: 18.2; role: topic -->
# Read a batch and its device

**By the end of this unit, you can write the shape of an input batch using calls as rows and features as columns.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → 18.2 Deep Learning Frameworks

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18 · Deep Learning](../README.md#deep-learning) introduces how to explain what a neural network can and cannot learn from the available call inputs.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Read a batch and its device](#lesson-18-2-part-1) · [2. Work it out · Write the shape of an input batch using calls as rows and features as columns](#lesson-18-2-part-2) · [3. Model and app · What does one row of a four-call batch represent?](#lesson-18-2-part-3) · [Practice and answers](#lesson-18-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 8 of 24 in this chapter**
> 📍 Course step 324 of 579 · Current lesson 18.2
>
> **[Next → 18.3 Observe loss under repeated updates](../03-training-deep-networks/README.md#observe-loss-under-repeated-updates)**
>
> [← Previous · 18.1.5 Check one update three ways](../01-neural-network-fundamentals/05-check-one-update-three-ways.md#check-one-update-three-ways)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-2)

<!-- learning-navigation: end 18.2 top -->

</details>

<a id="lesson-18-2-part-1"></a>

<p class="lesson-band"><strong>Topic 18.2 / Steps 1–3 · Read a batch and its device</strong></p>

<a id="lesson-18-2-step-1"></a>

## 1. Introduction: build intuition

Stack two calls with three inputs each. What does one row of a four-call batch represent?

Four calls can be evaluated together if they share the same feature order.

<a id="lesson-18-2-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

A tensor has values, shape, dtype and device. An nn.Module registers parameters and submodules. Dataset represents examples and DataLoader batches them. Framework execution models differ: TensorFlow/Keras exposes Sequential and Functional model APIs; Keras 3 can use different backends. JAX grad, jit and vmap transform functions, with Flax supplying neural modules. Lightning organizes PyTorch training. The CPU fixture checks the same batch idea without an accelerator.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Inspect batch dimensions and device placement before interpreting a tensor error or benchmarking speed.

<a id="lesson-18-2-part-2"></a>

<p class="lesson-band"><strong>Topic 18.2 / Steps 4–5 · Work it out · Write the shape of an input batch using calls as rows and features as columns</strong></p>

<a id="lesson-18-2-step-4"></a>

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

![Read a batch and its device. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/02-deep-learning-frameworks/figures/18.2.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Stack two calls with three inputs each. Use this case to write the shape of an input batch using calls as rows and features as columns.

**Worked reasoning.** The resulting array has two rows and three columns, containing six numbers in total.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 4 · <code>x</code> | <code>[[1], [2], [3], [4]]</code> |
| Line 5 · <code>y</code> | <code>[[3], [5], [7], [9]]</code> |
| Terminal · final line | <code>[8.0, 16.0]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/02-deep-learning-frameworks/examples/18.2.py` using the CPU environment in the chapter README. The [full example](examples/18.2.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
from torch.utils.data import TensorDataset,DataLoader
x=torch.tensor([[1.],[2.],[3.],[4.]])
y=2*x+1
loader=DataLoader(TensorDataset(x,y),batch_size=2,shuffle=False)
values=[]
for features,targets in loader:
    assert features.shape==targets.shape==(2,1)
    values.append(float(targets.sum()))
print('device',x.device.type,'dtype',str(x.dtype))
labels=['First target batch sum','Second target batch sum']
print([round(float(v),6) for v in values])
```

Expected output

```text
device cpu dtype torch.float32
[8.0, 16.0]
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

<a id="lesson-18-2-part-3"></a>

<p class="lesson-band"><strong>Topic 18.2 / Steps 6–7 · Model and app · What does one row of a four-call batch represent?</strong></p>

<a id="lesson-18-2-step-6"></a>

## 6. Show how to apply the concept to a model

One row is one opportunity, with its own standardized count and ordered channel indicators. Four rows form a batch of four separate inputs.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Changing device does not redefine a row.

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

<a id="quiz-18-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use inputs [0,1,2,3] with the same target rule and batch size. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.2.md) · [Fresh retry](practice/18.2.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-18-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Four calls can be evaluated together if they share the same feature order. Changing device does not redefine a row.

**Check your understanding.** What does one row of a four-call batch represent?

**Try it.** Four prepared calls each have three numerical inputs. What shape should a row-major batch have?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-2)

**You’re ready to continue when you can write the shape of an input batch using calls as rows and features as columns** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.3 · Training Deep Networks](../03-training-deep-networks/README.md#observe-loss-under-repeated-updates). There you will compare training and held-out losses to judge whether improvement transfers.

<!-- learning-navigation: start 18.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 8 of 24 in this chapter**
> 📍 Course step 324 of 579 · Current lesson 18.2
>
> **[Next → 18.3 Observe loss under repeated updates](../03-training-deep-networks/README.md#observe-loss-under-repeated-updates)**
>
> [← Previous · 18.1.5 Check one update three ways](../01-neural-network-fundamentals/05-check-one-update-three-ways.md#check-one-update-three-ways)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-2)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/02-deep-learning-frameworks/figures/18.2.png)

<!-- learning-navigation: end 18.2 bottom -->
