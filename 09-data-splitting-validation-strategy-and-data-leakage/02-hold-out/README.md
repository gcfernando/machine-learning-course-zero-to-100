<!-- node-id: 9.2; role: topic -->
# Create a holdout from the intended population

**By the end of this unit, you can choose a held-out group that matches who will receive predictions.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [9 Data Splitting, Validation Strategy, and Data Leakage](../README.md#split-data-for-the-question-you-will-answer) → 9.2 Hold-Out Splitting

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 9.2.1 | Section | [Choose split sizes for evidence precision](01-choose-split-sizes-for-evidence-precision.md#choose-split-sizes-for-evidence-precision) |
| 9.2.2 | Section | [Stratify when class proportions matter](02-stratify-when-class-proportions-matter.md#stratify-when-class-proportions-matter) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [9 · Data Splitting, Validation Strategy, and Data Leakage](../README.md#split-data-for-the-question-you-will-answer) introduces how to design a split that tests future calls from previously unseen customers.

**Before you start.** A split assigns different records to learning and checking. A fold is one temporary grouping used during repeated fitting and evaluation. [Revisit 5.1.5 · Draw the Prediction and Label Timeline](../../05-problem-framing-and-data-collection/01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline).

<!-- unit-reading-map -->

**In this unit**

[1. Create a holdout from the intended population](#lesson-9-2-part-1) · [2. Work it out · Choose a held-out group that matches who will receive predictions](#lesson-9-2-part-2) · [3. Model and app · Why is random call-level splitting risky when assessing new customers?](#lesson-9-2-part-3) · [Practice and answers](#lesson-9-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 9.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 3 of 17 in this chapter**
> 📍 Course step 169 of 579 · Current lesson 9.2
>
> **[Next → 9.2.1 Choose split sizes for evidence precision](01-choose-split-sizes-for-evidence-precision.md#choose-split-sizes-for-evidence-precision)**
>
> [← Previous · 9.1 Give every split a declared job](../01-purpose-of-splits/README.md#give-every-split-a-declared-job)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-2)

<!-- learning-navigation: end 9.2 top -->

</details>

<a id="lesson-9-2-part-1"></a>

<p class="lesson-band"><strong>Topic 9.2 / Steps 1–3 · Create a holdout from the intended population</strong></p>

<a id="lesson-9-2-step-1"></a>

## 1. Introduction: build intuition

Suppose a customer appears in both training and test rows. What does a held-out record represent?

Choose the unit that must be unseen in deployment before drawing a holdout.

<a id="lesson-9-2-step-2"></a>

## 2. What it is and why it matters

For exchangeable independent orders, sample a holdout using a recorded random seed. If the deployment question concerns future months or new customers, use those boundaries instead. One customer's correlated orders or overlapping time windows can make random rows overstate independence. Split before inspecting outcomes for modeling choices.

Retain immutable IDs for the raw observations. Check there is no overlap or omitted eligible row. A train/test split alone leaves no independent development set for repeated choice. For small data, cross-validation on development can use records efficiently while the final holdout stays outside all decisions.

**In the shared project.** A split assigns records to different jobs such as fitting and testing. Leakage occurs when evaluation or future information helps choose a rule that was supposed to be learned earlier.

<a id="lesson-9-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a split that mimics the intended future use. Random row splits can give a misleading answer when calls from one customer depend on each other.

Use a customer holdout for unseen-customer claims and a chronological boundary for future-event claims.

<a id="lesson-9-2-part-2"></a>

<p class="lesson-band"><strong>Topic 9.2 / Steps 4–5 · Work it out · Choose a held-out group that matches who will receive predictions</strong></p>

<a id="lesson-9-2-step-4"></a>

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

![10 eligible independent orders. Recorded seed 7. 8 fitting, 2 final. Assert disjoint IDs and coverage.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/figures/9.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-9-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose a customer appears in both training and test rows. Use this case to choose a held-out group that matches who will receive predictions.

**Worked reasoning.** A test on that row cannot by itself show how the model handles a customer it has never encountered.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 9.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>ids</code> | <code>[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]</code> |
| Line 3 · <code>train</code> | <code>[0, 2, 1, 9, 7, 3, 6, 4]</code> |
| Line 3 · <code>test</code> | <code>[8, 5]</code> |
| Terminal · final line | <code>[0, 1, 2, 3, 4, 6, 7, 9] [5, 8]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.2.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/examples/9.2.py`.

```python
from sklearn.model_selection import train_test_split
ids = list(range(10))
train, test = train_test_split(ids, test_size=2, random_state=7)
print(sorted(train), sorted(test))
assert set(train).isdisjoint(test)
assert set(train) | set(test) == set(ids)
```

Expected output

```text
[0, 1, 2, 3, 4, 6, 7, 9] [5, 8]
```

**Read the result.** The second list contains IDs 5 and 8. Cross them off the complete set of ten and you recover exactly the eight training IDs printed in the first list.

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

<a id="lesson-9-2-part-3"></a>

<p class="lesson-band"><strong>Topic 9.2 / Steps 6–7 · Model and app · Why is random call-level splitting risky when assessing new customers?</strong></p>

<a id="lesson-9-2-step-6"></a>

## 6. Show how to apply the concept to a model

The same customer’s other opportunity could be in training. Keep their calls together.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-9-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Choose the unit that must be unseen in deployment before drawing a holdout.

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

<a id="quiz-9-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change test_size to three. Check overlap and coverage, then explain which population assumption a random split requires. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.2.md) · [Fresh retry](practice/9.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [9.2.1 Choose split sizes for evidence precision](01-choose-split-sizes-for-evidence-precision.md)
- [9.2.2 Stratify when class proportions matter](02-stratify-when-class-proportions-matter.md)

<a id="lesson-9-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Choose the unit that must be unseen in deployment before drawing a holdout.

**Check your understanding.** Why is random call-level splitting risky when assessing new customers?

**Try it.** Why might a random holdout of individual opportunities overstate performance on new customers?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-9-2)

**You’re ready to continue when you can choose a held-out group that matches who will receive predictions** on the closing exercise and explain how you checked your answer.

**Next unit.** [9.2.1 · Common Split Ratios](01-choose-split-sizes-for-evidence-precision.md#choose-split-sizes-for-evidence-precision). There you will calculate how one changed decision affects a held-out accuracy estimate.

<!-- learning-navigation: start 9.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 3 of 17 in this chapter**
> 📍 Course step 169 of 579 · Current lesson 9.2
>
> **[Next → 9.2.1 Choose split sizes for evidence precision](01-choose-split-sizes-for-evidence-precision.md#choose-split-sizes-for-evidence-precision)**
>
> [← Previous · 9.1 Give every split a declared job](../01-purpose-of-splits/README.md#give-every-split-a-declared-job)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-2)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/figures/9.2.png)

<!-- learning-navigation: end 9.2 bottom -->
