<!-- node-id: 5.2.7; role: section -->
# Audit label validity and acquisition coverage

**By the end of this unit, you can check label quality by examining disagreements against the written rule.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [5 Problem Framing and Data Collection](../README.md#problem-framing-and-data-collection) → [5.2 Data Collection](README.md#collect-data-for-a-declared-observation) → 5.2.7 Audit Labels and Annotation Quality

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [5.2 · Data Collection](README.md#collect-data-for-a-declared-observation) introduces how to collect one row per opportunity with enough information to trace its source.

**Before you start.** The decision time is the moment an operator must act. Inputs must be available by that time, even when the answer comes much later. [Revisit 4.5 · The Machine Learning Lifecycle](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow).

<!-- unit-reading-map -->

**In this unit**

[1. Audit label validity and acquisition coverage](#lesson-5-2-7-part-1) · [2. Work it out · Check label quality by examining disagreements against the written rule](#lesson-5-2-7-part-2) · [3. Model and app · If only first opportunities are labeled in the masking exercise, which population is unseen?](#lesson-5-2-7-part-3) · [Practice and answers](#lesson-5-2-7-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 5.2.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 15 of 16 in this chapter**
> 📍 Course step 91 of 579 · Current lesson 5.2.7
>
> **[Next → 5.2.8 Join tables while keeping one row per order](08-join-tables-while-keeping-one-row-per-order.md#join-tables-while-keeping-one-row-per-order)**
>
> [← Previous · 5.2.6 Build a dataset as it existed at prediction time](06-build-a-dataset-as-it-existed-at-prediction-time.md#build-a-dataset-as-it-existed-at-prediction-time)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-2-7)

<!-- learning-navigation: end 5.2.7 top -->

</details>

<a id="lesson-5-2-7-part-1"></a>

<p class="lesson-band"><strong>Section 5.2.7 / Steps 1–3 · Audit label validity and acquisition coverage</strong></p>

<a id="lesson-5-2-7-step-1"></a>

## 1. Introduction: build intuition

Two reviewers disagree about one call. How do you resolve a disagreement?

Track which examples received a usable label and why.

<a id="lesson-5-2-7-step-2"></a>

## 2. What it is and why it matters

Reviewers A and B label the second order differently. An adjudicator reads the original promise and delivery records using the written rule, records a final label and keeps both initial judgments. Record who reviewed which case and why. A disagreement log can reveal an ambiguous policy or a faulty source.

For a small audit, select a random sample from the intended eligible population, add a separate targeted sample of rare failures and report the two sampling purposes. Their pooled error rate will be biased if selection probabilities differ and are ignored. Estimate cost per audited case, coverage by subgroup and what remains unobserved before buying more labels. Model confidence can prioritize review, while an independent sample is needed to assess broader error.

**In the shared project.** The observation is one contact opportunity. The prediction time is the moment a decision must be made. A data contract describes exactly which facts can be used then, their units and what counts as an answer.

<a id="lesson-5-2-7-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the decision and time window to choose data. A field that describes the later outcome can be useful for evaluation and still be unsuitable as input.

Audit label provenance and coverage whenever follow-up is selective or different reviewers may apply different rules.

<a id="lesson-5-2-7-part-2"></a>

<p class="lesson-band"><strong>Section 5.2.7 / Steps 4–5 · Work it out · Check label quality by examining disagreements against the written rule</strong></p>

<a id="lesson-5-2-7-step-4"></a>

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

![Two independent label lists. Disagreement at index 1. Read source with guide v1. Store final label and reason.](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.7.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-5-2-7-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two reviewers disagree about one call. Use this case to check label quality by examining disagreements against the written rule.

**Worked reasoning.** Look at its event date and subscription date before voting. Agreement alone cannot repair an unclear definition.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 5.2.7.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>a</code> | <code>[0, 0, 1, 1]</code> |
| Line 2 · <code>b</code> | <code>[0, 1, 1, 1]</code> |
| Line 3 · <code>disagreements</code> | <code>[1]</code> |
| Terminal · final line | <code>0 v1</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.2.7.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/02-data-collection/examples/5.2.7.py`.

```python
a = [0, 0, 1, 1]
b = [0, 1, 1, 1]
disagreements = [i for i,(left,right) in enumerate(zip(a,b)) if left != right]
print(disagreements)
adjudicated = {1: {"label": 0, "reason": "one-day grace window", "guide": "v1"}}
print(adjudicated[1]["label"], adjudicated[1]["guide"])
```

Expected output

```text
[1]
0 v1
```

**Read the result.** The disagreement is at index 1, the second example in Python. Its resolved label is 0 under guide v1. Keeping the reason and guide version lets another reader reproduce that decision.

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

<a id="lesson-5-2-7-part-3"></a>

<p class="lesson-band"><strong>Section 5.2.7 / Steps 6–7 · Model and app · If only first opportunities are labeled in the masking exercise, which population is unseen?</strong></p>

<a id="lesson-5-2-7-step-6"></a>

## 6. Show how to apply the concept to a model

Second opportunities have no visible labels. Accuracy on the visible subset alone cannot establish performance on them.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-5-2-7-step-7"></a>

## 7. Show the complete client-application-to-model flow

Different coverage can distort comparisons.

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

<a id="quiz-5-2-7"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use reviewer B=[1,0,1,0]. Identify disagreements without adjudicating from majority alone. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.2.7.md) · [Fresh retry](practice/5.2.7.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-5-2-7-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Track which examples received a usable label and why. Different coverage can distort comparisons.

**Check your understanding.** If only first opportunities are labeled in the masking exercise, which population is unseen?

**Try it.** A zero outcome was actually an unobserved follow-up. How would you record it for training?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-5-2-7)

**You’re ready to continue when you can check label quality by examining disagreements against the written rule** on the closing exercise and explain how you checked your answer.

**Next unit.** [5.2.8 · Join Tables Without Changing What a Row Means](08-join-tables-while-keeping-one-row-per-order.md#join-tables-while-keeping-one-row-per-order). There you will join two tables without accidentally multiplying the number of prediction rows.

<!-- learning-navigation: start 5.2.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 15 of 16 in this chapter**
> 📍 Course step 91 of 579 · Current lesson 5.2.7
>
> **[Next → 5.2.8 Join tables while keeping one row per order](08-join-tables-while-keeping-one-row-per-order.md#join-tables-while-keeping-one-row-per-order)**
>
> [← Previous · 5.2.6 Build a dataset as it existed at prediction time](06-build-a-dataset-as-it-existed-at-prediction-time.md#build-a-dataset-as-it-existed-at-prediction-time)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-2-7)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.7.png)

<!-- learning-navigation: end 5.2.7 bottom -->
