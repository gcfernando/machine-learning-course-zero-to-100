<!-- node-id: 12.2.4; role: section -->
# Identify the labels used by discriminant analysis

**By the end of this unit, you can identify when a lower-dimensional representation used supervision.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → [12.2 Dimensionality Reduction](README.md#separate-compression-from-grouping) → 12.2.4 Supervised Dimensionality Reduction

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12.2 · Dimensionality Reduction](README.md#separate-compression-from-grouping) introduces how to distinguish representing inputs with fewer numbers from assigning groups.

**Before you start.** A projection represents a point with coordinates along chosen directions. It can discard information. [Revisit 2.1.1 · Vectors and Matrices](../../02-mathematical-foundations/01-linear-algebra/01-vectors-and-matrices.md#vectors-and-matrices).

<!-- unit-reading-map -->

**In this unit**

[1. Identify the labels used by discriminant analysis](#lesson-12-2-4-part-1) · [2. Work it out · Identify when a lower-dimensional representation used supervision](#lesson-12-2-4-part-2) · [3. Model and app · Why does discriminant analysis need the training labels?](#lesson-12-2-4-part-3) · [Practice and answers](#lesson-12-2-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.2.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 14 of 23 in this chapter**
> 📍 Course step 232 of 579 · Current lesson 12.2.4
>
> **[Next → 12.2.5 Compare a random projection with a fitted variance direction](05-compare-a-random-projection-with-a-fitted-variance-direction.md#compare-a-random-projection-with-a-fitted-variance-direction)**
>
> [← Previous · 12.2.3 Train a small reconstruction network](03-train-a-small-reconstruction-network.md#train-a-small-reconstruction-network)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-2-4)

<!-- learning-navigation: end 12.2.4 top -->

</details>

<a id="lesson-12-2-4-part-1"></a>

<p class="lesson-band"><strong>Section 12.2.4 / Steps 1–3 · Identify the labels used by discriminant analysis</strong></p>

<a id="lesson-12-2-4-step-1"></a>

## 1. Introduction: build intuition

Ask what information determined the new direction. Why is Linear Discriminant Analysis supervised?

Discriminant analysis needs class labels when fitting a projection.

<a id="lesson-12-2-4-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Why is Linear Discriminant Analysis supervised? It uses class labels to find directions with strong between-class separation relative to within-class variation. With C classes it has at most C minus one discriminant components, also bounded by input dimension. A binary problem therefore has at most one discriminant component.

PCA ignores target labels and maximizes training variance, which can emphasize a nuisance direction. LDA can instead emphasize class separation, but label use places it inside target-aware fitting and selection folds. Latent Dirichlet Allocation is a different topic model also abbreviated LDA. The fixture fits a one-dimensional discriminant for two synthetic classes and reuses it on a new point.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-2-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use fewer coordinates for representation or inspection. A good picture alone cannot establish predictive value or preserve every distance.

Use discriminant analysis when class labels are available and class separation is the intended criterion.

<a id="lesson-12-2-4-part-2"></a>

<p class="lesson-band"><strong>Section 12.2.4 / Steps 4–5 · Work it out · Identify when a lower-dimensional representation used supervision</strong></p>

<a id="lesson-12-2-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

One customer contributes a first and a second opportunity. Hiding an outcome for practice must leave it distinct from a recorded zero.

**Miniature example.**

![Input or setting - [3,0]. Method - Identify the labels used by discriminant analysis. Checked result - [1].](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2-4.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-2-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Ask what information determined the new direction. Use this case to identify when a lower-dimensional representation used supervision.

**Worked reasoning.** If subscription outcomes guided its choice, fitting the projection already used labels.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.2.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>[3, 0]</code> |
| Line 3 · <code>X</code> | <code>[[0, 0], [0, 1], [1, 0], [1, 2], [3, 0], [3, 1], [4, 0], [4, 2]]</code> |
| Line 4 · <code>y</code> | <code>[0, 0, 0, 0, 1, 1, 1, 1]</code> |
| Terminal · final line | <code>[1]</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-2-4.py) contains

```python
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
query = [3,0]
X=[[0,0],[0,1],[1,0],[1,2],[3,0],[3,1],[4,0],[4,2]]
y=[0,0,0,0,1,1,1,1]
model=LinearDiscriminantAnalysis(n_components=1).fit(X,y)
print(model.transform([query]).shape)
print(model.predict([query]).tolist())
assert len(set(y))-1==1
```

Run

```text
python 12-unsupervised-learning/02-dimensionality-reduction/examples/12-2-4.py
```

Expected output

```text
(1, 1)
[1]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The label-dependent direction is learned from training only. New-row class probabilities or predictions need their own calibration and evaluation. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · labels</summary>

**Hand check on the call records.** For this constructed experiment reveal the first of each customer's two labels. This leaves 48 visible and 48 hidden labels, with all 96 input rows still present. Fourteen of the visible outcomes are positive.

From the course folder run `python projects/pre-call/course_cases.py labels`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (labels)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `visible_labels` = `48`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    visible = [r for r in train if r["call_id"].endswith("-0")]
    print(len(visible), len(train) - len(visible))
    print(sum(r["subscribed_within_7d"] for r in visible))

</details>

<a id="lesson-12-2-4-part-3"></a>

<p class="lesson-band"><strong>Section 12.2.4 / Steps 6–7 · Model and app · Why does discriminant analysis need the training labels?</strong></p>

<a id="lesson-12-2-4-step-6"></a>

## 6. Show how to apply the concept to a model

Discriminant analysis needs class labels when fitting a projection. Hiding those labels changes which methods are feasible.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-2-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Hiding those labels changes which methods are feasible.

The form accepts predictors only. The actual seven-day outcome is recorded later and cannot be supplied as a substitute for an input.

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

<a id="quiz-12-2-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [0,1]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-2-4.md) · [Fresh retry](practice/12-2-4.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-12-2-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Discriminant analysis needs class labels when fitting a projection. Hiding those labels changes which methods are feasible.

**Check your understanding.** Why does discriminant analysis need the training labels?

**Try it.** Could a discriminant projection that was fitted using subscription labels qualify as an entirely unsupervised representation?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-2-4)

**You’re ready to continue when you can identify when a lower-dimensional representation used supervision** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.2.5 · Compare Random Projections With PCA](05-compare-a-random-projection-with-a-fitted-variance-direction.md#compare-a-random-projection-with-a-fitted-variance-direction). There you will name the fitted quantities needed to reproduce a projection.

<!-- learning-navigation: start 12.2.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 14 of 23 in this chapter**
> 📍 Course step 232 of 579 · Current lesson 12.2.4
>
> **[Next → 12.2.5 Compare a random projection with a fitted variance direction](05-compare-a-random-projection-with-a-fitted-variance-direction.md#compare-a-random-projection-with-a-fitted-variance-direction)**
>
> [← Previous · 12.2.3 Train a small reconstruction network](03-train-a-small-reconstruction-network.md#train-a-small-reconstruction-network)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-2-4)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2-4.png)

<!-- learning-navigation: end 12.2.4 bottom -->
