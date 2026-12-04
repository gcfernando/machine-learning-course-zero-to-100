<!-- node-id: 18.9; role: topic -->
# Represent a category without inventing order

**By the end of this unit, you can distinguish a learned category representation from a fabricated numerical order.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → 18.9 Deep Learning for Tabular Data (Specialized)

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18 · Deep Learning](../README.md#deep-learning) introduces how to explain what a neural network can and cannot learn from the available call inputs.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Represent a category without inventing order](#lesson-18-9-part-1) · [2. Work it out · Distinguish a learned category representation from a fabricated numerical order](#lesson-18-9-part-2) · [3. Model and app · Why use two indicators instead of assigning a numerical rank to phone and email?](#lesson-18-9-part-3) · [Practice and answers](#lesson-18-9-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.9 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 24 of 24 in this chapter**
> 📍 Course step 340 of 579 · Current lesson 18.9
>
> **[Next → 19 Time Series Analysis and Forecasting](../../19-time-series-analysis-and-forecasting/README.md#time-series-analysis-and-forecasting)**
>
> [← Previous · 18.8 Freeze a feature extractor deliberately](../08-transfer-learning-and-fine-tuning/README.md#freeze-a-feature-extractor-deliberately)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-9)

<!-- learning-navigation: end 18.9 top -->

</details>

<a id="lesson-18-9-part-1"></a>

<p class="lesson-band"><strong>Topic 18.9 / Steps 1–3 · Represent a category without inventing order</strong></p>

<a id="lesson-18-9-step-1"></a>

## 1. Introduction: build intuition

Calling phone 2 and email 1 invents a one-dimensional spacing. Why use two indicators instead of assigning a numerical rank to phone and email?

Email and phone have names without a natural numerical order.

<a id="lesson-18-9-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

An embedding maps a category ID to a learned vector. Its ID is a lookup key, not a magnitude. MLPs can combine embeddings with numerical features. TabNet, FT-Transformer and tabular foundation models impose additional architectures or pretraining assumptions. Compare them with a strong boosted-tree baseline on identical permissible splits and resource budgets. Medium-sized table results do not establish that one family is always best.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-9-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Use embeddings for nominal categories when there is enough training evidence to learn useful coordinates.

<a id="lesson-18-9-part-2"></a>

<p class="lesson-band"><strong>Topic 18.9 / Steps 4–5 · Work it out · Distinguish a learned category representation from a fabricated numerical order</strong></p>

<a id="lesson-18-9-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The two recorded names identify categories. The letters in their names imply neither distance nor rank.

**Miniature example.**

![Represent a category without inventing order. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/09-deep-learning-for-tabular-data-specialized/figures/18.9.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-9-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Calling phone 2 and email 1 invents a one-dimensional spacing. Use this case to distinguish a learned category representation from a fabricated numerical order.

**Worked reasoning.** A learned embedding gives categories adjustable coordinates whose meaning comes from training evidence.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.9.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 5 · <code>category</code> | <code>[1]</code> |
| Line 6 · <code>numeric</code> | <code>[[3]]</code> |
| Line 9 · <code>values</code> | <code>[3, 0, 1]</code> |
| Terminal · final line | <code>[3.0, 0.0, 1.0]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/09-deep-learning-for-tabular-data-specialized/examples/18.9.py` using the CPU environment in the chapter README. The [full example](examples/18.9.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
embedding=torch.nn.Embedding(3,2)
with torch.no_grad():embedding.weight.copy_(torch.tensor([[1.,0.],[0.,1.],[0.,0.]]))
category=torch.tensor([1],dtype=torch.long)
numeric=torch.tensor([[3.]])
features=torch.cat([numeric,embedding(category)],dim=1)
print('combined shape',tuple(features.shape))
values=features.flatten().tolist()
labels=['Numerical feature','Embedding coordinate one','Embedding coordinate two']
print([round(float(v),6) for v in values])
```

Expected output

```text
combined shape (1, 3)
[3.0, 0.0, 1.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<details markdown="1"><summary>Shared project comparison · category</summary>

**Hand check on the call records.** Make two columns in the saved order email, phone. Encode email as (1,0) and phone as (0,1). The deliberately unseen probe post receives (0,0) and raises the unknown-channel flag.

From the course folder run `python projects/pre-call/course_cases.py category`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (category)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `vectors` = `{"email": [1, 0], "phone": [0, 1], "post": [0, 0]}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    order = run(["category"])["category"]["fitted_order"]
    for channel in ("email", "phone", "post"):
        print(channel, [int(channel == category) for category in order])

</details>

<a id="lesson-18-9-part-3"></a>

<p class="lesson-band"><strong>Topic 18.9 / Steps 6–7 · Model and app · Why use two indicators instead of assigning a numerical rank to phone and email?</strong></p>

<a id="lesson-18-9-step-6"></a>

## 6. Show how to apply the concept to a model

Email and phone have names without a natural numerical order. Keep the saved indicator order intact from training to the browser.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-9-step-7"></a>

## 7. Show the complete client-application-to-model flow

Keep the saved indicator order intact from training to the browser.

Try the constructed channel post. The server keeps both fitted indicator positions at zero and the browser presents an unfamiliar-channel warning.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 3,
      "channel": "post"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.2948506288508253,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": true
    }

The client displays **29.5%** and the contact decision. It also displays a warning about the unseen channel. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-18-9"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use category zero and numerical value five. Show the combined feature vector. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.9.md) · [Fresh retry](practice/18.9.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-18-9-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Email and phone have names without a natural numerical order. Keep the saved indicator order intact from training to the browser.

**Check your understanding.** Why use two indicators instead of assigning a numerical rank to phone and email?

**Try it.** Why use a learned category embedding for channels rather than assigning email the number 1 and phone the number 2?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-9)

**You’re ready to continue when you can distinguish a learned category representation from a fabricated numerical order** on the closing exercise and explain how you checked your answer.

**Next unit.** [19 · Time Series Analysis and Forecasting](../../19-time-series-analysis-and-forecasting/README.md#time-series-analysis-and-forecasting). There you will choose a time axis that matches what a forecast is meant to predict.

<!-- learning-navigation: start 18.9 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 24 of 24 in this chapter**
> 📍 Course step 340 of 579 · Current lesson 18.9
>
> **[Next → 19 Time Series Analysis and Forecasting](../../19-time-series-analysis-and-forecasting/README.md#time-series-analysis-and-forecasting)**
>
> [← Previous · 18.8 Freeze a feature extractor deliberately](../08-transfer-learning-and-fine-tuning/README.md#freeze-a-feature-extractor-deliberately)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-9)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/09-deep-learning-for-tabular-data-specialized/figures/18.9.png)

<!-- learning-navigation: end 18.9 bottom -->
