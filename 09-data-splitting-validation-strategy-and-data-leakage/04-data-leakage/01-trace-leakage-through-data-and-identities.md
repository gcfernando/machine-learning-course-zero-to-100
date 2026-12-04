<!-- node-id: 9.4.1; role: section -->
# Trace leakage through data and identities

**By the end of this unit, you can distinguish leakage across related rows from leakage through a future field.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [9 Data Splitting, Validation Strategy, and Data Leakage](../README.md#split-data-for-the-question-you-will-answer) → [9.4 Data Leakage](README.md#recognize-an-unfair-look-at-the-answer) → 9.4.1 Types of Leakage

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [9.4 · Data Leakage](README.md#recognize-an-unfair-look-at-the-answer) introduces how to trace a suspiciously accurate input back to when and how it was created.

**Before you start.** A split assigns different records to learning and checking. A fold is one temporary grouping used during repeated fitting and evaluation. [Revisit 5.1.5 · Draw the Prediction and Label Timeline](../../05-problem-framing-and-data-collection/01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline).

<!-- unit-reading-map -->

**In this unit**

[1. Trace leakage through data and identities](#lesson-9-4-1-part-1) · [2. Work it out · Distinguish leakage across related rows from leakage through a future field](#lesson-9-4-1-part-2) · [3. Model and app · Why remove a replay before assigning observations to groups?](#lesson-9-4-1-part-3) · [Practice and answers](#lesson-9-4-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 9.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 14 of 17 in this chapter**
> 📍 Course step 180 of 579 · Current lesson 9.4.1
>
> **[Next → 9.4.2 Fit every learned transformation on training only](02-fit-every-learned-transformation-on-training-only.md#fit-every-learned-transformation-on-training-only)**
>
> [← Previous · 9.4 Recognize an unfair look at the answer](README.md#recognize-an-unfair-look-at-the-answer)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-4-1)

<!-- learning-navigation: end 9.4.1 top -->

</details>

<a id="lesson-9-4-1-part-1"></a>

<p class="lesson-band"><strong>Section 9.4.1 / Steps 1–3 · Trace leakage through data and identities</strong></p>

<a id="lesson-9-4-1-step-1"></a>

## 1. Introduction: build intuition

Sharing a customer can contaminate a split even if all fields are timely. What can a duplicated customer reveal?

Trace leakage through IDs, duplicate records and joins as well as through individual columns.

<a id="lesson-9-4-1-step-2"></a>

## 2. What it is and why it matters

A lookup stores one outcome per customer. If validation repeats those customers, this memorizer gets every answer right. A new customer lacks a lookup entry. This demonstrates that random rows can evaluate memorization while the desired claim concerns new identities.

Other leakage paths include targets embedded in outcome-derived columns, future aggregates, imputers learned from all records and feature selection using final labels. Tuning repeatedly on final scores is also contamination. Trace raw source, transformation and availability for each field. Legitimate repeated identities can remain within a declared cohort. Their presence across partitions must match the target population and dependence assumptions.

**In the shared project.** A split assigns records to different jobs such as fitting and testing. Leakage occurs when evaluation or future information helps choose a rule that was supposed to be learned earlier.

<a id="lesson-9-4-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a split that mimics the intended future use. Random row splits can give a misleading answer when calls from one customer depend on each other.

Trace information through identities, timestamps and transformations whenever training and evaluation may share evidence.

<a id="lesson-9-4-1-part-2"></a>

<p class="lesson-band"><strong>Section 9.4.1 / Steps 4–5 · Work it out · Distinguish leakage across related rows from leakage through a future field</strong></p>

<a id="lesson-9-4-1-step-4"></a>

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

![Training lookup A0,B1. Same IDs: correct2/2. New C1,D0: correct1/2. Claims describe different populations.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/figures/9.4.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-9-4-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Sharing a customer can contaminate a split even if all fields are timely. Use this case to distinguish leakage across related rows from leakage through a future field.

**Worked reasoning.** Call duration can leak the future even if customer groups are disjoint. Check both boundaries.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 9.4.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>training</code> | <code>[[&#x27;A&#x27;, 0], [&#x27;B&#x27;, 1]]</code> |
| Line 2 · <code>lookup</code> | <code>{&#x27;A&#x27;: 0, &#x27;B&#x27;: 1}</code> |
| Line 4 · <code>new_validation</code> | <code>[[&#x27;C&#x27;, 1], [&#x27;D&#x27;, 0]]</code> |
| Terminal · final line | <code>new identities 1 of 2</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.4.1.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/examples/9.4.1.py`.

```python
training = [("A",0),("B",1)]
lookup = dict(training)
seen_validation = [("A",0),("B",1)]
new_validation = [("C",1),("D",0)]
print("shared identities", sum(lookup.get(k,0)==y for k,y in seen_validation), "of", len(seen_validation))
print("new identities", sum(lookup.get(k,0)==y for k,y in new_validation), "of", len(new_validation))
```

Expected output

```text
shared identities 2 of 2
new identities 1 of 2
```

**Read the result.** Compare two correct answers out of two for familiar identities with one out of two for unseen identities. With so few cases, the important observation is which identities cross the split.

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

<a id="lesson-9-4-1-part-3"></a>

<p class="lesson-band"><strong>Section 9.4.1 / Steps 6–7 · Model and app · Why remove a replay before assigning observations to groups?</strong></p>

<a id="lesson-9-4-1-step-6"></a>

## 6. Show how to apply the concept to a model

Copies across a boundary can expose the same event on both sides and give it double weight.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-9-4-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Trace leakage through IDs, duplicate records and joins as well as through individual columns.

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

<a id="quiz-9-4-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Add training E=1 and validation E=1. Does this improve evidence for future new customers? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.4.1.md) · [Fresh retry](practice/9.4.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-9-4-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Trace leakage through IDs, duplicate records and joins as well as through individual columns.

**Check your understanding.** Why remove a replay before assigning observations to groups?

**Try it.** What two distinct checks catch leakage from a repeated customer and from eventual call duration?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-9-4-1)

**You’re ready to continue when you can distinguish leakage across related rows from leakage through a future field** on the closing exercise and explain how you checked your answer.

**Next unit.** [9.4.2 · Prevention](02-fit-every-learned-transformation-on-training-only.md#fit-every-learned-transformation-on-training-only). There you will verify that later records cannot change the preprocessing learned earlier.

<!-- learning-navigation: start 9.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 14 of 17 in this chapter**
> 📍 Course step 180 of 579 · Current lesson 9.4.1
>
> **[Next → 9.4.2 Fit every learned transformation on training only](02-fit-every-learned-transformation-on-training-only.md#fit-every-learned-transformation-on-training-only)**
>
> [← Previous · 9.4 Recognize an unfair look at the answer](README.md#recognize-an-unfair-look-at-the-answer)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-4-1)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/figures/9.4.1.png)

<!-- learning-navigation: end 9.4.1 bottom -->
