<!-- node-id: 36.3.1; role: section -->
# Separate Relevance, Index Recall and Downstream Quality

**By the end of this unit, you can trace an answer error to retrieval, ranking or use of the retrieved evidence.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [36 Search and Information Retrieval](../README.md#search-and-information-retrieval) → [36.3 Retrieval Evaluation](README.md#retrieval-evaluation) → 36.3.1 Separate Relevance, Index Recall and Downstream Quality

**Build on the parent lesson.** [36.3 · Retrieval Evaluation](README.md#retrieval-evaluation) introduces how to choose a retrieval measure that matches how many results a user will inspect.

**Before you start.** Retrieval finds existing records. Ranking orders the records found. A relevant document is one that helps answer the particular query. [Revisit 20.2 · Text Representation](../../20-natural-language-processing-nlp/02-text-representation/README.md#fit-a-vocabulary-on-training-documents).

<!-- unit-reading-map -->

**In this unit**

[1. Separate Relevance, Index Recall and Downstream Quality](#lesson-36-3-1-part-1) · [2. Work it out · Trace an answer error to retrieval, ranking or use of the retrieved evidence](#lesson-36-3-1-part-2) · [3. Model and app · Why check downstream answer quality separately from retrieval success?](#lesson-36-3-1-part-3) · [Practice and answers](#lesson-36-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 36.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 36 · 7 of 7 in this chapter**
> 📍 Course step 543 of 579 · Current lesson 36.3.1
>
> **[Next → 37 Audio and speech machine learning](../../37-audio-and-speech-ml/README.md#audio-and-speech-machine-learning)**
>
> [← Previous · 36.3 Retrieval Evaluation](README.md#retrieval-evaluation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-36-3-1)

<!-- learning-navigation: end 36.3.1 top -->

</details>

<a id="lesson-36-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 36.3.1 / Steps 1–3 · Separate Relevance, Index Recall and Downstream Quality</strong></p>

<a id="lesson-36-3-1-step-1"></a>

## 1. Introduction: build intuition

Open the retrieved call record. How much of the exact neighbor set did a fast index recover?

Score retrieval of the right event separately from correctness of the final answer about its channel or subscription.

<a id="lesson-36-3-1-step-2"></a>

## 2. What it is and why it matters

With an exact top-two set A,B, compare the approximate top-two IDs. This is index recall relative to the exact vector search. Separately compare the actual ranked documents with human relevance judgments, and check whether an answer is supported by a retrieved passage.

**In the shared project.** Retrieval finds records relevant to a query. An index is a structure for looking up candidates efficiently. Ranking orders candidates; relevance is judged against the particular search question.

<a id="lesson-36-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Look up recorded facts directly when an identifier is known. A prediction model serves a different purpose when the answer is still unknown.

Assess retrieval and downstream answer quality separately when a response is generated from search results.

<a id="lesson-36-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 36.3.1 / Steps 4–5 · Work it out · Trace an answer error to retrieval, ranking or use of the retrieved evidence</strong></p>

<a id="lesson-36-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Searching for a customer gives two matching events. A particular event has one call ID.

**Miniature example.**

![approx = ['A', 'C'] gives 0.5.](../../assets/figures/36-search-and-information-retrieval/03-retrieval-evaluation/figures/36-3-1.png)

Follow the input into the calculation. Matching exact neighbors verifies the search algorithm's fidelity. It says nothing about whether the encoder represents the user's intent well.

<a id="lesson-36-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Open the retrieved call record. Use this case to trace an answer error to retrieval, ranking or use of the retrieved evidence.

**Worked reasoning.** If it has the right channel but the displayed explanation names another, inspect how the answer was built from the evidence.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 36.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>approx</code> | <code>[&#x27;A&#x27;, &#x27;C&#x27;]</code> |
| Terminal · final line | <code>0.5</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 36-search-and-information-retrieval/03-retrieval-evaluation/examples/36-3-1.py`. [Open the script](examples/36-3-1.py).

```python
approx = ['A', 'C']
print(len({'A','B'} & set(approx))/2)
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

<a id="lesson-36-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 36.3.1 / Steps 6–7 · Model and app · Why check downstream answer quality separately from retrieval success?</strong></p>

<a id="lesson-36-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

Retrieval tests whether the identified event was returned, while downstream evaluation tests whether the answer accurately used its fields. A system can find the right row and still state the wrong channel.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-36-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Score retrieval of the right event separately from correctness of the final answer about its channel or subscription.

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

<a id="quiz-36-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `approx` to `['B', 'A']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/36-3-1.md) · [Fresh retry](practice/36-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-36-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Score retrieval of the right event separately from correctness of the final answer about its channel or subscription.

**Check your understanding.** Why check downstream answer quality separately from retrieval success?

**Try it.** The correct document is retrieved, but the final explanation quotes the wrong channel. Which stage requires investigation?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-36-3-1)

**You’re ready to continue when you can trace an answer error to retrieval, ranking or use of the retrieved evidence** on the closing exercise and explain how you checked your answer.

**Next unit.** [37 · Audio and Speech ML](../../37-audio-and-speech-ml/README.md#audio-and-speech-machine-learning). There you will distinguish call metadata from an audio signal.

<!-- learning-navigation: start 36.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 36 · 7 of 7 in this chapter**
> 📍 Course step 543 of 579 · Current lesson 36.3.1
>
> **[Next → 37 Audio and speech machine learning](../../37-audio-and-speech-ml/README.md#audio-and-speech-machine-learning)**
>
> [← Previous · 36.3 Retrieval Evaluation](README.md#retrieval-evaluation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-36) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-36-3-1)
> 🔎 [Open full-size figure](../../assets/figures/36-search-and-information-retrieval/03-retrieval-evaluation/figures/36-3-1.png)

<!-- learning-navigation: end 36.3.1 bottom -->
