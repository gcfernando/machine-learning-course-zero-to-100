<!-- node-id: 8.6; role: topic -->
# Reduce dimensions without using future outcomes

**By the end of this unit, you can fit a reduced-coordinate representation without borrowing future input data.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → 8.6 Dimensionality Reduction as Feature Engineering

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8 · Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) introduces how to turn the available call fields into an ordered row a model can use.

**Before you start.** A feature is an input to a model. A transformation expresses that input in a form the model can use. [Revisit 7 · Data Cleaning and Preprocessing](../../07-data-cleaning-and-preprocessing/README.md#data-cleaning-and-preprocessing).

<!-- unit-reading-map -->

**In this unit**

[1. Reduce dimensions without using future outcomes](#lesson-8-6-part-1) · [2. Work it out · Fit a reduced-coordinate representation without borrowing future input data](#lesson-8-6-part-2) · [3. Model and app · Are the two channel indicators compressed without loss by dropping an arbitrary singular direction?](#lesson-8-6-part-3) · [Practice and answers](#lesson-8-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 29 of 31 in this chapter**
> 📍 Course step 164 of 579 · Current lesson 8.6
>
> **[Next → 8.7 Keep preprocessing and prediction together](../07-pipelines/README.md#keep-preprocessing-and-prediction-together)**
>
> [← Previous · 8.5.6 Measure how a selected feature changes across folds](../05-feature-selection/06-measure-how-a-selected-feature-changes-across-folds.md#measure-how-a-selected-feature-changes-across-folds)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-6)

<!-- learning-navigation: end 8.6 top -->

</details>

<a id="lesson-8-6-part-1"></a>

<p class="lesson-band"><strong>Topic 8.6 / Steps 1–3 · Reduce dimensions without using future outcomes</strong></p>

<a id="lesson-8-6-step-1"></a>

## 1. Introduction: build intuition

A future row has no label but still changes a fitted projection if included. Can two correlated measurements share a smaller representation?

Fit a projection inside the training boundary and save the projection if later inputs use it.

<a id="lesson-8-6-step-2"></a>

## 2. What it is and why it matters

If training rows are [1,2],[2,4],[3,6], both columns lie on one line. PCA centers the data and chooses orthogonal directions of maximal training variance. A one-component representation can reconstruct these noiseless collinear rows. Components and signs are fitted representation choices; their signs can flip without changing the reconstructed geometry.

Truncated SVD can work on sparse text matrices without the same centering step. Autoencoders learn nonlinear compression through reconstruction training. Linear Discriminant Analysis uses labels to find separating directions and therefore requires target-aware fitting boundaries. Dimension reduction can discard a low-variance feature useful for prediction. Fit the reducer inside each development fold and evaluate the downstream task, not just the variance retained.

**In the shared project.** Feature engineering builds useful inputs out of available measurements. Feature selection chooses which to keep. A transformation learned using later rows gives the model information it would not have had.

<a id="lesson-8-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Transform information that exists at prediction time. If the raw observation is unavailable or invalid, address that before choosing a numerical representation.

Fit dimension reduction on permitted training data and reuse its axes for all later calls.

<a id="lesson-8-6-part-2"></a>

<p class="lesson-band"><strong>Topic 8.6 / Steps 4–5 · Work it out · Fit a reduced-coordinate representation without borrowing future input data</strong></p>

<a id="lesson-8-6-step-4"></a>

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

![Input query → [4,8]. Fitting and representation → Reduce dimensions without using future outcomes. Checked result → [[4.0, 8.0]].](../../assets/figures/08-feature-engineering-and-feature-selection/06-dimensionality-reduction/figures/8-6.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A future row has no label but still changes a fitted projection if included. Use this case to fit a reduced-coordinate representation without borrowing future input data.

**Worked reasoning.** Keep it outside the fit and transform it afterward using the training rule.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>query</code> | <code>[4, 8]</code> |
| Line 5 · <code>encoded</code> | <code>[[4.47214]]</code> |
| Line 6 · <code>reconstructed</code> | <code>[[4, 8]]</code> |
| Terminal · final line | <code>0.0</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-6.py) contains

```python
import numpy as np
from sklearn.decomposition import PCA
query = [4,8]
transform=PCA(n_components=1).fit([[1,2],[2,4],[3,6]])
encoded=transform.transform([query])
reconstructed=transform.inverse_transform(encoded)
print(transform.n_components_)
print(np.round(reconstructed,4).tolist())
print(round(float(np.mean((np.asarray([query])-reconstructed)**2)),6))
assert transform.explained_variance_ratio_[0]>.9999
```

Run

```text
python 08-feature-engineering-and-feature-selection/06-dimensionality-reduction/examples/8-6.py
```

Expected output

```text
1
[[4.0, 8.0]]
0.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

A query off the fitted line has nonzero reconstruction error. Retained training variance does not guarantee preserved target information. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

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

<a id="lesson-8-6-part-3"></a>

<p class="lesson-band"><strong>Topic 8.6 / Steps 6–7 · Model and app · Are the two channel indicators compressed without loss by dropping an arbitrary singular direction?</strong></p>

<a id="lesson-8-6-step-6"></a>

## 6. Show how to apply the concept to a model

In the four-row example both singular values match. Their sizes supply no preferred direction for that choice.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Fit a projection inside the training boundary and save the projection if later inputs use it.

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

<a id="quiz-8-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [5,10]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-6.md) · [Fresh retry](practice/8-6.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-8-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Fit a projection inside the training boundary and save the projection if later inputs use it.

**Check your understanding.** Are the two channel indicators compressed without loss by dropping an arbitrary singular direction?

**Try it.** If a projection is fitted using all future call inputs but no labels, is the final evaluation independent of future data?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-6)

**You’re ready to continue when you can fit a reduced-coordinate representation without borrowing future input data** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.7 · Preprocessing Pipelines](../07-pipelines/README.md#keep-preprocessing-and-prediction-together). There you will reuse a complete fitted preprocessing chain for prediction.

<!-- learning-navigation: start 8.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 29 of 31 in this chapter**
> 📍 Course step 164 of 579 · Current lesson 8.6
>
> **[Next → 8.7 Keep preprocessing and prediction together](../07-pipelines/README.md#keep-preprocessing-and-prediction-together)**
>
> [← Previous · 8.5.6 Measure how a selected feature changes across folds](../05-feature-selection/06-measure-how-a-selected-feature-changes-across-folds.md#measure-how-a-selected-feature-changes-across-folds)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-6)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/06-dimensionality-reduction/figures/8-6.png)

<!-- learning-navigation: end 8.6 bottom -->
