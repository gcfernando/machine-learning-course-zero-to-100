<!-- node-id: 18.5.2; role: section -->
# Mask future positions before attention

**By the end of this unit, you can check what an attention mechanism may see at prediction time.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → [18.5 Sequence Models](README.md#carry-a-state-through-ordered-inputs) → 18.5.2 Attention and Transformers

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18.5 · Sequence Models](README.md#carry-a-state-through-ordered-inputs) introduces how to order observations before using a sequence model.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Mask future positions before attention](#lesson-18-5-2-part-1) · [2. Work it out · Check what an attention mechanism may see at prediction time](#lesson-18-5-2-part-2) · [3. Model and app · Why mask later calls from an earlier representation?](#lesson-18-5-2-part-3) · [Practice and answers](#lesson-18-5-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.5.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 19 of 24 in this chapter**
> 📍 Course step 335 of 579 · Current lesson 18.5.2
>
> **[Next → 18.6 Inspect the information lost through a bottleneck](../06-autoencoders-and-representation-learning/README.md#inspect-the-information-lost-through-a-bottleneck)**
>
> [← Previous · 18.5.1 Inspect a gated recurrent unit's shape](01-inspect-a-gated-recurrent-unit-s-shape.md#inspect-a-gated-recurrent-units-shape)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-5-2)

<!-- learning-navigation: end 18.5.2 top -->

</details>

<a id="lesson-18-5-2-part-1"></a>

<p class="lesson-band"><strong>Section 18.5.2 / Steps 1–3 · Mask future positions before attention</strong></p>

<a id="lesson-18-5-2-step-1"></a>

## 1. Introduction: build intuition

At the first call, cover later events and outcomes. Why mask later calls from an earlier representation?

Masking future inputs prevents a representation for an earlier call from seeing events that have yet to occur.

<a id="lesson-18-5-2-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

Scaled dot-product attention turns query-key similarities into weights and mixes values. Divide scores by square root of key width before softmax. A causal mask removes future keys for a decoder position. Multi-head attention gives separate subspaces. Positional encodings, including sinusoidal, learned or rotary forms, supply order information. Transformer blocks combine attention, feed-forward layers, residual paths and normalization. Encoder-only, decoder-only and encoder-decoder designs impose different visibility. Full pairwise attention has quadratic score storage in sequence length; efficient kernels such as FlashAttention reduce materialization costs while sparse/linear variants change the computation. MoE routes inputs to selected experts and state-space models supply different sequence mechanisms.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-5-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Use a causal mask when later events or tokens would be unavailable at prediction time.

<a id="lesson-18-5-2-part-2"></a>

<p class="lesson-band"><strong>Section 18.5.2 / Steps 4–5 · Work it out · Check what an attention mechanism may see at prediction time</strong></p>

<a id="lesson-18-5-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-0-01-0 | 2025-01-02 | 1 | email | 2025-01-12 |

Rows are ordered by customer in the CSV. Reading down the file is different from sorting calls by time.

**Miniature example.**

![Mask future positions before attention. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/05-sequence-models/figures/18.5.2.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-5-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** At the first call, cover later events and outcomes. Use this case to check what an attention mechanism may see at prediction time.

**Worked reasoning.** A representation used for that decision may combine only information available through that position.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.5.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>q</code> | <code>[[1, 0], [0, 1]]</code> |
| Line 3 · <code>k</code> | <code>[[1, 0], [0, 1]]</code> |
| Line 10 · <code>values</code> | <code>[1, 0, 0.330238, 0.669762]</code> |
| Terminal · final line | <code>[1.0, 0.0, 0.330238, 0.669762]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/05-sequence-models/examples/18.5.2.py` using the CPU environment in the chapter README. The [full example](examples/18.5.2.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
q=torch.eye(2);k=torch.eye(2);v=torch.tensor([[2.,0.],[0.,4.]])
scores=q@k.T/(2**.5)
scores=scores.masked_fill(torch.triu(torch.ones(2,2,dtype=torch.bool),diagonal=1),float('-inf'))
weights=torch.softmax(scores,dim=-1)
output=weights@v
assert torch.allclose(weights.sum(-1),torch.ones(2))
print('attention output',output.tolist())
values=weights.flatten().tolist()
labels=['Query1/key1','Query1/key2 masked','Query2/key1','Query2/key2']
print([round(float(v),6) for v in values])
```

Expected output

```text
attention output [[2.0, 0.0], [0.6604769229888916, 2.679046154022217]]
[1.0, 0.0, 0.330238, 0.669762]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<details markdown="1"><summary>Shared project comparison · timeline</summary>

**Hand check on the call records.** Choose January 8 as the simulated date when a forecast is issued. Even the earliest answer is released January 11, so zero outcomes are available. Five calls occurred on January 1; counts of opportunities and known outcomes are different series.

From the course folder run `python projects/pre-call/course_cases.py timeline`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timeline)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `known_outcomes_at_origin` = `0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    cutoff_day = "2025-01-08"
    known = [r for r in train if r["label_available_at_utc"][:10] <= cutoff_day]
    print(len(known), min(r["label_available_at_utc"][:10] for r in train))

</details>

<a id="lesson-18-5-2-part-3"></a>

<p class="lesson-band"><strong>Section 18.5.2 / Steps 6–7 · Model and app · Why mask later calls from an earlier representation?</strong></p>

<a id="lesson-18-5-2-step-6"></a>

## 6. Show how to apply the concept to a model

Masking future inputs prevents a representation for an earlier call from seeing events that have yet to occur.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-5-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Masking future inputs prevents a representation for an earlier call from seeing events that have yet to occur.

Today's browser result is immediately available. Any report about its actual error must wait for the outcome window and reporting delay.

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

<a id="quiz-18-5-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> For the first position in this causal two-token fixture, which value can contribute? Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.5.2.md) · [Fresh retry](practice/18.5.2.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-18-5-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Masking future inputs prevents a representation for an earlier call from seeing events that have yet to occur.

**Check your understanding.** Why mask later calls from an earlier representation?

**Try it.** When making a prediction at the first event in a sequence, may attention use the customer’s later subscription outcome?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-5-2)

**You’re ready to continue when you can check what an attention mechanism may see at prediction time** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.6 · Autoencoders and Representation Learning](../06-autoencoders-and-representation-learning/README.md#inspect-the-information-lost-through-a-bottleneck). There you will evaluate what information survives compression in an autoencoder.

<!-- learning-navigation: start 18.5.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 19 of 24 in this chapter**
> 📍 Course step 335 of 579 · Current lesson 18.5.2
>
> **[Next → 18.6 Inspect the information lost through a bottleneck](../06-autoencoders-and-representation-learning/README.md#inspect-the-information-lost-through-a-bottleneck)**
>
> [← Previous · 18.5.1 Inspect a gated recurrent unit's shape](01-inspect-a-gated-recurrent-unit-s-shape.md#inspect-a-gated-recurrent-units-shape)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-5-2)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/05-sequence-models/figures/18.5.2.png)

<!-- learning-navigation: end 18.5.2 bottom -->
