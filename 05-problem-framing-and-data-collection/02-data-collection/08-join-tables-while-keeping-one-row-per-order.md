<!-- node-id: 5.2.8; role: section -->
# Join tables while keeping one row per order

**By the end of this unit, you can join two tables without accidentally multiplying the number of prediction rows.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [5 Problem Framing and Data Collection](../README.md#problem-framing-and-data-collection) → [5.2 Data Collection](README.md#collect-data-for-a-declared-observation) → 5.2.8 Join Tables Without Changing What a Row Means

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [5.2 · Data Collection](README.md#collect-data-for-a-declared-observation) introduces how to collect one row per opportunity with enough information to trace its source.

**Before you start.** The decision time is the moment an operator must act. Inputs must be available by that time, even when the answer comes much later. [Revisit 4.5 · The Machine Learning Lifecycle](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow).

<!-- unit-reading-map -->

**In this unit**

[1. Join tables while keeping one row per order](#lesson-5-2-8-part-1) · [2. Work it out · Join two tables without accidentally multiplying the number of prediction rows](#lesson-5-2-8-part-2) · [3. Model and app · What could go wrong if two calls were joined to two outcomes by customer alone?](#lesson-5-2-8-part-3) · [Practice and answers](#lesson-5-2-8-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 5.2.8 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 16 of 16 in this chapter**
> 📍 Course step 92 of 579 · Current lesson 5.2.8
>
> **[Next → 6 Exploratory data analysis](../../06-exploratory-data-analysis-eda/README.md#exploratory-data-analysis)**
>
> [← Previous · 5.2.7 Audit label validity and acquisition coverage](07-audit-label-validity-and-acquisition-coverage.md#audit-label-validity-and-acquisition-coverage)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-2-8)

<!-- learning-navigation: end 5.2.8 top -->

</details>

<a id="lesson-5-2-8-part-1"></a>

<p class="lesson-band"><strong>Section 5.2.8 / Steps 1–3 · Join tables while keeping one row per order</strong></p>

<a id="lesson-5-2-8-step-1"></a>

## 1. Introduction: build intuition

Can adding store names create extra orders?

Check join cardinality using the event key and compare row counts before and after the join.

<a id="lesson-5-2-8-step-2"></a>

## 2. What it is and why it matters

Orders A and B refer to S1 and C refers to S9. A valid lookup has one S1 row named North and no S9. A left join keeps every order: A and B gain North and C stays with a missing name. Add a second S1 lookup named Harbor and both A and B get two matches. Five rows now describe three orders.

Before joining, check unique order identities, lookup key uniqueness and missing keys. Require a many-to-one relation from orders to stores. Afterwards reconcile row count, matched orders and unmatched keys. Conflicting store names require a trusted source or a versioned effective-date rule. Choosing the first row silently can corrupt features. Missing order keys need source repair or an explicitly unknown category.

**In the shared project.** The observation is one contact opportunity. The prediction time is the moment a decision must be made. A data contract describes exactly which facts can be used then, their units and what counts as an answer.

<a id="lesson-5-2-8-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the decision and time window to choose data. A field that describes the later outcome can be useful for evaluation and still be unsuitable as input.

Check key cardinality and effective dates before joining histories to opportunities. A one-to-many join can change every downstream denominator.

<a id="lesson-5-2-8-part-2"></a>

<p class="lesson-band"><strong>Section 5.2.8 / Steps 4–5 · Work it out · Join two tables without accidentally multiplying the number of prediction rows</strong></p>

<a id="lesson-5-2-8-step-4"></a>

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

![Orders A:S1, B:S1, C:S9. Lookup S1:North. Safe join keeps 3 rows. Duplicate S1 would create 5.](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.8.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-5-2-8-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If one call matches two rows on the right, how many rows come out?

**Worked reasoning.** Two. Check the right-side key and reconcile repeated matches before counting calls.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 5.2.8.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>3 1</code> |
| Terminal · final line | <code>Rejected ambiguous lookup</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.2.8.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/02-data-collection/examples/5.2.8.py`.

```python
import pandas as pd
orders = pd.DataFrame({"order": ["A","B","C"], "store": ["S1","S1","S9"]})
stores = pd.DataFrame({"store": ["S1"], "name": ["North"]})
joined = orders.merge(stores, on="store", how="left", validate="many_to_one", indicator=True)
print(len(joined), int((joined["_merge"] == "left_only").sum()))
conflict = pd.concat([stores, pd.DataFrame({"store":["S1"],"name":["Harbor"]})])
print(len(orders.merge(conflict, on="store", how="left")))
try:
    orders.merge(conflict, on="store", how="left", validate="many_to_one")
except pd.errors.MergeError:
    print("Rejected ambiguous lookup")
else:
    raise AssertionError("conflicting lookup accepted")
```

Expected output

```text
3 1
5
Rejected ambiguous lookup
```

**Read the result.** An order identifier appearing more than once in a lookup can multiply joined rows. The rejected lookup is the intended check. Compare the number of rows before and after the join.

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

<a id="lesson-5-2-8-part-3"></a>

<p class="lesson-band"><strong>Section 5.2.8 / Steps 6–7 · Model and app · What could go wrong if two calls were joined to two outcomes by customer alone?</strong></p>

<a id="lesson-5-2-8-step-6"></a>

## 6. Show how to apply the concept to a model

Each call could match both outcomes, producing four rows from two events. Match on the unique call ID.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-5-2-8-step-7"></a>

## 7. Show the complete client-application-to-model flow

Check join cardinality using the event key and compare row counts before and after the join.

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

<a id="quiz-5-2-8"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use orders D=S2,E=S8,F=S8 and two S8 lookup rows. Predict unchecked row count, then explain the safe join's failure. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.2.8.md) · [Fresh retry](practice/5.2.8.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-5-2-8-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Check join cardinality using the event key and compare row counts before and after the join.

**Check your understanding.** What could go wrong if two calls were joined to two outcomes by customer alone?

**Try it.** Joining one call to two matching customer-history rows produces two training rows. What rule would prevent that multiplication?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-5-2-8)

**You’re ready to continue when you can join two tables without accidentally multiplying the number of prediction rows** on the closing exercise and explain how you checked your answer.

**Next unit.** [6 · Exploratory Data Analysis (EDA)](../../06-exploratory-data-analysis-eda/README.md#exploratory-data-analysis). There you will use a small exploratory summary to ask a specific question about the calls.

<!-- learning-navigation: start 5.2.8 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 16 of 16 in this chapter**
> 📍 Course step 92 of 579 · Current lesson 5.2.8
>
> **[Next → 6 Exploratory data analysis](../../06-exploratory-data-analysis-eda/README.md#exploratory-data-analysis)**
>
> [← Previous · 5.2.7 Audit label validity and acquisition coverage](07-audit-label-validity-and-acquisition-coverage.md#audit-label-validity-and-acquisition-coverage)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-2-8)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.8.png)

<!-- learning-navigation: end 5.2.8 bottom -->
