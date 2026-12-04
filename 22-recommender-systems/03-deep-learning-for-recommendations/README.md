<!-- node-id: 22.3; role: topic -->
# Inspect a two-tower retrieval score

**By the end of this unit, you can rank two items using a learned user vector and item vectors.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [22 Recommender Systems](../README.md#recommender-systems) → 22.3 Deep Learning for Recommendations

**Before you begin.** [9.3.2 · Respect group and time structure](../../09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/02-respect-group-and-time-structure.md#respect-group-and-time-structure) · [15.1.1 · Confusion-Matrix-Based Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics) · [18.5.2 · Mask future positions before attention](../../18-deep-learning/05-sequence-models/02-mask-future-positions-before-attention.md#mask-future-positions-before-attention)

**Build on the parent lesson.** [22 · Recommender Systems](../README.md#recommender-systems) introduces how to distinguish no recorded interaction from a recorded rejection.

**Before you start.** Exposure means the user had an opportunity to see an item. A recommendation ranks or selects items for such opportunities. [Revisit 15.1 · Classification Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/README.md#classification-metrics).

<!-- unit-reading-map -->

**In this unit**

[1. Inspect a two-tower retrieval score](#lesson-22-3-part-1) · [2. Work it out · Rank two items using a learned user vector and item vectors](#lesson-22-3-part-2) · [3. Model and app · What representations are required on the two sides of a two-tower score?](#lesson-22-3-part-3) · [Practice and answers](#lesson-22-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 22.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 22 · 4 of 9 in this chapter**
> 📍 Course step 378 of 579 · Current lesson 22.3
>
> **[Next → 22.4 Measure what candidate generation leaves out](../04-candidate-retrieval-and-vector-search/README.md#measure-what-candidate-generation-leaves-out)**
>
> [← Previous · 22.2 Compare a popularity score and content similarity](../02-classical-approaches/README.md#compare-a-popularity-score-and-content-similarity)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-22-3)

<!-- learning-navigation: end 22.3 top -->

</details>

<a id="lesson-22-3-part-1"></a>

<p class="lesson-band"><strong>Topic 22.3 / Steps 1–3 · Inspect a two-tower retrieval score</strong></p>

<a id="lesson-22-3-step-1"></a>

## 1. Introduction: build intuition

For user [2, 1], the dot product with [1, 0] is two and with [0, 1] is one. What representations are required on the two sides of a two-tower score?

A two-tower score requires both a user representation and an item representation.

<a id="lesson-22-3-step-2"></a>

## 2. What it is and why it matters

What does the next recommendation depend on, and which of its outcomes can be checked? Read the [chapter event contract](../README.md) first.

A dual encoder maps user context and an item into compatible embedding spaces, and a dot product or other declared similarity ranks candidates. Neural collaborative filtering can learn an interaction function. Wide & Deep and DeepFM combine feature interactions differently. GRU4Rec, SASRec and BERT4Rec use sequence or session structure under explicit masking contracts; LightGCN propagates interaction graph representations. All need temporal and identity boundaries that prevent future feedback entering fitting.

**In the shared project.** A recommender scores or orders candidate items for a user. An exposure means an item was shown. A missing interaction may mean the user never saw it.

<a id="lesson-22-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Evaluate recommendations against what was available and shown. A missing interaction alone cannot establish dislike.

Use two-tower retrieval when many candidates must be scored efficiently with compatible embeddings.

<a id="lesson-22-3-part-2"></a>

<p class="lesson-band"><strong>Topic 22.3 / Steps 4–5 · Work it out · Rank two items using a learned user vector and item vectors</strong></p>

<a id="lesson-22-3-step-4"></a>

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

![Inspect a two-tower retrieval score. Each label names a score or count and its value is printed beside the bar.](../../assets/figures/22-recommender-systems/03-deep-learning-for-recommendations/figures/22.3.png)

Read the printed quantities with the denominator and candidate set stated above. A similarity, a count, a probability and a relevance metric measure different things. A higher numerical mark does not make those quantities interchangeable.

<a id="lesson-22-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For user [2, 1], the dot product with [1, 0] is two and with [0, 1] is one. Use this case to rank two items using a learned user vector and item vectors.

**Worked reasoning.** On this score the first item ranks higher.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 22.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>user</code> | <code>[1, 0]</code> |
| Line 3 · <code>item_vectors</code> | <code>[[0.8, 0.2], [0.1, 0.9], [0.6, 0.4]]</code> |
| Line 5 · <code>values</code> | <code>[0.8, 0.1, 0.6]</code> |
| Terminal · final line | <code>[0.8, 0.1, 0.6]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 22-recommender-systems/03-deep-learning-for-recommendations/examples/22.3.py`. The [complete program](examples/22.3.py) also writes the displayed figure.

```python
import numpy as np
user=np.array([1.,0.])
item_vectors=np.array([[.8,.2],[.1,.9],[.6,.4]])
scores=item_vectors@user
values=scores.tolist()
labels=['Item A','Item B','Cold-start item E']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.8, 0.1, 0.6]
```

The list preserves ranking order. A set keeps distinct item identities; an intersection counts which identities appear in both sets. The minus score in a sorting key puts larger scores first, followed by item ID for deterministic ties. A missing import means this environment needs the chapter's listed packages. Preserve identifiers, availability cutoffs and observed-feedback masks when adapting this calculation.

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

<a id="lesson-22-3-part-3"></a>

<p class="lesson-band"><strong>Topic 22.3 / Steps 6–7 · Model and app · What representations are required on the two sides of a two-tower score?</strong></p>

<a id="lesson-22-3-step-6"></a>

## 6. Show how to apply the concept to a model

A two-tower score requires both a user representation and an item representation. The channel indicator alone does not identify personalized relevance.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-22-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

The channel indicator alone does not identify personalized relevance.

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

<a id="quiz-22-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use user embedding [0,1]. Compute each dot-product score and the highest item. Attempt this before opening the answer, then run a small check and explain the result's scope.

<details><summary><strong>Optional hint</strong></summary>

Write the eligible item identities and the observed outcomes first. Count only the denominator declared by the requested metric.
</details>

[Worked answer](solutions/22.3.md) · [Fresh retry](practice/22.3.md)

You are ready when your result agrees and your interpretation respects the candidate, time and exposure boundaries. If you got stuck, revisit the figure and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-22-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A two-tower score requires both a user representation and an item representation. The channel indicator alone does not identify personalized relevance.

**Check your understanding.** What representations are required on the two sides of a two-tower score?

**Try it.** In a two-tower miniature, user vector (1, 2) is compared with items (2, 0) and (0, 2) by dot product. Which ranks first?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-22-3)

**You’re ready to continue when you can rank two items using a learned user vector and item vectors** on the closing exercise and explain how you checked your answer.

**Next unit.** [22.4 · Candidate Retrieval and Vector Search](../04-candidate-retrieval-and-vector-search/README.md#measure-what-candidate-generation-leaves-out). There you will separate candidate retrieval from ranking the retrieved items.

<!-- learning-navigation: start 22.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 22 · 4 of 9 in this chapter**
> 📍 Course step 378 of 579 · Current lesson 22.3
>
> **[Next → 22.4 Measure what candidate generation leaves out](../04-candidate-retrieval-and-vector-search/README.md#measure-what-candidate-generation-leaves-out)**
>
> [← Previous · 22.2 Compare a popularity score and content similarity](../02-classical-approaches/README.md#compare-a-popularity-score-and-content-similarity)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-22-3)
> 🔎 [Open full-size figure](../../assets/figures/22-recommender-systems/03-deep-learning-for-recommendations/figures/22.3.png)

<!-- learning-navigation: end 22.3 bottom -->
