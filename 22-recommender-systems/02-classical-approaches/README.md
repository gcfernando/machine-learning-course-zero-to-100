<!-- node-id: 22.2; role: topic -->
# Compare a popularity score and content similarity

**By the end of this unit, you can choose a recommendation baseline for an item with no interaction history.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [22 Recommender Systems](../README.md#recommender-systems) → 22.2 Classical Approaches

**Before you begin.** [9.3.2 · Respect group and time structure](../../09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/02-respect-group-and-time-structure.md#respect-group-and-time-structure) · [15.1.1 · Confusion-Matrix-Based Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics) · [18.5.2 · Mask future positions before attention](../../18-deep-learning/05-sequence-models/02-mask-future-positions-before-attention.md#mask-future-positions-before-attention)

**Build on the parent lesson.** [22 · Recommender Systems](../README.md#recommender-systems) introduces how to distinguish no recorded interaction from a recorded rejection.

**Before you start.** Exposure means the user had an opportunity to see an item. A recommendation ranks or selects items for such opportunities. [Revisit 15.1 · Classification Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/README.md#classification-metrics).

<!-- unit-reading-map -->

**In this unit**

[1. Compare a popularity score and content similarity](#lesson-22-2-part-1) · [2. Work it out · Choose a recommendation baseline for an item with no interaction history](#lesson-22-2-part-2) · [3. Model and app · How can popularity and success after exposure favor different options?](#lesson-22-2-part-3) · [Practice and answers](#lesson-22-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 22.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 22 · 3 of 9 in this chapter**
> 📍 Course step 377 of 579 · Current lesson 22.2
>
> **[Next → 22.3 Inspect a two-tower retrieval score](../03-deep-learning-for-recommendations/README.md#inspect-a-two-tower-retrieval-score)**
>
> [← Previous · 22.1 Distinguish a missing interaction from a rejection](../01-fundamentals/README.md#distinguish-a-missing-interaction-from-a-rejection)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-22-2)

<!-- learning-navigation: end 22.2 top -->

</details>

<a id="lesson-22-2-part-1"></a>

<p class="lesson-band"><strong>Topic 22.2 / Steps 1–3 · Compare a popularity score and content similarity</strong></p>

<a id="lesson-22-2-step-1"></a>

## 1. Introduction: build intuition

A new item has a description but no clicks. How can popularity and success after exposure favor different options?

A popularity count can rank frequently seen options.

<a id="lesson-22-2-step-2"></a>

## 2. What it is and why it matters

What does the next recommendation depend on, and which of its outcomes can be checked? Read the [chapter event contract](../README.md) first.

Popularity counts past interactions and supplies a required simple baseline. Content filtering compares declared item features with a user profile. Collaborative filtering draws on similar users or items using cosine or centered correlation. Matrix factorization learns user and item vectors under an observed-data objective. SVD-style and ALS methods differ in objective, constraints and missing-data treatment. Implicit ALS uses preference and confidence assumptions. Factorization machines express pairwise feature interactions. A hybrid must state how its signals are fitted and combined.

**In the shared project.** A recommender scores or orders candidate items for a user. An exposure means an item was shown. A missing interaction may mean the user never saw it.

<a id="lesson-22-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Evaluate recommendations against what was available and shown. A missing interaction alone cannot establish dislike.

Compare popularity for a historical baseline with content matching for items with few interactions.

<a id="lesson-22-2-part-2"></a>

<p class="lesson-band"><strong>Topic 22.2 / Steps 4–5 · Work it out · Choose a recommendation baseline for an item with no interaction history</strong></p>

<a id="lesson-22-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Two subscriptions appear among four opportunities, and the same customer contributes two rows.

**Miniature example.**

![Compare a popularity score and content similarity. Each label names a score or count and its value is printed beside the bar.](../../assets/figures/22-recommender-systems/02-classical-approaches/figures/22.2.png)

Read the printed quantities with the denominator and candidate set stated above. A similarity, a count, a probability and a relevance metric measure different things. A higher numerical mark does not make those quantities interchangeable.

<a id="lesson-22-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A new item has a description but no clicks. Use this case to choose a recommendation baseline for an item with no interaction history.

**Worked reasoning.** Content similarity can compare its description with known items. A history-only method lacks that item’s observed interactions.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 22.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>training</code> | <code>[&#x27;A&#x27;, &#x27;B&#x27;, &#x27;A&#x27;, &#x27;C&#x27;, &#x27;B&#x27;]</code> |
| Line 5 · <code>profile</code> | <code>[1, 0]</code> |
| Line 9 · <code>values</code> | <code>[0.970143, 0.110432, 0.83205]</code> |
| Terminal · final line | <code>[0.970143, 0.110432, 0.83205]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 22-recommender-systems/02-classical-approaches/examples/22.2.py`. The [complete program](examples/22.2.py) also writes the displayed figure.

```python
from collections import Counter
import numpy as np
training=['A','B','A','C','B']
popularity=Counter(training)
profile=np.array([1.,0.])
items={'A':np.array([.8,.2]),'B':np.array([.1,.9]),'E':np.array([.6,.4])}
content={name:float(profile@vector/(np.linalg.norm(profile)*np.linalg.norm(vector))) for name,vector in items.items()}
print('training popularity',dict(sorted(popularity.items())))
values=list(content.values())
labels=list(content)
print([round(float(v),6) for v in values])
```

Expected output

```text
training popularity {'A': 2, 'B': 2, 'C': 1}
[0.970143, 0.110432, 0.83205]
```

The list preserves ranking order. A set keeps distinct item identities; an intersection counts which identities appear in both sets. The minus score in a sorting key puts larger scores first, followed by item ID for deterministic ties. A missing import means this environment needs the chapter's listed packages. Preserve identifiers, availability cutoffs and observed-feedback masks when adapting this calculation.

<details markdown="1"><summary>Shared project comparison · frequency</summary>

**Hand check on the call records.** Add the outcome flags: 1 + 0 + 0 + 1 = 2. Divide by four calls to get 0.5. Extending the same count to all training calls gives 28/96, about 0.292.

From the course folder run `python projects/pre-call/course_cases.py frequency`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (frequency)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `share` = `0.5`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    flags = [row["subscribed_within_7d"] for row in train[:4]]
    print(sum(flags), len(flags), sum(flags) / len(flags))

</details>

<a id="lesson-22-2-part-3"></a>

<p class="lesson-band"><strong>Topic 22.2 / Steps 6–7 · Model and app · How can popularity and success after exposure favor different options?</strong></p>

<a id="lesson-22-2-step-6"></a>

## 6. Show how to apply the concept to a model

An item can appear frequently because the policy exposed it often. Estimate success conditional on being shown with the number of exposures as denominator.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-22-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Success conditional on exposure is a separate quantity with a different denominator.

The displayed estimate is for the entered count and channel. To show a sample proportion instead you would need to define which historical calls belong in its denominator.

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

<a id="quiz-22-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use profile [0,1] with the same item features. Which item has greatest cosine similarity? Attempt this before opening the answer, then run a small check and explain the result's scope.

<details><summary><strong>Optional hint</strong></summary>

Write the eligible item identities and the observed outcomes first. Count only the denominator declared by the requested metric.
</details>

[Worked answer](solutions/22.2.md) · [Fresh retry](practice/22.2.md)

You are ready when your result agrees and your interpretation respects the candidate, time and exposure boundaries. If you got stuck, revisit the figure and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-22-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A popularity count can rank frequently seen options. Success conditional on exposure is a separate quantity with a different denominator.

**Check your understanding.** How can popularity and success after exposure favor different options?

**Try it.** A new item has no interaction history but has descriptive features. Which baseline can still compare it with liked items?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-22-2)

**You’re ready to continue when you can choose a recommendation baseline for an item with no interaction history** on the closing exercise and explain how you checked your answer.

**Next unit.** [22.3 · Deep Learning for Recommendations](../03-deep-learning-for-recommendations/README.md#inspect-a-two-tower-retrieval-score). There you will rank two items using a learned user vector and item vectors.

<!-- learning-navigation: start 22.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 22 · 3 of 9 in this chapter**
> 📍 Course step 377 of 579 · Current lesson 22.2
>
> **[Next → 22.3 Inspect a two-tower retrieval score](../03-deep-learning-for-recommendations/README.md#inspect-a-two-tower-retrieval-score)**
>
> [← Previous · 22.1 Distinguish a missing interaction from a rejection](../01-fundamentals/README.md#distinguish-a-missing-interaction-from-a-rejection)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-22-2)
> 🔎 [Open full-size figure](../../assets/figures/22-recommender-systems/02-classical-approaches/figures/22.2.png)

<!-- learning-navigation: end 22.2 bottom -->
