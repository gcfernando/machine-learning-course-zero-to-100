<!-- node-id: 9.3.2; role: section -->
# Respect group and time structure

**By the end of this unit, you can respect time and label availability when constructing a validation fold.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [9 Data Splitting, Validation Strategy, and Data Leakage](../README.md#split-data-for-the-question-you-will-answer) → [9.3 Cross-Validation](README.md#rotate-development-folds-while-preserving-the-contract) → 9.3.2 Structure-Aware Methods

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [9.3 · Cross-Validation](README.md#rotate-development-folds-while-preserving-the-contract) introduces how to trace which customers are fitted and which are held out in one validation round.

**Before you start.** A split assigns different records to learning and checking. A fold is one temporary grouping used during repeated fitting and evaluation. [Revisit 5.1.5 · Draw the Prediction and Label Timeline](../../05-problem-framing-and-data-collection/01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline).

<!-- unit-reading-map -->

**In this unit**

[1. Respect group and time structure](#lesson-9-3-2-part-1) · [2. Work it out · Respect time and label availability when constructing a validation fold](#lesson-9-3-2-part-2) · [3. Model and app · Which observed dates verify that the earliest group’s labels had arrived before calibration began?](#lesson-9-3-2-part-3) · [Practice and answers](#lesson-9-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 9.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 8 of 17 in this chapter**
> 📍 Course step 174 of 579 · Current lesson 9.3.2
>
> **[Next → 9.3.3 Keep candidate selection inside nested validation](03-keep-candidate-selection-inside-nested-validation.md#keep-candidate-selection-inside-nested-validation)**
>
> [← Previous · 9.3.1 Compare standard cross-validation schemes](01-compare-standard-cross-validation-schemes.md#compare-standard-cross-validation-schemes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-3-2)

<!-- learning-navigation: end 9.3.2 top -->

</details>

<a id="lesson-9-3-2-part-1"></a>

<p class="lesson-band"><strong>Section 9.3.2 / Steps 1–3 · Respect group and time structure</strong></p>

<a id="lesson-9-3-2-step-1"></a>

## 1. Introduction: build intuition

An early call’s outcome is reported after training ends. Can the same customer appear on both sides?

Respect both customer boundaries and label availability when constructing evaluation groups.

<a id="lesson-9-3-2-step-2"></a>

## 2. What it is and why it matters

For a new-customer claim, all records of a customer must stay in one partition. GroupKFold assigns complete groups to folds. For future predictions, train before validation in time. Where label windows overlap, purge training observations whose outcome windows reach validation; an embargo can leave an additional gap.

Spatial folds hold out regions or separated blocks when nearby observations share conditions. Random nearby points can overstate transfer to a new area. Group, time and space answer different questions; combining them can reduce available rows. Assert the required boundaries and label maturity directly instead of relying only on a splitter name.

**In the shared project.** A split assigns records to different jobs such as fitting and testing. Leakage occurs when evaluation or future information helps choose a rule that was supposed to be learned earlier.

<a id="lesson-9-3-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a split that mimics the intended future use. Random row splits can give a misleading answer when calls from one customer depend on each other.

Match group or time splits to the source of dependence. Check when labels mature as well as when events occur.

<a id="lesson-9-3-2-part-2"></a>

<p class="lesson-band"><strong>Section 9.3.2 / Steps 4–5 · Work it out · Respect time and label availability when constructing a validation fold</strong></p>

<a id="lesson-9-3-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![Groups A,A,B,B,C,C. Hold complete customers. Train before validation. Purge unmatured outcome windows.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-9-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** An early call’s outcome is reported after training ends. Use this case to respect time and label availability when constructing a validation fold.

**Worked reasoning.** The call date alone makes it look eligible. Its label release time rules it out of that fit.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 9.3.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>groups</code> | <code>[&#x27;A&#x27;, &#x27;A&#x27;, &#x27;B&#x27;, &#x27;B&#x27;, &#x27;C&#x27;, &#x27;C&#x27;]</code> |
| Terminal · final line | <code>time [0, 1, 2] [4, 5]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.3.2.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/examples/9.3.2.py`.

```python
from sklearn.model_selection import GroupKFold, TimeSeriesSplit
groups = ["A","A","B","B","C","C"]
for train, valid in GroupKFold(n_splits=3).split(range(6),groups=groups):
    assert {groups[i] for i in train}.isdisjoint(groups[i] for i in valid)
    print("groups", len(train), len(valid))
for train, valid in TimeSeriesSplit(n_splits=2, gap=1).split(range(6)):
    assert max(train)+1 < min(valid)
    print("time", train.tolist(), valid.tolist())
```

Expected output

```text
groups 4 2
groups 4 2
groups 4 2
time [0] [2, 3]
time [0, 1, 2] [4, 5]
```

**Read the result.** For a group split, follow an entire group to one side. For a time split, inspect the largest training index and the smallest validation index. The two checks guard different deployment claims.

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

<a id="lesson-9-3-2-part-3"></a>

<p class="lesson-band"><strong>Section 9.3.2 / Steps 6–7 · Model and app · Which observed dates verify that the earliest group’s labels had arrived before calibration began?</strong></p>

<a id="lesson-9-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

January 27 is its latest label date, before the next group’s first prediction on February 5.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-9-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Respect both customer boundaries and label availability when constructing evaluation groups.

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

<a id="quiz-9-3-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use gap=0 in the temporal splitter. Explain why time order alone does not ensure a seven-day label window matures. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.3.2.md) · [Fresh retry](practice/9.3.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-9-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Respect both customer boundaries and label availability when constructing evaluation groups.

**Check your understanding.** Which observed dates verify that the earliest group’s labels had arrived before calibration began?

**Try it.** A training opportunity predates the validation period but its outcome arrives afterward. Is it eligible as labeled training data at the simulated cutoff?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-9-3-2)

**You’re ready to continue when you can respect time and label availability when constructing a validation fold** on the closing exercise and explain how you checked your answer.

**Next unit.** [9.3.3 · Nested Cross-Validation](03-keep-candidate-selection-inside-nested-validation.md#keep-candidate-selection-inside-nested-validation). There you will keep an outer validation group independent of inner model selection.

<!-- learning-navigation: start 9.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 8 of 17 in this chapter**
> 📍 Course step 174 of 579 · Current lesson 9.3.2
>
> **[Next → 9.3.3 Keep candidate selection inside nested validation](03-keep-candidate-selection-inside-nested-validation.md#keep-candidate-selection-inside-nested-validation)**
>
> [← Previous · 9.3.1 Compare standard cross-validation schemes](01-compare-standard-cross-validation-schemes.md#compare-standard-cross-validation-schemes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-3-2)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/03-cross-validation/figures/9.3.2.png)

<!-- learning-navigation: end 9.3.2 bottom -->
