<!-- node-id: 22.6; role: topic -->
# Read a ranking metric with its denominator

**By the end of this unit, you can calculate precision and recall at a declared recommendation cutoff.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [22 Recommender Systems](../README.md#recommender-systems) → 22.6 Evaluation

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 22.6.1 | Section | [Audit an exposure-aware popularity policy](01-audit-an-exposure-aware-popularity-policy.md#audit-an-exposure-aware-popularity-policy) |

**Before you begin.** [9.3.2 · Respect group and time structure](../../09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/02-respect-group-and-time-structure.md#respect-group-and-time-structure) · [15.1.1 · Confusion-Matrix-Based Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics) · [18.5.2 · Mask future positions before attention](../../18-deep-learning/05-sequence-models/02-mask-future-positions-before-attention.md#mask-future-positions-before-attention)

**Build on the parent lesson.** [22 · Recommender Systems](../README.md#recommender-systems) introduces how to distinguish no recorded interaction from a recorded rejection.

**Before you start.** Exposure means the user had an opportunity to see an item. A recommendation ranks or selects items for such opportunities. [Revisit 15.1 · Classification Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/README.md#classification-metrics).

<!-- unit-reading-map -->

**In this unit**

[1. Read a ranking metric with its denominator](#lesson-22-6-part-1) · [2. Work it out · Calculate precision and recall at a declared recommendation cutoff](#lesson-22-6-part-2) · [3. Model and app · What reference information would make a ranking score meaningful?](#lesson-22-6-part-3) · [Practice and answers](#lesson-22-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 22.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 22 · 7 of 9 in this chapter**
> 📍 Course step 381 of 579 · Current lesson 22.6
>
> **[Next → 22.6.1 Audit an exposure-aware popularity policy](01-audit-an-exposure-aware-popularity-policy.md#audit-an-exposure-aware-popularity-policy)**
>
> [← Previous · 22.5 State whether the objective scores items or orders](../05-learning-to-rank/README.md#state-whether-the-objective-scores-items-or-orders)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-22-6)

<!-- learning-navigation: end 22.6 top -->

</details>

<a id="lesson-22-6-part-1"></a>

<p class="lesson-band"><strong>Topic 22.6 / Steps 1–3 · Read a ranking metric with its denominator</strong></p>

<a id="lesson-22-6-step-1"></a>

## 1. Introduction: build intuition

Three of four displayed items are relevant and six relevant items exist. What reference information would make a ranking score meaningful?

A ranking metric needs a candidate set and relevance judgments.

<a id="lesson-22-6-step-2"></a>

## 2. What it is and why it matters

What does the next recommendation depend on, and which of its outcomes can be checked? Read the [chapter event contract](../README.md) first.

Precision@k counts relevant items among k returned slots, while Recall@k divides by the declared relevant-item set. MAP averages per-query average precision under a stated truncation convention; MRR uses the reciprocal first relevant rank. NDCG discounts gain by position and divides by the best possible gain for the same candidate labels. A hit rate records any relevant result. Coverage, diversity, novelty and serendipity answer different questions. Popularity, position and exposure bias affect which outcomes are visible. A/B tests and interleaving need randomized assignment, logging and appropriate unit-level analysis.

**In the shared project.** A recommender scores or orders candidate items for a user. An exposure means an item was shown. A missing interaction may mean the user never saw it.

<a id="lesson-22-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Evaluate recommendations against what was available and shown. A missing interaction alone cannot establish dislike.

State the cutoff and denominator when scoring ranked output.

<a id="lesson-22-6-part-2"></a>

<p class="lesson-band"><strong>Topic 22.6 / Steps 4–5 · Work it out · Calculate precision and recall at a declared recommendation cutoff</strong></p>

<a id="lesson-22-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |
| call-0-02-0 | 2 | phone | 0 |

The recorded channel describes what happened. It supplies no probability for how that contact choice was assigned.

![The zero cells identify input combinations absent from training](../../assets/figures/pre-call/observed-inputs.png)

*The zero cells identify input combinations absent from training.*

**Miniature example.**

![Read a ranking metric with its denominator. Each label names a score or count and its value is printed beside the bar.](../../assets/figures/22-recommender-systems/06-evaluation/figures/22.6.png)

Read the printed quantities with the denominator and candidate set stated above. A similarity, a count, a probability and a relevance metric measure different things. A higher numerical mark does not make those quantities interchangeable.

<a id="lesson-22-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Three of four displayed items are relevant and six relevant items exist. Use this case to calculate precision and recall at a declared recommendation cutoff.

**Worked reasoning.** Precision at four is three fourths. Recall at four is three sixths.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 22.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>relevance</code> | <code>[0, 1, 1]</code> |
| Line 3 · <code>k</code> | <code>2</code> |
| Line 9 · <code>values</code> | <code>[0.5, 0.5, 0.5, 0.386853]</code> |
| Terminal · final line | <code>[0.5, 0.5, 0.5, 0.386853]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 22-recommender-systems/06-evaluation/examples/22.6.py`. The [complete program](examples/22.6.py) also writes the displayed figure.

```python
from math import log2
relevance=[0,1,1]
k=2
precision=sum(relevance[:k])/k
recall=sum(relevance[:k])/sum(relevance)
rr=1/(relevance.index(1)+1)
dcg=sum(r/log2(i+2) for i,r in enumerate(relevance[:k]))
ideal=sum(r/log2(i+2) for i,r in enumerate(sorted(relevance,reverse=True)[:k]))
values=[precision,recall,rr,dcg/ideal]
labels=['Precision@2','Recall@2','Reciprocal rank','NDCG@2']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.5, 0.5, 0.5, 0.386853]
```

The list preserves ranking order. A set keeps distinct item identities; an intersection counts which identities appear in both sets. The minus score in a sorting key puts larger scores first, followed by item ID for deterministic ties. A missing import means this environment needs the chapter's listed packages. Preserve identifiers, availability cutoffs and observed-feedback masks when adapting this calculation.

<details markdown="1"><summary>Shared project comparison · support</summary>

**Hand check on the call records.** Count training calls with one prior contact and email: 14. With one prior contact and phone: zero. A comparison of outcomes between these two observed groups has an empty denominator on the phone side.

From the course folder run `python projects/pre-call/course_cases.py support`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (support)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `count1_phone` = `0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from collections import Counter
    pairs = Counter((r["prior_contacts"], r["channel"]) for r in train)
    print(pairs[1, "email"], pairs[1, "phone"])

</details>

<a id="lesson-22-6-part-3"></a>

<p class="lesson-band"><strong>Topic 22.6 / Steps 6–7 · Model and app · What reference information would make a ranking score meaningful?</strong></p>

<a id="lesson-22-6-step-6"></a>

## 6. Show how to apply the concept to a model

A ranking metric needs a candidate set and relevance judgments. Here we observe outcomes only for the recorded channel.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-22-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Here we observe outcomes only for the recorded channel.

A valid input can lie in an unobserved part of the training table. An unknown-channel warning checks the name only and cannot certify support for every count-channel combination.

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

<a id="quiz-22-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use relevance [1,0,1] with k two. Compute precision, recall and reciprocal rank. Attempt this before opening the answer, then run a small check and explain the result's scope.

<details><summary><strong>Optional hint</strong></summary>

Write the eligible item identities and the observed outcomes first. Count only the denominator declared by the requested metric.
</details>

[Worked answer](solutions/22.6.md) · [Fresh retry](practice/22.6.md)

You are ready when your result agrees and your interpretation respects the candidate, time and exposure boundaries. If you got stuck, revisit the figure and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [22.6.1 Audit an exposure-aware popularity policy](01-audit-an-exposure-aware-popularity-policy.md)

<a id="lesson-22-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A ranking metric needs a candidate set and relevance judgments. Here we observe outcomes only for the recorded channel.

**Check your understanding.** What reference information would make a ranking score meaningful?

**Try it.** A top-three list contains two relevant items, and five items in the catalog are relevant. Find precision@3 and recall@3.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-22-6)

**You’re ready to continue when you can calculate precision and recall at a declared recommendation cutoff** on the closing exercise and explain how you checked your answer.

**Next unit.** [22.6.1 · Evaluate an Exposure-Aware Ranking Policy](01-audit-an-exposure-aware-popularity-policy.md#audit-an-exposure-aware-popularity-policy). There you will compare item popularity using both clicks and exposure.

<!-- learning-navigation: start 22.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 22 · 7 of 9 in this chapter**
> 📍 Course step 381 of 579 · Current lesson 22.6
>
> **[Next → 22.6.1 Audit an exposure-aware popularity policy](01-audit-an-exposure-aware-popularity-policy.md#audit-an-exposure-aware-popularity-policy)**
>
> [← Previous · 22.5 State whether the objective scores items or orders](../05-learning-to-rank/README.md#state-whether-the-objective-scores-items-or-orders)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-22-6)
> 🔎 [Open full-size figure](../../assets/figures/22-recommender-systems/06-evaluation/figures/22.6.png)

<!-- learning-navigation: end 22.6 bottom -->
