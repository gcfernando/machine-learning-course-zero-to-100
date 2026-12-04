<!-- node-id: 18.3.5; role: section -->
# Check a tiny batch before scaling up

**By the end of this unit, you can use a tiny fitting test to diagnose a broken training setup.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → [18.3 Training Deep Networks](README.md#observe-loss-under-repeated-updates) → 18.3.5 Debugging Neural Networks

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18.3 · Training Deep Networks](README.md#observe-loss-under-repeated-updates) introduces how to compare training and held-out losses to judge whether improvement transfers.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Check a tiny batch before scaling up](#lesson-18-3-5-part-1) · [2. Work it out · Use a tiny fitting test to diagnose a broken training setup](#lesson-18-3-5-part-2) · [3. Model and app · Can a deterministic model perfectly classify these two email events?](#lesson-18-3-5-part-3) · [Practice and answers](#lesson-18-3-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.3.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 14 of 24 in this chapter**
> 📍 Course step 330 of 579 · Current lesson 18.3.5
>
> **[Next → 18.3.6 Prove a saved parameter set reloads correctly](06-prove-a-saved-parameter-set-reloads-correctly.md#prove-a-saved-parameter-set-reloads-correctly)**
>
> [← Previous · 18.3.4 Accumulate the same gradient under a declared reduction](04-accumulate-the-same-gradient-under-a-declared-reduction.md#accumulate-the-same-gradient-under-a-declared-reduction)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-3-5)

<!-- learning-navigation: end 18.3.5 top -->

</details>

<a id="lesson-18-3-5-part-1"></a>

<p class="lesson-band"><strong>Section 18.3.5 / Steps 1–3 · Check a tiny batch before scaling up</strong></p>

<a id="lesson-18-3-5-step-1"></a>

## 1. Introduction: build intuition

Choose a few consistent examples the network should be able to fit. Can a deterministic model perfectly classify these two email events?

Try fitting the two identical email inputs with opposite labels.

<a id="lesson-18-3-5-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

Inspect loss, gradient norms and activation distributions on a tiny controlled batch. A model unable to fit a trivial batch may have a bad loss interface, optimizer state, missing gradients, a shape mismatch or insufficient capacity. Evaluation mode changes some layers, while disabled gradient recording is a separate setting. TensorBoard, MLflow and Weights & Biases can record events but cannot decide whether a split is valid.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-3-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Verify a tiny batch before scaling an experiment. A label conflict can resemble an implementation failure.

<a id="lesson-18-3-5-part-2"></a>

<p class="lesson-band"><strong>Section 18.3.5 / Steps 4–5 · Work it out · Use a tiny fitting test to diagnose a broken training setup</strong></p>

<a id="lesson-18-3-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

The same customer appears twice with equal inputs and different outcomes. The event IDs distinguish the opportunities.

![Two events share inputs and have different outcomes](../../assets/figures/pre-call/two-calls.png)

*Two events share inputs and have different outcomes.*

**Miniature example.**

![Check a tiny batch before scaling up. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.5.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-3-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Choose a few consistent examples the network should be able to fit. Use this case to use a tiny fitting test to diagnose a broken training setup.

**Worked reasoning.** If their training loss cannot fall, inspect labels, shapes and updates before scaling the experiment.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.3.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 5 · <code>x</code> | <code>[[-1], [0], [1]]</code> |
| Line 6 · <code>y</code> | <code>[[-1], [1], [3]]</code> |
| Terminal · final line | <code>[5.05133, 0.0]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/03-training-deep-networks/examples/18.3.5.py` using the CPU environment in the chapter README. The [full example](examples/18.3.5.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
torch.manual_seed(7)
model=torch.nn.Linear(1,1)
x=torch.tensor([[-1.],[0.],[1.]])
y=2*x+1
optimizer=torch.optim.SGD(model.parameters(),lr=.1)
values=[]
for epoch in range(60):
    optimizer.zero_grad()
    prediction=model(x)
    assert prediction.shape==y.shape
    loss=((prediction-y)**2).mean()
    if epoch in [0,59]:values.append(loss.item())
    loss.backward()
    assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters())
    optimizer.step()
labels=['Tiny-batch initial MSE','Tiny-batch final MSE']
print([round(float(v),6) for v in values])
```

Expected output

```text
[5.05133, 0.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

<details markdown="1"><summary>Shared project comparison · identity</summary>

**Hand check on the call records.** Compare the two dates and event IDs before removing anything. Preserve both opportunities, keep them together in the split, and score both from their identical inputs.

From the course folder run `python projects/pre-call/course_cases.py identity`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (identity)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `observed_outcomes` = `[0, 1]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    for row in train[2:4]:
        print(row["call_id"], row["customer_id"], row["prior_contacts"],
              row["channel"], row["subscribed_within_7d"])

</details>

<a id="lesson-18-3-5-part-3"></a>

<p class="lesson-band"><strong>Section 18.3.5 / Steps 6–7 · Model and app · Can a deterministic model perfectly classify these two email events?</strong></p>

<a id="lesson-18-3-5-step-6"></a>

## 6. Show how to apply the concept to a model

Try fitting the two identical email inputs with opposite labels. Perfect deterministic classification on both is impossible with those fields.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-3-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Perfect deterministic classification on both is impossible with those fields.

Two users can send the same model inputs for separate events. Their identical scores remain valid responses even if their later answers differ.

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

<a id="quiz-18-3-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Explain what to inspect if a binary target tensor has shape (3,) but model logits have shape (3,1). Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.3.5.md) · [Fresh retry](practice/18.3.5.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-18-3-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Try fitting the two identical email inputs with opposite labels. Perfect deterministic classification on both is impossible with those fields.

**Check your understanding.** Can a deterministic model perfectly classify these two email events?

**Try it.** Why try fitting a tiny, consistent batch before increasing neural network size?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-3-5)

**You’re ready to continue when you can use a tiny fitting test to diagnose a broken training setup** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.3.6 · Debug, Checkpoint and Reload a Training Run](06-prove-a-saved-parameter-set-reloads-correctly.md#prove-a-saved-parameter-set-reloads-correctly). There you will verify a reloaded neural model from the original user fields.

<!-- learning-navigation: start 18.3.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 14 of 24 in this chapter**
> 📍 Course step 330 of 579 · Current lesson 18.3.5
>
> **[Next → 18.3.6 Prove a saved parameter set reloads correctly](06-prove-a-saved-parameter-set-reloads-correctly.md#prove-a-saved-parameter-set-reloads-correctly)**
>
> [← Previous · 18.3.4 Accumulate the same gradient under a declared reduction](04-accumulate-the-same-gradient-under-a-declared-reduction.md#accumulate-the-same-gradient-under-a-declared-reduction)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-3-5)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/03-training-deep-networks/figures/18.3.5.png)

<!-- learning-navigation: end 18.3.5 bottom -->
