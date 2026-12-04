<!-- node-id: 17.2.5; role: section -->
# Combine fairness evidence with recourse

**By the end of this unit, you can test whether a person can trace and challenge a specific decision.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [17 Responsible AI: Fairness, Privacy, and Security](../README.md#responsible-ai-fairness-privacy-and-security) → [17.2 Fairness and Bias](README.md#compare-harms-using-an-explicit-decision-policy) → 17.2.5 Audit Fairness and Document Recourse

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [17.2 · Fairness and Bias](README.md#compare-harms-using-an-explicit-decision-policy) introduces how to define the group, outcome and denominator before interpreting a fairness difference.

**Before you start.** A selection rate divides selected people or cases by the eligible people or cases in a group. A true-positive rate uses only actual positives. [Revisit 15.1 · Classification Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/README.md#classification-metrics).

<!-- unit-reading-map -->

**In this unit**

[1. Combine fairness evidence with recourse](#lesson-17-2-5-part-1) · [2. Work it out · Test whether a person can trace and challenge a specific decision](#lesson-17-2-5-part-2) · [3. Model and app · Which historical input could a customer correct but not change retroactively?](#lesson-17-2-5-part-3) · [Practice and answers](#lesson-17-2-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 17.2.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 8 of 11 in this chapter**
> 📍 Course step 313 of 579 · Current lesson 17.2.5
>
> **[Next → 17.3 State the privacy mechanism and threat model](../03-privacy/README.md#state-the-privacy-mechanism-and-threat-model)**
>
> [← Previous · 17.2.4 Audit intersections and uncertainty](04-audit-intersections-and-uncertainty.md#audit-intersections-and-uncertainty)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-2-5)

<!-- learning-navigation: end 17.2.5 top -->

</details>

<a id="lesson-17-2-5-part-1"></a>

<p class="lesson-band"><strong>Section 17.2.5 / Steps 1–3 · Combine fairness evidence with recourse</strong></p>

<a id="lesson-17-2-5-step-1"></a>

## 1. Introduction: build intuition

Take one disputed event ID and try to recover the decision, reviewer and correction path. Can the person challenge the inputs and decision?

A person cannot change a historical contact count after the fact.

<a id="lesson-17-2-5-step-2"></a>

## 2. What it is and why it matters

Document groups,denominators,label coverage,uncertainty and the policy's intended use. Keep case-level review access restricted. A model card should state excluded populations,known gaps,performance date and who maintains the system. Explain how people can correct a mistaken input and obtain a human review with authority.

Selected-only labels can hide false negatives among people never offered a service. Pending labels differ from permanently unobserved outcomes. A small-group metric can expose individuals, so use appropriate reporting controls while retaining an internal accountable audit. A reporting threshold is a disclosure policy and does not establish a privacy guarantee.

**In the shared project.** A policy maps a score to an action. A harm is an adverse consequence of an action or error. To evaluate harm across groups, specify whose decisions are counted and which outcomes are observable.

<a id="lesson-17-2-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Declare the group and the decision before comparing rates. Different denominators answer different fairness questions.

Evaluate whether a person can obtain a meaningful correction as well as whether metrics differ between groups.

<a id="lesson-17-2-5-part-2"></a>

<p class="lesson-band"><strong>Section 17.2.5 / Steps 4–5 · Work it out · Test whether a person can trace and challenge a specific decision</strong></p>

<a id="lesson-17-2-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

The same customer appears twice with equal inputs and different outcomes. The event IDs distinguish the opportunities.

![Two events share inputs and have different outcomes](../../assets/figures/pre-call/two-calls.png)

*Two events share inputs and have different outcomes.*

**Miniature example.**

![Known3,pending2,unobserved15. Coverage3/20. Correction path documented. Human review owner named.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-17-2-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Take one disputed event ID and try to recover the decision, reviewer and correction path. Use this case to test whether a person can trace and challenge a specific decision.

**Worked reasoning.** A visible review button alone does not demonstrate that the process works.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 17.2.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>audit</code> | <code>{&#x27;known&#x27;: 3, &#x27;pending&#x27;: 2, &#x27;unobserved&#x27;: 15}</code> |
| Line 3 · <code>case</code> | <code>{&#x27;input_correction&#x27;: &#x27;available&#x27;, &#x27;review_owner&#x27;: &#x27;human-review-team&#x27;}</code> |
| Terminal · final line | <code>available True</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.2.5.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/02-fairness/examples/17.2.5.py`.

```python
audit = {"known": 3,"pending": 2,"unobserved": 15}
print("coverage", audit["known"], "/", sum(audit.values()))
case = {"input_correction":"available","review_owner":"human-review-team"}
print(case["input_correction"],bool(case["review_owner"]))
```

Expected output

```text
coverage 3 / 20
available True
```

**Read the result.** Only three of twenty cases have the relevant evidence. A documented way to request a correction is a separate condition. Its availability cannot fill in the seventeen missing outcomes.

<details markdown="1"><summary>Shared project comparison · identity</summary>

**Hand check on the call records.** Compare the two dates and event IDs before removing anything. Preserve both opportunities, keep them together in the split, and score both from their identical inputs.

From the course folder run `python projects/pre-call/course_cases.py identity`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (identity)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `observed_outcomes` = `[0, 1]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    for row in train[2:4]:
        print(row["call_id"], row["customer_id"], row["prior_contacts"],
              row["channel"], row["subscribed_within_7d"])

</details>

<a id="lesson-17-2-5-part-3"></a>

<p class="lesson-band"><strong>Section 17.2.5 / Steps 6–7 · Model and app · Which historical input could a customer correct but not change retroactively?</strong></p>

<a id="lesson-17-2-5-step-6"></a>

## 6. Show how to apply the concept to a model

A person cannot change a historical contact count after the fact. Separate a possible data correction from actionable recourse.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-17-2-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Separate a possible data correction from actionable recourse.

Two users can send the same model inputs for separate events. Their identical scores remain valid responses even if their later answers differ.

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

<a id="quiz-17-2-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> One pending outcome arrives. Update coverage and explain whether this establishes overall miss rate. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.2.5.md) · [Fresh retry](practice/17.2.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-17-2-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A person cannot change a historical contact count after the fact. Separate a possible data correction from actionable recourse.

**Check your understanding.** Which historical input could a customer correct but not change retroactively?

**Try it.** A review button exists, but only three of twenty disputed events can be linked to the original decision. What aspect of recourse can you measure?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-17-2-5)

**You’re ready to continue when you can test whether a person can trace and challenge a specific decision** on the closing exercise and explain how you checked your answer.

**Next unit.** [17.3 · Privacy](../03-privacy/README.md#state-the-privacy-mechanism-and-threat-model). There you will identify what must be accounted for across repeated releases of protected statistics.

<!-- learning-navigation: start 17.2.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 8 of 11 in this chapter**
> 📍 Course step 313 of 579 · Current lesson 17.2.5
>
> **[Next → 17.3 State the privacy mechanism and threat model](../03-privacy/README.md#state-the-privacy-mechanism-and-threat-model)**
>
> [← Previous · 17.2.4 Audit intersections and uncertainty](04-audit-intersections-and-uncertainty.md#audit-intersections-and-uncertainty)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-2-5)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.5.png)

<!-- learning-navigation: end 17.2.5 bottom -->
