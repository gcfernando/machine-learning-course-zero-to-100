<!-- node-id: 13.1.1; role: section -->
# Check smoothness and cluster assumptions

**By the end of this unit, you can check an assumption behind transferring labels between nearby examples.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [13 Semi-Supervised and Self-Supervised Learning](../README.md#learn-with-scarce-labels-and-reusable-representations) → [13.1 Semi-Supervised Learning](README.md#learn-with-a-small-labeled-subset) → 13.1.1 Underlying Assumptions

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [13.1 · Semi-Supervised Learning](README.md#learn-with-a-small-labeled-subset) introduces how to distinguish a guessed training label from a verified outcome.

**Before you start.** A verified label is an observed answer. A pseudo-label is a guess offered as training information. [Revisit 10 · Supervised Learning](../../10-supervised-learning/README.md#supervised-learning).

<!-- unit-reading-map -->

**In this unit**

[1. Check smoothness and cluster assumptions](#lesson-13-1-1-part-1) · [2. Work it out · Check an assumption behind transferring labels between nearby examples](#lesson-13-1-1-part-2) · [3. Model and app · Which two recorded rows challenge the smoothness assumption?](#lesson-13-1-1-part-3) · [Practice and answers](#lesson-13-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 13.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 3 of 14 in this chapter**
> 📍 Course step 244 of 579 · Current lesson 13.1.1
>
> **[Next → 13.1.2 Compare classical label-sharing methods](02-compare-classical-label-sharing-methods.md#compare-classical-label-sharing-methods)**
>
> [← Previous · 13.1 Learn with a small labeled subset](README.md#learn-with-a-small-labeled-subset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-1-1)

<!-- learning-navigation: end 13.1.1 top -->

</details>

<a id="lesson-13-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 13.1.1 / Steps 1–3 · Check smoothness and cluster assumptions</strong></p>

<a id="lesson-13-1-1-step-1"></a>

## 1. Introduction: build intuition

Two identical input rows can lead to different observed answers. Do nearby points share labels?

Identical features can accompany opposite outcomes.

<a id="lesson-13-1-1-step-2"></a>

## 2. What it is and why it matters

The smoothness assumption says small changes in the representation usually preserve a label. The cluster assumption favors a boundary through sparse regions. A manifold assumption says high-dimensional observations concentrate near a lower-dimensional structure along which labels vary smoothly. These are assumptions about representation and task, not universal facts.

Imagine two positions .1 and .2 that are close numerically but have opposite labels because a threshold lies between them. Propagating labels across that boundary can fail. Plot labeled examples, inspect known exceptions and use a representative labeled development set to assess the assumption before introducing generated labels.

**In the shared project.** A label is a known target value. Semi-supervised learning uses labeled and unlabeled examples together. Self-supervised learning derives a practice target from the inputs, such as a deliberately hidden value.

<a id="lesson-13-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use extra input-only examples when their relationship to the labeled task is defensible. Keep genuine held-out answers for judging the result.

Inspect contradictory neighbors before assuming nearby opportunities share a class.

<a id="lesson-13-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 13.1.1 / Steps 4–5 · Work it out · Check an assumption behind transferring labels between nearby examples</strong></p>

<a id="lesson-13-1-1-step-4"></a>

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

![Sorted points0,.1,9.9,10. Neighbor gaps.1,9.8,.1. Largest gap9.8. Verify geometry against labels.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-13-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two identical input rows can lead to different observed answers. Use this case to check an assumption behind transferring labels between nearby examples.

**Worked reasoning.** Copying a neighbor’s label is therefore an assumption, even when the input distance is zero.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 13.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>points</code> | <code>[0, 0.1, 9.9, 10]</code> |
| Line 2 · <code>gaps</code> | <code>[0.1, 9.8, 0.1]</code> |
| Terminal · final line | <code>largest gap index 1</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.1.1.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/01-semi-supervised/examples/13.1.1.py`.

```python
points = [0., .1, 9.9, 10.]
gaps = [right-left for left,right in zip(points,points[1:])]
print([round(g,6) for g in gaps])
print("largest gap index", max(range(len(gaps)),key=gaps.__getitem__))
```

Expected output

```text
[0.1, 9.8, 0.1]
largest gap index 1
```

**Read the result.** The gap of 9.8 lies between two gaps of 0.1. That break suggests a grouping in the inputs. You still need examples with observed labels to check whether the grouping respects the target.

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

<a id="lesson-13-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 13.1.1 / Steps 6–7 · Model and app · Which two recorded rows challenge the smoothness assumption?</strong></p>

<a id="lesson-13-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

Identical features can accompany opposite outcomes. Require evidence before propagating one customer's subscription to a similar event.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-13-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Require evidence before propagating one customer's subscription to a similar event.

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

<a id="quiz-13-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use points [0,.2,.3,10]. Identify the largest gap and explain why density alone cannot prove its label boundary. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.1.1.md) · [Fresh retry](practice/13.1.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-13-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Identical features can accompany opposite outcomes. Require evidence before propagating one customer's subscription to a similar event.

**Check your understanding.** Which two recorded rows challenge the smoothness assumption?

**Try it.** call-0-01-0 and call-0-01-1 have identical inputs but opposite outcomes. What assumption would exact label propagation violate here?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-13-1-1)

**You’re ready to continue when you can check an assumption behind transferring labels between nearby examples** on the closing exercise and explain how you checked your answer.

**Next unit.** [13.1.2 · Classical Methods](02-compare-classical-label-sharing-methods.md#compare-classical-label-sharing-methods). There you will recognize uncertainty when nearby labeled observations disagree.

<!-- learning-navigation: start 13.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 3 of 14 in this chapter**
> 📍 Course step 244 of 579 · Current lesson 13.1.1
>
> **[Next → 13.1.2 Compare classical label-sharing methods](02-compare-classical-label-sharing-methods.md#compare-classical-label-sharing-methods)**
>
> [← Previous · 13.1 Learn with a small labeled subset](README.md#learn-with-a-small-labeled-subset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-1-1)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.1.png)

<!-- learning-navigation: end 13.1.1 bottom -->
