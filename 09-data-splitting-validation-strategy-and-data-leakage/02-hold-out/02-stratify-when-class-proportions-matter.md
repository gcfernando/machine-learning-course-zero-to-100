<!-- node-id: 9.2.2; role: section -->
# Stratify when class proportions matter

**By the end of this unit, you can check class proportions and customer overlap as separate split properties.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [9 Data Splitting, Validation Strategy, and Data Leakage](../README.md#split-data-for-the-question-you-will-answer) → [9.2 Hold-Out Splitting](README.md#create-a-holdout-from-the-intended-population) → 9.2.2 Stratified Sampling

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [9.2 · Hold-Out Splitting](README.md#create-a-holdout-from-the-intended-population) introduces how to choose a held-out group that matches who will receive predictions.

**Before you start.** A split assigns different records to learning and checking. A fold is one temporary grouping used during repeated fitting and evaluation. [Revisit 5.1.5 · Draw the Prediction and Label Timeline](../../05-problem-framing-and-data-collection/01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline).

<!-- unit-reading-map -->

**In this unit**

[1. Stratify when class proportions matter](#lesson-9-2-2-part-1) · [2. Work it out · Check class proportions and customer overlap as separate split properties](#lesson-9-2-2-part-2) · [3. Model and app · May a later customer be moved into training just to equalize positive rates?](#lesson-9-2-2-part-3) · [Practice and answers](#lesson-9-2-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 9.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 5 of 17 in this chapter**
> 📍 Course step 171 of 579 · Current lesson 9.2.2
>
> **[Next → 9.3 Rotate development folds while preserving the contract](../03-cross-validation/README.md#rotate-development-folds-while-preserving-the-contract)**
>
> [← Previous · 9.2.1 Choose split sizes for evidence precision](01-choose-split-sizes-for-evidence-precision.md#choose-split-sizes-for-evidence-precision)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-2-2)

<!-- learning-navigation: end 9.2.2 top -->

</details>

<a id="lesson-9-2-2-part-1"></a>

<p class="lesson-band"><strong>Section 9.2.2 / Steps 1–3 · Stratify when class proportions matter</strong></p>

<a id="lesson-9-2-2-step-1"></a>

## 1. Introduction: build intuition

Each half might contain exactly half positives and still include calls from the same person. Will a rare positive appear in both partitions?

Stratification can balance class proportions if it is compatible with time and entity constraints.

<a id="lesson-9-2-2-step-2"></a>

## 2. What it is and why it matters

Stratified sampling divides each class across train and evaluation while preserving proportions as closely as integer counts allow. With eight negatives and four positives, a six-record evaluation can contain four negatives and two positives. Check the actual counts and each group's identity.

Stratification cannot create enough rare cases when there are only one or two, and it does not repair group or temporal leakage. A future cohort can legitimately have different prevalence. For grouped data use a method respecting both requirements when feasible. Evaluate under the actual deployment class mix even if fitting uses resampling.

**In the shared project.** A split assigns records to different jobs such as fitting and testing. Leakage occurs when evaluation or future information helps choose a rule that was supposed to be learned earlier.

<a id="lesson-9-2-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a split that mimics the intended future use. Random row splits can give a misleading answer when calls from one customer depend on each other.

Stratify when preserving rare classes matters, while separately enforcing customer and time boundaries.

<a id="lesson-9-2-2-part-2"></a>

<p class="lesson-band"><strong>Section 9.2.2 / Steps 4–5 · Work it out · Check class proportions and customer overlap as separate split properties</strong></p>

<a id="lesson-9-2-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The channel groups each contain a subscription and a non-subscription in this slice. Group size matters when comparing fractions.

**Miniature example.**

![12 labels: 8 no,4 yes. Stratified half split. Each half: 4 no,2 yes. Check groups and time separately.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/figures/9.2.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-9-2-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Each half might contain exactly half positives and still include calls from the same person. Use this case to check class proportions and customer overlap as separate split properties.

**Worked reasoning.** Check both the label proportions and the sets of customer IDs.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 9.2.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>y</code> | <code>[0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1]</code> |
| Line 4 · <code>train</code> | <code>[5, 6, 11, 2, 9, 0]</code> |
| Line 4 · <code>test</code> | <code>[1, 7, 4, 10, 8, 3]</code> |
| Terminal · final line | <code>Counter({0: 4, 1: 2})</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.2.2.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/examples/9.2.2.py`.

```python
from sklearn.model_selection import train_test_split
from collections import Counter
y = [0]*8 + [1]*4
train, test = train_test_split(list(range(12)), test_size=6, stratify=y, random_state=7)
print(Counter(y[i] for i in train))
print(Counter(y[i] for i in test))
```

Expected output

```text
Counter({0: 4, 1: 2})
Counter({0: 4, 1: 2})
```

**Read the result.** Both printed groups have four zeros and two ones. The positive fraction is therefore 2/6 in each group. Matching that fraction still leaves customer overlap and time ordering to check separately.

<details markdown="1"><summary>Shared project comparison · groups</summary>

**Hand check on the call records.** On the full training cohort divide 15 subscriptions by 48 email calls and 13 by 48 phone calls. The rates are 31.25% and about 27.08%. The difference is about 4.17 percentage points.

From the course folder run `python projects/pre-call/course_cases.py groups`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (groups)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    for channel in ("email", "phone"):
        rows = [r for r in train if r["channel"] == channel]
        positives = sum(r["subscribed_within_7d"] for r in rows)
        print(channel, positives, len(rows), positives / len(rows))

</details>

<a id="lesson-9-2-2-part-3"></a>

<p class="lesson-band"><strong>Section 9.2.2 / Steps 6–7 · Model and app · May a later customer be moved into training just to equalize positive rates?</strong></p>

<a id="lesson-9-2-2-step-6"></a>

## 6. Show how to apply the concept to a model

That would change the future-cohort claim. Preserve chronology and report actual class counts.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-9-2-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Stratification can balance class proportions if it is compatible with time and entity constraints.

The backend predicts for one call. Group rates belong in an evaluation report with denominators; the client should not label the current customer's outcome as a group fact.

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

<a id="quiz-9-2-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use test_size three. Predict class counts in the test and remaining fitting records. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.2.2.md) · [Fresh retry](practice/9.2.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-9-2-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Stratification can balance class proportions if it is compatible with time and entity constraints.

**Check your understanding.** May a later customer be moved into training just to equalize positive rates?

**Try it.** A split preserves the subscription rate but shares customer IDs between fitting and testing. What problem remains?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-9-2-2)

**You’re ready to continue when you can check class proportions and customer overlap as separate split properties** on the closing exercise and explain how you checked your answer.

**Next unit.** [9.3 · Cross-Validation](../03-cross-validation/README.md#rotate-development-folds-while-preserving-the-contract). There you will trace which customers are fitted and which are held out in one validation round.

<!-- learning-navigation: start 9.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 5 of 17 in this chapter**
> 📍 Course step 171 of 579 · Current lesson 9.2.2
>
> **[Next → 9.3 Rotate development folds while preserving the contract](../03-cross-validation/README.md#rotate-development-folds-while-preserving-the-contract)**
>
> [← Previous · 9.2.1 Choose split sizes for evidence precision](01-choose-split-sizes-for-evidence-precision.md#choose-split-sizes-for-evidence-precision)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-2-2)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/figures/9.2.2.png)

<!-- learning-navigation: end 9.2.2 bottom -->
