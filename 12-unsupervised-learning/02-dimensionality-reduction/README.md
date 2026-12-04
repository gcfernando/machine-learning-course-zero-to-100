<!-- node-id: 12.2; role: topic -->
# Separate compression from grouping

**By the end of this unit, you can distinguish representing inputs with fewer numbers from assigning groups.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → 12.2 Dimensionality Reduction

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 12.2.1 | Section | [Inspect a fitted linear decomposition](01-inspect-a-fitted-linear-decomposition.md#inspect-a-fitted-linear-decomposition) |
| 12.2.2 | Section | [Treat a neighborhood embedding as a visualization](02-treat-a-neighborhood-embedding-as-a-visualization.md#treat-a-neighborhood-embedding-as-a-visualization) |
| 12.2.3 | Section | [Train a small reconstruction network](03-train-a-small-reconstruction-network.md#train-a-small-reconstruction-network) |
| 12.2.4 | Section | [Identify the labels used by discriminant analysis](04-identify-the-labels-used-by-discriminant-analysis.md#identify-the-labels-used-by-discriminant-analysis) |
| 12.2.5 | Section | [Compare a random projection with a fitted variance direction](05-compare-a-random-projection-with-a-fitted-variance-direction.md#compare-a-random-projection-with-a-fitted-variance-direction) |

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12 · Unsupervised Learning](../README.md#unsupervised-learning) introduces how to select a useful question that can be studied without subscription labels.

**Before you start.** A projection represents a point with coordinates along chosen directions. It can discard information. [Revisit 2.1.1 · Vectors and Matrices](../../02-mathematical-foundations/01-linear-algebra/01-vectors-and-matrices.md#vectors-and-matrices).

<!-- unit-reading-map -->

**In this unit**

[1. Separate compression from grouping](#lesson-12-2-part-1) · [2. Work it out · Distinguish representing inputs with fewer numbers from assigning groups](#lesson-12-2-part-2) · [3. Model and app · How can four rows be compressed without establishing the number of segments?](#lesson-12-2-part-3) · [Practice and answers](#lesson-12-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 10 of 23 in this chapter**
> 📍 Course step 228 of 579 · Current lesson 12.2
>
> **[Next → 12.2.1 Inspect a fitted linear decomposition](01-inspect-a-fitted-linear-decomposition.md#inspect-a-fitted-linear-decomposition)**
>
> [← Previous · 12.1.7 Hand-trace a responsibility and inspect stability](../01-clustering/07-hand-trace-a-responsibility-and-inspect-stability.md#hand-trace-a-responsibility-and-inspect-stability)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-2)

<!-- learning-navigation: end 12.2 top -->

</details>

<a id="lesson-12-2-part-1"></a>

<p class="lesson-band"><strong>Topic 12.2 / Steps 1–3 · Separate compression from grouping</strong></p>

<a id="lesson-12-2-step-1"></a>

## 1. Introduction: build intuition

A three-number input can become a point on a two-dimensional map. What information remains in fewer coordinates?

Encoding four rows as two repeated patterns compresses their descriptions.

<a id="lesson-12-2-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What information remains in fewer coordinates? Measurements [1,2],[2,4],[3,6] lie on one line. A one-dimensional representation can retain their position along that line. This reduces coordinates without declaring discrete groups. PCA chooses directions of training variance; choosing two clusters asks a different question.

Fit the reduction using only permitted training records and reuse it for new samples. Centering, scaling and the number of components affect the representation. A component with small variance may still matter for a target. Evaluate reconstruction and the downstream task separately. Compression, denoising and visualization have different success criteria.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use fewer coordinates for representation or inspection. A good picture alone cannot establish predictive value or preserve every distance.

Choose compression for a compact representation and clustering for group assignments.

<a id="lesson-12-2-part-2"></a>

<p class="lesson-band"><strong>Topic 12.2 / Steps 4–5 · Work it out · Distinguish representing inputs with fewer numbers from assigning groups</strong></p>

<a id="lesson-12-2-step-4"></a>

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

![Input or setting - [4,8]. Method - Separate compression from grouping. Checked result - [[4.0, 8.0]].](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A three-number input can become a point on a two-dimensional map. Use this case to distinguish representing inputs with fewer numbers from assigning groups.

**Worked reasoning.** There is still no group label until a separate grouping rule is applied.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>query</code> | <code>[4, 8]</code> |
| Line 5 · <code>compressed</code> | <code>[[4.47214]]</code> |
| Line 6 · <code>restored</code> | <code>[[4, 8]]</code> |
| Terminal · final line | <code>0.0</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-2.py) contains

```python
import numpy as np
from sklearn.decomposition import PCA
query = [4,8]
model=PCA(1).fit([[1,2],[2,4],[3,6]])
compressed=model.transform([query])
restored=model.inverse_transform(compressed)
print(compressed.shape)
print(np.round(restored,4).tolist())
print(round(float(np.mean((np.array([query])-restored)**2)),6))
```

Run

```text
python 12-unsupervised-learning/02-dimensionality-reduction/examples/12-2.py
```

Expected output

```text
(1, 1)
[[4.0, 8.0]]
0.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

A reconstruction error measures lost geometry under this representation. It is not a classification accuracy or a causal grouping. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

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

<a id="lesson-12-2-part-3"></a>

<p class="lesson-band"><strong>Topic 12.2 / Steps 6–7 · Model and app · How can four rows be compressed without establishing the number of segments?</strong></p>

<a id="lesson-12-2-step-6"></a>

## 6. Show how to apply the concept to a model

Encoding four rows as two repeated patterns compresses their descriptions. It leaves the number of customer segments undecided.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

It leaves the number of customer segments undecided.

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

<a id="quiz-12-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [5,10]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-2.md) · [Fresh retry](practice/12-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

## Sections

- [12.2.1 — Inspect a fitted linear decomposition](01-inspect-a-fitted-linear-decomposition.md)
- [12.2.2 — Treat a neighborhood embedding as a visualization](02-treat-a-neighborhood-embedding-as-a-visualization.md)
- [12.2.3 — Train a small reconstruction network](03-train-a-small-reconstruction-network.md)
- [12.2.4 — Identify the labels used by discriminant analysis](04-identify-the-labels-used-by-discriminant-analysis.md)
- [12.2.5 — Compare a random projection with a fitted variance direction](05-compare-a-random-projection-with-a-fitted-variance-direction.md)

<a id="lesson-12-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Encoding four rows as two repeated patterns compresses their descriptions. It leaves the number of customer segments undecided.

**Check your understanding.** How can four rows be compressed without establishing the number of segments?

**Try it.** Does representing the call inputs with two coordinates instead of three also assign a cluster label?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-2)

**You’re ready to continue when you can distinguish representing inputs with fewer numbers from assigning groups** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.2.1 · Linear Methods](01-inspect-a-fitted-linear-decomposition.md#inspect-a-fitted-linear-decomposition). There you will reuse a learned center and projection direction on a new input.

<!-- learning-navigation: start 12.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 10 of 23 in this chapter**
> 📍 Course step 228 of 579 · Current lesson 12.2
>
> **[Next → 12.2.1 Inspect a fitted linear decomposition](01-inspect-a-fitted-linear-decomposition.md#inspect-a-fitted-linear-decomposition)**
>
> [← Previous · 12.1.7 Hand-trace a responsibility and inspect stability](../01-clustering/07-hand-trace-a-responsibility-and-inspect-stability.md#hand-trace-a-responsibility-and-inspect-stability)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-2)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2.png)

<!-- learning-navigation: end 12.2 bottom -->
