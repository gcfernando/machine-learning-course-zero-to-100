<!-- node-id: 9.4; role: topic -->
# Recognize an unfair look at the answer

**By the end of this unit, you can trace a suspiciously accurate input back to when and how it was created.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [9 Data Splitting, Validation Strategy, and Data Leakage](../README.md#split-data-for-the-question-you-will-answer) → 9.4 Data Leakage

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 9.4.1 | Section | [Trace leakage through data and identities](01-trace-leakage-through-data-and-identities.md#trace-leakage-through-data-and-identities) |
| 9.4.2 | Section | [Fit every learned transformation on training only](02-fit-every-learned-transformation-on-training-only.md#fit-every-learned-transformation-on-training-only) |
| 9.4.3 | Section | [Reserve calibration, policy and final cohorts](03-reserve-calibration-policy-and-final-cohorts.md#reserve-calibration-policy-and-final-cohorts) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [9 · Data Splitting, Validation Strategy, and Data Leakage](../README.md#split-data-for-the-question-you-will-answer) introduces how to design a split that tests future calls from previously unseen customers.

**Before you start.** A split assigns different records to learning and checking. A fold is one temporary grouping used during repeated fitting and evaluation. [Revisit 5.1.5 · Draw the Prediction and Label Timeline](../../05-problem-framing-and-data-collection/01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline).

<!-- unit-reading-map -->

**In this unit**

[1. Recognize an unfair look at the answer](#lesson-9-4-part-1) · [2. Work it out · Trace a suspiciously accurate input back to when and how it was created](#lesson-9-4-part-2) · [3. Model and app · Which field could yield a deceptively perfect retrospective rule?](#lesson-9-4-part-3) · [Practice and answers](#lesson-9-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 9.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 13 of 17 in this chapter**
> 📍 Course step 179 of 579 · Current lesson 9.4
>
> **[Next → 9.4.1 Trace leakage through data and identities](01-trace-leakage-through-data-and-identities.md#trace-leakage-through-data-and-identities)**
>
> [← Previous · 9.3.6 Weight evaluation for the intended population](../03-cross-validation/06-weight-evaluation-for-the-intended-population.md#weight-evaluation-for-the-intended-population)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-4)

<!-- learning-navigation: end 9.4 top -->

</details>

<a id="lesson-9-4-part-1"></a>

<p class="lesson-band"><strong>Topic 9.4 / Steps 1–3 · Recognize an unfair look at the answer</strong></p>

<a id="lesson-9-4-step-1"></a>

## 1. Introduction: build intuition

An input perfectly matches the target. Why did a model suddenly score perfectly?

Check when each field was observable, including information encoded indirectly in data preparation.

<a id="lesson-9-4-step-2"></a>

## 2. What it is and why it matters

A post-outcome field such as delivered status may encode the target. A duplicate held-out record can reveal its own answer through a fitting copy. Feature selection across all rows can use the final labels indirectly. A high score should trigger a provenance and timing audit.

A target must be known to evaluate predictions later, but it cannot be a prediction-time feature. The following demonstration deliberately uses the label itself and prints a perfect score. It is an invalid comparison retained to recognize the failure. Genuine validation evaluates only fields available at the cutoff and refits every learned step inside its allowed training partition.

**In the shared project.** A split assigns records to different jobs such as fitting and testing. Leakage occurs when evaluation or future information helps choose a rule that was supposed to be learned earlier.

<a id="lesson-9-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a split that mimics the intended future use. Random row splits can give a misleading answer when calls from one customer depend on each other.

Audit suspiciously good performance by reconstructing what was actually known at prediction time.

<a id="lesson-9-4-part-2"></a>

<p class="lesson-band"><strong>Topic 9.4 / Steps 4–5 · Work it out · Trace a suspiciously accurate input back to when and how it was created</strong></p>

<a id="lesson-9-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

**Miniature example.**

![Outcome truth0,1,1,0. Copy outcome into feature. Perfect4/4 is invalid. Audit feature provenance.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/figures/9.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-9-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** An input perfectly matches the target. Use this case to trace a suspiciously accurate input back to when and how it was created.

**Worked reasoning.** Ask who wrote it and when. If it was added after the outcome, it cannot help a real pre-call decision.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 9.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>truth</code> | <code>[0, 1, 1, 0]</code> |
| Line 2 · <code>leaky_feature</code> | <code>[0, 1, 1, 0]</code> |
| Line 3 · <code>leaky_prediction</code> | <code>[0, 1, 1, 0]</code> |
| Terminal · final line | <code>INVALID demonstration correct 4 of 4</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.4.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/examples/9.4.py`.

```python
truth = [0,1,1,0]
leaky_feature = truth.copy()
leaky_prediction = leaky_feature
print("INVALID demonstration correct", sum(a==b for a,b in zip(truth,leaky_prediction)), "of", len(truth))
allowed = {"items", "prior_contacts"}
assert "delivery_status" not in allowed
```

Expected output

```text
INVALID demonstration correct 4 of 4
```

**Read the result.** Copying the eventual answer into a feature makes four of four predictions correct here. That apparent success diagnoses an information leak. The copied field would be unavailable on a real request.

<details markdown="1"><summary>Shared project comparison · timing</summary>

**Hand check on the call records.** Start at January 1. Its seven-day outcome is recorded on January 11. At prediction time pass only earlier contact count and planned channel, then join the eventual answer using the event ID.

From the course folder run `python projects/pre-call/course_cases.py timing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `outcome_available_after_days` = `10`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from datetime import datetime
    row = train[0]
    start = datetime.fromisoformat(row["prediction_time_utc"])
    available = datetime.fromisoformat(row["label_available_at_utc"])
    print((available - start).days)

</details>

<a id="lesson-9-4-part-3"></a>

<p class="lesson-band"><strong>Topic 9.4 / Steps 6–7 · Model and app · Which field could yield a deceptively perfect retrospective rule?</strong></p>

<a id="lesson-9-4-step-6"></a>

## 6. Show how to apply the concept to a model

Eventual duration is generated directly from the outcome. It is unavailable before contact.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-9-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Check when each field was observable, including information encoded indirectly in data preparation.

Submit the request before contact begins. The browser has no field for eventual duration or subscription, and the backend rejects extra fields.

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

<a id="quiz-9-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A feature is call duration and the prediction is made before the call. Explain the problem and choose a field to audit for eligibility. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.4.md) · [Fresh retry](practice/9.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [9.4.1 Trace leakage through data and identities](01-trace-leakage-through-data-and-identities.md)
- [9.4.2 Fit every learned transformation on training only](02-fit-every-learned-transformation-on-training-only.md)
- [9.4.3 Reserve calibration, policy and final cohorts](03-reserve-calibration-policy-and-final-cohorts.md)

<a id="lesson-9-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Check when each field was observable, including information encoded indirectly in data preparation.

**Check your understanding.** Which field could yield a deceptively perfect retrospective rule?

**Try it.** A feature predicts the training labels perfectly. Which question about its provenance would you ask before trusting it?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-9-4)

**You’re ready to continue when you can trace a suspiciously accurate input back to when and how it was created** on the closing exercise and explain how you checked your answer.

**Next unit.** [9.4.1 · Types of Leakage](01-trace-leakage-through-data-and-identities.md#trace-leakage-through-data-and-identities). There you will distinguish leakage across related rows from leakage through a future field.

<!-- learning-navigation: start 9.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 13 of 17 in this chapter**
> 📍 Course step 179 of 579 · Current lesson 9.4
>
> **[Next → 9.4.1 Trace leakage through data and identities](01-trace-leakage-through-data-and-identities.md#trace-leakage-through-data-and-identities)**
>
> [← Previous · 9.3.6 Weight evaluation for the intended population](../03-cross-validation/06-weight-evaluation-for-the-intended-population.md#weight-evaluation-for-the-intended-population)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-4)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/figures/9.4.png)

<!-- learning-navigation: end 9.4 bottom -->
