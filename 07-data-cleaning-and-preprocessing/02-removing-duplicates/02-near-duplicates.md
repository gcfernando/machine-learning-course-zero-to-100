<!-- node-id: 7.2.2; role: section -->
# Use a similarity match as a review candidate

**By the end of this unit, you can investigate a possible near-duplicate before combining records.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.2 Removing Duplicates](README.md#define-one-observation-before-deduplicating) → 7.2.2 Near-Duplicates

**Build on the parent lesson.** [7.2 · Removing Duplicates](README.md#define-one-observation-before-deduplicating) introduces how to decide whether two similar records represent one event or two.

**Before you start.** A cleaning rule checks what a value means. A learned replacement is a number calculated from accepted training values. [Revisit 6.2 · Understanding Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it).

<!-- unit-reading-map -->

**In this unit**

[1. Use a similarity match as a review candidate](#lesson-7-2-2-part-1) · [2. Work it out · Investigate a possible near-duplicate before combining records](#lesson-7-2-2-part-2) · [3. Model and app · Can shared channel and count justify merging two calls?](#lesson-7-2-2-part-3) · [Practice and answers](#lesson-7-2-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 12 of 33 in this chapter**
> 📍 Course step 114 of 579 · Current lesson 7.2.2
>
> **[Next → 7.3 Normalize units before comparing values](../03-fixing-inconsistent-data/README.md#normalize-units-before-comparing-values)**
>
> [← Previous · 7.2.1 Prove replay safety](01-exact-duplicates.md#prove-replay-safety)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-2-2)

<!-- learning-navigation: end 7.2.2 top -->

</details>

<a id="lesson-7-2-2-part-1"></a>

<p class="lesson-band"><strong>Section 7.2.2 / Steps 1–3 · Use a similarity match as a review candidate</strong></p>

<a id="lesson-7-2-2-step-1"></a>

## 1. Introduction: build intuition

Two calls have similar timestamps and the same channel but different IDs. Can shared channel and count justify merging two calls?

Use near matches as candidates for human review when identities are uncertain.

<a id="lesson-7-2-2-step-2"></a>

## 2. What it is and why it matters

North Dock and north  dock differ only in case and spaces. Normalizing both gives one candidate. North Docks is another plausible name and may belong to another depot. Fuzzy matching, text signatures and image embeddings generate candidates; approval should use additional identifiers. Keep related entities within the intended data partition.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-2-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Apply fixed domain checks as soon as the field is understood. Learn numerical replacements from the training records after splitting.

Use approximate matching to prioritize review where exact keys are imperfect. Require evidence before merging records.

<a id="lesson-7-2-2-part-2"></a>

<p class="lesson-band"><strong>Section 7.2.2 / Steps 4–5 · Work it out · Investigate a possible near-duplicate before combining records</strong></p>

<a id="lesson-7-2-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Searching for a customer gives two matching events. A particular event has one call ID.

<a id="lesson-7-2-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two calls have similar timestamps and the same channel but different IDs. Use this case to investigate a possible near-duplicate before combining records.

**Worked reasoning.** Similarity makes a review worthwhile. It does not by itself establish identity.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.2.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>names</code> | <code>[&#x27;North Dock&#x27;, &#x27;north  dock&#x27;, &#x27;North Docks&#x27;]</code> |
| Terminal · final line | <code>[&#x27;north dock&#x27;, &#x27;north dock&#x27;, &#x27;north docks&#x27;]</code> |

</details>

**Run the miniature calculation.**

![North Dock; north  dock; North Docks](../../assets/figures/07-data-cleaning-and-preprocessing/02-removing-duplicates/figures/7-2-2.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/02-removing-duplicates/examples/7-2-2.py`. [Open the script](examples/7-2-2.py).

```python
names = ['North Dock','north  dock','North Docks']
print([' '.join(x.casefold().split()) for x in names])
```

Expected output

```text
['north dock', 'north dock', 'north docks']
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

<a id="lesson-7-2-2-part-3"></a>

<p class="lesson-band"><strong>Section 7.2.2 / Steps 6–7 · Model and app · Can shared channel and count justify merging two calls?</strong></p>

<a id="lesson-7-2-2-step-6"></a>

## 6. Show how to apply the concept to a model

They cannot. Exact model inputs can coincide for distinct opportunities; check the event IDs and evidence.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-2-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Use near matches as candidates for human review when identities are uncertain.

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

<a id="quiz-7-2-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Two source rows normalize to river lane but have different postal codes. What would you compare before linking?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-2-2.md) · [Fresh retry](practice/7-2-2.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-7-2-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Use near matches as candidates for human review when identities are uncertain.

**Check your understanding.** Can shared channel and count justify merging two calls?

**Try it.** Two call IDs differ by one character and have identical inputs. What should a fuzzy match trigger?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-2-2)

**You’re ready to continue when you can investigate a possible near-duplicate before combining records** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.3 · Fixing Inconsistent Data](../03-fixing-inconsistent-data/README.md#normalize-units-before-comparing-values). There you will standardize representations without changing what the original values mean.

<!-- learning-navigation: start 7.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 12 of 33 in this chapter**
> 📍 Course step 114 of 579 · Current lesson 7.2.2
>
> **[Next → 7.3 Normalize units before comparing values](../03-fixing-inconsistent-data/README.md#normalize-units-before-comparing-values)**
>
> [← Previous · 7.2.1 Prove replay safety](01-exact-duplicates.md#prove-replay-safety)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-2-2)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/02-removing-duplicates/figures/7-2-2.png)

<!-- learning-navigation: end 7.2.2 bottom -->
