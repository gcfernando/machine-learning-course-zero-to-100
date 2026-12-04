<!-- node-id: 5.1.2; role: section -->
# Choose a task, target and observation unit

**By the end of this unit, you can count prediction opportunities separately from the number of people.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [5 Problem Framing and Data Collection](../README.md#problem-framing-and-data-collection) → [5.1 Problem Definition](README.md#define-the-decision-before-fitting-a-model) → 5.1.2 Framing the ML Task

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [5.1 · Problem Definition](README.md#define-the-decision-before-fitting-a-model) introduces how to describe the user, action and deadline for a proposed prediction.

**Before you start.** The decision time is the moment an operator must act. Inputs must be available by that time, even when the answer comes much later. [Revisit 4.5 · The Machine Learning Lifecycle](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow).

<!-- unit-reading-map -->

**In this unit**

[1. Choose a task, target and observation unit](#lesson-5-1-2-part-1) · [2. Work it out · Count prediction opportunities separately from the number of people](#lesson-5-1-2-part-2) · [3. Model and app · Can we collapse both email events into one customer row without changing the task?](#lesson-5-1-2-part-3) · [Practice and answers](#lesson-5-1-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 5.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 4 of 16 in this chapter**
> 📍 Course step 80 of 579 · Current lesson 5.1.2
>
> **[Next → 5.1.3 Connect model errors to decision costs](03-connect-model-errors-to-decision-costs.md#connect-model-errors-to-decision-costs)**
>
> [← Previous · 5.1.1 Understand the use case and its baseline](01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-1-2)

<!-- learning-navigation: end 5.1.2 top -->

</details>

<a id="lesson-5-1-2-part-1"></a>

<p class="lesson-band"><strong>Section 5.1.2 / Steps 1–3 · Choose a task, target and observation unit</strong></p>

<a id="lesson-5-1-2-step-1"></a>

## 1. Introduction: build intuition

One customer receives two distinct calls. What exactly does one prediction describe?

Fix the prediction unit before counting labels or splitting examples.

<a id="lesson-5-1-2-step-2"></a>

## 2. What it is and why it matters

Here it describes one submitted order, not one customer. A customer can submit several orders. The label is one if the delivered date is more than one day after the promised date. Fix whether cancelled orders are excluded, separately labeled or handled by another decision before collecting examples.

Classification predicts a category; regression predicts a number such as minutes late. Forecasting predicts values for future times. Ranking orders candidates, clustering groups similar observations without given labels, and generation creates an output such as text. Choose the form that serves the decision. A delivery label defined from a later event belongs in evaluation and fitting targets; it is unavailable as an input at submission.

**In the shared project.** The observation is one contact opportunity. The prediction time is the moment a decision must be made. A data contract describes exactly which facts can be used then, their units and what counts as an answer.

<a id="lesson-5-1-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the decision and time window to choose data. A field that describes the later outcome can be useful for evaluation and still be unsuitable as input.

Choose the row unit before counting labels. Predicting per call and predicting per customer require different tables.

<a id="lesson-5-1-2-part-2"></a>

<p class="lesson-band"><strong>Section 5.1.2 / Steps 4–5 · Work it out · Count prediction opportunities separately from the number of people</strong></p>

<a id="lesson-5-1-2-step-4"></a>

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

![Unit: one submitted order. Promise day 2. Delivered day 4. Target = 1 (more than one day late).](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-5-1-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** One customer receives two distinct calls. Use this case to count prediction opportunities separately from the number of people.

**Worked reasoning.** Draw two rows under one customer name. There are two prediction opportunities and one person.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 5.1.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>records</code> | <code>[[&#x27;A&#x27;, 2, 3], [&#x27;B&#x27;, 2, 4], [&#x27;C&#x27;, 3, 3]]</code> |
| Terminal · final line | <code>[(&#x27;A&#x27;, 0), (&#x27;B&#x27;, 1), (&#x27;C&#x27;, 0)]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.1.2.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/01-problem-definition/examples/5.1.2.py`.

```python
records = [("A", 2, 3), ("B", 2, 4), ("C", 3, 3)]
labels = [(order, int(delivered > promised + 1)) for order, promised, delivered in records]
print(labels)
```

Expected output

```text
[('A', 0), ('B', 1), ('C', 0)]
```

**Read the result.** Each pair keeps an observation ID beside its target. Read (B, 1) as one observed positive case. Counting pairs tells you the number of observations; adding the labels tells you the number of positives.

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

<a id="lesson-5-1-2-part-3"></a>

<p class="lesson-band"><strong>Section 5.1.2 / Steps 6–7 · Model and app · Can we collapse both email events into one customer row without changing the task?</strong></p>

<a id="lesson-5-1-2-step-6"></a>

## 6. Show how to apply the concept to a model

No. One person has two opportunities and two different outcomes. A per-person target needs its own definition.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-5-1-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Fix the prediction unit before counting labels or splitting examples.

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

<a id="quiz-5-1-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Order D is promised on day five and delivered on day six. Label it under the same definition and explain the boundary. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.1.2.md) · [Fresh retry](practice/5.1.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-5-1-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Fix the prediction unit before counting labels or splitting examples.

**Check your understanding.** Can we collapse both email events into one customer row without changing the task?

**Try it.** Two rows share a customer ID and have different call IDs. How many prediction opportunities do they represent?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-5-1-2)

**You’re ready to continue when you can count prediction opportunities separately from the number of people** on the closing exercise and explain how you checked your answer.

**Next unit.** [5.1.3 · Success Metrics](03-connect-model-errors-to-decision-costs.md#connect-model-errors-to-decision-costs). There you will translate different kinds of decision mistakes into a common cost.

<!-- learning-navigation: start 5.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 4 of 16 in this chapter**
> 📍 Course step 80 of 579 · Current lesson 5.1.2
>
> **[Next → 5.1.3 Connect model errors to decision costs](03-connect-model-errors-to-decision-costs.md#connect-model-errors-to-decision-costs)**
>
> [← Previous · 5.1.1 Understand the use case and its baseline](01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-1-2)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.2.png)

<!-- learning-navigation: end 5.1.2 bottom -->
