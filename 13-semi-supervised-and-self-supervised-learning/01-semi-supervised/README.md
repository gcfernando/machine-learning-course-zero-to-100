<!-- node-id: 13.1; role: topic -->
# Learn with a small labeled subset

**By the end of this unit, you can distinguish a guessed training label from a verified outcome.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [13 Semi-Supervised and Self-Supervised Learning](../README.md#learn-with-scarce-labels-and-reusable-representations) → 13.1 Semi-Supervised Learning

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 13.1.1 | Section | [Check smoothness and cluster assumptions](01-check-smoothness-and-cluster-assumptions.md#check-smoothness-and-cluster-assumptions) |
| 13.1.2 | Section | [Compare classical label-sharing methods](02-compare-classical-label-sharing-methods.md#compare-classical-label-sharing-methods) |
| 13.1.3 | Section | [Use consistency without inventing target evidence](03-use-consistency-without-inventing-target-evidence.md#use-consistency-without-inventing-target-evidence) |
| 13.1.4 | Section | [Audit continuous pseudo-labels in regression](04-audit-continuous-pseudo-labels-in-regression.md#audit-continuous-pseudo-labels-in-regression) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [13 · Semi-Supervised and Self-Supervised Learning](../README.md#learn-with-scarce-labels-and-reusable-representations) introduces how to design a label-scarce experiment while preserving genuine outcomes for evaluation.

**Before you start.** A verified label is an observed answer. A pseudo-label is a guess offered as training information. [Revisit 10 · Supervised Learning](../../10-supervised-learning/README.md#supervised-learning).

<!-- unit-reading-map -->

**In this unit**

[1. Learn with a small labeled subset](#lesson-13-1-part-1) · [2. Work it out · Distinguish a guessed training label from a verified outcome](#lesson-13-1-part-2) · [3. Model and app · How can you create a reproducible partially labeled sample?](#lesson-13-1-part-3) · [Practice and answers](#lesson-13-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 13.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 2 of 14 in this chapter**
> 📍 Course step 243 of 579 · Current lesson 13.1
>
> **[Next → 13.1.1 Check smoothness and cluster assumptions](01-check-smoothness-and-cluster-assumptions.md#check-smoothness-and-cluster-assumptions)**
>
> [← Previous · 13 Learn with scarce labels and reusable representations](../README.md#learn-with-scarce-labels-and-reusable-representations)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-1)

<!-- learning-navigation: end 13.1 top -->

</details>

<a id="lesson-13-1-part-1"></a>

<p class="lesson-band"><strong>Topic 13.1 / Steps 1–3 · Learn with a small labeled subset</strong></p>

<a id="lesson-13-1-step-1"></a>

## 1. Introduction: build intuition

A neighboring call suggests yes for an unlabeled call. Can unlabeled observations help identify a boundary?

Mask the second call from every training customer.

<a id="lesson-13-1-step-2"></a>

## 2. What it is and why it matters

Four one-dimensional points lie near zero or near ten. Only the endpoints have labels. Label propagation links nearby inputs and uses the labeled endpoints to infer the unlabeled middle points. It relies on geometry matching label structure. More unlabeled records can make a wrong geometry assumption more influential.

Keep final test inputs outside graph fitting for an inductive claim. If a method uses the evaluation inputs during fitting without their labels, it is transductive and needs that deployment setting stated. Compare a labeled-only baseline on a separate untouched set and track the source of every human and generated label.

**In the shared project.** A label is a known target value. Semi-supervised learning uses labeled and unlabeled examples together. Self-supervised learning derives a practice target from the inputs, such as a deliberately hidden value.

<a id="lesson-13-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use extra input-only examples when their relationship to the labeled task is defensible. Keep genuine held-out answers for judging the result.

Use unlabeled data only when its structure can plausibly inform the labeled task.

<a id="lesson-13-1-part-2"></a>

<p class="lesson-band"><strong>Topic 13.1 / Steps 4–5 · Work it out · Distinguish a guessed training label from a verified outcome</strong></p>

<a id="lesson-13-1-step-4"></a>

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

![Inputs0,.1,9.9,10. Endpoint labels0 and1. Nearby graph relations. Inferred labels0,0,1,1.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-13-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A neighboring call suggests yes for an unlabeled call. Use this case to distinguish a guessed training label from a verified outcome.

**Worked reasoning.** Record that guess and its origin separately. It cannot serve as independent evidence that the prediction was correct.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 13.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>X</code> | <code>[[0], [0.1], [9.9], [10]]</code> |
| Line 3 · <code>y</code> | <code>[0, -1, -1, 1]</code> |
| Terminal · final line | <code>[0, 1]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.1.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/01-semi-supervised/examples/13.1.py`.

```python
from sklearn.semi_supervised import LabelSpreading
X = [[0.],[.1],[9.9],[10.]]
y = [0,-1,-1,1]
model = LabelSpreading(kernel="rbf", gamma=1).fit(X,y)
print(model.transduction_.tolist())
print(model.predict([[.2],[9.8]]).tolist())
```

Expected output

```text
[0, 0, 1, 1]
[0, 1]
```

**Read the result.** The algorithm fills four positions from just two observed labels. Mark which labels were supplied and which the neighborhood rule inferred before evaluating its predictions.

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

<a id="lesson-13-1-part-3"></a>

<p class="lesson-band"><strong>Topic 13.1 / Steps 6–7 · Model and app · How can you create a reproducible partially labeled sample?</strong></p>

<a id="lesson-13-1-step-6"></a>

## 6. Show how to apply the concept to a model

Mask the second call from every training customer. The remaining labels form a reproducible small-label experiment.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-13-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The remaining labels form a reproducible small-label experiment.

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

<a id="quiz-13-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change the evaluation inputs to [.3,9.7]. Predict the labels and explain why these are separate from graph fitting. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.1.md) · [Fresh retry](practice/13.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [13.1.1 Check smoothness and cluster assumptions](01-check-smoothness-and-cluster-assumptions.md)
- [13.1.2 Compare classical label-sharing methods](02-compare-classical-label-sharing-methods.md)
- [13.1.3 Use consistency without inventing target evidence](03-use-consistency-without-inventing-target-evidence.md)
- [13.1.4 Audit continuous pseudo-labels in regression](04-audit-continuous-pseudo-labels-in-regression.md)

<a id="lesson-13-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Mask the second call from every training customer. The remaining labels form a reproducible small-label experiment.

**Check your understanding.** How can you create a reproducible partially labeled sample?

**Try it.** A call receives a guessed label from a nearby labeled example. How should the training table distinguish the two labels?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-13-1)

**You’re ready to continue when you can distinguish a guessed training label from a verified outcome** on the closing exercise and explain how you checked your answer.

**Next unit.** [13.1.1 · Underlying Assumptions](01-check-smoothness-and-cluster-assumptions.md#check-smoothness-and-cluster-assumptions). There you will check an assumption behind transferring labels between nearby examples.

<!-- learning-navigation: start 13.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 2 of 14 in this chapter**
> 📍 Course step 243 of 579 · Current lesson 13.1
>
> **[Next → 13.1.1 Check smoothness and cluster assumptions](01-check-smoothness-and-cluster-assumptions.md#check-smoothness-and-cluster-assumptions)**
>
> [← Previous · 13 Learn with scarce labels and reusable representations](../README.md#learn-with-scarce-labels-and-reusable-representations)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-1)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.png)

<!-- learning-navigation: end 13.1 bottom -->
