<!-- node-id: 8.1.3; role: section -->
# Keep target information out of a row’s encoding

**By the end of this unit, you can encode a category with outcome statistics without revealing a row’s own answer.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → [8.1 Encoding Categorical Data](README.md#turn-category-names-into-model-inputs) → 8.1.3 Target Encoding (High-Cardinality Categories)

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8.1 · Encoding Categorical Data](README.md#turn-category-names-into-model-inputs) introduces how to explain how to represent a category without inventing numerical distance.

**Before you start.** A category names a group. Encoding turns that name into one or more numerical entries with a declared meaning. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Keep target information out of a row’s encoding](#lesson-8-1-3-part-1) · [2. Work it out · Encode a category with outcome statistics without revealing a row’s own answer](#lesson-8-1-3-part-2) · [3. Model and app · Why is a row’s own outcome unsuitable as part of its encoded channel average?](#lesson-8-1-3-part-3) · [Practice and answers](#lesson-8-1-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 5 of 31 in this chapter**
> 📍 Course step 140 of 579 · Current lesson 8.1.3
>
> **[Next → 8.1.4 Control a growing category vocabulary](04-control-a-growing-category-vocabulary.md#control-a-growing-category-vocabulary)**
>
> [← Previous · 8.1.2 Encode a true order explicitly](02-encode-a-true-order-explicitly.md#encode-a-true-order-explicitly)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-1-3)

<!-- learning-navigation: end 8.1.3 top -->

</details>

<a id="lesson-8-1-3-part-1"></a>

<p class="lesson-band"><strong>Section 8.1.3 / Steps 1–3 · Keep target information out of a row’s encoding</strong></p>

<a id="lesson-8-1-3-step-1"></a>

## 1. Introduction: build intuition

Imagine a category appearing once with outcome yes. Can a category encoding reveal its own label?

Fit any target-based encoding from other training examples using folds that exclude the query customer.

<a id="lesson-8-1-3-step-2"></a>

## 2. What it is and why it matters

A target mean assigns a category the average target among fitting rows. With nearly unique IDs, computing a mean on the same row can copy its outcome directly. Cross-fitting builds each training row’s representation from a different fitting fold. For a held-out row, use the mapping fitted on the permitted complete training cohort.

This explicit two-fold fixture has four A rows with labels 0,0,1,1. The first fold contains the two zero labels and receives mean one from the other fold. The second receives zero. The same-row full-training mean would be 0.5. This contrast shows information flow, not a guarantee of prediction quality. For grouped/time data, both the outer evaluation and the encoding folds must respect those boundaries. Smoothing adds a declared amount of global-mean evidence for rare categories. scikit-learn TargetEncoder.fit_transform performs internal cross-fitting; fit followed by transform on the same rows uses full-training encodings.

**In the shared project.** Feature engineering builds useful inputs out of available measurements. Feature selection chooses which to keep. A transformation learned using later rows gives the model information it would not have had.

<a id="lesson-8-1-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Encode a category when a numerical model needs it. A genuine count already has a meaningful numerical distance.

Use out-of-fold target encoding when labels inform a category estimate. Rare categories require particular care.

<a id="lesson-8-1-3-part-2"></a>

<p class="lesson-band"><strong>Section 8.1.3 / Steps 4–5 · Work it out · Encode a category with outcome statistics without revealing a row’s own answer</strong></p>

<a id="lesson-8-1-3-step-4"></a>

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

![Input query → [0,0,1,1]. Fitting and representation → Keep target information out of a row’s encoding. Checked result → [1.0, 1.0, 0.0, 0.0].](../../assets/figures/08-feature-engineering-and-feature-selection/01-categorical-encoding/figures/8-1-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-1-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Imagine a category appearing once with outcome yes. Use this case to encode a category with outcome statistics without revealing a row’s own answer.

**Worked reasoning.** Its own mean would reveal that answer completely. Calculate training encodings without that row’s outcome.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.1.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>query</code> | <code>[0, 0, 1, 1]</code> |
| Line 3 · <code>folds</code> | <code>[[0, 1], [2, 3]]</code> |
| Line 11 · <code>training_mean</code> | <code>0.5</code> |
| Terminal · final line | <code>0.5</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-1-3.py) contains

```python
query = [0,0,1,1]
labels=query
folds=[[0,1],[2,3]]
encoded=[None]*4
for held in folds:
    fitting=[i for i in range(4) if i not in held]
    mean=sum(labels[i] for i in fitting)/len(fitting)
    for i in held:
        encoded[i]=mean
print(encoded)
training_mean=sum(labels)/len(labels)
print(training_mean)
assert all(v is not None for v in encoded)
```

Run

```text
python 08-feature-engineering-and-feature-selection/01-categorical-encoding/examples/8-1-3.py
```

Expected output

```text
[1.0, 1.0, 0.0, 0.0]
0.5
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The changed training-label fixture must be cross-fitted anew. No row may supply its own fold’s target encoding. Inference uses the new complete-training mean. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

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

<a id="lesson-8-1-3-part-3"></a>

<p class="lesson-band"><strong>Section 8.1.3 / Steps 6–7 · Model and app · Why is a row’s own outcome unsuitable as part of its encoded channel average?</strong></p>

<a id="lesson-8-1-3-step-6"></a>

## 6. Show how to apply the concept to a model

It passes future target information into the feature. Validation and incoming requests cannot reproduce that information.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-1-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Fit any target-based encoding from other training examples using folds that exclude the query customer.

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

<a id="quiz-8-1-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> This exercise replaces the complete training-label fixture while keeping the two fold memberships fixed. Recompute the encodings without using the held fold's labels. In a copy of the worked program set `query = [0,1,1,1]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-1-3.md) · [Fresh retry](practice/8-1-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-8-1-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Fit any target-based encoding from other training examples using folds that exclude the query customer.

**Check your understanding.** Why is a row’s own outcome unsuitable as part of its encoded channel average?

**Try it.** An email opportunity has label 1. May its own outcome contribute to the target mean used as its training input?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-1-3)

**You’re ready to continue when you can encode a category with outcome statistics without revealing a row’s own answer** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.1.4 · Other Encodings](04-control-a-growing-category-vocabulary.md#control-a-growing-category-vocabulary). There you will handle an unfamiliar category without silently changing feature width.

<!-- learning-navigation: start 8.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 5 of 31 in this chapter**
> 📍 Course step 140 of 579 · Current lesson 8.1.3
>
> **[Next → 8.1.4 Control a growing category vocabulary](04-control-a-growing-category-vocabulary.md#control-a-growing-category-vocabulary)**
>
> [← Previous · 8.1.2 Encode a true order explicitly](02-encode-a-true-order-explicitly.md#encode-a-true-order-explicitly)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-1-3)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/01-categorical-encoding/figures/8-1-3.png)

<!-- learning-navigation: end 8.1.3 bottom -->
