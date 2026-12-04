<!-- node-id: 8.3.2; role: section -->
# Inspect polynomial terms and interactions

**By the end of this unit, you can construct a squared count and a count-by-channel interaction.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → [8.3 Feature Construction](README.md#build-a-feature-that-exists-at-prediction-time) → 8.3.2 Polynomial Features (Feature Expansion)

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8.3 · Feature Construction](README.md#build-a-feature-that-exists-at-prediction-time) introduces how to construct a derived input using only information available before contact.

**Before you start.** A feature is an input to a model. A transformation expresses that input in a form the model can use. [Revisit 7 · Data Cleaning and Preprocessing](../../07-data-cleaning-and-preprocessing/README.md#data-cleaning-and-preprocessing).

<!-- unit-reading-map -->

**In this unit**

[1. Inspect polynomial terms and interactions](#lesson-8-3-2-part-1) · [2. Work it out · Construct a squared count and a count-by-channel interaction](#lesson-8-3-2-part-2) · [3. Model and app · What does count multiplied by the email indicator represent?](#lesson-8-3-2-part-3) · [Practice and answers](#lesson-8-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 17 of 31 in this chapter**
> 📍 Course step 152 of 579 · Current lesson 8.3.2
>
> **[Next → 8.3.3 Give domain features units and a cutoff](03-give-domain-features-units-and-a-cutoff.md#give-domain-features-units-and-a-cutoff)**
>
> [← Previous · 8.3.1 Declare bin edges and boundary inclusion](01-declare-bin-edges-and-boundary-inclusion.md#declare-bin-edges-and-boundary-inclusion)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-3-2)

<!-- learning-navigation: end 8.3.2 top -->

</details>

<a id="lesson-8-3-2-part-1"></a>

<p class="lesson-band"><strong>Section 8.3.2 / Steps 1–3 · Inspect polynomial terms and interactions</strong></p>

<a id="lesson-8-3-2-step-1"></a>

## 1. Introduction: build intuition

A count of two gives a square of four. How can a linear prediction use a curved representation?

Interaction terms can express different slopes across channels at the cost of more fitted terms.

<a id="lesson-8-3-2-step-2"></a>

## 2. What it is and why it matters

For input two, squared and cubed values are four and eight. For two inputs x1 and x2, degree two adds their squares and product. For [2,3], these are [2,3,4,6,9] when no bias column is included. A linear model on these columns can express curvature and interactions.

PolynomialFeatures expands the representation according to a declared degree. Feature counts grow quickly with inputs and degree. The product term assumes joint effects that differ from separate contributions. Standardize and regularize within a pipeline where appropriate, and compare the degree on development data. If a separate model already has an intercept, including a constant bias feature can be redundant.

**In the shared project.** Feature engineering builds useful inputs out of available measurements. Feature selection chooses which to keep. A transformation learned using later rows gives the model information it would not have had.

<a id="lesson-8-3-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Transform information that exists at prediction time. If the raw observation is unavailable or invalid, address that before choosing a numerical representation.

Try interactions when one feature’s effect may depend on another. Evaluate added flexibility inside training folds.

<a id="lesson-8-3-2-part-2"></a>

<p class="lesson-band"><strong>Section 8.3.2 / Steps 4–5 · Work it out · Construct a squared count and a count-by-channel interaction</strong></p>

<a id="lesson-8-3-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Four channel names occupy just two distinct positions when written as indicators. Equal positions do not imply equal outcomes.

![Two distinct events coincide in feature space](../../assets/figures/pre-call/two-calls.png)

*Two distinct events coincide in feature space.*

**Miniature example.**

![Input query → [2,3]. Fitting and representation → Inspect polynomial terms and interactions. Checked result → [[2, 3, 4, 6, 9]].](../../assets/figures/08-feature-engineering-and-feature-selection/03-feature-construction/figures/8-3-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A count of two gives a square of four. Use this case to construct a squared count and a count-by-channel interaction.

**Worked reasoning.** Multiply two by an email indicator of one to obtain two, or by zero to obtain zero for a non-email row.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.3.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>[2, 3]</code> |
| Line 4 · <code>row</code> | <code>[[2, 3, 4, 6, 9]]</code> |
| Terminal · final line | <code>[[2, 3, 4, 6, 9]]</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-3-2.py) contains

```python
from sklearn.preprocessing import PolynomialFeatures
query = [2,3]
poly=PolynomialFeatures(degree=2,include_bias=False).fit([[1,1]])
row=poly.transform([query])
print(poly.get_feature_names_out(["items","weight"]).tolist())
print(row.astype(int).tolist())
assert row.shape==(1,5)
```

Run

```text
python 08-feature-engineering-and-feature-selection/03-feature-construction/examples/8-3-2.py
```

Expected output

```text
['items', 'weight', 'items^2', 'items weight', 'weight^2']
[[2, 3, 4, 6, 9]]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The output order must travel with the model. The product column is an interaction, not an extra raw observation. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · representation</summary>

**Hand check on the call records.** Write a row per call in email, phone order: (0,1), (0,1), (1,0), (1,0). Count four rows, two columns and two distinct row values. Each column has squared length two.

From the course folder run `python projects/pre-call/course_cases.py representation`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (representation)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `shape` = `[4, 2]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    channels = ("email", "phone")
    encoded = [tuple(int(r["channel"] == c) for c in channels) for r in train[:4]]
    print(encoded, len(set(encoded)))

</details>

<a id="lesson-8-3-2-part-3"></a>

<p class="lesson-band"><strong>Section 8.3.2 / Steps 6–7 · Model and app · What does count multiplied by the email indicator represent?</strong></p>

<a id="lesson-8-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

It preserves the count for an email and becomes zero for phone. A model using that term needs a corresponding coefficient.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Interaction terms can express different slopes across channels at the cost of more fitted terms.

The browser submits a raw count and a name. The model's numeric array is constructed on the server in saved order, so the user need not know which position denotes email.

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

<a id="quiz-8-3-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [3,4]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-3-2.md) · [Fresh retry](practice/8-3-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-8-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Interaction terms can express different slopes across channels at the cost of more fitted terms.

**Check your understanding.** What does count multiplied by the email indicator represent?

**Try it.** For count 3 with email indicator 1, compute the squared count and their interaction. What happens to the interaction for phone?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-3-2)

**You’re ready to continue when you can construct a squared count and a count-by-channel interaction** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.3.3 · Domain-Driven Features](03-give-domain-features-units-and-a-cutoff.md#give-domain-features-units-and-a-cutoff). There you will define a historical count with a precise unit and time window.

<!-- learning-navigation: start 8.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 17 of 31 in this chapter**
> 📍 Course step 152 of 579 · Current lesson 8.3.2
>
> **[Next → 8.3.3 Give domain features units and a cutoff](03-give-domain-features-units-and-a-cutoff.md#give-domain-features-units-and-a-cutoff)**
>
> [← Previous · 8.3.1 Declare bin edges and boundary inclusion](01-declare-bin-edges-and-boundary-inclusion.md#declare-bin-edges-and-boundary-inclusion)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-3-2)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/03-feature-construction/figures/8-3-2.png)

<!-- learning-navigation: end 8.3.2 bottom -->
