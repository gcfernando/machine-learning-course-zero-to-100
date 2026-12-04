<!-- node-id: 8.7; role: topic -->
# Keep preprocessing and prediction together

**By the end of this unit, you can reuse a complete fitted preprocessing chain for prediction.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → 8.7 Preprocessing Pipelines

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 8.7.1 | Section | [Trace feature names, unknowns and schema at inference](01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference) |

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8 · Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) introduces how to turn the available call fields into an ordered row a model can use.

**Before you start.** A feature is an input to a model. A transformation expresses that input in a form the model can use. [Revisit 7 · Data Cleaning and Preprocessing](../../07-data-cleaning-and-preprocessing/README.md#data-cleaning-and-preprocessing).

<!-- unit-reading-map -->

**In this unit**

[1. Keep preprocessing and prediction together](#lesson-8-7-part-1) · [2. Work it out · Reuse a complete fitted preprocessing chain for prediction](#lesson-8-7-part-2) · [3. Model and app · What would two identical coefficient arrays fail to establish about two services?](#lesson-8-7-part-3) · [Practice and answers](#lesson-8-7-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 30 of 31 in this chapter**
> 📍 Course step 165 of 579 · Current lesson 8.7
>
> **[Next → 8.7.1 Trace feature names, unknowns and schema at inference](01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)**
>
> [← Previous · 8.6 Reduce dimensions without using future outcomes](../06-dimensionality-reduction/README.md#reduce-dimensions-without-using-future-outcomes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-7)

<!-- learning-navigation: end 8.7 top -->

</details>

<a id="lesson-8-7-part-1"></a>

<p class="lesson-band"><strong>Topic 8.7 / Steps 1–3 · Keep preprocessing and prediction together</strong></p>

<a id="lesson-8-7-step-1"></a>

## 1. Introduction: build intuition

One count should enter the same model with the same coordinate tomorrow. What exactly must a serving process reload?

Persist feature construction and scoring parameters together to prevent a mismatch at serving time.

<a id="lesson-8-7-step-2"></a>

## 2. What it is and why it matters

A fitted model expects the same numerical representation used during fitting. A pipeline ties fitted preprocessing and prediction into one artifact. ColumnTransformer applies numeric and category transformations to selected columns. The numeric branch imputes missing counts from training and standardizes them. The category branch produces named indicators. Text could have a separate fitted vocabulary/vectorizer.

The fixture's observation is one order at submission, with item count and service as known inputs. Outcome labels are synthetic. We fit on four development-training rows only. A future query is transformed by the fitted branches and predicted without refitting. Persist the complete fitted object and model version. Feature stores add reusable, point-in-time-correct features with lineage and freshness controls; they do not automatically prevent training–serving skew.

This lesson serializes only an artifact generated in the same process, checks its byte digest, reloads it and proves prediction parity. Pickle/joblib can execute code when loaded, so this demonstration's trust condition matters. Use a reviewed artifact source, fixed environment and explicit schema before deploying a stored model. A matching digest verifies expected bytes, while the trustworthiness of the approved source needs its own control.

**In the shared project.** Feature engineering builds useful inputs out of available measurements. Feature selection chooses which to keep. A transformation learned using later rows gives the model information it would not have had.

<a id="lesson-8-7-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Transform information that exists at prediction time. If the raw observation is unavailable or invalid, address that before choosing a numerical representation.

Package transformations and prediction together when either one depends on fitted values or feature order.

<a id="lesson-8-7-part-2"></a>

<p class="lesson-band"><strong>Topic 8.7 / Steps 4–5 · Work it out · Reuse a complete fitted preprocessing chain for prediction</strong></p>

<a id="lesson-8-7-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![Input query → (3,"express"). Fitting and representation → Keep preprocessing and prediction together. Checked result → [[0.5227, 0.4773]].](../../assets/figures/08-feature-engineering-and-feature-selection/07-pipelines/figures/8-7.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-7-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** One count should enter the same model with the same coordinate tomorrow. Use this case to reuse a complete fitted preprocessing chain for prediction.

**Worked reasoning.** Save its fitted center and scale alongside the weights so incoming traffic cannot move its ruler.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.7.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 9 · <code>query</code> | <code>[3, &#x27;express&#x27;]</code> |
| Line 14 · <code>before</code> | <code>[[0.522737, 0.477263]]</code> |
| Line 16 · <code>approved</code> | <code>&#x27;2bf700dadcda60408bb4843739ba4400917ef922d4b85c5cf626671165b6bf27&#x27;</code> |
| Terminal · final line | <code>reload parity True</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-7.py) contains

```python
import pickle,hashlib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
query = (3,"express")
training=pd.DataFrame({"items":[1,2,4,5],"service":["std","express","std","express"]})
features=ColumnTransformer([("number",make_pipeline(SimpleImputer(strategy="median"),StandardScaler()),["items"]),("category",OneHotEncoder(handle_unknown="ignore",sparse_output=False),["service"])])
model=make_pipeline(features,LogisticRegression(random_state=0)).fit(training,[0,0,1,1])
future=pd.DataFrame([query],columns=["items","service"])
before=model.predict_proba(future)
blob=pickle.dumps(model)
approved=hashlib.sha256(blob).hexdigest()
assert hashlib.sha256(blob).hexdigest()==approved
restored=pickle.loads(blob)
assert np.allclose(before,restored.predict_proba(future),atol=1e-12)
print(np.round(before,4).tolist())
print("reload parity",True)
```

Run

```text
python 08-feature-engineering-and-feature-selection/07-pipelines/examples/8-7.py
```

Expected output

```text
[[0.5227, 0.4773]]
reload parity True
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Numeric imputation/scaling and category columns travel with the model. The same bytes must produce the same probability for a fixed raw request. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-8-7-part-3"></a>

<p class="lesson-band"><strong>Topic 8.7 / Steps 6–7 · Model and app · What would two identical coefficient arrays fail to establish about two services?</strong></p>

<a id="lesson-8-7-step-6"></a>

## 6. Show how to apply the concept to a model

One could use a different median, scale or category order and produce different scores.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-7-step-7"></a>

## 7. Show the complete client-application-to-model flow

Persist feature construction and scoring parameters together to prevent a mismatch at serving time.

The service verifies the saved model at startup. The version in a successful response identifies the approved artifact used for this request.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": null,
      "channel": "phone"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.29489906679966865,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **29.5%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-8-7"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = (4,"std")`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-7.md) · [Fresh retry](practice/8-7.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

## Sections

- [8.7.1 — Trace feature names, unknowns and schema at inference](01-trace-feature-names-unknowns-and-schema-at-inference.md)

<a id="lesson-8-7-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Persist feature construction and scoring parameters together to prevent a mismatch at serving time.

**Check your understanding.** What would two identical coefficient arrays fail to establish about two services?

**Try it.** A service loads fitted coefficients but estimates a fresh count mean from incoming traffic. What can change for the same caller?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-7)

**You’re ready to continue when you can reuse a complete fitted preprocessing chain for prediction** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.7.1 · Verify a Fitted Transformation at Inference](01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference). There you will verify feature order and width when an incoming category is unfamiliar.

<!-- learning-navigation: start 8.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 30 of 31 in this chapter**
> 📍 Course step 165 of 579 · Current lesson 8.7
>
> **[Next → 8.7.1 Trace feature names, unknowns and schema at inference](01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)**
>
> [← Previous · 8.6 Reduce dimensions without using future outcomes](../06-dimensionality-reduction/README.md#reduce-dimensions-without-using-future-outcomes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-7)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/07-pipelines/figures/8-7.png)

<!-- learning-navigation: end 8.7 bottom -->
