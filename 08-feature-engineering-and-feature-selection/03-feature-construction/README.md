<!-- node-id: 8.3; role: topic -->
# Build a feature that exists at prediction time

**By the end of this unit, you can construct a derived input using only information available before contact.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → 8.3 Feature Construction

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 8.3.1 | Section | [Declare bin edges and boundary inclusion](01-declare-bin-edges-and-boundary-inclusion.md#declare-bin-edges-and-boundary-inclusion) |
| 8.3.2 | Section | [Inspect polynomial terms and interactions](02-inspect-polynomial-terms-and-interactions.md#inspect-polynomial-terms-and-interactions) |
| 8.3.3 | Section | [Give domain features units and a cutoff](03-give-domain-features-units-and-a-cutoff.md#give-domain-features-units-and-a-cutoff) |
| 8.3.4 | Section | [Bound automated feature generation](04-bound-automated-feature-generation.md#bound-automated-feature-generation) |
| 8.3.5 | Section | [Check spline boundaries and historical windows](05-check-spline-boundaries-and-historical-windows.md#check-spline-boundaries-and-historical-windows) |

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8 · Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) introduces how to turn the available call fields into an ordered row a model can use.

**Before you start.** A feature is an input to a model. A transformation expresses that input in a form the model can use. [Revisit 7 · Data Cleaning and Preprocessing](../../07-data-cleaning-and-preprocessing/README.md#data-cleaning-and-preprocessing).

<!-- unit-reading-map -->

**In this unit**

[1. Build a feature that exists at prediction time](#lesson-8-3-part-1) · [2. Work it out · Construct a derived input using only information available before contact](#lesson-8-3-part-2) · [3. Model and app · Why exclude a very predictive post-call duration?](#lesson-8-3-part-3) · [Practice and answers](#lesson-8-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 15 of 31 in this chapter**
> 📍 Course step 150 of 579 · Current lesson 8.3
>
> **[Next → 8.3.1 Declare bin edges and boundary inclusion](01-declare-bin-edges-and-boundary-inclusion.md#declare-bin-edges-and-boundary-inclusion)**
>
> [← Previous · 8.2.7 Distinguish column scaling from row normalization](../02-scaling-and-transformation/07-distinguish-column-scaling-from-row-normalization.md#distinguish-column-scaling-from-row-normalization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-3)

<!-- learning-navigation: end 8.3 top -->

</details>

<a id="lesson-8-3-part-1"></a>

<p class="lesson-band"><strong>Topic 8.3 / Steps 1–3 · Build a feature that exists at prediction time</strong></p>

<a id="lesson-8-3-step-1"></a>

## 1. Introduction: build intuition

Could you square a known contact count before the call?

Construct features only from records already available at prediction time.

<a id="lesson-8-3-step-2"></a>

## 2. What it is and why it matters

A feature is a representation of known input. From an order’s item count and total weight, derive weight per item if the count is positive. For three items weighing six kg, the ratio is two kg per item. Define what to do for zero count before dividing.

Construction includes bins, polynomial terms, domain ratios, text lengths, time lags, point-in-time aggregates and learned representations. The timestamp when a source becomes available matters as much as the event timestamp. Using a delivery's eventual duration in a feature for a submitted order leaks its answer. Record names, units, schema and missing-history rules, and evaluate whether the new representation helps a development baseline.

**In the shared project.** Feature engineering builds useful inputs out of available measurements. Feature selection chooses which to keep. A transformation learned using later rows gives the model information it would not have had.

<a id="lesson-8-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Transform information that exists at prediction time. If the raw observation is unavailable or invalid, address that before choosing a numerical representation.

Construct a derived feature only from inputs whose values are available by the prediction instant.

<a id="lesson-8-3-part-2"></a>

<p class="lesson-band"><strong>Topic 8.3 / Steps 4–5 · Work it out · Construct a derived input using only information available before contact</strong></p>

<a id="lesson-8-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

**Miniature example.**

![Input query → (3,6). Fitting and representation → Build a feature that exists at prediction time. Checked result → 2.0.](../../assets/figures/08-feature-engineering-and-feature-selection/03-feature-construction/figures/8-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Could you square a known contact count before the call?

**Worked reasoning.** Yes. You cannot calculate a feature from the current call’s final duration at that time.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>query</code> | <code>[3, 6]</code> |
| Line 2 · <code>items</code> | <code>3</code> |
| Line 2 · <code>weight_kg</code> | <code>6</code> |
| Terminal · final line | <code>kg per item</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-3.py) contains

```python
query = (3,6)
items,weight_kg=query
if items<=0:
    raise ValueError("positive item count required")
print(round(weight_kg/items,3))
print("kg per item")
```

Run

```text
python 08-feature-engineering-and-feature-selection/03-feature-construction/examples/8-3.py
```

Expected output

```text
2.0
kg per item
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

A ratio needs valid numerator/denominator units and a declared zero policy. Inputs must be available at the prediction cutoff. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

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

<a id="lesson-8-3-part-3"></a>

<p class="lesson-band"><strong>Topic 8.3 / Steps 6–7 · Model and app · Why exclude a very predictive post-call duration?</strong></p>

<a id="lesson-8-3-step-6"></a>

## 6. Show how to apply the concept to a model

It reveals information from after the decision. An offline score using it cannot be reproduced before the call.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Construct features only from records already available at prediction time.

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

<a id="quiz-8-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = (4,10)`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-3.md) · [Fresh retry](practice/8-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

## Sections

- [8.3.1 — Declare bin edges and boundary inclusion](01-declare-bin-edges-and-boundary-inclusion.md)
- [8.3.2 — Inspect polynomial terms and interactions](02-inspect-polynomial-terms-and-interactions.md)
- [8.3.3 — Give domain features units and a cutoff](03-give-domain-features-units-and-a-cutoff.md)
- [8.3.4 — Bound automated feature generation](04-bound-automated-feature-generation.md)
- [8.3.5 — Check spline boundaries and historical windows](05-check-spline-boundaries-and-historical-windows.md)

<a id="lesson-8-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Construct features only from records already available at prediction time.

**Check your understanding.** Why exclude a very predictive post-call duration?

**Try it.** Which derived input can be computed before contact: the square of prior_contacts or the eventual call duration per prior contact?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-3)

**You’re ready to continue when you can construct a derived input using only information available before contact** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.3.1 · Binning (Discretization)](01-declare-bin-edges-and-boundary-inclusion.md#declare-bin-edges-and-boundary-inclusion). There you will assign a count to a bin using its stated endpoint convention.

<!-- learning-navigation: start 8.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 15 of 31 in this chapter**
> 📍 Course step 150 of 579 · Current lesson 8.3
>
> **[Next → 8.3.1 Declare bin edges and boundary inclusion](01-declare-bin-edges-and-boundary-inclusion.md#declare-bin-edges-and-boundary-inclusion)**
>
> [← Previous · 8.2.7 Distinguish column scaling from row normalization](../02-scaling-and-transformation/07-distinguish-column-scaling-from-row-normalization.md#distinguish-column-scaling-from-row-normalization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-3)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/03-feature-construction/figures/8-3.png)

<!-- learning-navigation: end 8.3 bottom -->
