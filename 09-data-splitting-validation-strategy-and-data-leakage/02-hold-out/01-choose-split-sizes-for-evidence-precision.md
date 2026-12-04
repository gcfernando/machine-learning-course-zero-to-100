<!-- node-id: 9.2.1; role: section -->
# Choose split sizes for evidence precision

**By the end of this unit, you can calculate how one changed decision affects a held-out accuracy estimate.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [9 Data Splitting, Validation Strategy, and Data Leakage](../README.md#split-data-for-the-question-you-will-answer) → [9.2 Hold-Out Splitting](README.md#create-a-holdout-from-the-intended-population) → 9.2.1 Common Split Ratios

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [9.2 · Hold-Out Splitting](README.md#create-a-holdout-from-the-intended-population) introduces how to choose a held-out group that matches who will receive predictions.

**Before you start.** A split assigns different records to learning and checking. A fold is one temporary grouping used during repeated fitting and evaluation. [Revisit 5.1.5 · Draw the Prediction and Label Timeline](../../05-problem-framing-and-data-collection/01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline).

<!-- unit-reading-map -->

**In this unit**

[1. Choose split sizes for evidence precision](#lesson-9-2-1-part-1) · [2. Work it out · Calculate how one changed decision affects a held-out accuracy estimate](#lesson-9-2-1-part-2) · [3. Model and app · Do 96 calls provide 96 independent customer histories?](#lesson-9-2-1-part-3) · [Practice and answers](#lesson-9-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 9.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 4 of 17 in this chapter**
> 📍 Course step 170 of 579 · Current lesson 9.2.1
>
> **[Next → 9.2.2 Stratify when class proportions matter](02-stratify-when-class-proportions-matter.md#stratify-when-class-proportions-matter)**
>
> [← Previous · 9.2 Create a holdout from the intended population](README.md#create-a-holdout-from-the-intended-population)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-2-1)

<!-- learning-navigation: end 9.2.1 top -->

</details>

<a id="lesson-9-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 9.2.1 / Steps 1–3 · Choose split sizes for evidence precision</strong></p>

<a id="lesson-9-2-1-step-1"></a>

## 1. Introduction: build intuition

On ten test calls each correct answer contributes one tenth to accuracy. How many final cases are enough?

Size an evaluation set for the precision of the claimed metric and its important subgroups.

<a id="lesson-9-2-1-step-2"></a>

## 2. What it is and why it matters

Eight of ten records may train and two may test, but one error changes the observed test error by fifty percentage points. Two hundred final cases give much smaller per-case jumps. Ratios such as 80/20,70/20/10 or60/20/20 are conventions. Pick a design with enough labels, groups and rare outcomes to measure the important metrics.

On a million observations, one percent can still provide ten thousand final cases. Correlations reduce the information compared with independent cases, and groups or time horizons must remain valid even if they make the split sizes uneven. State the denominator and uncertainty rather than relying on a percentage alone.

**In the shared project.** A split assigns records to different jobs such as fitting and testing. Leakage occurs when evaluation or future information helps choose a rule that was supposed to be learned earlier.

<a id="lesson-9-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a split that mimics the intended future use. Random row splits can give a misleading answer when calls from one customer depend on each other.

Choose holdout size for the precision needed as well as the training data available.

<a id="lesson-9-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 9.2.1 / Steps 4–5 · Work it out · Calculate how one changed decision affects a held-out accuracy estimate</strong></p>

<a id="lesson-9-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Two calls by one person can be related. There are fewer independently sampled people than call records.

**Miniature example.**

![Total 100 observations. Train60; develop20; final20. One error /20. Rate changes 5 percentage points.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/figures/9.2.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-9-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** On ten test calls each correct answer contributes one tenth to accuracy. Use this case to calculate how one changed decision affects a held-out accuracy estimate.

**Worked reasoning.** With a larger fixed denominator one changed prediction moves the fraction by less.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 9.2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>total</code> | <code>100</code> |
| Line 2 · <code>counts</code> | <code>[60, 20]</code> |
| Terminal · final line | <code>one final error changes rate by 5.0 percentage points</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.2.1.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/examples/9.2.1.py`.

```python
total = 100
counts = [int(total*.6), int(total*.2)]
counts.append(total-sum(counts))
print(counts)
print("one final error changes rate by", 100/counts[-1], "percentage points")
```

Expected output

```text
[60, 20, 20]
one final error changes rate by 5.0 percentage points
```

**Read the result.** One changed outcome among twenty final observations moves an error rate by 1/20, or five percentage points. The final denominator determines the resolution of the reported rate.

<details markdown="1"><summary>Shared project comparison · uncertainty</summary>

**Hand check on the call records.** Draw 48 training customers with replacement, including both calls whenever a customer is picked. A draw still contains 96 events. Repeat 1,000 times with seed 42 and take the middle 95% of the resulting rates; the endpoints round to 0.2289 and 0.3646.

From the course folder run `python projects/pre-call/course_cases.py uncertainty`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (uncertainty)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    sample = run(["uncertainty"])["uncertainty"]
    print(sample["customers"], sample["resamples"], sample["percentile_interval"])

</details>

<a id="lesson-9-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 9.2.1 / Steps 6–7 · Model and app · Do 96 calls provide 96 independent customer histories?</strong></p>

<a id="lesson-9-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

There are 48 customers with two calls each. Precision depends on that grouping and on how rare the outcome is.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-9-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Size an evaluation set for the precision of the claimed metric and its important subgroups.

The displayed number is a single calibrated estimate. The separate resampling interval measures uncertainty about a group rate and has no field in this response.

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

<a id="quiz-9-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use total=1000. Report counts and the effect of one extra final error. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.2.1.md) · [Fresh retry](practice/9.2.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-9-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Size an evaluation set for the precision of the claimed metric and its important subgroups.

**Check your understanding.** Do 96 calls provide 96 independent customer histories?

**Try it.** With 96 final opportunities, how much does one newly correct prediction change accuracy?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-9-2-1)

**You’re ready to continue when you can calculate how one changed decision affects a held-out accuracy estimate** on the closing exercise and explain how you checked your answer.

**Next unit.** [9.2.2 · Stratified Sampling](02-stratify-when-class-proportions-matter.md#stratify-when-class-proportions-matter). There you will check class proportions and customer overlap as separate split properties.

<!-- learning-navigation: start 9.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 4 of 17 in this chapter**
> 📍 Course step 170 of 579 · Current lesson 9.2.1
>
> **[Next → 9.2.2 Stratify when class proportions matter](02-stratify-when-class-proportions-matter.md#stratify-when-class-proportions-matter)**
>
> [← Previous · 9.2 Create a holdout from the intended population](README.md#create-a-holdout-from-the-intended-population)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-2-1)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/02-hold-out/figures/9.2.1.png)

<!-- learning-navigation: end 9.2.1 bottom -->
