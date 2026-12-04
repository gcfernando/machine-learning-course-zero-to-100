<!-- node-id: 8.1.1; role: section -->
# Give an unordered category its own column

**By the end of this unit, you can encode a channel in a declared order of indicator columns.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → [8.1 Encoding Categorical Data](README.md#turn-category-names-into-model-inputs) → 8.1.1 One-Hot Encoding (Unordered / Nominal Categories)

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8.1 · Encoding Categorical Data](README.md#turn-category-names-into-model-inputs) introduces how to explain how to represent a category without inventing numerical distance.

**Before you start.** A category names a group. Encoding turns that name into one or more numerical entries with a declared meaning. [Revisit 6.2.1 · Statistical Data Types](../../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Give an unordered category its own column](#lesson-8-1-1-part-1) · [2. Work it out · Encode a channel in a declared order of indicator columns](#lesson-8-1-1-part-2) · [3. Model and app · What vector represents phone in the approved channel layout?](#lesson-8-1-1-part-3) · [Practice and answers](#lesson-8-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 3 of 31 in this chapter**
> 📍 Course step 138 of 579 · Current lesson 8.1.1
>
> **[Next → 8.1.2 Encode a true order explicitly](02-encode-a-true-order-explicitly.md#encode-a-true-order-explicitly)**
>
> [← Previous · 8.1 Turn category names into model inputs](README.md#turn-category-names-into-model-inputs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-1-1)

<!-- learning-navigation: end 8.1.1 top -->

</details>

<a id="lesson-8-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 8.1.1 / Steps 1–3 · Give an unordered category its own column</strong></p>

<a id="lesson-8-1-1-step-1"></a>

## 1. Introduction: build intuition

Under headings email and phone, mark email as [1, 0]. How many indicators are active for a known category?

Use individual indicators for nominal names and record the training order.

<a id="lesson-8-1-1-step-2"></a>

## 2. What it is and why it matters

Declare columns Red,Blue,Green. A Green row has zero in Red and Blue and one in Green. The sum is one. An unknown Purple maps to all zeros under the chosen ignore policy. Preserve that policy after fitting.

With an intercept in an unregularized linear model, retaining all indicators creates a linear dependency because they sum to one. Dropping one reference column removes that particular dependency. Regularized models can use all columns, and dropping changes the symmetry of the penalty. Large vocabularies create many sparse columns. Consider rare grouping or another encoding, selected on development data. One-hot encoding does not decide which category is more useful.

**In the shared project.** Feature engineering builds useful inputs out of available measurements. Feature selection chooses which to keep. A transformation learned using later rows gives the model information it would not have had.

<a id="lesson-8-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Encode a category when a numerical model needs it. A genuine count already has a meaningful numerical distance.

Use separate indicators when categories have no intrinsic order and the vocabulary is manageable.

<a id="lesson-8-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 8.1.1 / Steps 4–5 · Work it out · Encode a channel in a declared order of indicator columns</strong></p>

<a id="lesson-8-1-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The two recorded names identify categories. The letters in their names imply neither distance nor rank.

**Miniature example.**

![Input query → "Green". Fitting and representation → Give an unordered category its own column. Checked result → [0, 0, 1].](../../assets/figures/08-feature-engineering-and-feature-selection/01-categorical-encoding/figures/8-1-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Under headings email and phone, mark email as [1, 0]. Use this case to encode a channel in a declared order of indicator columns.

**Worked reasoning.** Draw a box around the headings so the two positions retain their meaning.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>&#x27;Green&#x27;</code> |
| Line 5 · <code>row</code> | <code>[0, 0, 1]</code> |
| Terminal · final line | <code>1</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-1-1.py) contains

```python
from sklearn.preprocessing import OneHotEncoder
query = "Green"
encoder=OneHotEncoder(categories=[["Red","Blue","Green"]],handle_unknown="ignore",sparse_output=False)
encoder.fit([["Red"],["Blue"],["Green"]])
row=encoder.transform([[query]])[0]
assert len(row)==3 and row.sum() in [0,1]
print(row.astype(int).tolist())
print(int(row.sum()))
```

Run

```text
python 08-feature-engineering-and-feature-selection/01-categorical-encoding/examples/8-1-1.py
```

Expected output

```text
[0, 0, 1]
1
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Known categories activate one indicator. Unknown values activate none under this declared policy. A reference-category drop changes interpretation. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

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

<a id="lesson-8-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 8.1.1 / Steps 6–7 · Model and app · What vector represents phone in the approved channel layout?</strong></p>

<a id="lesson-8-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

The order is email, phone, so phone becomes [0,1].

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Use individual indicators for nominal names and record the training order.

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

<a id="quiz-8-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "Red"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-1-1.md) · [Fresh retry](practice/8-1-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-8-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Use individual indicators for nominal names and record the training order.

**Check your understanding.** What vector represents phone in the approved channel layout?

**Try it.** Under the saved email, phone order, encode a phone call. Which entry would change for email?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-1-1)

**You’re ready to continue when you can encode a channel in a declared order of indicator columns** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.1.2 · Ordinal Encoding (Ordered Categories)](02-encode-a-true-order-explicitly.md#encode-a-true-order-explicitly). There you will decide whether a category has an order worth encoding.

<!-- learning-navigation: start 8.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 3 of 31 in this chapter**
> 📍 Course step 138 of 579 · Current lesson 8.1.1
>
> **[Next → 8.1.2 Encode a true order explicitly](02-encode-a-true-order-explicitly.md#encode-a-true-order-explicitly)**
>
> [← Previous · 8.1 Turn category names into model inputs](README.md#turn-category-names-into-model-inputs)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-1-1)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/01-categorical-encoding/figures/8-1-1.png)

<!-- learning-navigation: end 8.1.1 bottom -->
