<!-- node-id: 8.3.5; role: section -->
# Check spline boundaries and historical windows

**By the end of this unit, you can construct a rolling feature whose inputs stop before prediction.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → [8.3 Feature Construction](README.md#build-a-feature-that-exists-at-prediction-time) → 8.3.5 Construct Spline and Point-in-Time Features

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8.3 · Feature Construction](README.md#build-a-feature-that-exists-at-prediction-time) introduces how to construct a derived input using only information available before contact.

**Before you start.** A feature is an input to a model. A transformation expresses that input in a form the model can use. [Revisit 7 · Data Cleaning and Preprocessing](../../07-data-cleaning-and-preprocessing/README.md#data-cleaning-and-preprocessing).

<!-- unit-reading-map -->

**In this unit**

[1. Check spline boundaries and historical windows](#lesson-8-3-5-part-1) · [2. Work it out · Construct a rolling feature whose inputs stop before prediction](#lesson-8-3-5-part-2) · [3. Model and app · Why would a centered moving average be questionable at the moment of a call?](#lesson-8-3-5-part-3) · [Practice and answers](#lesson-8-3-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.3.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 20 of 31 in this chapter**
> 📍 Course step 155 of 579 · Current lesson 8.3.5
>
> **[Next → 8.4 Select a transformation for the task contract](../04-choose-a-transformation/README.md#select-a-transformation-for-the-task-contract)**
>
> [← Previous · 8.3.4 Bound automated feature generation](04-bound-automated-feature-generation.md#bound-automated-feature-generation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-3-5)

<!-- learning-navigation: end 8.3.5 top -->

</details>

<a id="lesson-8-3-5-part-1"></a>

<p class="lesson-band"><strong>Section 8.3.5 / Steps 1–3 · Check spline boundaries and historical windows</strong></p>

<a id="lesson-8-3-5-step-1"></a>

## 1. Introduction: build intuition

Draw three calls on a timeline and predict at the third. What happens between and beyond fitted knots?

Fit spline knots on training values and compute historical windows using only earlier events.

<a id="lesson-8-3-5-step-2"></a>

## 2. What it is and why it matters

A linear spline joins straight segments at knots. The truncated-power basis x, max(x-2,0), max(x-4,0) changes slope at two and four. At x=3 the columns are [3,1,0]. This explicit basis extrapolates linearly beyond the final knot unless the model or input contract restricts it. A fitted B-spline basis such as SplineTransformer uses a different representation with a declared extrapolation policy.

Time aggregates must use records known at the prediction cutoff and inside the declared historical window. Feature age is the time since the newest permitted event. Missing history should produce a named missing result or an agreed default. Knots and window lengths chosen from data belong to development. Freeze both before final use.

**In the shared project.** Feature engineering builds useful inputs out of available measurements. Feature selection chooses which to keep. A transformation learned using later rows gives the model information it would not have had.

<a id="lesson-8-3-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Transform information that exists at prediction time. If the raw observation is unavailable or invalid, address that before choosing a numerical representation.

Use splines for smooth nonlinear responses within supported ranges, and history windows only where prior observations are available.

<a id="lesson-8-3-5-part-2"></a>

<p class="lesson-band"><strong>Section 8.3.5 / Steps 4–5 · Work it out · Construct a rolling feature whose inputs stop before prediction</strong></p>

<a id="lesson-8-3-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-0-01-0 | 2025-01-02 | 1 | email | 2025-01-12 |

Rows are ordered by customer in the CSV. Reading down the file is different from sorting calls by time.

**Miniature example.**

![Input query → 3. Fitting and representation → Check spline boundaries and historical windows. Checked result → [3, 1, 0].](../../assets/figures/08-feature-engineering-and-feature-selection/03-feature-construction/figures/8-3-5.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-3-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Draw three calls on a timeline and predict at the third. Use this case to construct a rolling feature whose inputs stop before prediction.

**Worked reasoning.** Only the first two are eligible as prior calls. End the counting window just before the third.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.3.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>query</code> | <code>3</code> |
| Line 2 · <code>knots</code> | <code>[2, 4]</code> |
| Line 7 · <code>window</code> | <code>[4]</code> |
| Terminal · final line | <code>[4] 4.0</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-3-5.py) contains

```python
query = 3
knots=[2,4]
basis=[query]+[max(query-k,0) for k in knots]
print(basis)
cutoff=5
known_events=[(1,1,2),(4,6,8),(3,3,4)]
window=[value for event,available,value in known_events if cutoff-3<event<=cutoff and available<=cutoff]
print(window,sum(window)/len(window) if window else None)
assert window==[4]
```

Run

```text
python 08-feature-engineering-and-feature-selection/03-feature-construction/examples/8-3-5.py
```

Expected output

```text
[3, 1, 0]
[4] 4.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The hinge basis is explicit and extrapolates linearly. The historical mean excludes the event whose arrival is after the cutoff. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · timeline</summary>

**Hand check on the call records.** Choose January 8 as the simulated date when a forecast is issued. Even the earliest answer is released January 11, so zero outcomes are available. Five calls occurred on January 1; counts of opportunities and known outcomes are different series.

From the course folder run `python projects/pre-call/course_cases.py timeline`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timeline)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `known_outcomes_at_origin` = `0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    cutoff_day = "2025-01-08"
    known = [r for r in train if r["label_available_at_utc"][:10] <= cutoff_day]
    print(len(known), min(r["label_available_at_utc"][:10] for r in train))

</details>

<a id="lesson-8-3-5-part-3"></a>

<p class="lesson-band"><strong>Section 8.3.5 / Steps 6–7 · Model and app · Why would a centered moving average be questionable at the moment of a call?</strong></p>

<a id="lesson-8-3-5-step-6"></a>

## 6. Show how to apply the concept to a model

Its future half could contain information that has not yet arrived.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-3-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Fit spline knots on training values and compute historical windows using only earlier events.

Today's browser result is immediately available. Any report about its actual error must wait for the outcome window and reporting delay.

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

<a id="quiz-8-3-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 5`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-3-5.md) · [Fresh retry](practice/8-3-5.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-8-3-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Fit spline knots on training values and compute historical windows using only earlier events.

**Check your understanding.** Why would a centered moving average be questionable at the moment of a call?

**Try it.** A rolling contact count includes the current opportunity itself. How would you change the window for a pre-contact prediction?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-3-5)

**You’re ready to continue when you can construct a rolling feature whose inputs stop before prediction** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.4 · Choosing a Transformation Technique](../04-choose-a-transformation/README.md#select-a-transformation-for-the-task-contract). There you will choose a transformation compatible with both training and serving.

<!-- learning-navigation: start 8.3.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 20 of 31 in this chapter**
> 📍 Course step 155 of 579 · Current lesson 8.3.5
>
> **[Next → 8.4 Select a transformation for the task contract](../04-choose-a-transformation/README.md#select-a-transformation-for-the-task-contract)**
>
> [← Previous · 8.3.4 Bound automated feature generation](04-bound-automated-feature-generation.md#bound-automated-feature-generation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-3-5)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/03-feature-construction/figures/8-3-5.png)

<!-- learning-navigation: end 8.3.5 bottom -->
