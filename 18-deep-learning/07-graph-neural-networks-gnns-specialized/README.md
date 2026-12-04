<!-- node-id: 18.7; role: topic -->
# Aggregate a declared neighborhood

**By the end of this unit, you can select graph neighbors available at the time of a prediction.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → 18.7 Graph Neural Networks (GNNs) (Specialized)

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 18.7.1 | Section | [Separate graph structure from hidden labels](01-separate-graph-structure-from-hidden-labels.md#separate-graph-structure-from-hidden-labels) |

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18 · Deep Learning](../README.md#deep-learning) introduces how to explain what a neural network can and cannot learn from the available call inputs.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Aggregate a declared neighborhood](#lesson-18-7-part-1) · [2. Work it out · Select graph neighbors available at the time of a prediction](#lesson-18-7-part-2) · [3. Model and app · Which edge between call events has an observable justification?](#lesson-18-7-part-3) · [Practice and answers](#lesson-18-7-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 21 of 24 in this chapter**
> 📍 Course step 337 of 579 · Current lesson 18.7
>
> **[Next → 18.7.1 Separate graph structure from hidden labels](01-separate-graph-structure-from-hidden-labels.md#separate-graph-structure-from-hidden-labels)**
>
> [← Previous · 18.6 Inspect the information lost through a bottleneck](../06-autoencoders-and-representation-learning/README.md#inspect-the-information-lost-through-a-bottleneck)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-7)

<!-- learning-navigation: end 18.7 top -->

</details>

<a id="lesson-18-7-part-1"></a>

<p class="lesson-band"><strong>Topic 18.7 / Steps 1–3 · Aggregate a declared neighborhood</strong></p>

<a id="lesson-18-7-step-1"></a>

## 1. Introduction: build intuition

A later event can be linked to the same customer in today’s graph. Which edge between call events has an observable justification?

A graph needs an explicit edge rule.

<a id="lesson-18-7-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

A graph represents entities as nodes and relationships as edges. Message passing combines neighbor information before updating each node. GCN, GraphSAGE and GAT differ in normalization, aggregation or attention. Node classification, link prediction and whole-graph classification have different split units. PyTorch Geometric and DGL provide graph interfaces. The CPU matrix example makes the aggregation explicit.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-7-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Use graph aggregation only with meaningful edges known at the relevant cutoff.

<a id="lesson-18-7-part-2"></a>

<p class="lesson-band"><strong>Topic 18.7 / Steps 4–5 · Work it out · Select graph neighbors available at the time of a prediction</strong></p>

<a id="lesson-18-7-step-4"></a>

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

![Aggregate a declared neighborhood. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/07-graph-neural-networks-gnns-specialized/figures/18.7.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-7-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A later event can be linked to the same customer in today’s graph. Use this case to select graph neighbors available at the time of a prediction.

**Worked reasoning.** It was not a known neighbor at yesterday’s decision. Reconstruct the earlier graph before aggregating neighbors.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.7.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>adjacency</code> | <code>[[0, 1, 0], [1, 0, 1], [0, 1, 0]]</code> |
| Line 4 · <code>features</code> | <code>[[1], [2], [4]]</code> |
| Line 8 · <code>values</code> | <code>[1.5, 2.33333, 3]</code> |
| Terminal · final line | <code>[1.5, 2.333333, 3.0]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/07-graph-neural-networks-gnns-specialized/examples/18.7.py` using the CPU environment in the chapter README. The [full example](examples/18.7.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
adjacency=torch.tensor([[0.,1.,0.],[1.,0.,1.],[0.,1.,0.]])
features=torch.tensor([[1.],[2.],[4.]])
with_self=adjacency+torch.eye(3)
aggregation=with_self/with_self.sum(1,keepdim=True)
updated=aggregation@features
values=updated.flatten().tolist()
labels=['Node A','Node B','Node C']
print([round(float(v),6) for v in values])
```

Expected output

```text
[1.5, 2.333333, 3.0]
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

<a id="lesson-18-7-part-3"></a>

<p class="lesson-band"><strong>Topic 18.7 / Steps 6–7 · Model and app · Which edge between call events has an observable justification?</strong></p>

<a id="lesson-18-7-step-6"></a>

## 6. Show how to apply the concept to a model

A graph needs an explicit edge rule. Two events with the same customer form a defensible link; equal outcomes alone do not.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-7-step-7"></a>

## 7. Show the complete client-application-to-model flow

Two events with the same customer form a defensible link; equal outcomes alone do not.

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

<a id="quiz-18-7"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use features [2,4,8] under the same graph and self-inclusive mean. Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.7.md) · [Fresh retry](practice/18.7.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [18.7.1 Separate graph structure from hidden labels](01-separate-graph-structure-from-hidden-labels.md)

<a id="lesson-18-7-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A graph needs an explicit edge rule. Two events with the same customer form a defensible link; equal outcomes alone do not.

**Check your understanding.** Which edge between call events has an observable justification?

**Try it.** A graph joins call opportunities to customers. Which neighbors may contribute to a representation at a particular decision time?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-7)

**You’re ready to continue when you can select graph neighbors available at the time of a prediction** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.7.1 · Validate Message Passing and Graph Splits](01-separate-graph-structure-from-hidden-labels.md#separate-graph-structure-from-hidden-labels). There you will check graph edges as well as node fields for leaked target information.

<!-- learning-navigation: start 18.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 21 of 24 in this chapter**
> 📍 Course step 337 of 579 · Current lesson 18.7
>
> **[Next → 18.7.1 Separate graph structure from hidden labels](01-separate-graph-structure-from-hidden-labels.md#separate-graph-structure-from-hidden-labels)**
>
> [← Previous · 18.6 Inspect the information lost through a bottleneck](../06-autoencoders-and-representation-learning/README.md#inspect-the-information-lost-through-a-bottleneck)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-7)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/07-graph-neural-networks-gnns-specialized/figures/18.7.png)

<!-- learning-navigation: end 18.7 bottom -->
