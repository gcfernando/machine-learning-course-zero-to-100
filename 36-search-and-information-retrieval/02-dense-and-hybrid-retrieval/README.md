<!-- node-id: 36.2; role: topic -->
# Dense and Hybrid Retrieval

**By the end of this unit, you can combine exact matching and semantic similarity for differently worded queries.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [36 Search and Information Retrieval](../README.md#search-and-information-retrieval) → 36.2 Dense and Hybrid Retrieval

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 36.2.1 | Section | [Compare Candidate Generation and Re-Ranking](01-compare-candidate-generation-and-re-ranking.md#compare-candidate-generation-and-re-ranking) |

**Build on the parent lesson.** [36 · Search and Information Retrieval](../README.md#search-and-information-retrieval) introduces how to choose between retrieving a known fact and predicting an unknown outcome.

**Before you start.** Retrieval finds existing records. Ranking orders the records found. A relevant document is one that helps answer the particular query. [Revisit 20.2 · Text Representation](../../20-natural-language-processing-nlp/02-text-representation/README.md#fit-a-vocabulary-on-training-documents).

<!-- unit-reading-map -->

**In this unit**

[1. Dense and Hybrid Retrieval](#lesson-36-2-part-1) · [2. Work it out · Combine exact matching and semantic similarity for differently worded queries](#lesson-36-2-part-2) · [3. Model and app · Can channel-only dense vectors distinguish two email events with identical inputs?](#lesson-36-2-part-3) · [Practice and answers](#lesson-36-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 36.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 36 · 4 of 7 in this chapter**
> 📍 Course step 540 of 579 · Current lesson 36.2
>
> **[Next → 36.2.1 Compare Candidate Generation and Re-Ranking](01-compare-candidate-generation-and-re-ranking.md#compare-candidate-generation-and-re-ranking)**
>
> [← Previous · 36.1.1 Build an Inverted Index and a BM25 Baseline](../01-lexical-retrieval/01-build-an-inverted-index-and-a-bm25-baseline.md#build-an-inverted-index-and-a-bm25-baseline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-36-2)

<!-- learning-navigation: end 36.2 top -->

</details>

<a id="lesson-36-2-part-1"></a>

<p class="lesson-band"><strong>Topic 36.2 / Steps 1–3 · Dense and Hybrid Retrieval</strong></p>

<a id="lesson-36-2-step-1"></a>

## 1. Introduction: build intuition

A query says telephone while a document says phone. How do we compare a query with a dense document vector?

Dense retrieval compares representations.

<a id="lesson-36-2-step-2"></a>

## 2. What it is and why it matters

Use a two-coordinate teaching representation for maintenance and billing. The query vector [1,0] asks about maintenance. Compute cosine similarity with a document vector. In practice a learned encoder defines the coordinates and must be evaluated against real query intent.

**In the shared project.** Retrieval finds records relevant to a query. An index is a structure for looking up candidates efficiently. Ranking orders candidates; relevance is judged against the particular search question.

<a id="lesson-36-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Look up recorded facts directly when an identifier is known. A prediction model serves a different purpose when the answer is still unknown.

Try dense retrieval for wording variation and hybrid retrieval when exact identifiers also matter.

<a id="lesson-36-2-part-2"></a>

<p class="lesson-band"><strong>Topic 36.2 / Steps 4–5 · Work it out · Combine exact matching and semantic similarity for differently worded queries</strong></p>

<a id="lesson-36-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Four channel names occupy just two distinct positions when written as indicators. Equal positions do not imply equal outcomes.

![Two distinct events coincide in feature space](../../assets/figures/pre-call/two-calls.png)

*Two distinct events coincide in feature space.*

**Miniature example.**

![doc = [3, 4] gives 0.6.](../../assets/figures/36-search-and-information-retrieval/02-dense-and-hybrid-retrieval/figures/36-2.png)

Follow the input into the calculation. Exact search computes this score for every eligible document. Approximate indexes trade speed or memory against recovery of exact neighbors.

<a id="lesson-36-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A query says telephone while a document says phone. Use this case to combine exact matching and semantic similarity for differently worded queries.

**Worked reasoning.** Semantic similarity may find it despite the word difference, while exact identifiers remain useful for precise matches.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 36.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>doc</code> | <code>[3, 4]</code> |
| Terminal · final line | <code>0.6</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 36-search-and-information-retrieval/02-dense-and-hybrid-retrieval/examples/36-2.py`. [Open the script](examples/36-2.py).

```python
doc = [3, 4]
import math
print(round(doc[0]/math.hypot(*doc),3))
```

Expected output

```text
0.6
```

<details markdown="1"><summary>Shared project comparison · representation</summary>

**Hand check on the call records.** Write a row per call in email, phone order: (0,1), (0,1), (1,0), (1,0). Count four rows, two columns and two distinct row values. Each column has squared length two.

From the course folder run `python projects/pre-call/course_cases.py representation`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (representation)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `shape` = `[4, 2]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    channels = ("email", "phone")
    encoded = [tuple(int(r["channel"] == c) for c in channels) for r in train[:4]]
    print(encoded, len(set(encoded)))

</details>

<a id="lesson-36-2-part-3"></a>

<p class="lesson-band"><strong>Topic 36.2 / Steps 6–7 · Model and app · Can channel-only dense vectors distinguish two email events with identical inputs?</strong></p>

<a id="lesson-36-2-step-6"></a>

## 6. Show how to apply the concept to a model

Dense retrieval compares representations. Identical channel vectors cannot distinguish two separate calls unless more identifying information is available.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-36-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Identical channel vectors cannot distinguish two separate calls unless more identifying information is available.

The browser submits a raw count and a name. The model's numeric array is constructed on the server in saved order, so the user need not know which position denotes email.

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

<a id="quiz-36-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `doc` to `[4, 0]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/36-2.md) · [Fresh retry](practice/36-2.md). Move on when you can justify your output on a new case.

- [36.2.1 Compare Candidate Generation and Re-Ranking](01-compare-candidate-generation-and-re-ranking.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-36-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Dense retrieval compares representations. Identical channel vectors cannot distinguish two separate calls unless more identifying information is available.

**Check your understanding.** Can channel-only dense vectors distinguish two email events with identical inputs?

**Try it.** A query uses “telephone” while the record uses “phone.” How might hybrid retrieval help?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-36-2)

**You’re ready to continue when you can combine exact matching and semantic similarity for differently worded queries** on the closing exercise and explain how you checked your answer.

**Next unit.** [36.2.1 · Compare Candidate Generation and Re-Ranking](01-compare-candidate-generation-and-re-ranking.md#compare-candidate-generation-and-re-ranking). There you will distinguish a missing candidate from a wrongly ordered candidate.

<!-- learning-navigation: start 36.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 36 · 4 of 7 in this chapter**
> 📍 Course step 540 of 579 · Current lesson 36.2
>
> **[Next → 36.2.1 Compare Candidate Generation and Re-Ranking](01-compare-candidate-generation-and-re-ranking.md#compare-candidate-generation-and-re-ranking)**
>
> [← Previous · 36.1.1 Build an Inverted Index and a BM25 Baseline](../01-lexical-retrieval/01-build-an-inverted-index-and-a-bm25-baseline.md#build-an-inverted-index-and-a-bm25-baseline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-36-2)
> 🔎 [Open full-size figure](../../assets/figures/36-search-and-information-retrieval/02-dense-and-hybrid-retrieval/figures/36-2.png)

<!-- learning-navigation: end 36.2 bottom -->
