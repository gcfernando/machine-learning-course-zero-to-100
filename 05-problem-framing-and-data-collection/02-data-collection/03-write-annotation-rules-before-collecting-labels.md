<!-- node-id: 5.2.3; role: section -->
# Write annotation rules before collecting labels

**By the end of this unit, you can apply one written outcome definition consistently when assigning labels.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [5 Problem Framing and Data Collection](../README.md#problem-framing-and-data-collection) → [5.2 Data Collection](README.md#collect-data-for-a-declared-observation) → 5.2.3 Data Labeling and Annotation

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [5.2 · Data Collection](README.md#collect-data-for-a-declared-observation) introduces how to collect one row per opportunity with enough information to trace its source.

**Before you start.** The decision time is the moment an operator must act. Inputs must be available by that time, even when the answer comes much later. [Revisit 4.5 · The Machine Learning Lifecycle](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow).

<!-- unit-reading-map -->

**In this unit**

[1. Write annotation rules before collecting labels](#lesson-5-2-3-part-1) · [2. Work it out · Apply one written outcome definition consistently when assigning labels](#lesson-5-2-3-part-2) · [3. Model and app · May a pending subscription outcome be annotated as no?](#lesson-5-2-3-part-3) · [Practice and answers](#lesson-5-2-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 5.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 11 of 16 in this chapter**
> 📍 Course step 87 of 579 · Current lesson 5.2.3
>
> **[Next → 5.2.4 Audit quality beyond missing cells](04-audit-quality-beyond-missing-cells.md#audit-quality-beyond-missing-cells)**
>
> [← Previous · 5.2.2 Keep version, metadata and lineage](02-keep-version-metadata-and-lineage.md#keep-version-metadata-and-lineage)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-2-3)

<!-- learning-navigation: end 5.2.3 top -->

</details>

<a id="lesson-5-2-3-part-1"></a>

<p class="lesson-band"><strong>Section 5.2.3 / Steps 1–3 · Write annotation rules before collecting labels</strong></p>

<a id="lesson-5-2-3-step-1"></a>

## 1. Introduction: build intuition

A subscription occurs after the agreed seven-day window. Would two reviewers give the same answer?

Before labeling, define yes, no and the conditions under which an answer is still unknown.

<a id="lesson-5-2-3-step-2"></a>

## 2. What it is and why it matters

A label guide for our orders says late means delivered more than one day after the promise. It also says how to treat missing deliveries, cancellations and ambiguous scans. Ask reviewers to label independently, then compare and adjudicate disagreements against source evidence. Agreement can be high while both reviewers use the wrong definition.

Experts supply domain judgments; crowdsourcing scales simpler tasks; programmatic labeling uses rules that can conflict; model assistance can accelerate review while introducing anchoring. Cohen's kappa adjusts two-reviewer agreement for marginal label frequencies; Fleiss' kappa generalizes a related idea to multiple raters. Undefined chance-agreement denominators need explicit reporting. Active learning chooses informative unlabeled cases but changes the reviewed population. Synthetic and augmented examples need provenance and a check that their labels remain valid.

**In the shared project.** The observation is one contact opportunity. The prediction time is the moment a decision must be made. A data contract describes exactly which facts can be used then, their units and what counts as an answer.

<a id="lesson-5-2-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the decision and time window to choose data. A field that describes the later outcome can be useful for evaluation and still be unsuitable as input.

Write annotation rules before independent reviewers label ambiguous cases. Revise and version the rules when their interpretations diverge.

<a id="lesson-5-2-3-part-2"></a>

<p class="lesson-band"><strong>Section 5.2.3 / Steps 4–5 · Work it out · Apply one written outcome definition consistently when assigning labels</strong></p>

<a id="lesson-5-2-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

One customer contributes a first and a second opportunity. Hiding an outcome for practice must leave it distinct from a recorded zero.

**Miniature example.**

![Reviewer A: 0,0,1,1. Reviewer B: 0,1,1,1. Agree on 3 of 4. Adjudicate item 2 from source.](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-5-2-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A subscription occurs after the agreed seven-day window. Use this case to apply one written outcome definition consistently when assigning labels.

**Worked reasoning.** Consult the written window rule before assigning a value. Record unresolved disagreements separately.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 5.2.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>rater_a</code> | <code>[0, 0, 1, 1]</code> |
| Line 3 · <code>rater_b</code> | <code>[0, 1, 1, 1]</code> |
| Terminal · final line | <code>0.5</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.2.3.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/02-data-collection/examples/5.2.3.py`.

```python
from sklearn.metrics import cohen_kappa_score
rater_a = [0, 0, 1, 1]
rater_b = [0, 1, 1, 1]
print(sum(a == b for a,b in zip(rater_a,rater_b)), "of", len(rater_a))
print(round(cohen_kappa_score(rater_a, rater_b), 6))
```

Expected output

```text
3 of 4
0.5
```

**Read the result.** The raters agree on three of four labels, or 75%. Their chance-adjusted agreement is 0.5. That second number accounts for how often each rater chooses each class.

<details markdown="1"><summary>Shared project comparison · labels</summary>

**Hand check on the call records.** For this constructed experiment reveal the first of each customer's two labels. This leaves 48 visible and 48 hidden labels, with all 96 input rows still present. Fourteen of the visible outcomes are positive.

From the course folder run `python projects/pre-call/course_cases.py labels`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (labels)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `visible_labels` = `48`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    visible = [r for r in train if r["call_id"].endswith("-0")]
    print(len(visible), len(train) - len(visible))
    print(sum(r["subscribed_within_7d"] for r in visible))

</details>

<a id="lesson-5-2-3-part-3"></a>

<p class="lesson-band"><strong>Section 5.2.3 / Steps 6–7 · Model and app · May a pending subscription outcome be annotated as no?</strong></p>

<a id="lesson-5-2-3-step-6"></a>

## 6. Show how to apply the concept to a model

Only a completed observation window with an available label can establish no. Missing evidence is a separate state.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-5-2-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Before labeling, define yes, no and the conditions under which an answer is still unknown.

The form accepts predictors only. The actual seven-day outcome is recorded later and cannot be supplied as a substitute for an input.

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

<a id="quiz-5-2-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change rater B to [0,0,1,1]. Compute observed agreement and kappa, then name one reason the labels could still be invalid. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.2.3.md) · [Fresh retry](practice/5.2.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-5-2-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Before labeling, define yes, no and the conditions under which an answer is still unknown.

**Check your understanding.** May a pending subscription outcome be annotated as no?

**Try it.** Two annotators disagree whether a subscription after the window counts. What should happen before using that label?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-5-2-3)

**You’re ready to continue when you can apply one written outcome definition consistently when assigning labels** on the closing exercise and explain how you checked your answer.

**Next unit.** [5.2.4 · Data Quality Dimensions](04-audit-quality-beyond-missing-cells.md#audit-quality-beyond-missing-cells). There you will distinguish a missing, invalid or duplicated value when checking quality.

<!-- learning-navigation: start 5.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 11 of 16 in this chapter**
> 📍 Course step 87 of 579 · Current lesson 5.2.3
>
> **[Next → 5.2.4 Audit quality beyond missing cells](04-audit-quality-beyond-missing-cells.md#audit-quality-beyond-missing-cells)**
>
> [← Previous · 5.2.2 Keep version, metadata and lineage](02-keep-version-metadata-and-lineage.md#keep-version-metadata-and-lineage)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-2-3)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.3.png)

<!-- learning-navigation: end 5.2.3 bottom -->
