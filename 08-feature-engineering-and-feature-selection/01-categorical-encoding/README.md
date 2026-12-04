<!-- node-id: 8.1; role: topic -->
# Turn category names into model inputs

**By the end of this unit, you can explain how to represent a category without inventing numerical distance.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → 8.1 Encoding Categorical Data

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 8.1.1 | Section | [Give an unordered category its own column](01-give-an-unordered-category-its-own-column.md#give-an-unordered-category-its-own-column) |
| 8.1.2 | Section | [Encode a true order explicitly](02-encode-a-true-order-explicitly.md#encode-a-true-order-explicitly) |
| 8.1.3 | Section | [Keep target information out of a row’s encoding](03-keep-target-information-out-of-a-row-s-encoding.md#keep-target-information-out-of-a-rows-encoding) |
| 8.1.4 | Section | [Control a growing category vocabulary](04-control-a-growing-category-vocabulary.md#control-a-growing-category-vocabulary) |

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8 · Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) introduces how to turn the available call fields into an ordered row a model can use.

**Before you start.** A category names a group. Encoding turns that name into one or more numerical entries with a declared meaning. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Turn category names into model inputs](#lesson-8-1-part-1) · [2. Work it out · Explain how to represent a category without inventing numerical distance](#lesson-8-1-part-2) · [3. Model and app · Would assigning email=1 and phone=2 establish an ordering between channels?](#lesson-8-1-part-3) · [Practice and answers](#lesson-8-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 2 of 31 in this chapter**
> 📍 Course step 137 of 579 · Current lesson 8.1
>
> **[Next → 8.1.1 Give an unordered category its own column](01-give-an-unordered-category-its-own-column.md#give-an-unordered-category-its-own-column)**
>
> [← Previous · 8 Feature engineering and feature selection](../README.md#feature-engineering-and-feature-selection)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-1)

<!-- learning-navigation: end 8.1 top -->

</details>

<a id="lesson-8-1-part-1"></a>

<p class="lesson-band"><strong>Topic 8.1 / Steps 1–3 · Turn category names into model inputs</strong></p>

<a id="lesson-8-1-step-1"></a>

## 1. Introduction: build intuition

Would assigning phone the number nine make it nine times as much as email?

Choose an encoding that matches the meaning of the category.

<a id="lesson-8-1-step-2"></a>

## 2. What it is and why it matters

A category is a named group. Red, Blue and Green have no inherent numerical order. If Red becomes zero and Green two, a distance-based model can treat Green as farther from Red than Blue is. That interpretation is an encoding assumption. One-hot coding instead gives each category its own indicator column. With order Red,Blue,Green, Red becomes [1,0,0]. A tree implementation with native categorical handling can use another contract.

Fit the vocabulary using only permitted training records and retain column names/order for inference. Unknown, missing and rare values need explicit policies. Encodings that depend on the target additionally require leakage-safe training representations. The sections below distinguish nominal, ordinal, target-based and compact encodings. Choose based on the input meaning and validated model behavior.

**In the shared project.** Feature engineering builds useful inputs out of available measurements. Feature selection chooses which to keep. A transformation learned using later rows gives the model information it would not have had.

<a id="lesson-8-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Encode a category when a numerical model needs it. A genuine count already has a meaningful numerical distance.

Encode nominal categories according to their meaning. Handle new categories deliberately at prediction time.

<a id="lesson-8-1-part-2"></a>

<p class="lesson-band"><strong>Topic 8.1 / Steps 4–5 · Work it out · Explain how to represent a category without inventing numerical distance</strong></p>

<a id="lesson-8-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The two recorded names identify categories. The letters in their names imply neither distance nor rank.

**Miniature example.**

![Input query → "Blue". Fitting and representation → Turn category names into model inputs. Checked result → [[0, 1, 0]].](../../assets/figures/08-feature-engineering-and-feature-selection/01-categorical-encoding/figures/8-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Would assigning phone the number nine make it nine times as much as email?

**Worked reasoning.** Category names have no such scale. Use indicators when that distinction matters.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>&#x27;Blue&#x27;</code> |
| Line 5 · <code>result</code> | <code>[[0, 1, 0]]</code> |
| Terminal · final line | <code>[[0, 1, 0]]</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-1.py) contains

```python
from sklearn.preprocessing import OneHotEncoder
query = "Blue"
encoder = OneHotEncoder(categories=[["Red","Blue","Green"]],handle_unknown="ignore",sparse_output=False)
encoder.fit([["Red"],["Blue"],["Green"]])
result=encoder.transform([[query]])
assert result.shape==(1,3)
print(encoder.get_feature_names_out(["color"]).tolist())
print(result.astype(int).tolist())
```

Run

```text
python 08-feature-engineering-and-feature-selection/01-categorical-encoding/examples/8-1.py
```

Expected output

```text
['color_Red', 'color_Blue', 'color_Green']
[[0, 1, 0]]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

One-hot columns express membership. An all-zero unknown vector needs monitoring and can resemble a dropped reference category. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · category</summary>

**Hand check on the call records.** Make two columns in the saved order email, phone. Encode email as (1,0) and phone as (0,1). The deliberately unseen probe post receives (0,0) and raises the unknown-channel flag.

From the course folder run `python projects/pre-call/course_cases.py category`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (category)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `vectors` = `{"email": [1, 0], "phone": [0, 1], "post": [0, 0]}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    order = run(["category"])["category"]["fitted_order"]
    for channel in ("email", "phone", "post"):
        print(channel, [int(channel == category) for category in order])

</details>

<a id="lesson-8-1-part-3"></a>

<p class="lesson-band"><strong>Topic 8.1 / Steps 6–7 · Model and app · Would assigning email=1 and phone=2 establish an ordering between channels?</strong></p>

<a id="lesson-8-1-step-6"></a>

## 6. Show how to apply the concept to a model

Those numbers would be arbitrary names. The current representation gives the two channels separate indicators.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Choose an encoding that matches the meaning of the category.

Try the constructed channel post. The server keeps both fitted indicator positions at zero and the browser presents an unfamiliar-channel warning.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 3,
      "channel": "post"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.2948506288508253,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": true
    }

The client displays **29.5%** and the contact decision. It also displays a warning about the unseen channel. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-8-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "Green"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-1.md) · [Fresh retry](practice/8-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

## Sections

- [8.1.1 — Give an unordered category its own column](01-give-an-unordered-category-its-own-column.md)
- [8.1.2 — Encode a true order explicitly](02-encode-a-true-order-explicitly.md)
- [8.1.3 — Keep target information out of a row’s encoding](03-keep-target-information-out-of-a-row-s-encoding.md)
- [8.1.4 — Control a growing category vocabulary](04-control-a-growing-category-vocabulary.md)

<a id="lesson-8-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Choose an encoding that matches the meaning of the category.

**Check your understanding.** Would assigning email=1 and phone=2 establish an ordering between channels?

**Try it.** For the channels email and phone, why might the codes 0 and 1 mislead a model using numerical distance?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-1)

**You’re ready to continue when you can explain how to represent a category without inventing numerical distance** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.1.1 · One-Hot Encoding (Unordered / Nominal Categories)](01-give-an-unordered-category-its-own-column.md#give-an-unordered-category-its-own-column). There you will encode a channel in a declared order of indicator columns.

<!-- learning-navigation: start 8.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 2 of 31 in this chapter**
> 📍 Course step 137 of 579 · Current lesson 8.1
>
> **[Next → 8.1.1 Give an unordered category its own column](01-give-an-unordered-category-its-own-column.md#give-an-unordered-category-its-own-column)**
>
> [← Previous · 8 Feature engineering and feature selection](../README.md#feature-engineering-and-feature-selection)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-1)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/01-categorical-encoding/figures/8-1.png)

<!-- learning-navigation: end 8.1 bottom -->
