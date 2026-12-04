<!-- node-id: 22; role: chapter -->
# Recommender systems

**By the end of this unit, you can distinguish no recorded interaction from a recorded rejection.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 22.1 | Topic | [Distinguish a missing interaction from a rejection](01-fundamentals/README.md#distinguish-a-missing-interaction-from-a-rejection) |
| 22.2 | Topic | [Compare a popularity score and content similarity](02-classical-approaches/README.md#compare-a-popularity-score-and-content-similarity) |
| 22.3 | Topic | [Inspect a two-tower retrieval score](03-deep-learning-for-recommendations/README.md#inspect-a-two-tower-retrieval-score) |
| 22.4 | Topic | [Measure what candidate generation leaves out](04-candidate-retrieval-and-vector-search/README.md#measure-what-candidate-generation-leaves-out) |
| 22.5 | Topic | [State whether the objective scores items or orders](05-learning-to-rank/README.md#state-whether-the-objective-scores-items-or-orders) |
| 22.6 | Topic | [Read a ranking metric with its denominator](06-evaluation/README.md#read-a-ranking-metric-with-its-denominator) |
| 22.7 | Topic | [Declare an exploration probability](07-advanced-topics-optional/README.md#declare-an-exploration-probability) |

[Companion files, figures and worked solutions](../docs/companion-files/22.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** Exposure means the user had an opportunity to see an item. A recommendation ranks or selects items for such opportunities. [Revisit 15.1 · Classification Metrics](../15-model-evaluation-selection-and-comparison/01-classification-metrics/README.md#classification-metrics).

<!-- unit-reading-map -->

**In this unit**

[1. Recommender systems](#lesson-22-part-1) · [2. Work it out · Distinguish no recorded interaction from a recorded rejection](#lesson-22-part-2) · [3. Model and app · Why can't the two observed channels reveal what would have happened under every alternative?](#lesson-22-part-3) · [Practice and answers](#lesson-22-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 22 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 22 · 1 of 9 in this chapter**
> 📍 Course step 375 of 579 · Current chapter overview 22
>
> **[Next → 22.1 Distinguish a missing interaction from a rejection](01-fundamentals/README.md#distinguish-a-missing-interaction-from-a-rejection)**
>
> [← Previous · 21.6 Preserve preprocessing through deployment](../21-computer-vision-cv/06-deployment/README.md#preserve-preprocessing-through-deployment)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 22 top -->

</details>

<a id="lesson-22-part-1"></a>

<p class="lesson-band"><strong>Chapter 22 / Steps 1–3 · Recommender systems</strong></p>

<a id="lesson-22-step-1"></a>

## 1. Introduction: build intuition

A colleague wants to recommend email instead of phone. You know which channel was recorded but cannot observe both outcomes for the same opportunity.

A score for calling one customer arrives. Can the client use it as a ranking of several products?

<a id="lesson-22-step-2"></a>

## 2. What it is and why it matters

A recommender scores or orders candidate items for a user. An exposure means an item was shown. A missing interaction may mean the user never saw it.

**Chapter guide and learning sequence**

> [!NOTE]
> Which items can you recommend, and what feedback do you actually observe? Complete the split, evaluation and representation lessons before this specialization. You will build a popularity baseline, inspect content and embedding scores, separate retrieval from ranking and evaluate a policy on declared exposure pairs. Estimated study time is three to five hours including fresh tasks.

## Fix the temporal and exposure contract

The original synthetic training history contains five positive interactions before day five: U1 chose A and B, U2 chose A and C, and U3 chose B. Fit popularity from those events only, giving A=2, B=2 and C=1. A missing interaction remains unobserved, with no negative label inferred from the absence of an event.

At prediction time on day eight, catalog items A, B, C and E are available. D became unavailable on day seven. New item E arrived on day six and has no training interactions. Exclude items already consumed under this task's policy. The controlled evaluation records two exposed eligible items per user. U1's pair is C/E, U5's is A/C and U2's is B/E. U5 is a cold-start user. Outcomes available after exposure identify E, A and B respectively as the one positive in each audited pair.

The evaluation candidate set is the complete labeled pair logged for each user. No additional unobserved item is sampled as a negative. This makes the reported offline relevance conditional on that exposure policy. It does not identify utility over every catalog item or the effect of showing a different item. A final online or temporal test is reserved outside these examples. Clicks represent the declared event, and longer-term satisfaction needs a separate outcome contract.

## Lessons

1. [Feedback and sparsity](01-fundamentals/README.md)
2. [Popularity, content and collaboration](02-classical-approaches/README.md)
3. [Two-tower and neural interfaces](03-deep-learning-for-recommendations/README.md)
4. [Retrieval](04-candidate-retrieval-and-vector-search/README.md)
5. [Learning to rank](05-learning-to-rank/README.md)
6. [Metrics](06-evaluation/README.md)
7. [Exposure-aware policy evaluation](06-evaluation/01-audit-an-exposure-aware-popularity-policy.md)
8. [Exploration and multiple objectives](07-advanced-topics-optional/README.md)

## Read metrics as separate observations

Run `python 22-recommender-systems/check_answers.py` from the course folder with NumPy 2.2.3 installed. The binary-relevance metric fixture [0,1,1] gives Precision@2=0.5, Recall@2=0.5, reciprocal rank=0.5 and truncated AP@2=0.25 when AP divides by all two relevant items. NDCG@2 is about 0.386853. Query averages must state their aggregation rule. With no relevant candidate, this implementation reports recall, AP and NDCG as undefined and reciprocal rank zero.

Coverage is the distinct recommended catalog fraction. Diversity can be a mean pairwise feature distance. Novelty can be negative log training popularity. For two recommended items A and B from four available items, coverage is 0.5; their orthogonal feature vectors have cosine distance one. Both have training popularity 2/5, giving novelty about 1.321928 bits per item. A separate declared serendipity convention counts useful recommendations outside the expected content profile: if A was expected and B was unexpectedly relevant, the rate is one of two. These definitions are project choices and do not estimate online causal benefit.

The [metric-check report](metric-checks.json) records the exact calculations and fresh-case assertions. Precision, retrieval recall and population utility have different denominators. A reranker cannot repair a relevant item lost during candidate retrieval.

## Chapter checkpoint

Declare the prediction cutoff, eligible catalog, seen-item policy, observed-feedback mask and tie rule. Fit a training-only baseline. Evaluate the same candidate sets for every compared ranker and report user/item cold-start slices with counts. Separate retrieval quality, offline relevance and online utility. Explain one exposure limitation before proposing a randomized evaluation. Retry with a new eligible-item or user-history case without using future feedback to fit its score.

[Sources](sources.md) ? [Verification and scope](review.md) ? [Course home](../README.md)

<a id="lesson-22-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Evaluate recommendations against what was available and shown. A missing interaction alone cannot establish dislike.

Use recommendation methods when a decision selects from a candidate set and exposure affects what feedback is observable.

Imagine choosing a channel for a customer.

Inspect whether relevant combinations occur before judging behavior on them. A frozen model may return a score for a valid but unseen combination, without empirical evidence for how good that score is.

<a id="lesson-22-part-2"></a>

<p class="lesson-band"><strong>Chapter 22 / Steps 4–5 · Work it out · Distinguish no recorded interaction from a recorded rejection</strong></p>

<a id="lesson-22-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |
| call-0-02-0 | 2 | phone | 0 |

The recorded channel describes what happened. It supplies no probability for how that contact choice was assigned.

![The zero cells identify input combinations absent from training](../assets/figures/pre-call/observed-inputs.png)

*The zero cells identify input combinations absent from training.*

<a id="lesson-22-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A customer can decline a displayed item. Use this case to distinguish no recorded interaction from a recorded rejection.

**Worked reasoning.** An item never displayed gave them no opportunity to decline. Keep exposure information with any response.

**Work it through on paper.** A ranking needs a candidate set and comparable scores for those candidates. One subscription probability for one opportunity supplies neither the products nor their relative order.

**Manual calculation or check.** Count training calls with one prior contact and email: 14. With one prior contact and phone: zero. A comparison of outcomes between these two observed groups has an empty denominator on the phone side.

From the course folder run `python projects/pre-call/course_cases.py support`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (support)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `count1_phone` = `0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from collections import Counter
    pairs = Counter((r["prior_contacts"], r["channel"]) for r in train)
    print(pairs[1, "email"], pairs[1, "phone"])

<a id="lesson-22-part-3"></a>

<p class="lesson-band"><strong>Chapter 22 / Steps 6–7 · Model and app · Why can&#x27;t the two observed channels reveal what would have happened under every alternative?</strong></p>

<a id="lesson-22-step-6"></a>

## 6. Show how to apply the concept to a model

Inspect whether relevant combinations occur before judging behavior on them. A frozen model may return a score for a valid but unseen combination, without empirical evidence for how good that score is.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-22-step-7"></a>

## 7. Show the complete client-application-to-model flow

The table shows channels that were recorded, without outcomes for channels never tried.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-22-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Imagine choosing a channel for a customer. The table shows channels that were recorded, without outcomes for channels never tried.

**Check your understanding.** Why can't the two observed channels reveal what would have happened under every alternative?

**Try it.** A customer never saw an item. Should the recommendation table record that missing interaction as rejection?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-22)

**You’re ready to continue when you can distinguish no recorded interaction from a recorded rejection** on the closing exercise and explain how you checked your answer.

**Next unit.** [22.1 · Fundamentals](01-fundamentals/README.md#distinguish-a-missing-interaction-from-a-rejection). There you will interpret a recommendation outcome in the context of what the user saw.

<!-- learning-navigation: start 22 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 22 · 1 of 9 in this chapter**
> 📍 Course step 375 of 579 · Current chapter overview 22
>
> **[Next → 22.1 Distinguish a missing interaction from a rejection](01-fundamentals/README.md#distinguish-a-missing-interaction-from-a-rejection)**
>
> [← Previous · 21.6 Preserve preprocessing through deployment](../21-computer-vision-cv/06-deployment/README.md#preserve-preprocessing-through-deployment)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 22 bottom -->
