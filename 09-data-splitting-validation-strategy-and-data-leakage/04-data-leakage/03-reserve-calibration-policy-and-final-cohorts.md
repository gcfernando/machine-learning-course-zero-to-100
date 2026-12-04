<!-- node-id: 9.4.3; role: section -->
# Reserve calibration, policy and final cohorts
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [9 Data Splitting, Validation Strategy, and Data Leakage](../README.md#split-data-for-the-question-you-will-answer) → [9.4 Data Leakage](README.md#recognize-an-unfair-look-at-the-answer) → 9.4.3 Allocate Data for Selection and Final Evaluation

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

<!-- unit-reading-map -->

**In this unit**

[1. Reserve calibration, policy and final cohorts](#lesson-9-4-3-part-1) · [2. Reserve calibration, policy and final cohorts](#lesson-9-4-3-part-2) · [3. Which step chooses the 0.1 threshold?](#lesson-9-4-3-part-3) · [Practice and answers](#lesson-9-4-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 9.4.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 16 of 17 in this chapter**
> 📍 Course step 182 of 579 · Current lesson 9.4.3
>
> **[Next → 9.5 Evaluate the distribution you intend to serve](../05-distribution/README.md#evaluate-the-distribution-you-intend-to-serve)**
>
> [← Previous · 9.4.2 Fit every learned transformation on training only](02-fit-every-learned-transformation-on-training-only.md#fit-every-learned-transformation-on-training-only)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-4-3)

<!-- learning-navigation: end 9.4.3 top -->

</details>

<a id="lesson-9-4-3-part-1"></a>

<p class="lesson-band"><strong>Section 9.4.3 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-9-4-3-step-1"></a>

## 1. Introduction: build intuition

Which examples choose an action threshold?

Reserve separate data for probability calibration, decision policy and final evaluation.

<a id="lesson-9-4-3-step-2"></a>

## 2. What it is and why it matters

The pre-call project has four cohorts:96 training,96 calibration,96 policy-selection and96 final records. Fit features and coefficients using the first, calibrate probabilities on independent predictions in the second, select actions in the third and freeze the workflow before final outcomes. This makes the role of each fitted choice visible.

With limited data use a carefully declared cross-fitting design for development predictions. Thresholds learned on in-sample fitted scores can be optimistic. A refit changes the score-producing model and can require new calibration and policy selection under a valid recipe. Keep a deliberately contaminated comparison in a separate activity, never as the valid result. Once final data informs redesign, obtain new final evidence for the changed workflow.

**In the shared project.** A split assigns records to different jobs such as fitting and testing. Leakage occurs when evaluation or future information helps choose a rule that was supposed to be learned earlier.

<a id="lesson-9-4-3-step-3"></a>

## 3. When and where to use it

Use separate later cohorts when calibration and action selection both consume outcome evidence.

<a id="lesson-9-4-3-part-2"></a>

<p class="lesson-band"><strong>Section 9.4.3 / Steps 4–5 · Reserve calibration, policy and final cohorts</strong></p>

<a id="lesson-9-4-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![Train96: fit model. Calibration96: fit probability map. Policy96: select actions. Final96: frozen evaluation.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/figures/9.4.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-9-4-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 9.4.3.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>train 96 0 95</code> |
| Terminal · final line | <code>final 96 288 383</code> |

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.4.3.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/examples/9.4.3.py`.

```python
cohorts = {name: list(range(start,start+96)) for name,start in [("train",0),("calibration",96),("policy",192),("final",288)]}
for role, ids in cohorts.items():
    print(role, len(ids), ids[0], ids[-1])
for left, ids in cohorts.items():
    for right, other in cohorts.items():
        if left != right:
            assert set(ids).isdisjoint(other)
```

Expected output

```text
train 96 0 95
calibration 96 96 191
policy 96 192 287
final 96 288 383
```

**Read the result.** Read the inclusive endpoints of each group. Indices 0 through 95 give 96 rows. The next 96 calibrate probabilities, the next choose an action policy, and the final 96 evaluate the frozen choices.

<details markdown="1"><summary>Shared project comparison · split</summary>

**Hand check on the call records.** Keep each customer's events together. Compare the latest training label, January 27, with the first calibration call, February 5. All 96 training answers are available before calibration begins.

From the course folder run `python projects/pre-call/course_cases.py split`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (split)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `sizes` = `[96, 96, 96, 96]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    split = run(["split"])["split"]
    print(list(zip(split["roles"], split["sizes"])))
    print(split["last_earliest_cohort_label"] < split["first_calibration_prediction"])

</details>

<a id="lesson-9-4-3-part-3"></a>

<p class="lesson-band"><strong>Section 9.4.3 / Steps 6–7 · Which step chooses the 0.1 threshold?</strong></p>

<a id="lesson-9-4-3-step-6"></a>

## 6. Show how to apply the concept to a model

The third cohort supplies outcomes for the declared utility comparison after calibration.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-9-4-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Reserve separate data for probability calibration, decision policy and final evaluation.

The server loads parameters learned earlier. A new prediction request belongs to none of the fitting or calibration jobs and cannot update their constants.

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

<a id="quiz-9-4-3"></a>

## Practical quiz

> [!TIP]
> Could final ID300 choose a threshold if its true outcome is visible? State the consequence of doing so. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.4.3.md) · [Fresh retry](practice/9.4.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-9-4-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Reserve separate data for probability calibration, decision policy and final evaluation.

**Check your understanding.** Which step chooses the 0.1 threshold?

**Try it.** Why separate the calls used to calibrate probabilities from those used to set a decision threshold?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-9-4-3)

**Continue.** [9.5 · Evaluate the distribution you intend to serve](../05-distribution/README.md#evaluate-the-distribution-you-intend-to-serve). Evaluate on the mixture of people and opportunities you actually intend to serve.

<!-- learning-navigation: start 9.4.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 16 of 17 in this chapter**
> 📍 Course step 182 of 579 · Current lesson 9.4.3
>
> **[Next → 9.5 Evaluate the distribution you intend to serve](../05-distribution/README.md#evaluate-the-distribution-you-intend-to-serve)**
>
> [← Previous · 9.4.2 Fit every learned transformation on training only](02-fit-every-learned-transformation-on-training-only.md#fit-every-learned-transformation-on-training-only)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-4-3)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/figures/9.4.3.png)

<!-- learning-navigation: end 9.4.3 bottom -->
