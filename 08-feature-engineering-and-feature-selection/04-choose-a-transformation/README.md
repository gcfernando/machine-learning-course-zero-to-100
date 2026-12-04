<!-- node-id: 8.4; role: topic -->
# Select a transformation for the task contract

**By the end of this unit, you can choose a transformation compatible with both training and serving.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → 8.4 Choosing a Transformation Technique

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8 · Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) introduces how to turn the available call fields into an ordered row a model can use.

**Before you start.** A feature is an input to a model. A transformation expresses that input in a form the model can use. [Revisit 7 · Data Cleaning and Preprocessing](../../07-data-cleaning-and-preprocessing/README.md#data-cleaning-and-preprocessing).

<!-- unit-reading-map -->

**In this unit**

[1. Select a transformation for the task contract](#lesson-8-4-part-1) · [2. Work it out · Choose a transformation compatible with both training and serving](#lesson-8-4-part-2) · [3. Model and app · Can a new transformation be installed only in the JavaScript form?](#lesson-8-4-part-3) · [Practice and answers](#lesson-8-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 21 of 31 in this chapter**
> 📍 Course step 156 of 579 · Current lesson 8.4
>
> **[Next → 8.5 Keep a feature only for a stated reason](../05-feature-selection/README.md#keep-a-feature-only-for-a-stated-reason)**
>
> [← Previous · 8.3.5 Check spline boundaries and historical windows](../03-feature-construction/05-check-spline-boundaries-and-historical-windows.md#check-spline-boundaries-and-historical-windows)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-4)

<!-- learning-navigation: end 8.4 top -->

</details>

<a id="lesson-8-4-part-1"></a>

<p class="lesson-band"><strong>Topic 8.4 / Steps 1–3 · Select a transformation for the task contract</strong></p>

<a id="lesson-8-4-step-1"></a>

## 1. Introduction: build intuition

Would a transformation requiring tomorrow’s label run on today’s form?

Decide whether each operation changes a field’s meaning, type, availability or only its representation.

<a id="lesson-8-4-step-2"></a>

## 2. What it is and why it matters

Begin with the raw baseline. Min-max suits a declared range, standardization supports many distance or regularized models, logs compress positive multiplicative variation, robust scaling uses median/IQR, power transforms fit a family, and quantile transforms change ranks. Bins discard within-bin detail and polynomials add interactions. None is automatically best.

Suppose a downstream interface requires values in [0,1]. Training has values twenty and one hundred. Plain min-max extrapolates beyond this interval. A clipped version enforces the interface but loses tail magnitude. Record that loss, validate the policy on development cases and retain original values for audit. If a model requires exact original magnitudes, clipping is a conflicting requirement. Transform selection stays outside final-test outcome inspection.

**In the shared project.** Feature engineering builds useful inputs out of available measurements. Feature selection chooses which to keep. A transformation learned using later rows gives the model information it would not have had.

<a id="lesson-8-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Transform information that exists at prediction time. If the raw observation is unavailable or invalid, address that before choosing a numerical representation.

Choose a transformation for the target, model and domain. A mathematically valid transform can still be unavailable at serving time.

<a id="lesson-8-4-part-2"></a>

<p class="lesson-band"><strong>Topic 8.4 / Steps 4–5 · Work it out · Choose a transformation compatible with both training and serving</strong></p>

<a id="lesson-8-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![Input query → 120. Fitting and representation → Select a transformation for the task contract. Checked result → 1.0.](../../assets/figures/08-feature-engineering-and-feature-selection/04-choose-a-transformation/figures/8-4.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Would a transformation requiring tomorrow’s label run on today’s form?

**Worked reasoning.** It has no valid input there. Choose a rule that uses available fields and saved training parameters.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>120</code> |
| Line 6 · <code>value</code> | <code>1</code> |
| Terminal · final line | <code>1.0</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-4.py) contains

```python
from sklearn.preprocessing import MinMaxScaler
query = 120
plain=MinMaxScaler().fit([[20],[100]])
bounded=MinMaxScaler(clip=True).fit([[20],[100]])
print(round(float(plain.transform([[query]])[0,0]),3))
value=float(bounded.transform([[query]])[0,0])
print(round(value,3))
assert 0<=value<=1
```

Run

```text
python 08-feature-engineering-and-feature-selection/04-choose-a-transformation/examples/8-4.py
```

Expected output

```text
1.25
1.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Clipping meets the range contract while preserving the original raw value in the audit. It must be chosen before final evaluation. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · schema</summary>

**Hand check on the call records.** Use the integer 1 and the string email with schema pre-call-v1. As constructed probes, replace 1 with −3 or add a fourth field. Both are rejected before scoring.

From the course folder run `python projects/pre-call/course_cases.py schema`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (schema)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `rejected` = `2`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    checks = run(["schema"])["schema"]
    print(checks["valid"])
    print(checks["rejected"], checks["reasons"])

</details>

<a id="lesson-8-4-part-3"></a>

<p class="lesson-band"><strong>Topic 8.4 / Steps 6–7 · Model and app · Can a new transformation be installed only in the JavaScript form?</strong></p>

<a id="lesson-8-4-step-6"></a>

## 6. Show how to apply the concept to a model

Doing so would disagree with direct API requests and training. A learned transform belongs with the model.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Decide whether each operation changes a field’s meaning, type, availability or only its representation.

First submit the valid request. A negative count is stopped by the form; sending it directly to the API produces a validation error before scoring.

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

<a id="quiz-8-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 60`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-4.md) · [Fresh retry](practice/8-4.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-8-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Decide whether each operation changes a field’s meaning, type, availability or only its representation.

**Check your understanding.** Can a new transformation be installed only in the JavaScript form?

**Try it.** A transformation needs the future subscription flag to compute a new request. Can it be part of the serving pipeline?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-4)

**You’re ready to continue when you can choose a transformation compatible with both training and serving** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.5 · Feature Selection](../05-feature-selection/README.md#keep-a-feature-only-for-a-stated-reason). There you will decide whether a proposed feature can survive selection and deployment.

<!-- learning-navigation: start 8.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 21 of 31 in this chapter**
> 📍 Course step 156 of 579 · Current lesson 8.4
>
> **[Next → 8.5 Keep a feature only for a stated reason](../05-feature-selection/README.md#keep-a-feature-only-for-a-stated-reason)**
>
> [← Previous · 8.3.5 Check spline boundaries and historical windows](../03-feature-construction/05-check-spline-boundaries-and-historical-windows.md#check-spline-boundaries-and-historical-windows)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-4)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/04-choose-a-transformation/figures/8-4.png)

<!-- learning-navigation: end 8.4 bottom -->
