<!-- node-id: 8.3.1; role: section -->
# Declare bin edges and boundary inclusion

**By the end of this unit, you can assign a count to a bin using its stated endpoint convention.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → [8.3 Feature Construction](README.md#build-a-feature-that-exists-at-prediction-time) → 8.3.1 Binning (Discretization)

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8.3 · Feature Construction](README.md#build-a-feature-that-exists-at-prediction-time) introduces how to construct a derived input using only information available before contact.

**Before you start.** A feature is an input to a model. A transformation expresses that input in a form the model can use. [Revisit 7 · Data Cleaning and Preprocessing](../../07-data-cleaning-and-preprocessing/README.md#data-cleaning-and-preprocessing).

<!-- unit-reading-map -->

**In this unit**

[1. Declare bin edges and boundary inclusion](#lesson-8-3-1-part-1) · [2. Work it out · Assign a count to a bin using its stated endpoint convention](#lesson-8-3-1-part-2) · [3. Model and app · Under bins [0,3) and [3,6), which bin receives three contacts?](#lesson-8-3-1-part-3) · [Practice and answers](#lesson-8-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 16 of 31 in this chapter**
> 📍 Course step 151 of 579 · Current lesson 8.3.1
>
> **[Next → 8.3.2 Inspect polynomial terms and interactions](02-inspect-polynomial-terms-and-interactions.md#inspect-polynomial-terms-and-interactions)**
>
> [← Previous · 8.3 Build a feature that exists at prediction time](README.md#build-a-feature-that-exists-at-prediction-time)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-3-1)

<!-- learning-navigation: end 8.3.1 top -->

</details>

<a id="lesson-8-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 8.3.1 / Steps 1–3 · Declare bin edges and boundary inclusion</strong></p>

<a id="lesson-8-3-1-step-1"></a>

## 1. Introduction: build intuition

In a bin from zero inclusive to two exclusive, 1 belongs and 2 does not. Which bin contains age twelve?

Define interval edges and tell the learner where an exact boundary value goes.

<a id="lesson-8-3-1-step-2"></a>

## 2. What it is and why it matters

Domain-defined integer-age bins can use Child from zero through twelve, Teen thirteen through nineteen and Adult twenty through sixty. For nonnegative integer ages, left/right inclusion is unambiguous in those stated ranges. A continuous age needs exact interval endpoints instead of informal rounded labels.

Equal-width bins divide the numerical range. Equal-frequency bins use fitted quantiles. Domain bins use a declared contract, and model-based bins use fitted splits. Fitted edges need training-only estimation. Binning discards within-bin variation. A linear model may gain a threshold feature while a decision tree can already learn splits. Do not silently force values outside the domain into the nearest label.

**In the shared project.** Feature engineering builds useful inputs out of available measurements. Feature selection chooses which to keep. A transformation learned using later rows gives the model information it would not have had.

<a id="lesson-8-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Transform information that exists at prediction time. If the raw observation is unavailable or invalid, address that before choosing a numerical representation.

Use bins for a deliberately coarse representation. Declare inclusion rules and handling outside the fitted range.

<a id="lesson-8-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 8.3.1 / Steps 4–5 · Work it out · Assign a count to a bin using its stated endpoint convention</strong></p>

<a id="lesson-8-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-05-0 | 5 | email | 1 |

One earlier contact and five earlier contacts have the same unit. Their numerical distance depends on the scale chosen for analysis.

**Miniature example.**

![Input query → 12. Fitting and representation → Declare bin edges and boundary inclusion. Checked result → Child.](../../assets/figures/08-feature-engineering-and-feature-selection/03-feature-construction/figures/8-3-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** In a bin from zero inclusive to two exclusive, 1 belongs and 2 does not. Use this case to assign a count to a bin using its stated endpoint convention.

**Worked reasoning.** Write the boundary rule before assigning counts.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>query</code> | <code>12</code> |
| Terminal · final line | <code>Child</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-3-1.py) contains

```python
query = 12
if type(query) is not int or not 0<=query<=60:
    raise ValueError("age must be an integer from 0 to 60")
if query<=12:
    label="Child"
elif query<=19:
    label="Teen"
else:
    label="Adult"
print(label)
```

Run

```text
python 08-feature-engineering-and-feature-selection/03-feature-construction/examples/8-3-1.py
```

Expected output

```text
Child
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The boundary policy determines the output. Check twelve/thirteen and nineteen/twenty when changing bins. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · scale</summary>

**Hand check on the call records.** For count 1 subtract the saved mean 2.625, then divide by the saved scale 1.653595: about −0.982708. Separately, a min–max transformation fitted on 0 to 5 would turn the constructed probe 6 into 6/5 = 1.2.

From the course folder run `python projects/pre-call/course_cases.py scale`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (scale)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `standardized_one` = `-0.982708`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scale = run(["scale"])["scale"]
    print(round((1 - scale["saved_mean"]) / scale["saved_scale"], 6))

</details>

<a id="lesson-8-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 8.3.1 / Steps 6–7 · Model and app · Under bins [0,3) and [3,6), which bin receives three contacts?</strong></p>

<a id="lesson-8-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

The second. Library defaults and serving rules must agree on endpoint inclusion.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Define interval edges and tell the learner where an exact boundary value goes.

The user enters a whole contact count. The backend performs the saved subtraction and division once. Sending a pre-scaled decimal breaches the raw-input contract.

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

<a id="quiz-8-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 13`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-3-1.md) · [Fresh retry](practice/8-3-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-8-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Define interval edges and tell the learner where an exact boundary value goes.

**Check your understanding.** Under bins [0,3) and [3,6), which bin receives three contacts?

**Try it.** Define count bins as [0,2) and [2,5]. Which contains the count 2? Would 6 fit either?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-3-1)

**You’re ready to continue when you can assign a count to a bin using its stated endpoint convention** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.3.2 · Polynomial Features (Feature Expansion)](02-inspect-polynomial-terms-and-interactions.md#inspect-polynomial-terms-and-interactions). There you will construct a squared count and a count-by-channel interaction.

<!-- learning-navigation: start 8.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 16 of 31 in this chapter**
> 📍 Course step 151 of 579 · Current lesson 8.3.1
>
> **[Next → 8.3.2 Inspect polynomial terms and interactions](02-inspect-polynomial-terms-and-interactions.md#inspect-polynomial-terms-and-interactions)**
>
> [← Previous · 8.3 Build a feature that exists at prediction time](README.md#build-a-feature-that-exists-at-prediction-time)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-3-1)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/03-feature-construction/figures/8-3-1.png)

<!-- learning-navigation: end 8.3.1 bottom -->
