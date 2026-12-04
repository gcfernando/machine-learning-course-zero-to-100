<!-- node-id: 18.7.1; role: section -->
# Separate graph structure from hidden labels

**By the end of this unit, you can check graph edges as well as node fields for leaked target information.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [18 Deep Learning](../README.md#deep-learning) → [18.7 Graph Neural Networks (GNNs) (Specialized)](README.md#aggregate-a-declared-neighborhood) → 18.7.1 Validate Message Passing and Graph Splits

**Before you begin.** [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [2.2.1 · Derivatives from nearby values](../../02-mathematical-foundations/02-calculus/01-derivatives-from-nearby-values.md#derivatives-from-nearby-values) · [14.2 · Take a step using the objective slope](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

**Build on the parent lesson.** [18.7 · Graph Neural Networks (GNNs) (Specialized)](README.md#aggregate-a-declared-neighborhood) introduces how to select graph neighbors available at the time of a prediction.

**Before you start.** A weight multiplies an input. A bias adds a constant. A layer applies such operations and a further rule, called an activation. A gradient tracks how an error changes with a weight. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Separate graph structure from hidden labels](#lesson-18-7-1-part-1) · [2. Work it out · Check graph edges as well as node fields for leaked target information](#lesson-18-7-1-part-2) · [3. Model and app · How can a graph accidentally move held-out information into training?](#lesson-18-7-1-part-3) · [Practice and answers](#lesson-18-7-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 18.7.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 18 · 22 of 24 in this chapter**
> 📍 Course step 338 of 579 · Current lesson 18.7.1
>
> **[Next → 18.8 Freeze a feature extractor deliberately](../08-transfer-learning-and-fine-tuning/README.md#freeze-a-feature-extractor-deliberately)**
>
> [← Previous · 18.7 Aggregate a declared neighborhood](README.md#aggregate-a-declared-neighborhood)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-18-7-1)

<!-- learning-navigation: end 18.7.1 top -->

</details>

<a id="lesson-18-7-1-part-1"></a>

<p class="lesson-band"><strong>Section 18.7.1 / Steps 1–3 · Separate graph structure from hidden labels</strong></p>

<a id="lesson-18-7-1-step-1"></a>

## 1. Introduction: build intuition

An edge created because two calls later subscribed reveals outcome information even when their label fields are hidden. How can a graph accidentally move held-out information into training?

Edges between training and held-out customers can transfer label information.

<a id="lesson-18-7-1-step-2"></a>

## 2. What it is and why it matters

If a tensor is unfamiliar, think of a table with a declared size along each axis. Complete the [chapter setup](../README.md), including tensor shapes and the gradient bridge, before using it.

An adjacency matrix records edge weights; a combinatorial Laplacian is degree minus adjacency. Homophily associates nearby labels or attributes, while heterophily can violate a neighbor-similarity assumption. Repeated averaging can oversmooth distinct nodes. Sampling changes which neighborhoods and normalization are seen. A transductive protocol may expose unlabeled test-node features and edges under its rules. An inductive new-node evaluation must exclude prohibited future nodes, edges and labels from fitting.

**In the shared project.** A neural network computes weighted sums of inputs, then applies functions called activations. Several layers can build new representations. Training adjusts the weights using a loss measured on known examples.

<a id="lesson-18-7-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a neural candidate when the available observations support the proposed representation. Compare against a simple model on the same held-out calls.

Audit how edges are constructed even when outcome columns are excluded from node inputs.

<a id="lesson-18-7-1-part-2"></a>

<p class="lesson-band"><strong>Section 18.7.1 / Steps 4–5 · Work it out · Check graph edges as well as node fields for leaked target information</strong></p>

<a id="lesson-18-7-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![Separate graph structure from hidden labels. Category labels and printed fixture values identify the quantity being compared.](../../assets/figures/18-deep-learning/07-graph-neural-networks-gnns-specialized/figures/18.7.1.png)

Read the category and its printed value together. The surrounding calculation states whether a mark measures an activation, a loss, a gradient, a shape or a prediction. These quantities have different roles during training.

<a id="lesson-18-7-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** An edge created because two calls later subscribed reveals outcome information even when their label fields are hidden. Use this case to check graph edges as well as node fields for leaked target information.

**Worked reasoning.** Trace how and when every edge was created.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 18.7.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>adjacency</code> | <code>[[0, 1, 0], [1, 0, 1], [0, 1, 0]]</code> |
| Line 4 · <code>degree</code> | <code>[[1, 0, 0], [0, 2, 0], [0, 0, 1]]</code> |
| Line 10 · <code>values</code> | <code>[1, 2, 1]</code> |
| Terminal · final line | <code>[1.0, 2.0, 1.0]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 18-deep-learning/07-graph-neural-networks-gnns-specialized/examples/18.7.1.py` using the CPU environment in the chapter README. The [full example](examples/18.7.1.py) also writes the displayed figure.

```python
import torch
torch.set_num_threads(1)
adjacency=torch.tensor([[0.,1.,0.],[1.,0.,1.],[0.,1.,0.]])
degree=torch.diag(adjacency.sum(1))
laplacian=degree-adjacency
assert torch.equal(laplacian.sum(1),torch.zeros(3))
train_nodes=torch.tensor([0,1])
train_graph=adjacency[train_nodes][:,train_nodes]
print('training graph shape',tuple(train_graph.shape))
values=degree.diag().tolist()
labels=['Degree A','Degree B','Degree C']
print([round(float(v),6) for v in values])
```

Expected output

```text
training graph shape (2, 2)
[1.0, 2.0, 1.0]
```

A tensor stores its shape, dtype and device with its numbers. Brackets preserve the input order. `requires_grad` enables derivative tracking, `backward` accumulates parameter gradients, and `no_grad` disables recording inside its block. A missing import means this environment needs the chapter dependencies. A shape mismatch needs the input/output contract checked before changing the loss.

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

<a id="lesson-18-7-1-part-3"></a>

<p class="lesson-band"><strong>Section 18.7.1 / Steps 6–7 · Model and app · How can a graph accidentally move held-out information into training?</strong></p>

<a id="lesson-18-7-1-step-6"></a>

## 6. Show how to apply the concept to a model

Edges between training and held-out customers can transfer label information. Build the graph under the intended prediction-time boundary.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-18-7-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Build the graph under the intended prediction-time boundary.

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

<a id="quiz-18-7-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> For a graph-level holdout, can two copies of the same original graph appear on opposite sides after augmentation? Attempt this before opening the answer, then run a small check and explain the meaning of its output.

<details><summary><strong>Optional hint</strong></summary>

Trace the declared input through one operation at a time. Write each intermediate shape or number before moving on.
</details>

[Worked answer](solutions/18.7.1.md) · [Fresh retry](practice/18.7.1.md)

You are ready when your calculation agrees and your explanation preserves the declared training/evaluation behavior. If you got stuck, revisit the figure and use the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-18-7-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Edges between training and held-out customers can transfer label information. Build the graph under the intended prediction-time boundary.

**Check your understanding.** How can a graph accidentally move held-out information into training?

**Try it.** A graph includes links between customers with the same future outcome. Could those edges leak labels even if the labels are hidden?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-18-7-1)

**You’re ready to continue when you can check graph edges as well as node fields for leaked target information** on the closing exercise and explain how you checked your answer.

**Next unit.** [18.8 · Transfer Learning and Fine-Tuning](../08-transfer-learning-and-fine-tuning/README.md#freeze-a-feature-extractor-deliberately). There you will verify which parameters may change during transfer learning.

<!-- learning-navigation: start 18.7.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 18 · 22 of 24 in this chapter**
> 📍 Course step 338 of 579 · Current lesson 18.7.1
>
> **[Next → 18.8 Freeze a feature extractor deliberately](../08-transfer-learning-and-fine-tuning/README.md#freeze-a-feature-extractor-deliberately)**
>
> [← Previous · 18.7 Aggregate a declared neighborhood](README.md#aggregate-a-declared-neighborhood)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-18) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-18-7-1)
> 🔎 [Open full-size figure](../../assets/figures/18-deep-learning/07-graph-neural-networks-gnns-specialized/figures/18.7.1.png)

<!-- learning-navigation: end 18.7.1 bottom -->
