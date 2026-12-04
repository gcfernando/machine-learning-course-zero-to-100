<!-- node-id: 9.1; role: topic -->
# Give every split a declared job

**By the end of this unit, you can assign distinct data groups to fitting, calibration, cutoff choice and final evaluation.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [9 Data Splitting, Validation Strategy, and Data Leakage](../README.md#split-data-for-the-question-you-will-answer) → 9.1 Purpose of Each Split

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [9 · Data Splitting, Validation Strategy, and Data Leakage](../README.md#split-data-for-the-question-you-will-answer) introduces how to design a split that tests future calls from previously unseen customers.

**Before you start.** A split assigns different records to learning and checking. A fold is one temporary grouping used during repeated fitting and evaluation. [Revisit 5.1.5 · Draw the Prediction and Label Timeline](../../05-problem-framing-and-data-collection/01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline).

<!-- unit-reading-map -->

**In this unit**

[1. Give every split a declared job](#lesson-9-1-part-1) · [2. Work it out · Assign distinct data groups to fitting, calibration, cutoff choice and final evaluation](#lesson-9-1-part-2) · [3. Model and app · Can the calibration group select the final-test winner after observing final error?](#lesson-9-1-part-3) · [Practice and answers](#lesson-9-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 9.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 2 of 17 in this chapter**
> 📍 Course step 168 of 579 · Current lesson 9.1
>
> **[Next → 9.2 Create a holdout from the intended population](../02-hold-out/README.md#create-a-holdout-from-the-intended-population)**
>
> [← Previous · 9 Split data for the question you will answer](../README.md#split-data-for-the-question-you-will-answer)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-1)

<!-- learning-navigation: end 9.1 top -->

</details>

<a id="lesson-9-1-part-1"></a>

<p class="lesson-band"><strong>Topic 9.1 / Steps 1–3 · Give every split a declared job</strong></p>

<a id="lesson-9-1-step-1"></a>

## 1. Introduction: build intuition

Which records may choose the model?

Write the role of each partition before any fitting or error inspection.

<a id="lesson-9-1-step-2"></a>

## 2. What it is and why it matters

Training examples fit coefficients and preprocessing. Development or validation examples choose settings, stopping times and decisions. A final test estimates the frozen workflow on the population represented by that sampling design. The code counts six fitting records, two development records and two untouched test records. A small test provides imprecise evidence.

Calibration and threshold choice can require separate development partitions or valid cross-fitting. Opening final outcomes and then changing the workflow consumes that holdout for claims about the new workflow. Save IDs, roles, cutoffs and the decision log before fitting. A random seed makes an assignment reproducible but does not make an inappropriate boundary valid.

**In the shared project.** A split assigns records to different jobs such as fitting and testing. Leakage occurs when evaluation or future information helps choose a rule that was supposed to be learned earlier.

<a id="lesson-9-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a split that mimics the intended future use. Random row splits can give a misleading answer when calls from one customer depend on each other.

Give fitting, calibration, policy selection and final evaluation separate roles before inspecting results.

<a id="lesson-9-1-part-2"></a>

<p class="lesson-band"><strong>Topic 9.1 / Steps 4–5 · Work it out · Assign distinct data groups to fitting, calibration, cutoff choice and final evaluation</strong></p>

<a id="lesson-9-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![Train IDs 0–5. Development IDs 6–7. Final IDs 8–9. Freeze choices before final test.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/figures/9.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-9-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If thresholds compete on one group, its outcomes selected the winner. Use this case to assign distinct data groups to fitting, calibration, cutoff choice and final evaluation.

**Worked reasoning.** Use a different untouched group to report the performance of that fixed threshold.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 9.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>roles</code> | <code>{&#x27;train&#x27;: [0, 1, 2, 3, 4, 5], &#x27;development&#x27;: [6, 7], &#x27;test&#x27;: [8, 9]}</code> |
| Terminal · final line | <code>test 2</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.1.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/examples/9.1.py`.

```python
roles = {"train": list(range(6)), "development": [6,7], "test": [8,9]}
for role, ids in roles.items():
    print(role, len(ids))
assert set(roles["train"]).isdisjoint(roles["test"])
assert set(roles["development"]).isdisjoint(roles["test"])
```

Expected output

```text
train 6
development 2
test 2
```

**Read the result.** Six training rows plus two development rows plus two final rows account for all ten observations. Give each group its job before inspecting the answers.

**Reproducibility.** Save each observation's split assignment and the dataset digest. A seed alone cannot reproduce a split if the input ordering changes. Verify this by reversing the input order and comparing held-out IDs.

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

<a id="lesson-9-1-part-3"></a>

<p class="lesson-band"><strong>Topic 9.1 / Steps 6–7 · Model and app · Can the calibration group select the final-test winner after observing final error?</strong></p>

<a id="lesson-9-1-step-6"></a>

## 6. Show how to apply the concept to a model

That would reuse final evidence for selection. A revised candidate needs new independent evaluation.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-9-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Write the role of each partition before any fitting or error inspection.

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

<a id="quiz-9-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Move record five from training to development. Report all counts and identify which data can choose a threshold. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.1.md) · [Fresh retry](practice/9.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

<a id="lesson-9-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Write the role of each partition before any fitting or error inspection.

**Check your understanding.** Can the calibration group select the final-test winner after observing final error?

**Try it.** Which cohort sets the contact cutoff, and which evaluates that frozen cutoff?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-9-1)

**You’re ready to continue when you can assign distinct data groups to fitting, calibration, cutoff choice and final evaluation** on the closing exercise and explain how you checked your answer.

**Next unit.** [9.2 · Hold-Out Splitting](../02-hold-out/README.md#create-a-holdout-from-the-intended-population). There you will choose a held-out group that matches who will receive predictions.

<!-- learning-navigation: start 9.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 2 of 17 in this chapter**
> 📍 Course step 168 of 579 · Current lesson 9.1
>
> **[Next → 9.2 Create a holdout from the intended population](../02-hold-out/README.md#create-a-holdout-from-the-intended-population)**
>
> [← Previous · 9 Split data for the question you will answer](../README.md#split-data-for-the-question-you-will-answer)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-1)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/figures/9.1.png)

<!-- learning-navigation: end 9.1 bottom -->
