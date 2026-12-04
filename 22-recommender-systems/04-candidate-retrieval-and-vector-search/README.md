<!-- node-id: 22.4; role: topic -->
# Measure what candidate generation leaves out

**By the end of this unit, you can separate candidate retrieval from ranking the retrieved items.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [22 Recommender Systems](../README.md#recommender-systems) → 22.4 Candidate Retrieval and Vector Search

**Before you begin.** [9.3.2 · Respect group and time structure](../../09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/02-respect-group-and-time-structure.md#respect-group-and-time-structure) · [15.1.1 · Confusion-Matrix-Based Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics) · [18.5.2 · Mask future positions before attention](../../18-deep-learning/05-sequence-models/02-mask-future-positions-before-attention.md#mask-future-positions-before-attention)

**Build on the parent lesson.** [22 · Recommender Systems](../README.md#recommender-systems) introduces how to distinguish no recorded interaction from a recorded rejection.

**Before you start.** Exposure means the user had an opportunity to see an item. A recommendation ranks or selects items for such opportunities. [Revisit 15.1 · Classification Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/README.md#classification-metrics).

<!-- unit-reading-map -->

**In this unit**

[1. Measure what candidate generation leaves out](#lesson-22-4-part-1) · [2. Work it out · Separate candidate retrieval from ranking the retrieved items](#lesson-22-4-part-2) · [3. Model and app · What happens when the only relevant candidate never reaches the ranking stage?](#lesson-22-4-part-3) · [Practice and answers](#lesson-22-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 22.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 22 · 5 of 9 in this chapter**
> 📍 Course step 379 of 579 · Current lesson 22.4
>
> **[Next → 22.5 State whether the objective scores items or orders](../05-learning-to-rank/README.md#state-whether-the-objective-scores-items-or-orders)**
>
> [← Previous · 22.3 Inspect a two-tower retrieval score](../03-deep-learning-for-recommendations/README.md#inspect-a-two-tower-retrieval-score)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-22-4)

<!-- learning-navigation: end 22.4 top -->

</details>

<a id="lesson-22-4-part-1"></a>

<p class="lesson-band"><strong>Topic 22.4 / Steps 1–3 · Measure what candidate generation leaves out</strong></p>

<a id="lesson-22-4-step-1"></a>

## 1. Introduction: build intuition

Write a shortlist containing A and B. What happens when the only relevant candidate never reaches the ranking stage?

Inspect the candidate set before ranking it.

<a id="lesson-22-4-step-2"></a>

## 2. What it is and why it matters

What does the next recommendation depend on, and which of its outcomes can be checked? Read the [chapter event contract](../README.md) first.

Candidate generation limits the items available to the ranker. A reranker cannot recover an omitted item. Exact embedding retrieval provides a small correctness reference for ANN. HNSW uses a navigable graph, IVF partitions candidate regions and product quantization compresses representations. FAISS, ScaNN and Annoy supply retrieval implementations. Vector databases such as Milvus, Qdrant, Weaviate or pgvector add storage and serving interfaces. Evaluate their recall, filters, freshness, memory and latency under a fixed candidate universe.

**In the shared project.** A recommender scores or orders candidate items for a user. An exposure means an item was shown. A missing interaction may mean the user never saw it.

<a id="lesson-22-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Evaluate recommendations against what was available and shown. A missing interaction alone cannot establish dislike.

Measure candidate recall before tuning a ranker restricted to those candidates.

<a id="lesson-22-4-part-2"></a>

<p class="lesson-band"><strong>Topic 22.4 / Steps 4–5 · Work it out · Separate candidate retrieval from ranking the retrieved items</strong></p>

<a id="lesson-22-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Searching for a customer gives two matching events. A particular event has one call ID.

**Miniature example.**

![Measure what candidate generation leaves out. Each label names a score or count and its value is printed beside the bar.](../../assets/figures/22-recommender-systems/04-candidate-retrieval-and-vector-search/figures/22.4.png)

Read the printed quantities with the denominator and candidate set stated above. A similarity, a count, a probability and a relevance metric measure different things. A higher numerical mark does not make those quantities interchangeable.

<a id="lesson-22-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Write a shortlist containing A and B. Use this case to separate candidate retrieval from ranking the retrieved items.

**Worked reasoning.** No reordering of that shortlist can return C. Measure missing relevant candidates before tuning the ranker.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 22.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>exact</code> | <code>[&#x27;A&#x27;, &#x27;E&#x27;]</code> |
| Line 2 · <code>approximate</code> | <code>[&#x27;A&#x27;, &#x27;B&#x27;]</code> |
| Line 4 · <code>values</code> | <code>[0.5]</code> |
| Terminal · final line | <code>[0.5]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 22-recommender-systems/04-candidate-retrieval-and-vector-search/examples/22.4.py`. The [complete program](examples/22.4.py) also writes the displayed figure.

```python
exact=['A','E']
approximate=['A','B']
recall=len(set(exact)&set(approximate))/len(exact)
values=[recall]
labels=['ANN recall of exact top two']
print('omitted exact item',sorted(set(exact)-set(approximate)))
print([round(float(v),6) for v in values])
```

Expected output

```text
omitted exact item ['E']
[0.5]
```

The list preserves ranking order. A set keeps distinct item identities; an intersection counts which identities appear in both sets. The minus score in a sorting key puts larger scores first, followed by item ID for deterministic ties. A missing import means this environment needs the chapter's listed packages. Preserve identifiers, availability cutoffs and observed-feedback masks when adapting this calculation.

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

<a id="lesson-22-4-part-3"></a>

<p class="lesson-band"><strong>Topic 22.4 / Steps 6–7 · Model and app · What happens when the only relevant candidate never reaches the ranking stage?</strong></p>

<a id="lesson-22-4-step-6"></a>

## 6. Show how to apply the concept to a model

Inspect the candidate set before ranking it. A correct option omitted by retrieval can never appear at the top after re-ranking.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-22-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

A correct option omitted by retrieval can never appear at the top after re-ranking.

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

<a id="quiz-22-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> The exact top three are [A,B,E] and an approximate result is [A,C,E]. Compute retrieval recall and identify the omitted item. Attempt this before opening the answer, then run a small check and explain the result's scope.

<details><summary><strong>Optional hint</strong></summary>

Write the eligible item identities and the observed outcomes first. Count only the denominator declared by the requested metric.
</details>

[Worked answer](solutions/22.4.md) · [Fresh retry](practice/22.4.md)

You are ready when your result agrees and your interpretation respects the candidate, time and exposure boundaries. If you got stuck, revisit the figure and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-22-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Inspect the candidate set before ranking it. A correct option omitted by retrieval can never appear at the top after re-ranking.

**Check your understanding.** What happens when the only relevant candidate never reaches the ranking stage?

**Try it.** A relevant item was never retrieved as a candidate. Can a perfect second-stage ranker put it first?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-22-4)

**You’re ready to continue when you can separate candidate retrieval from ranking the retrieved items** on the closing exercise and explain how you checked your answer.

**Next unit.** [22.5 · Learning to Rank](../05-learning-to-rank/README.md#state-whether-the-objective-scores-items-or-orders). There you will choose a ranking measure that reflects the position of relevant recommendations.

<!-- learning-navigation: start 22.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 22 · 5 of 9 in this chapter**
> 📍 Course step 379 of 579 · Current lesson 22.4
>
> **[Next → 22.5 State whether the objective scores items or orders](../05-learning-to-rank/README.md#state-whether-the-objective-scores-items-or-orders)**
>
> [← Previous · 22.3 Inspect a two-tower retrieval score](../03-deep-learning-for-recommendations/README.md#inspect-a-two-tower-retrieval-score)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-22-4)
> 🔎 [Open full-size figure](../../assets/figures/22-recommender-systems/04-candidate-retrieval-and-vector-search/figures/22.4.png)

<!-- learning-navigation: end 22.4 bottom -->
