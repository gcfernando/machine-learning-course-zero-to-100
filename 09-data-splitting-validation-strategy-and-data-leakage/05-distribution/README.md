<!-- node-id: 9.5; role: topic -->
# Evaluate the distribution you intend to serve

**By the end of this unit, you can identify new evaluation evidence needed when deployment inputs change.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [9 Data Splitting, Validation Strategy, and Data Leakage](../README.md#split-data-for-the-question-you-will-answer) → 9.5 Distribution Considerations

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [9 · Data Splitting, Validation Strategy, and Data Leakage](../README.md#split-data-for-the-question-you-will-answer) introduces how to design a split that tests future calls from previously unseen customers.

**Before you start.** A split assigns different records to learning and checking. A fold is one temporary grouping used during repeated fitting and evaluation. [Revisit 5.1.5 · Draw the Prediction and Label Timeline](../../05-problem-framing-and-data-collection/01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline).

<!-- unit-reading-map -->

**In this unit**

[1. Evaluate the distribution you intend to serve](#lesson-9-5-part-1) · [2. Work it out · Identify new evaluation evidence needed when deployment inputs change](#lesson-9-5-part-2) · [3. Model and app · Can similar overall error hide a shift in which channel dominates?](#lesson-9-5-part-3) · [Practice and answers](#lesson-9-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 9.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 17 of 17 in this chapter**
> 📍 Course step 183 of 579 · Current lesson 9.5
>
> **[Next → 10 Supervised learning](../../10-supervised-learning/README.md#supervised-learning)**
>
> [← Previous · 9.4.3 Reserve calibration, policy and final cohorts](../04-data-leakage/03-reserve-calibration-policy-and-final-cohorts.md#reserve-calibration-policy-and-final-cohorts)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-5)

<!-- learning-navigation: end 9.5 top -->

</details>

<a id="lesson-9-5-part-1"></a>

<p class="lesson-band"><strong>Topic 9.5 / Steps 1–3 · Evaluate the distribution you intend to serve</strong></p>

<a id="lesson-9-5-step-1"></a>

## 1. Introduction: build intuition

If half of incoming calls use a new channel, an earlier test with none of that channel gives no direct performance measurement for that half. What if tomorrow's inputs look different?

Evaluate on the mixture of people and opportunities you actually intend to serve.

<a id="lesson-9-5-step-2"></a>

## 2. What it is and why it matters

A change in the distribution of features is covariate shift. A model trained on small orders may face larger ones later. This does not by itself prove a performance decline. Concept shift changes the relation between features and outcomes. Class-mix changes can also affect calibration and decision costs.

Compare production-like validation and deliberately shifted stress sets separately. Adversarial validation trains a classifier to distinguish training from evaluation inputs using its own held-out records. Success can signal detectable differences, but does not identify their cause or establish error on the original task. Keep that analysis within development if it informs design. Investigate units, sources, group mix and outcome labels before retraining.

**In the shared project.** A split assigns records to different jobs such as fitting and testing. Leakage occurs when evaluation or future information helps choose a rule that was supposed to be learned earlier.

<a id="lesson-9-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a split that mimics the intended future use. Random row splits can give a misleading answer when calls from one customer depend on each other.

Evaluate the expected deployment distribution or report the limits when new groups lack observations.

<a id="lesson-9-5-part-2"></a>

<p class="lesson-band"><strong>Topic 9.5 / Steps 4–5 · Work it out · Identify new evaluation evidence needed when deployment inputs change</strong></p>

<a id="lesson-9-5-step-4"></a>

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

![Train counts1,2,3,4. Future5,6,7,8. All4 outside train range. Investigate; collect outcome evidence.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/05-distribution/figures/9.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-9-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If half of incoming calls use a new channel, an earlier test with none of that channel gives no direct performance measurement for that half. Use this case to identify new evaluation evidence needed when deployment inputs change.

**Worked reasoning.** Collect appropriately labeled later examples.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 9.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>train_items</code> | <code>[1, 2, 3, 4]</code> |
| Line 3 · <code>future_items</code> | <code>[5, 6, 7, 8]</code> |
| Terminal · final line | <code>outside training range 4 of 4</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.5.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/05-distribution/examples/9.5.py`.

```python
from statistics import mean
train_items = [1,2,3,4]
future_items = [5,6,7,8]
print("means", mean(train_items), mean(future_items))
print("outside training range", sum(x>max(train_items) for x in future_items), "of", len(future_items))
```

Expected output

```text
means 2.5 6.5
outside training range 4 of 4
```

**Read the result.** All four later values exceed the training range, and the mean rises from 2.5 to 6.5. That establishes an input shift. Measuring its effect on prediction error also requires outcomes.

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

<a id="lesson-9-5-part-3"></a>

<p class="lesson-band"><strong>Topic 9.5 / Steps 6–7 · Model and app · Can similar overall error hide a shift in which channel dominates?</strong></p>

<a id="lesson-9-5-step-6"></a>

## 6. Show how to apply the concept to a model

Yes. Report channel denominators and errors alongside the aggregate before claiming transfer.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-9-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Evaluate on the mixture of people and opportunities you actually intend to serve.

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

<a id="quiz-9-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use future items [2,3,4,5]. Count observations outside the training range and explain the performance claim available. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.5.md) · [Fresh retry](practice/9.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

<a id="lesson-9-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Evaluate on the mixture of people and opportunities you actually intend to serve.

**Check your understanding.** Can similar overall error hide a shift in which channel dominates?

**Try it.** A new deployment channel accounts for half of incoming requests but was absent during fitting. What additional evaluation would you need?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-9-5)

**You’re ready to continue when you can identify new evaluation evidence needed when deployment inputs change** on the closing exercise and explain how you checked your answer.

**Next unit.** [10 · Supervised Learning](../../10-supervised-learning/README.md#supervised-learning). There you will explain what a supervised model can predict when equal inputs have different observed answers.

<!-- learning-navigation: start 9.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 17 of 17 in this chapter**
> 📍 Course step 183 of 579 · Current lesson 9.5
>
> **[Next → 10 Supervised learning](../../10-supervised-learning/README.md#supervised-learning)**
>
> [← Previous · 9.4.3 Reserve calibration, policy and final cohorts](../04-data-leakage/03-reserve-calibration-policy-and-final-cohorts.md#reserve-calibration-policy-and-final-cohorts)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-5)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/05-distribution/figures/9.5.png)

<!-- learning-navigation: end 9.5 bottom -->
