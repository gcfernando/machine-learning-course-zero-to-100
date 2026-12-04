<!-- node-id: 18.6; role: topic -->
# Inspect the information lost through a bottleneck

**By the end of this unit, you can evaluate what information survives compression in an autoencoder.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → 18.6 Autoencoders and Representation Learning

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18 · Deep Learning](../README.md#deep-learning) introduces how to explain what a neural network can and cannot learn from the available call inputs.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Inspect the information lost through a bottleneck](#lesson-18-6-part-1) · [2. Work it out · Evaluate what information survives compression in an autoencoder](#lesson-18-6-part-2) · [3. Model and app · Which distinctions vanish when both email calls share one representation?](#lesson-18-6-part-3) · [Practice and answers](#lesson-18-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 20 of 24 in this chapter**
> 📍 Course step 336 of 579 · Current lesson 18.6
>
> **[Next → 18.7 Aggregate a declared neighborhood](../07-graph-neural-networks-gnns-specialized/README.md#aggregate-a-declared-neighborhood)**
>
> [← Previous · 18.5.2 Mask future positions before attention](../05-sequence-models/02-mask-future-positions-before-attention.md#mask-future-positions-before-attention)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-6)

<!-- learning-navigation: end 18.6 top -->

</details>

<a id="lesson-18-6-part-1"></a>

<p class="lesson-band"><strong>Topic 18.6 / Steps 1–3 · Inspect the information lost through a bottleneck</strong></p>

<a id="lesson-18-6-step-1"></a>

## 1. Introduction: build intuition

Compare each reconstructed input with the corresponding original. Which distinctions vanish when both email calls share one representation?

A bottleneck can discard distinctions.

<a id="lesson-18-6-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

An autoencoder encodes an input and reconstructs it through a bottleneck or other constraint. Undercomplete, sparse and denoising objectives impose different constraints. A VAE models a latent distribution with a reconstruction term and divergence regularizer. Siamese and triplet objectives learn distances with declared pair or triplet semantics. A low reconstruction error does not by itself prove a representation useful for the downstream task.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Use a bottleneck to test what information a compact representation retains, including infrequent features.

<a id="lesson-18-6-part-2"></a>

<p class="lesson-band"><strong>Topic 18.6 / Steps 4–5 · Work it out · Evaluate what information survives compression in an autoencoder</strong></p>

<a id="lesson-18-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Four channel names occupy just two distinct positions when written as indicators. Equal positions do not imply equal outcomes.

![Two distinct events coincide in feature space](../../assets/figures/pre-call/two-calls.png)

*Two distinct events coincide in feature space.*

**Miniature example.**

![Inspect the information lost through a bottleneck. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/06-autoencoders-and-representation-learning/figures/18.6.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Compare each reconstructed input with the corresponding original. Use this case to evaluate what information survives compression in an autoencoder.

**Worked reasoning.** A good count reconstruction can coexist with a lost channel, so report errors by field.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>x</code> | <code>[1, 3]</code> |
| Line 4 · <code>latent</code> | <code>2</code> |
| Line 8 · <code>values</code> | <code>[1]</code> |
| Terminal · final line | <code>[1.0]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/06-autoencoders-and-representation-learning/examples/18.6.py` using the CPU environment in the chapter README. The [full example](examples/18.6.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
x=torch.tensor([1.,3.])
latent=x.mean()
reconstruction=latent.repeat(2)
error=((x-reconstruction)**2).mean()
print('latent',latent.item(),'reconstruction',reconstruction.tolist())
values=[error.item()]
labels=['Mean squared reconstruction error']
print([round(float(v),6) for v in values])
```

Expected output

```text
latent 2.0 reconstruction [2.0, 2.0]
[1.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<details markdown="1"><summary>Shared project comparison · representation</summary>

**Hand check on the call records.** Write a row per call in email, phone order: (0,1), (0,1), (1,0), (1,0). Count four rows, two columns and two distinct row values. Each column has squared length two.

From the course folder run `python projects/pre-call/course_cases.py representation`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (representation)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `shape` = `[4, 2]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    channels = ("email", "phone")
    encoded = [tuple(int(r["channel"] == c) for c in channels) for r in train[:4]]
    print(encoded, len(set(encoded)))

</details>

<a id="lesson-18-6-part-3"></a>

<p class="lesson-band"><strong>Topic 18.6 / Steps 6–7 · Model and app · Which distinctions vanish when both email calls share one representation?</strong></p>

<a id="lesson-18-6-step-6"></a>

## 6. Show how to apply the concept to a model

A bottleneck can discard distinctions. Test whether records you still need to distinguish map to the same representation.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Test whether records you still need to distinguish map to the same representation.

The browser submits a raw count and a name. The model's numeric array is constructed on the server in saved order, so the user need not know which position denotes email.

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

<a id="quiz-18-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Compress [2,6] to its mean and reconstruct both entries from that one number. Compute error. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.6.md) · [Fresh retry](practice/18.6.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-18-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A bottleneck can discard distinctions. Test whether records you still need to distinguish map to the same representation.

**Check your understanding.** Which distinctions vanish when both email calls share one representation?

**Try it.** An encoder maps three call features into one coordinate. How would you check whether the bottleneck discarded useful channel information?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-6)

**You’re ready to continue when you can evaluate what information survives compression in an autoencoder** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.7 · Graph Neural Networks (GNNs) (Specialized)](../07-graph-neural-networks-gnns-specialized/README.md#aggregate-a-declared-neighborhood). There you will select graph neighbors available at the time of a prediction.

<!-- learning-navigation: start 18.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 20 of 24 in this chapter**
> 📍 Course step 336 of 579 · Current lesson 18.6
>
> **[Next → 18.7 Aggregate a declared neighborhood](../07-graph-neural-networks-gnns-specialized/README.md#aggregate-a-declared-neighborhood)**
>
> [← Previous · 18.5.2 Mask future positions before attention](../05-sequence-models/02-mask-future-positions-before-attention.md#mask-future-positions-before-attention)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-6)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/06-autoencoders-and-representation-learning/figures/18.6.png)

<!-- learning-navigation: end 18.6 bottom -->
