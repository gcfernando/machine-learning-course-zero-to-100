<!-- node-id: 36.1; role: topic -->
# Lexical Retrieval

**By the end of this unit, you can use an exact term to retrieve matching records.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [36 Search and Information Retrieval](../README.md#search-and-information-retrieval) → 36.1 Lexical Retrieval

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 36.1.1 | Section | [Build an Inverted Index and a BM25 Baseline](01-build-an-inverted-index-and-a-bm25-baseline.md#build-an-inverted-index-and-a-bm25-baseline) |

**Build on the parent lesson.** [36 · Search and Information Retrieval](../README.md#search-and-information-retrieval) introduces how to choose between retrieving a known fact and predicting an unknown outcome.

**Before you start.** Retrieval finds existing records. Ranking orders the records found. A relevant document is one that helps answer the particular query. [Revisit 20.2 · Text Representation](../../20-natural-language-processing-nlp/02-text-representation/README.md#fit-a-vocabulary-on-training-documents).

<!-- unit-reading-map -->

**In this unit**

[1. Lexical Retrieval](#lesson-36-1-part-1) · [2. Work it out · Use an exact term to retrieve matching records](#lesson-36-1-part-2) · [3. Model and app · When does exact ID lookup suffice, and when might a lexical index help?](#lesson-36-1-part-3) · [Practice and answers](#lesson-36-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 36.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 36 · 2 of 7 in this chapter**
> 📍 Course step 538 of 579 · Current lesson 36.1
>
> **[Next → 36.1.1 Build an Inverted Index and a BM25 Baseline](01-build-an-inverted-index-and-a-bm25-baseline.md#build-an-inverted-index-and-a-bm25-baseline)**
>
> [← Previous · 36 Search and Information Retrieval](../README.md#search-and-information-retrieval)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-36-1)

<!-- learning-navigation: end 36.1 top -->

</details>

<a id="lesson-36-1-part-1"></a>

<p class="lesson-band"><strong>Topic 36.1 / Steps 1–3 · Lexical Retrieval</strong></p>

<a id="lesson-36-1-step-1"></a>

## 1. Introduction: build intuition

If the query contains an exact unique call ID, match that identifier first. Which documents mention a term?

Searching by an exact event identifier works for this file.

<a id="lesson-36-1-step-2"></a>

## 2. What it is and why it matters

Split three maintenance notes into lowercase words. An inverted index maps each term to the IDs of documents containing it. Repeated terms can increase term frequency while the posting list still contains the document only once.

**In the shared project.** Retrieval finds records relevant to a query. An index is a structure for looking up candidates efficiently. Ranking orders candidates; relevance is judged against the particular search question.

<a id="lesson-36-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Look up recorded facts directly when an identifier is known. A prediction model serves a different purpose when the answer is still unknown.

Prefer exact lookup for identifiers and lexical matching when the actual words determine relevance.

<a id="lesson-36-1-part-2"></a>

<p class="lesson-band"><strong>Topic 36.1 / Steps 4–5 · Work it out · Use an exact term to retrieve matching records</strong></p>

<a id="lesson-36-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Searching for a customer gives two matching events. A particular event has one call ID.

**Miniature example.**

![query = 'filter' gives [0, 1].](../../assets/figures/36-search-and-information-retrieval/01-lexical-retrieval/figures/36-1.png)

Follow the input into the calculation. Exact term matching misses synonyms such as strainer. Inspect the tokens before attributing an empty result to ranking.

<a id="lesson-36-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If the query contains an exact unique call ID, match that identifier first. Use this case to use an exact term to retrieve matching records.

**Worked reasoning.** A textually similar identifier can describe a different call.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 36.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>query</code> | <code>&#x27;filter&#x27;</code> |
| Line 2 · <code>docs</code> | <code>[&#x27;clean filter filter&#x27;, &#x27;valve filter&#x27;, &#x27;inspect hose&#x27;]</code> |
| Terminal · final line | <code>[0, 1]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 36-search-and-information-retrieval/01-lexical-retrieval/examples/36-1.py`. [Open the script](examples/36-1.py).

```python
query = 'filter'
docs=['clean filter filter','valve filter','inspect hose']
print([i for i,doc in enumerate(docs) if query in doc.split()])
```

Expected output

```text
[0, 1]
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

<a id="lesson-36-1-part-3"></a>

<p class="lesson-band"><strong>Topic 36.1 / Steps 6–7 · Model and app · When does exact ID lookup suffice, and when might a lexical index help?</strong></p>

<a id="lesson-36-1-step-6"></a>

## 6. Show how to apply the concept to a model

Searching by an exact event identifier works for this file. Lexical retrieval becomes useful when the query describes words in documents.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-36-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Lexical retrieval becomes useful when the query describes words in documents.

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

<a id="quiz-36-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `query` to `'valve'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/36-1.md) · [Fresh retry](practice/36-1.md). Move on when you can justify your output on a new case.

- [36.1.1 Build an Inverted Index and a BM25 Baseline](01-build-an-inverted-index-and-a-bm25-baseline.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-36-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Searching by an exact event identifier works for this file. Lexical retrieval becomes useful when the query describes words in documents.

**Check your understanding.** When does exact ID lookup suffice, and when might a lexical index help?

**Try it.** A user supplies the exact event ID. Why might an exact lexical lookup be preferable to similarity search for this query?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-36-1)

**You’re ready to continue when you can use an exact term to retrieve matching records** on the closing exercise and explain how you checked your answer.

**Next unit.** [36.1.1 · Build an Inverted Index and a BM25 Baseline](01-build-an-inverted-index-and-a-bm25-baseline.md#build-an-inverted-index-and-a-bm25-baseline). There you will build a small inverted index mapping a term to the documents containing it.

<!-- learning-navigation: start 36.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 36 · 2 of 7 in this chapter**
> 📍 Course step 538 of 579 · Current lesson 36.1
>
> **[Next → 36.1.1 Build an Inverted Index and a BM25 Baseline](01-build-an-inverted-index-and-a-bm25-baseline.md#build-an-inverted-index-and-a-bm25-baseline)**
>
> [← Previous · 36 Search and Information Retrieval](../README.md#search-and-information-retrieval)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-36-1)
> 🔎 [Open full-size figure](../../assets/figures/36-search-and-information-retrieval/01-lexical-retrieval/figures/36-1.png)

<!-- learning-navigation: end 36.1 bottom -->
