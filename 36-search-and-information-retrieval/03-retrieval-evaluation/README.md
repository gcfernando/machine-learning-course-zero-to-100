<!-- node-id: 36.3; role: topic -->
# Retrieval Evaluation
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [36 Search and Information Retrieval](../README.md#search-and-information-retrieval) → 36.3 Retrieval Evaluation

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 36.3.1 | Section | [Separate Relevance, Index Recall and Downstream Quality](01-separate-relevance-index-recall-and-downstream-quality.md#separate-relevance-index-recall-and-downstream-quality) |

<!-- unit-reading-map -->

**In this unit**

[1. Retrieval Evaluation](#lesson-36-3-part-1) · [2. Retrieval Evaluation](#lesson-36-3-part-2) · [3. What establishes relevance for an exact-event query?](#lesson-36-3-part-3) · [Practice and answers](#lesson-36-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 36.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 36 · 6 of 7 in this chapter**
> 📍 Course step 542 of 579 · Current lesson 36.3
>
> **[Next → 36.3.1 Separate Relevance, Index Recall and Downstream Quality](01-separate-relevance-index-recall-and-downstream-quality.md#separate-relevance-index-recall-and-downstream-quality)**
>
> [← Previous · 36.2.1 Compare Candidate Generation and Re-Ranking](../02-dense-and-hybrid-retrieval/01-compare-candidate-generation-and-re-ranking.md#compare-candidate-generation-and-re-ranking)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-36-3)

<!-- learning-navigation: end 36.3 top -->

</details>

<a id="lesson-36-3-part-1"></a>

<p class="lesson-band"><strong>Topic 36.3 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-36-3-step-1"></a>

## 1. Introduction: build intuition

How quickly does a reader reach a relevant result?

Define what counts as a relevant event before evaluating a search. In the worked program, start with <code>relevance</code> at <code>[0, 1, 1]</code>. Follow that value to the result in step 5.

<a id="lesson-36-3-step-2"></a>

## 2. What it is and why it matters

For a binary relevance list in rank order, reciprocal rank is one divided by the position of the first relevant item. If no item is relevant, use zero. Mean reciprocal rank averages across queries and can hide failures on particular intents.

**In the shared project.** Retrieval finds records relevant to a query. An index is a structure for looking up candidates efficiently. Ranking orders candidates; relevance is judged against the particular search question.

<a id="lesson-36-3-step-3"></a>

## 3. When and where to use it

Choose retrieval metrics around how many results users see and how relevance is judged.

<a id="lesson-36-3-part-2"></a>

<p class="lesson-band"><strong>Topic 36.3 / Steps 4–5 · Retrieval Evaluation</strong></p>

<a id="lesson-36-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Searching for a customer gives two matching events. A particular event has one call ID.

**Miniature example.**

![relevance = [0, 1, 1] gives 0.5.](../../assets/figures/36-search-and-information-retrieval/03-retrieval-evaluation/figures/36-3.png)

Follow the input into the calculation. A second relevant document does not change reciprocal rank. Use additional metrics when the user needs a collection of answers.

<a id="lesson-36-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 36.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>relevance</code> | <code>[0, 1, 1]</code> |
| Line 2 · <code>hits</code> | <code>[2, 3]</code> |
| Terminal · final line | <code>0.5</code> |

**Run the miniature calculation.**

From the course folder run `python 36-search-and-information-retrieval/03-retrieval-evaluation/examples/36-3.py`. [Open the script](examples/36-3.py).

```python
relevance = [0, 1, 1]
hits=[i for i,flag in enumerate(relevance,start=1) if flag]
print(1/hits[0] if hits else 0)
```

Expected output

```text
0.5
```

<details markdown="1"><summary>Shared project comparison · retrieval</summary>

**Hand check on the call records.** Build a lookup with call_id as its key. Looking up call-0-01-0 returns email. Looking up the customer's ID in a customer-to-events index yields both event IDs. An invented missing ID matches zero records.

From the course folder run `python projects/pre-call/course_cases.py retrieval`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (retrieval)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `events_for_customer` = `["call-0-01-0", "call-0-01-1"]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    by_event = {r["call_id"]: r for r in train}
    row = by_event["call-0-01-0"]
    print(row["channel"], [r["call_id"] for r in train if r["customer_id"] == row["customer_id"]])

</details>

<a id="lesson-36-3-part-3"></a>

<p class="lesson-band"><strong>Topic 36.3 / Steps 6–7 · What establishes relevance for an exact-event query?</strong></p>

<a id="lesson-36-3-step-6"></a>

## 6. Show how to apply the concept to a model

Define what counts as a relevant event before evaluating a search. An exact ID query supplies a simple one-answer check.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-36-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

An exact ID query supplies a simple one-answer check.

The form estimates a new event using two features. A historical lookup would require the event ID; identical features can refer to several events.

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

<a id="quiz-36-3"></a>

## Practical quiz

> [!TIP]
> Change `relevance` to `[1, 0, 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/36-3.md) · [Fresh retry](practice/36-3.md). Move on when you can justify your output on a new case.

- [36.3.1 Separate Relevance, Index Recall and Downstream Quality](01-separate-relevance-index-recall-and-downstream-quality.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-36-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Define what counts as a relevant event before evaluating a search. An exact ID query supplies a simple one-answer check.

**Check your understanding.** What establishes relevance for an exact-event query?

**Try it.** A system retrieves the right event at rank five. Which user question distinguishes success at rank five from success at rank one?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-36-3)

**Continue.** [36.3.1 · Separate Relevance, Index Recall and Downstream Quality](01-separate-relevance-index-recall-and-downstream-quality.md#separate-relevance-index-recall-and-downstream-quality). Score retrieval of the right event separately from correctness of the final answer about its channel or subscription.

<!-- learning-navigation: start 36.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 36 · 6 of 7 in this chapter**
> 📍 Course step 542 of 579 · Current lesson 36.3
>
> **[Next → 36.3.1 Separate Relevance, Index Recall and Downstream Quality](01-separate-relevance-index-recall-and-downstream-quality.md#separate-relevance-index-recall-and-downstream-quality)**
>
> [← Previous · 36.2.1 Compare Candidate Generation and Re-Ranking](../02-dense-and-hybrid-retrieval/01-compare-candidate-generation-and-re-ranking.md#compare-candidate-generation-and-re-ranking)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-36-3)
> 🔎 [Open full-size figure](../../assets/figures/36-search-and-information-retrieval/03-retrieval-evaluation/figures/36-3.png)

<!-- learning-navigation: end 36.3 bottom -->
