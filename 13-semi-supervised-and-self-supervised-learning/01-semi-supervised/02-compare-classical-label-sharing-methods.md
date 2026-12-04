<!-- node-id: 13.1.2; role: section -->
# Compare classical label-sharing methods

**By the end of this unit, you can recognize uncertainty when nearby labeled observations disagree.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [13 Semi-Supervised and Self-Supervised Learning](../README.md#learn-with-scarce-labels-and-reusable-representations) → [13.1 Semi-Supervised Learning](README.md#learn-with-a-small-labeled-subset) → 13.1.2 Classical Methods

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [13.1 · Semi-Supervised Learning](README.md#learn-with-a-small-labeled-subset) introduces how to distinguish a guessed training label from a verified outcome.

**Before you start.** A verified label is an observed answer. A pseudo-label is a guess offered as training information. [Revisit 10 · Supervised Learning](../../10-supervised-learning/README.md#supervised-learning).

<!-- unit-reading-map -->

**In this unit**

[1. Compare classical label-sharing methods](#lesson-13-1-2-part-1) · [2. Work it out · Recognize uncertainty when nearby labeled observations disagree](#lesson-13-1-2-part-2) · [3. Model and app · How should you distinguish a propagated label from an observed one?](#lesson-13-1-2-part-3) · [Practice and answers](#lesson-13-1-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 13.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 4 of 14 in this chapter**
> 📍 Course step 245 of 579 · Current lesson 13.1.2
>
> **[Next → 13.1.3 Use consistency without inventing target evidence](03-use-consistency-without-inventing-target-evidence.md#use-consistency-without-inventing-target-evidence)**
>
> [← Previous · 13.1.1 Check smoothness and cluster assumptions](01-check-smoothness-and-cluster-assumptions.md#check-smoothness-and-cluster-assumptions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-1-2)

<!-- learning-navigation: end 13.1.2 top -->

</details>

<a id="lesson-13-1-2-part-1"></a>

<p class="lesson-band"><strong>Section 13.1.2 / Steps 1–3 · Compare classical label-sharing methods</strong></p>

<a id="lesson-13-1-2-step-1"></a>

## 1. Introduction: build intuition

One equally close neighbor says yes and another says no. Which predictions should become training labels?

A neighbor's confidence may propose a provisional label.

<a id="lesson-13-1-2-step-2"></a>

## 2. What it is and why it matters

Self-training fits labeled rows, predicts unlabeled rows and adds only sufficiently confident pseudo-labels. A model can reinforce its own mistakes, so inspect calibration and class coverage on independent development data. Co-training asks models using different feature views to teach each other; useful views and appropriate conditional assumptions matter.

Label propagation diffuses labels through a similarity graph. Label spreading adds regularization and can soften labeled-node influence. Transductive SVMs choose a low-density margin using unlabeled points, producing a harder nonconvex optimization problem. The numerical example demonstrates confidence selection only; a full self-training loop must preserve original-label provenance and fixed evaluation.

**In the shared project.** A label is a known target value. Semi-supervised learning uses labeled and unlabeled examples together. Self-supervised learning derives a practice target from the inputs, such as a deliberately hidden value.

<a id="lesson-13-1-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use extra input-only examples when their relationship to the labeled task is defensible. Keep genuine held-out answers for judging the result.

Use propagation or related methods when the similarity structure is defensible and uncertainty can be audited.

<a id="lesson-13-1-2-part-2"></a>

<p class="lesson-band"><strong>Section 13.1.2 / Steps 4–5 · Work it out · Recognize uncertainty when nearby labeled observations disagree</strong></p>

<a id="lesson-13-1-2-step-4"></a>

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

![Probabilities.95,.6,.9 maximum. Confidence threshold.9. Keep rows0 and2. Record pseudo-label provenance.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-13-1-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** One equally close neighbor says yes and another says no. Use this case to recognize uncertainty when nearby labeled observations disagree.

**Worked reasoning.** The neighborhood provides conflicting evidence. Preserve that uncertainty instead of treating either as verified.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 13.1.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>probabilities</code> | <code>[[0.95, 0.05], [0.6, 0.4], [0.1, 0.9]]</code> |
| Line 2 · <code>threshold</code> | <code>0.9</code> |
| Line 3 · <code>selected</code> | <code>[[0, 0], [2, 1]]</code> |
| Terminal · final line | <code>[(0, 0), (2, 1)]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.1.2.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/01-semi-supervised/examples/13.1.2.py`.

```python
probabilities = [[.95,.05],[.6,.4],[.1,.9]]
threshold = .9
selected = [(i,max(range(len(p)),key=p.__getitem__)) for i,p in enumerate(probabilities) if max(p)>=threshold]
print(selected)
```

Expected output

```text
[(0, 0), (2, 1)]
```

**Read the result.** Read the returned pairs as index and proposed label. Keep these proposals identifiable during fitting so later evaluation can use labels obtained independently.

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

<a id="lesson-13-1-2-part-3"></a>

<p class="lesson-band"><strong>Section 13.1.2 / Steps 6–7 · Model and app · How should you distinguish a propagated label from an observed one?</strong></p>

<a id="lesson-13-1-2-step-6"></a>

## 6. Show how to apply the concept to a model

A neighbor's confidence may propose a provisional label. Retain its origin and keep held-out true labels separate for scoring.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-13-1-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Retain its origin and keep held-out true labels separate for scoring.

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

<a id="quiz-13-1-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Raise threshold to .96. Which pseudo-labels remain? Explain whether fewer selected rows guarantees greater correctness. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.1.2.md) · [Fresh retry](practice/13.1.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-13-1-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A neighbor's confidence may propose a provisional label. Retain its origin and keep held-out true labels separate for scoring.

**Check your understanding.** How should you distinguish a propagated label from an observed one?

**Try it.** Two labeled calls disagree and an unlabeled call lies equally near both. What does this tell you about propagating a hard label?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-13-1-2)

**You’re ready to continue when you can recognize uncertainty when nearby labeled observations disagree** on the closing exercise and explain how you checked your answer.

**Next unit.** [13.1.3 · Modern Deep Semi-Supervised Methods](03-use-consistency-without-inventing-target-evidence.md#use-consistency-without-inventing-target-evidence). There you will judge whether an input change should preserve a guessed label.

<!-- learning-navigation: start 13.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 4 of 14 in this chapter**
> 📍 Course step 245 of 579 · Current lesson 13.1.2
>
> **[Next → 13.1.3 Use consistency without inventing target evidence](03-use-consistency-without-inventing-target-evidence.md#use-consistency-without-inventing-target-evidence)**
>
> [← Previous · 13.1.1 Check smoothness and cluster assumptions](01-check-smoothness-and-cluster-assumptions.md#check-smoothness-and-cluster-assumptions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-1-2)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.2.png)

<!-- learning-navigation: end 13.1.2 bottom -->
