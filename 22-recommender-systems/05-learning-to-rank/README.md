<!-- node-id: 22.5; role: topic -->
# State whether the objective scores items or orders

**By the end of this unit, you can choose a ranking measure that reflects the position of relevant recommendations.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [22 Recommender Systems](../README.md#recommender-systems) → 22.5 Learning to Rank

**Before you begin.** [9.3.2 · Respect group and time structure](../../09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/02-respect-group-and-time-structure.md#respect-group-and-time-structure) · [15.1.1 · Confusion-Matrix-Based Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics) · [18.5.2 · Mask future positions before attention](../../18-deep-learning/05-sequence-models/02-mask-future-positions-before-attention.md#mask-future-positions-before-attention)

**Build on the parent lesson.** [22 · Recommender Systems](../README.md#recommender-systems) introduces how to distinguish no recorded interaction from a recorded rejection.

**Before you start.** Exposure means the user had an opportunity to see an item. A recommendation ranks or selects items for such opportunities. [Revisit 15.1 · Classification Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/README.md#classification-metrics).

<!-- unit-reading-map -->

**In this unit**

[1. State whether the objective scores items or orders](#lesson-22-5-part-1) · [2. Work it out · Choose a ranking measure that reflects the position of relevant recommendations](#lesson-22-5-part-2) · [3. Model and app · How does scoring an individual opportunity differ from scoring an ordering?](#lesson-22-5-part-3) · [Practice and answers](#lesson-22-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 22.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 22 · 6 of 9 in this chapter**
> 📍 Course step 380 of 579 · Current lesson 22.5
>
> **[Next → 22.6 Read a ranking metric with its denominator](../06-evaluation/README.md#read-a-ranking-metric-with-its-denominator)**
>
> [← Previous · 22.4 Measure what candidate generation leaves out](../04-candidate-retrieval-and-vector-search/README.md#measure-what-candidate-generation-leaves-out)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-22-5)

<!-- learning-navigation: end 22.5 top -->

</details>

<a id="lesson-22-5-part-1"></a>

<p class="lesson-band"><strong>Topic 22.5 / Steps 1–3 · State whether the objective scores items or orders</strong></p>

<a id="lesson-22-5-step-1"></a>

## 1. Introduction: build intuition

Two lists contain one relevant item each. How does scoring an individual opportunity differ from scoring an ordering?

A probability estimate for one call is a pointwise score.

<a id="lesson-22-5-step-2"></a>

## 2. What it is and why it matters

What does the next recommendation depend on, and which of its outcomes can be checked? Read the [chapter event contract](../README.md) first.

Pointwise losses fit per-item outcomes. Pairwise losses favor a preferred item over another. Listwise procedures use list structure or metric-related effects. LambdaMART is a boosted-tree ranking approach using gradient weighting related to ranking improvements. Its training groups must match query/user contexts. Pair construction and negative sampling from exposure logs can introduce bias if unexposed items are treated as observed negatives.

**In the shared project.** A recommender scores or orders candidate items for a user. An exposure means an item was shown. A missing interaction may mean the user never saw it.

<a id="lesson-22-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Evaluate recommendations against what was available and shown. A missing interaction alone cannot establish dislike.

Choose a score for individual items or an objective for their ordered list according to the product decision.

<a id="lesson-22-5-part-2"></a>

<p class="lesson-band"><strong>Topic 22.5 / Steps 4–5 · Work it out · Choose a ranking measure that reflects the position of relevant recommendations</strong></p>

<a id="lesson-22-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-3-00-0 | blank | phone | 0 |
| call-3-00-1 | blank | phone | 1 |
| call-3-01-0 | 1 | email | 0 |

These are later evaluation opportunities. A contact recommendation can be followed by either outcome.

**Miniature example.**

![State whether the objective scores items or orders. Each label names a score or count and its value is printed beside the bar.](../../assets/figures/22-recommender-systems/05-learning-to-rank/figures/22.5.png)

Read the printed quantities with the denominator and candidate set stated above. A similarity, a count, a probability and a relevance metric measure different things. A higher numerical mark does not make those quantities interchangeable.

<a id="lesson-22-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two lists contain one relevant item each. Use this case to choose a ranking measure that reflects the position of relevant recommendations.

**Worked reasoning.** Putting it first versus tenth can matter to the user. An item-level click score alone does not evaluate that ordering.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 22.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>score_difference</code> | <code>[2, -2]</code> |
| Line 3 · <code>values</code> | <code>[0.126928, 2.12693]</code> |
| Terminal · final line | <code>[0.126928, 2.126928]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 22-recommender-systems/05-learning-to-rank/examples/22.5.py`. The [complete program](examples/22.5.py) also writes the displayed figure.

```python
from math import log,exp
score_difference=[2.,-2.]
values=[log(1+exp(-d)) for d in score_difference]
labels=['Relevant item ahead by two','Relevant item behind by two']
print([round(float(v),6) for v in values])
```

Expected output

```text
[0.126928, 2.126928]
```

The list preserves ranking order. A set keeps distinct item identities; an intersection counts which identities appear in both sets. The minus score in a sorting key puts larger scores first, followed by item ID for deterministic ties. A missing import means this environment needs the chapter's listed packages. Preserve identifiers, availability cutoffs and observed-feedback masks when adapting this calculation.

<details markdown="1"><summary>Shared project comparison · policy</summary>

**Hand check on the call records.** At cutoff 0.1 all 96 final calls are marked for contact. The 29 subscriptions earn 29 × 5 points and 67 non-subscriptions cost 67 × 2. The total is 145 − 134 = 11 points.

From the course folder run `python projects/pre-call/course_cases.py policy`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (policy)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `marked_for_contact` = `96`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    counts = run(["policy"])["policy"]["model"]["confusion"]
    print(5 * counts["tp"] - 2 * counts["fp"])

</details>

<a id="lesson-22-5-part-3"></a>

<p class="lesson-band"><strong>Topic 22.5 / Steps 6–7 · Model and app · How does scoring an individual opportunity differ from scoring an ordering?</strong></p>

<a id="lesson-22-5-step-6"></a>

## 6. Show how to apply the concept to a model

A probability estimate for one call is a pointwise score. Comparing two entire lists requires an objective defined over ordering.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-22-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Comparing two entire lists requires an objective defined over ordering.

Read both response fields. The contact flag determines the action wording; the numerical probability supplies the percentage.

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

<a id="quiz-22-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Calculate the pairwise logistic loss for differences one and minus one. Attempt this before opening the answer, then run a small check and explain the result's scope.

<details><summary><strong>Optional hint</strong></summary>

Write the eligible item identities and the observed outcomes first. Count only the denominator declared by the requested metric.
</details>

[Worked answer](solutions/22.5.md) · [Fresh retry](practice/22.5.md)

You are ready when your result agrees and your interpretation respects the candidate, time and exposure boundaries. If you got stuck, revisit the figure and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-22-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A probability estimate for one call is a pointwise score. Comparing two entire lists requires an objective defined over ordering.

**Check your understanding.** How does scoring an individual opportunity differ from scoring an ordering?

**Try it.** A score predicts whether one item is clicked. Is that enough to evaluate the usefulness of a whole ordered list?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-22-5)

**You’re ready to continue when you can choose a ranking measure that reflects the position of relevant recommendations** on the closing exercise and explain how you checked your answer.

**Next unit.** [22.6 · Evaluation](../06-evaluation/README.md#read-a-ranking-metric-with-its-denominator). There you will calculate precision and recall at a declared recommendation cutoff.

<!-- learning-navigation: start 22.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 22 · 6 of 9 in this chapter**
> 📍 Course step 380 of 579 · Current lesson 22.5
>
> **[Next → 22.6 Read a ranking metric with its denominator](../06-evaluation/README.md#read-a-ranking-metric-with-its-denominator)**
>
> [← Previous · 22.4 Measure what candidate generation leaves out](../04-candidate-retrieval-and-vector-search/README.md#measure-what-candidate-generation-leaves-out)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-22-5)
> 🔎 [Open full-size figure](../../assets/figures/22-recommender-systems/05-learning-to-rank/figures/22.5.png)

<!-- learning-navigation: end 22.5 bottom -->
