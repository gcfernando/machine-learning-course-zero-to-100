# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-36"></a>

## 36 · Search and Information Retrieval

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What distinguishes recovering yesterday's event from estimating tomorrow's outcome? | A user wants the channel of a past event. Retrieving the recorded row and predicting a future outcome answer different questions. |
| Practice | To answer “Which channel was recorded for call-0-01-0?”, do you need a fitted classifier? | An exact lookup by call ID retrieves email from the CSV. A classifier is needed for estimating an unknown outcome, not retrieving this observed fact. |

**Project check.** The output includes `events_for_customer` = `["call-0-01-0", "call-0-01-1"]`.

[Return to the lesson](README.md#search-and-information-retrieval)

<a id="answer-36-1"></a>

## 36.1 · Lexical Retrieval

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | When does exact ID lookup suffice, and when might a lexical index help? | Searching by an exact event identifier works for this file. Lexical retrieval becomes useful when the query describes words in documents. |
| Practice | A user supplies the exact event ID. Why might an exact lexical lookup be preferable to similarity search for this query? | The identifier uniquely names the record. Approximate similarity can return a neighboring but different event. |

**Project check.** The output includes `events_for_customer` = `["call-0-01-0", "call-0-01-1"]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-lexical-retrieval/solutions/36-1.md).

[Return to the lesson](01-lexical-retrieval/README.md#lexical-retrieval)

<a id="answer-36-1-1"></a>

## 36.1.1 · Build an Inverted Index and a BM25 Baseline

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can one index term point to more than one event? | An inverted index maps terms to matching documents. Map a customer to two call IDs by hand before inspecting the word-based index. |
| Practice | Two short documents contain the term email. What would an inverted index store for that term? | A postings list identifying those documents, often with frequencies or positions. Ranking such as BM25 also uses corpus statistics and document length. |

**Project check.** The output includes `events_for_customer` = `["call-0-01-0", "call-0-01-1"]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-lexical-retrieval/solutions/36-1-1.md).

[Return to the lesson](01-lexical-retrieval/01-build-an-inverted-index-and-a-bm25-baseline.md#build-an-inverted-index-and-a-bm25-baseline)

<a id="answer-36-2"></a>

## 36.2 · Dense and Hybrid Retrieval

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can channel-only dense vectors distinguish two email events with identical inputs? | Dense retrieval compares representations. Identical channel vectors cannot distinguish two separate calls unless more identifying information is available. |
| Practice | A query uses “telephone” while the record uses “phone.” How might hybrid retrieval help? | A semantic representation may match related wording, while lexical matching preserves exact terms and IDs. Evaluate the combined ranking against known relevant records. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-dense-and-hybrid-retrieval/solutions/36-2.md).

[Return to the lesson](02-dense-and-hybrid-retrieval/README.md#dense-and-hybrid-retrieval)

<a id="answer-36-2-1"></a>

## 36.2.1 · Compare Candidate Generation and Re-Ranking

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which correct answers cannot be recovered by re-ranking? | First collect candidate events, then re-rank them. A missing correct event cannot be repaired by changing the ranking score. |
| Practice | The right call does not appear among the 20 retrieved candidates. Would a stronger reranker alone fix the miss? | No. It never sees the missing call. First inspect candidate generation and recall at 20. |

**Project check.** The output includes `events_for_customer` = `["call-0-01-0", "call-0-01-1"]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-dense-and-hybrid-retrieval/solutions/36-2-1.md).

[Return to the lesson](02-dense-and-hybrid-retrieval/01-compare-candidate-generation-and-re-ranking.md#compare-candidate-generation-and-re-ranking)

<a id="answer-36-3"></a>

## 36.3 · Retrieval Evaluation

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What establishes relevance for an exact-event query? | Define what counts as a relevant event before evaluating a search. An exact ID query supplies a simple one-answer check. |
| Practice | A system retrieves the right event at rank five. Which user question distinguishes success at rank five from success at rank one? | Ask how many results the user will inspect. Recall within five can succeed while first-result accuracy fails. |

**Project check.** The output includes `events_for_customer` = `["call-0-01-0", "call-0-01-1"]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-retrieval-evaluation/solutions/36-3.md).

[Return to the lesson](03-retrieval-evaluation/README.md#retrieval-evaluation)

<a id="answer-36-3-1"></a>

## 36.3.1 · Separate Relevance, Index Recall and Downstream Quality

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why check downstream answer quality separately from retrieval success? | Retrieval tests whether the identified event was returned, while downstream evaluation tests whether the answer accurately used its fields. A system can find the right row and still state the wrong channel. |
| Practice | The correct document is retrieved, but the final explanation quotes the wrong channel. Which stage requires investigation? | Retrieval succeeded for that document. Inspect extraction, grounding and response generation separately from candidate recall. |

**Interpretation.** Score retrieval of the right event separately from correctness of the final answer about its channel or subscription.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-retrieval-evaluation/solutions/36-3-1.md).

[Return to the lesson](03-retrieval-evaluation/01-separate-relevance-index-recall-and-downstream-quality.md#separate-relevance-index-recall-and-downstream-quality)
