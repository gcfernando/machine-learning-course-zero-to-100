<!-- node-id: 36; role: chapter -->
# Search and Information Retrieval

**By the end of this unit, you can choose between retrieving a known fact and predicting an unknown outcome.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 36.1 | Topic | [Lexical Retrieval](01-lexical-retrieval/README.md#lexical-retrieval) |
| 36.2 | Topic | [Dense and Hybrid Retrieval](02-dense-and-hybrid-retrieval/README.md#dense-and-hybrid-retrieval) |
| 36.3 | Topic | [Retrieval Evaluation](03-retrieval-evaluation/README.md#retrieval-evaluation) |

[Companion files, figures and worked solutions](../docs/companion-files/36.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** Retrieval finds existing records. Ranking orders the records found. A relevant document is one that helps answer the particular query. [Revisit 20.2 · Text Representation](../20-natural-language-processing-nlp/02-text-representation/README.md#fit-a-vocabulary-on-training-documents).

<!-- unit-reading-map -->

**In this unit**

[1. Search and Information Retrieval](#lesson-36-part-1) · [2. Work it out · Choose between retrieving a known fact and predicting an unknown outcome](#lesson-36-part-2) · [3. Model and app · What distinguishes recovering yesterday's event from estimating tomorrow's outcome?](#lesson-36-part-3) · [Practice and answers](#lesson-36-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 36 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 36 · 1 of 7 in this chapter**
> 📍 Course step 537 of 579 · Current chapter overview 36
>
> **[Next → 36.1 Lexical Retrieval](01-lexical-retrieval/README.md#lexical-retrieval)**
>
> [← Previous · 35.3.1 Compare Models at a Declared Horizon](../35-survival-and-time-to-event-analysis/03-evaluation-under-censoring/01-compare-models-at-a-declared-horizon.md#compare-models-at-a-declared-horizon)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 36 top -->

</details>

<a id="lesson-36-part-1"></a>

<p class="lesson-band"><strong>Chapter 36 / Steps 1–3 · Search and Information Retrieval</strong></p>

<a id="lesson-36-step-1"></a>

## 1. Introduction: build intuition

Someone wants to find a particular earlier email opportunity. Two rows share the person's ID, so a search can return the wrong event even when the name matches.

Two rows share a customer ID. How do you retrieve the channel for one particular opportunity?

<a id="lesson-36-step-2"></a>

## 2. What it is and why it matters

Retrieval finds records relevant to a query. An index is a structure for looking up candidates efficiently. Ranking orders candidates; relevance is judged against the particular search question.

**Chapter guide and learning sequence**

> [!NOTE]
> Trace a query through tokenization, lexical and vector candidate generation, optional reranking and relevance evaluation. Use stable document IDs for all comparisons.

- [36.1 Lexical Retrieval](01-lexical-retrieval/README.md)
- [36.1.1 Build an Inverted Index and a BM25 Baseline](01-lexical-retrieval/01-build-an-inverted-index-and-a-bm25-baseline.md)
- [36.2 Dense and Hybrid Retrieval](02-dense-and-hybrid-retrieval/README.md)
- [36.2.1 Compare Candidate Generation and Re-Ranking](02-dense-and-hybrid-retrieval/01-compare-candidate-generation-and-re-ranking.md)
- [36.3 Retrieval Evaluation](03-retrieval-evaluation/README.md)
- [36.3.1 Separate Relevance, Index Recall and Downstream Quality](03-retrieval-evaluation/01-separate-relevance-index-recall-and-downstream-quality.md)

[Run the local retrieval comparison](retrieve.py) · [Evaluate generated answers](../23-generative-ai-and-foundation-models/05-evaluating-generative-models/README.md).

## Sources and review

[Apache Lucene BM25Similarity](https://lucene.apache.org/core/10_3_1/core/org/apache/lucene/search/similarities/BM25Similarity.html).

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)

<a id="lesson-36-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Look up recorded facts directly when an identifier is known. A prediction model serves a different purpose when the answer is still unknown.

Use retrieval when the answer already exists in recorded material. Use prediction when estimating an unknown outcome.

A user wants the channel of a past event.

Use event keys to join a prediction back to the right source row and later answer. Exact record lookup does not estimate a future subscription probability.

<a id="lesson-36-part-2"></a>

<p class="lesson-band"><strong>Chapter 36 / Steps 4–5 · Work it out · Choose between retrieving a known fact and predicting an unknown outcome</strong></p>

<a id="lesson-36-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Searching for a customer gives two matching events. A particular event has one call ID.

<a id="lesson-36-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For a known event ID, the channel is already in its row. Use this case to choose between retrieving a known fact and predicting an unknown outcome.

**Worked reasoning.** Look it up directly. Predicting a later subscription is a different task.

**Work it through on paper.** Look up the unique call ID. The row with call-0-01-0 records email. Looking up the customer alone could return more than one event.

**Manual calculation or check.** Build a lookup with call_id as its key. Looking up call-0-01-0 returns email. Looking up the customer's ID in a customer-to-events index yields both event IDs. An invented missing ID matches zero records.

From the course folder run `python projects/pre-call/course_cases.py retrieval`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (retrieval)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `events_for_customer` = `["call-0-01-0", "call-0-01-1"]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    by_event = {r["call_id"]: r for r in train}
    row = by_event["call-0-01-0"]
    print(row["channel"], [r["call_id"] for r in train if r["customer_id"] == row["customer_id"]])

<a id="lesson-36-part-3"></a>

<p class="lesson-band"><strong>Chapter 36 / Steps 6–7 · Model and app · What distinguishes recovering yesterday&#x27;s event from estimating tomorrow&#x27;s outcome?</strong></p>

<a id="lesson-36-step-6"></a>

## 6. Show how to apply the concept to a model

Use event keys to join a prediction back to the right source row and later answer. Exact record lookup does not estimate a future subscription probability.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-36-step-7"></a>

## 7. Show the complete client-application-to-model flow

Retrieving the recorded row and predicting a future outcome answer different questions.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-36-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A user wants the channel of a past event. Retrieving the recorded row and predicting a future outcome answer different questions.

**Check your understanding.** What distinguishes recovering yesterday's event from estimating tomorrow's outcome?

**Try it.** To answer “Which channel was recorded for call-0-01-0?”, do you need a fitted classifier?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-36)

**You’re ready to continue when you can choose between retrieving a known fact and predicting an unknown outcome** on the closing exercise and explain how you checked your answer.

**Next unit.** [36.1 · Lexical Retrieval](01-lexical-retrieval/README.md#lexical-retrieval). There you will use an exact term to retrieve matching records.

<!-- learning-navigation: start 36 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 36 · 1 of 7 in this chapter**
> 📍 Course step 537 of 579 · Current chapter overview 36
>
> **[Next → 36.1 Lexical Retrieval](01-lexical-retrieval/README.md#lexical-retrieval)**
>
> [← Previous · 35.3.1 Compare Models at a Declared Horizon](../35-survival-and-time-to-event-analysis/03-evaluation-under-censoring/01-compare-models-at-a-declared-horizon.md#compare-models-at-a-declared-horizon)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 36 bottom -->
