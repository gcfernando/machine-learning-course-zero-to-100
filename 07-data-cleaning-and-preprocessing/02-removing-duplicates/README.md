<!-- node-id: 7.2; role: topic -->
# Define one observation before deduplicating

**By the end of this unit, you can decide whether two similar records represent one event or two.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → 7.2 Removing Duplicates

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 7.2.1 | Section | [Prove replay safety](01-exact-duplicates.md#prove-replay-safety) |
| 7.2.2 | Section | [Use a similarity match as a review candidate](02-near-duplicates.md#use-a-similarity-match-as-a-review-candidate) |

**Build on the parent lesson.** [7 · Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) introduces how to choose how to handle a replay, a missing count and an invalid count.

**Before you start.** A cleaning rule checks what a value means. A learned replacement is a number calculated from accepted training values. [Revisit 6.2 · Understanding Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it).

<!-- unit-reading-map -->

**In this unit**

[1. Define one observation before deduplicating](#lesson-7-2-part-1) · [2. Work it out · Decide whether two similar records represent one event or two](#lesson-7-2-part-2) · [3. Model and app · Which pair should survive even though both rows say one previous contact and email?](#lesson-7-2-part-3) · [Practice and answers](#lesson-7-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 10 of 33 in this chapter**
> 📍 Course step 112 of 579 · Current lesson 7.2
>
> **[Next → 7.2.1 Prove replay safety](01-exact-duplicates.md#prove-replay-safety)**
>
> [← Previous · 7.1.3.4 Distinguish observed and filled values](../01-handling-missing-values/03-handling-strategies.md#distinguish-observed-and-filled-values)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-2)

<!-- learning-navigation: end 7.2 top -->

</details>

<a id="lesson-7-2-part-1"></a>

<p class="lesson-band"><strong>Topic 7.2 / Steps 1–3 · Define one observation before deduplicating</strong></p>

<a id="lesson-7-2-step-1"></a>

## 1. Introduction: build intuition

The same person can be contacted twice. Which pair should survive even though both rows say one previous contact and email?

Deduplicate by the event identifier and payload together.

<a id="lesson-7-2-step-2"></a>

## 2. What it is and why it matters

A courier can deliver two parcels of the same size. Two rows with equal quantity describe distinct events when their delivery IDs differ. An identical replay of an existing ID can be removed under a declared ingest contract. Retain the rejected row and reason for audit.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Apply fixed domain checks as soon as the field is understood. Learn numerical replacements from the training records after splitting.

Deduplicate by the identity of an event. Equal counts or repeated customer IDs alone do not identify a replay.

<a id="lesson-7-2-part-2"></a>

<p class="lesson-band"><strong>Topic 7.2 / Steps 4–5 · Work it out · Decide whether two similar records represent one event or two</strong></p>

<a id="lesson-7-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

The same customer appears twice with equal inputs and different outcomes. The event IDs distinguish the opportunities.

![Two events share inputs and have different outcomes](../../assets/figures/pre-call/two-calls.png)

*Two events share inputs and have different outcomes.*

<a id="lesson-7-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** The same person can be contacted twice. Use this case to decide whether two similar records represent one event or two.

**Worked reasoning.** Compare event identity and source history before removing a record simply because the customer matches.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>rows</code> | <code>[[&#x27;A&#x27;, 4], [&#x27;A&#x27;, 4], [&#x27;B&#x27;, 4]]</code> |
| Terminal · final line | <code>[(&#x27;A&#x27;, 4), (&#x27;B&#x27;, 4)]</code> |

</details>

**Run the miniature calculation.**

![A,4; A,4 replay; B,4 distinct](../../assets/figures/07-data-cleaning-and-preprocessing/02-removing-duplicates/figures/7-2.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/02-removing-duplicates/examples/7-2.py`. [Open the script](examples/7-2.py).

```python
rows = [('A',4),('A',4),('B',4)]
print(list(dict.fromkeys(rows)))
```

Expected output

```text
[('A', 4), ('B', 4)]
```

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

<a id="lesson-7-2-part-3"></a>

<p class="lesson-band"><strong>Topic 7.2 / Steps 6–7 · Model and app · Which pair should survive even though both rows say one previous contact and email?</strong></p>

<a id="lesson-7-2-step-6"></a>

## 6. Show how to apply the concept to a model

The two call-0-01 events have different call IDs and different observed outcomes.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

A customer is allowed to return.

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

<a id="quiz-7-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Rows X,2; Y,2; X,2 arrive. Give accepted IDs and reason for the last row.

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-2.md) · [Fresh retry](practice/7-2.md)

Continue when you can give both the result and the reason for the action.

- [7.2.1 Exact Duplicates](01-exact-duplicates.md)
- [7.2.2 Near-Duplicates](02-near-duplicates.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-7-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Deduplicate by the event identifier and payload together. A customer is allowed to return.

**Check your understanding.** Which pair should survive even though both rows say one previous contact and email?

**Try it.** Two rows have the same customer and channel but occur a week apart under different call IDs. Should one disappear during deduplication?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-2)

**You’re ready to continue when you can decide whether two similar records represent one event or two** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.2.1 · Exact Duplicates](01-exact-duplicates.md#prove-replay-safety). There you will remove one replay of an event while retaining distinct opportunities.

<!-- learning-navigation: start 7.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 10 of 33 in this chapter**
> 📍 Course step 112 of 579 · Current lesson 7.2
>
> **[Next → 7.2.1 Prove replay safety](01-exact-duplicates.md#prove-replay-safety)**
>
> [← Previous · 7.1.3.4 Distinguish observed and filled values](../01-handling-missing-values/03-handling-strategies.md#distinguish-observed-and-filled-values)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-2)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/02-removing-duplicates/figures/7-2.png)

<!-- learning-navigation: end 7.2 bottom -->
