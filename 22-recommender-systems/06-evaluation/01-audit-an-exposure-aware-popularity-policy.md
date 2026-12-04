<!-- node-id: 22.6.1; role: section -->
# Audit an exposure-aware popularity policy

**By the end of this unit, you can compare item popularity using both clicks and exposure.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [22 Recommender Systems](../README.md#recommender-systems) → [22.6 Evaluation](README.md#read-a-ranking-metric-with-its-denominator) → 22.6.1 Evaluate an Exposure-Aware Ranking Policy

**Before you begin.** [9.3.2 · Respect group and time structure](../../09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/02-respect-group-and-time-structure.md#respect-group-and-time-structure) · [15.1.1 · Confusion-Matrix-Based Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics) · [18.5.2 · Mask future positions before attention](../../18-deep-learning/05-sequence-models/02-mask-future-positions-before-attention.md#mask-future-positions-before-attention)

**Build on the parent lesson.** [22.6 · Evaluation](README.md#read-a-ranking-metric-with-its-denominator) introduces how to calculate precision and recall at a declared recommendation cutoff.

**Before you start.** Exposure means the user had an opportunity to see an item. A recommendation ranks or selects items for such opportunities. [Revisit 15.1 · Classification Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/README.md#classification-metrics).

<!-- unit-reading-map -->

**In this unit**

[1. Audit an exposure-aware popularity policy](#lesson-22-6-1-part-1) · [2. Work it out · Compare item popularity using both clicks and exposure](#lesson-22-6-1-part-2) · [3. Model and app · Why inspect exposures alongside totals in a popularity audit?](#lesson-22-6-1-part-3) · [Practice and answers](#lesson-22-6-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 22.6.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 22 · 8 of 9 in this chapter**
> 📍 Course step 382 of 579 · Current lesson 22.6.1
>
> **[Next → 22.7 Declare an exploration probability](../07-advanced-topics-optional/README.md#declare-an-exploration-probability)**
>
> [← Previous · 22.6 Read a ranking metric with its denominator](README.md#read-a-ranking-metric-with-its-denominator)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-22-6-1)

<!-- learning-navigation: end 22.6.1 top -->

</details>

<a id="lesson-22-6-1-part-1"></a>

<p class="lesson-band"><strong>Section 22.6.1 / Steps 1–3 · Audit an exposure-aware popularity policy</strong></p>

<a id="lesson-22-6-1-step-1"></a>

## 1. Introduction: build intuition

An item with eight clicks in eighty displays has a lower click rate than one with four clicks in ten displays, even though it has more total clicks. Why inspect exposures alongside totals in a popularity audit?

Count exposure to each channel before treating raw subscription totals as a popularity policy's performance.

<a id="lesson-22-6-1-step-2"></a>

## 2. What it is and why it matters

What does the next recommendation depend on, and which of its outcomes can be checked? Read the [chapter event contract](../README.md) first.

Fit popularity only on events before day five. At day eight, evaluate fixed eligible, fully labeled exposed pairs for three users. U1 has seen A and B, so only C and E are eligible in its audited pair. U5 is a cold-start user with candidates A and C. U2 has seen A and C, so its audited pair is B and E. E is a new item available from day six. D is unavailable at the prediction cutoff and is excluded. No sampled negative is added. Relevance here is conditional on the logged exposure pairs. Missing outcomes outside those pairs remain unknown.

**In the shared project.** A recommender scores or orders candidate items for a user. An exposure means an item was shown. A missing interaction may mean the user never saw it.

<a id="lesson-22-6-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Evaluate recommendations against what was available and shown. A missing interaction alone cannot establish dislike.

Compare popularity under comparable exposure, especially when position changes the chance of interaction.

<a id="lesson-22-6-1-part-2"></a>

<p class="lesson-band"><strong>Section 22.6.1 / Steps 4–5 · Work it out · Compare item popularity using both clicks and exposure</strong></p>

<a id="lesson-22-6-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Filtering to email leaves two events here, with different outcomes. Filtering to subscriptions leaves one phone and one email event.

**Miniature example.**

![Audit an exposure-aware popularity policy. Each label names a score or count and its value is printed beside the bar.](../../assets/figures/22-recommender-systems/06-evaluation/figures/22.6.1.png)

Read the printed quantities with the denominator and candidate set stated above. A similarity, a count, a probability and a relevance metric measure different things. A higher numerical mark does not make those quantities interchangeable.

<a id="lesson-22-6-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Which has the larger click rate, eight clicks in eighty displays or four clicks in ten displays?

**Worked reasoning.** Eight divided by eighty gives 10%, while four divided by ten gives 40%. Total clicks alone reverse that comparison.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 22.6.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>training</code> | <code>[&#x27;A&#x27;, &#x27;B&#x27;, &#x27;A&#x27;, &#x27;C&#x27;, &#x27;B&#x27;]</code> |
| Line 4 · <code>candidates</code> | <code>{&#x27;U1&#x27;: [&#x27;C&#x27;, &#x27;E&#x27;], &#x27;U5&#x27;: [&#x27;A&#x27;, &#x27;C&#x27;], &#x27;U2&#x27;: [&#x27;B&#x27;, &#x27;E&#x27;]}</code> |
| Line 10 · <code>values</code> | <code>[0.666667]</code> |
| Terminal · final line | <code>[0.666667]</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 22-recommender-systems/06-evaluation/examples/22.6.1.py`. The [complete program](examples/22.6.1.py) also writes the displayed figure.

```python
from collections import Counter
training=['A','B','A','C','B']
popularity=Counter(training)
candidates={'U1':['C','E'],'U5':['A','C'],'U2':['B','E']}
relevant={'U1':{'E'},'U5':{'A'},'U2':{'B'}}
ranked={user:sorted(items,key=lambda item:(-popularity[item],item)) for user,items in candidates.items()}
hits={user:int(items[0] in relevant[user]) for user,items in ranked.items()}
print('frozen rankings',ranked)
print('cold-start user U5 hit',hits['U5'],'cold-start item E first',ranked['U1'][0]=='E')
values=[sum(hits.values())/len(hits)]
labels=['Hit@1 across three audited exposure pairs']
print([round(float(v),6) for v in values])
```

Expected output

```text
frozen rankings {'U1': ['C', 'E'], 'U5': ['A', 'C'], 'U2': ['B', 'E']}
cold-start user U5 hit 1 cold-start item E first False
[0.666667]
```

The list preserves ranking order. A set keeps distinct item identities; an intersection counts which identities appear in both sets. The minus score in a sorting key puts larger scores first, followed by item ID for deterministic ties. A missing import means this environment needs the chapter's listed packages. Preserve identifiers, availability cutoffs and observed-feedback masks when adapting this calculation.

<details markdown="1"><summary>Shared project comparison · conditional</summary>

**Hand check on the call records.** In the entire training group, 15 of 48 emails led to a subscription. The fraction is 15/48 = 0.3125. Among all 28 subscriptions, the fraction from email is 15/28 ≈ 0.536.

From the course folder run `python projects/pre-call/course_cases.py conditional`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (conditional)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `positive_given_email` = `0.3125`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    email = [r for r in train if r["channel"] == "email"]
    positive = [r for r in train if r["subscribed_within_7d"] == 1]
    both = sum(r["subscribed_within_7d"] for r in email)
    print(both / len(email), both / len(positive))

</details>

<a id="lesson-22-6-1-part-3"></a>

<p class="lesson-band"><strong>Section 22.6.1 / Steps 6–7 · Model and app · Why inspect exposures alongside totals in a popularity audit?</strong></p>

<a id="lesson-22-6-1-step-6"></a>

## 6. Show how to apply the concept to a model

Count exposure to each channel before treating raw subscription totals as a popularity policy's performance.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-22-6-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Count exposure to each channel before treating raw subscription totals as a popularity policy's performance.

Selecting email changes a model input. The answer is the estimate for this count and channel, not the fraction of subscribers who happened to use email.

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

<a id="quiz-22-6-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Keep the frozen popularity and candidate sets. If U1 instead has relevant item C, compute the new conditional hit@1. Explain what this cannot tell you about unexposed items. Attempt this before opening the answer, then run a small check and explain the result's scope.

<details><summary><strong>Optional hint</strong></summary>

Write the eligible item identities and the observed outcomes first. Count only the denominator declared by the requested metric.
</details>

[Worked answer](solutions/22.6.1.md) · [Fresh retry](practice/22.6.1.md)

You are ready when your result agrees and your interpretation respects the candidate, time and exposure boundaries. If you got stuck, revisit the figure and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-22-6-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Count exposure to each channel before treating raw subscription totals as a popularity policy's performance.

**Check your understanding.** Why inspect exposures alongside totals in a popularity audit?

**Try it.** Item A has 20 clicks from 100 displays and B has 10 clicks from 20 displays. Which wins on clicks and on clicks per display?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-22-6-1)

**You’re ready to continue when you can compare item popularity using both clicks and exposure** on the closing exercise and explain how you checked your answer.

**Next unit.** [22.7 · Advanced Topics (Optional)](../07-advanced-topics-optional/README.md#declare-an-exploration-probability). There you will identify when historical display choices prevent an offline policy comparison.

<!-- learning-navigation: start 22.6.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 22 · 8 of 9 in this chapter**
> 📍 Course step 382 of 579 · Current lesson 22.6.1
>
> **[Next → 22.7 Declare an exploration probability](../07-advanced-topics-optional/README.md#declare-an-exploration-probability)**
>
> [← Previous · 22.6 Read a ranking metric with its denominator](README.md#read-a-ranking-metric-with-its-denominator)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-22) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-22-6-1)
> 🔎 [Open full-size figure](../../assets/figures/22-recommender-systems/06-evaluation/figures/22.6.1.png)

<!-- learning-navigation: end 22.6.1 bottom -->
