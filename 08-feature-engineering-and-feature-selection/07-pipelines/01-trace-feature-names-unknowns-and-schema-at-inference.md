<!-- node-id: 8.7.1; role: section -->
# Trace feature names, unknowns and schema at inference

**By the end of this unit, you can verify feature order and width when an incoming category is unfamiliar.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → [8.7 Preprocessing Pipelines](README.md#keep-preprocessing-and-prediction-together) → 8.7.1 Verify a Fitted Transformation at Inference

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8.7 · Preprocessing Pipelines](README.md#keep-preprocessing-and-prediction-together) introduces how to reuse a complete fitted preprocessing chain for prediction.

**Before you start.** A feature is an input to a model. A transformation expresses that input in a form the model can use. [Revisit 7 · Data Cleaning and Preprocessing](../../07-data-cleaning-and-preprocessing/README.md#data-cleaning-and-preprocessing).

<!-- unit-reading-map -->

**In this unit**

[1. Trace feature names, unknowns and schema at inference](#lesson-8-7-1-part-1) · [2. Work it out · Verify feature order and width when an incoming category is unfamiliar](#lesson-8-7-1-part-2) · [3. Model and app · What would a third channel column do to the current estimator?](#lesson-8-7-1-part-3) · [Practice and answers](#lesson-8-7-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.7.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 31 of 31 in this chapter**
> 📍 Course step 166 of 579 · Current lesson 8.7.1
>
> **[Next → 9 Split data for the question you will answer](../../09-data-splitting-validation-strategy-and-data-leakage/README.md#split-data-for-the-question-you-will-answer)**
>
> [← Previous · 8.7 Keep preprocessing and prediction together](README.md#keep-preprocessing-and-prediction-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-7-1)

<!-- learning-navigation: end 8.7.1 top -->

</details>

<a id="lesson-8-7-1-part-1"></a>

<p class="lesson-band"><strong>Section 8.7.1 / Steps 1–3 · Trace feature names, unknowns and schema at inference</strong></p>

<a id="lesson-8-7-1-step-1"></a>

## 1. Introduction: build intuition

Take a new channel the encoder has never seen. Which raw field becomes which numerical column?

Trace a named feature through validation, its saved encoded position and the response warning.

<a id="lesson-8-7-1-step-2"></a>

## 2. What it is and why it matters

Declare raw names items and service. Fit the median replacement on training item counts 1,2,4,5, so a missing count becomes three. The category vocabulary is express and std in the fitted library order. Numeric output comes first because the transformer lists that branch first. get_feature_names_out records the exact fitted order.

For an unknown drone service, handle_unknown=ignore produces zeros in both service indicators. This is a declared representation, and the raw unknown should remain visible to monitoring. A missing category may need a distinct code or imputation depending on the contract. Reject missing or extra raw field names before the model call when the endpoint contract requires exact fields. A DataFrame lets selection use column names; a positional array requires a strict positional schema.

The script checks rejection of an unexpected field, transforms the fresh query, serializes the fitted preprocessing and proves transform parity on reload. Extending it to a model requires the prediction-parity check in the parent topic. Changes in names, order, category policy or learned values create a new artifact version and require compatibility checks.

**In the shared project.** Feature engineering builds useful inputs out of available measurements. Feature selection chooses which to keep. A transformation learned using later rows gives the model information it would not have had.

<a id="lesson-8-7-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Transform information that exists at prediction time. If the raw observation is unavailable or invalid, address that before choosing a numerical representation.

Validate raw names and units before encoding and keep the numerical vector consistent with the saved model.

<a id="lesson-8-7-1-part-2"></a>

<p class="lesson-band"><strong>Section 8.7.1 / Steps 4–5 · Work it out · Verify feature order and width when an incoming category is unfamiliar</strong></p>

<a id="lesson-8-7-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The two recorded names identify categories. The letters in their names imply neither distance nor rank.

**Miniature example.**

![Input query → (None,"drone"). Fitting and representation → Trace feature names, unknowns and schema at inference. Checked result → [[3.0, 0.0, 0.0]].](../../assets/figures/08-feature-engineering-and-feature-selection/07-pipelines/figures/8-7-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-7-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Take a new channel the encoder has never seen. Use this case to verify feature order and width when an incoming category is unfamiliar.

**Worked reasoning.** Count the output slots before scoring. The fallback can change their values, but the model still needs its fitted number and order of inputs.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.7.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 7 · <code>query</code> | <code>[None, &#x27;drone&#x27;]</code> |
| Line 11 · <code>request</code> | <code>{&#x27;items&#x27;: None, &#x27;service&#x27;: &#x27;drone&#x27;}</code> |
| Line 20 · <code>bad</code> | <code>{&#x27;items&#x27;: None, &#x27;service&#x27;: &#x27;drone&#x27;, &#x27;post_call_duration&#x27;: 99}</code> |
| Terminal · final line | <code>extra field rejected True</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-7-1.py) contains

```python
import pickle
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
query = (None,"drone")
training=pd.DataFrame({"items":[1,2,4,5],"service":["std","express","std","express"]})
transform=ColumnTransformer([("number",SimpleImputer(strategy="median"),["items"]),("category",OneHotEncoder(handle_unknown="ignore",sparse_output=False),["service"])])
transform.fit(training)
request=dict(zip(["items","service"],query))
def validate_schema(raw):
    if set(raw)!={"items","service"}:
        raise ValueError("request needs items and service only")
validate_schema(request)
future=pd.DataFrame([request])
encoded=transform.transform(future)
restored=pickle.loads(pickle.dumps(transform))
assert np.allclose(encoded,restored.transform(future),atol=1e-12)
bad=dict(request,post_call_duration=99)
try:
    validate_schema(bad)
except ValueError:
    rejected=True
else:
    raise AssertionError("extra raw field accepted")
print(transform.get_feature_names_out().tolist())
print(encoded.tolist())
print("extra field rejected",rejected)
```

Run

```text
python 08-feature-engineering-and-feature-selection/07-pipelines/examples/8-7-1.py
```

Expected output

```text
['number__items', 'category__service_express', 'category__service_std']
[[3.0, 0.0, 0.0]]
extra field rejected True
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The schema check and output-column order are explicit. Unknown service indicators are zero while the training-only numeric replacement stays three. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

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

<a id="lesson-8-7-1-part-3"></a>

<p class="lesson-band"><strong>Section 8.7.1 / Steps 6–7 · Model and app · What would a third channel column do to the current estimator?</strong></p>

<a id="lesson-8-7-1-step-6"></a>

## 6. Show how to apply the concept to a model

It would change the expected width. The frozen unknown-category path uses two zero indicators instead.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-7-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Trace a named feature through validation, its saved encoded position and the response warning.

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

<a id="quiz-8-7-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = (6,"std")`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-7-1.md) · [Fresh retry](practice/8-7-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-8-7-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Trace a named feature through validation, its saved encoded position and the response warning.

**Check your understanding.** What would a third channel column do to the current estimator?

**Try it.** Send the constructed valid channel sms with one earlier contact. Which part of the representation stays fixed and which response field signals unfamiliarity?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-7-1)

**You’re ready to continue when you can verify feature order and width when an incoming category is unfamiliar** on the closing exercise and explain how you checked your answer.

**Next unit.** [9 · Data Splitting, Validation Strategy, and Data Leakage](../../09-data-splitting-validation-strategy-and-data-leakage/README.md#split-data-for-the-question-you-will-answer). There you will design a split that tests future calls from previously unseen customers.

<!-- learning-navigation: start 8.7.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 31 of 31 in this chapter**
> 📍 Course step 166 of 579 · Current lesson 8.7.1
>
> **[Next → 9 Split data for the question you will answer](../../09-data-splitting-validation-strategy-and-data-leakage/README.md#split-data-for-the-question-you-will-answer)**
>
> [← Previous · 8.7 Keep preprocessing and prediction together](README.md#keep-preprocessing-and-prediction-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-7-1)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/07-pipelines/figures/8-7-1.png)

<!-- learning-navigation: end 8.7.1 bottom -->
