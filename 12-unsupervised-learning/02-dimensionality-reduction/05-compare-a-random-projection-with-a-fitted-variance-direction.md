<!-- node-id: 12.2.5; role: section -->
# Compare a random projection with a fitted variance direction

**By the end of this unit, you can name the fitted quantities needed to reproduce a projection.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → [12.2 Dimensionality Reduction](README.md#separate-compression-from-grouping) → 12.2.5 Compare Random Projections With PCA

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12.2 · Dimensionality Reduction](README.md#separate-compression-from-grouping) introduces how to distinguish representing inputs with fewer numbers from assigning groups.

**Before you start.** A projection represents a point with coordinates along chosen directions. It can discard information. [Revisit 2.1.1 · Vectors and Matrices](../../02-mathematical-foundations/01-linear-algebra/01-vectors-and-matrices.md#vectors-and-matrices).

<!-- unit-reading-map -->

**In this unit**

[1. Compare a random projection with a fitted variance direction](#lesson-12-2-5-part-1) · [2. Work it out · Name the fitted quantities needed to reproduce a projection](#lesson-12-2-5-part-2) · [3. Model and app · Which projection depends on observed training variance?](#lesson-12-2-5-part-3) · [Practice and answers](#lesson-12-2-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.2.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 15 of 23 in this chapter**
> 📍 Course step 233 of 579 · Current lesson 12.2.5
>
> **[Next → 12.3 Investigate an unusual observation before acting](../03-anomaly-detection/README.md#investigate-an-unusual-observation-before-acting)**
>
> [← Previous · 12.2.4 Identify the labels used by discriminant analysis](04-identify-the-labels-used-by-discriminant-analysis.md#identify-the-labels-used-by-discriminant-analysis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-2-5)

<!-- learning-navigation: end 12.2.5 top -->

</details>

<a id="lesson-12-2-5-part-1"></a>

<p class="lesson-band"><strong>Section 12.2.5 / Steps 1–3 · Compare a random projection with a fitted variance direction</strong></p>

<a id="lesson-12-2-5-step-1"></a>

## 1. Introduction: build intuition

A random projection needs its actual mapping or a reproducible construction. Does a projection have to learn the data distribution?

A fixed random direction can be chosen without fitting.

<a id="lesson-12-2-5-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Does a projection have to learn the data distribution? A Gaussian random projection uses a seeded random matrix scaled to approximately preserve distances under suitable dimension assumptions. It does not choose directions of maximum training variance. A PCA basis is estimated from training covariance. Both can lose information when only a few dimensions are retained.

Fit on twenty synthetic five-dimensional training rows, then compare the distance from zero to a fresh query before and after each mapping. This is a single-pair check. Johnson–Lindenstrauss style bounds concern enough dimensions for a finite set and tolerance, not a guarantee that every pair is preserved at dimension three. Runtime depends on hardware, input shape and implementation; record measured fitting and transform time separately when scaling beyond the small fixture.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-2-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use fewer coordinates for representation or inspection. A good picture alone cannot establish predictive value or preserve every distance.

Choose a random projection for a data-independent mapping or a fitted projection to retain training variance.

<a id="lesson-12-2-5-part-2"></a>

<p class="lesson-band"><strong>Section 12.2.5 / Steps 4–5 · Work it out · Name the fitted quantities needed to reproduce a projection</strong></p>

<a id="lesson-12-2-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-05-0 | 5 | email | 1 |

One earlier contact and five earlier contacts have the same unit. Their numerical distance depends on the scale chosen for analysis.

**Miniature example.**

![Input or setting - [1,2,0,0,0]. Method - Compare a random projection with a fitted variance direction. Checked result - 0.7103 0.6823.](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2-5.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-2-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A random projection needs its actual mapping or a reproducible construction. Use this case to name the fitted quantities needed to reproduce a projection.

**Worked reasoning.** A centered principal-component projection also needs its training center and fitted directions.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.2.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 4 · <code>query</code> | <code>[1, 2, 0, 0, 0]</code> |
| Line 9 · <code>pair</code> | <code>[[0, 0, 0, 0, 0], [1, 2, 0, 0, 0]]</code> |
| Line 10 · <code>raw_distance</code> | <code>2.23607</code> |
| Terminal · final line | <code>1.3703 0.3872</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-2-5.py) contains

```python
import numpy as np
from sklearn.random_projection import GaussianRandomProjection
from sklearn.decomposition import PCA
query = [1,2,0,0,0]
rng=np.random.default_rng(7)
training=rng.normal(size=(20,5))
random=GaussianRandomProjection(n_components=3,random_state=7).fit(training)
pca=PCA(3).fit(training)
pair=np.array([[0,0,0,0,0],query])
raw_distance=np.linalg.norm(pair[1]-pair[0])
print(round(float(raw_distance),4))
for model in [random,pca]:
    transformed=model.transform(pair)
    distance=np.linalg.norm(transformed[1]-transformed[0])
    print(round(float(distance),4),round(float(abs(distance/raw_distance-1)),4))
```

Run

```text
python 12-unsupervised-learning/02-dimensionality-reduction/examples/12-2-5.py
```

Expected output

```text
2.2361
0.7103 0.6823
1.3703 0.3872
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The printed relative distortion applies to one new pair. It cannot establish preservation for all future points. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · scale</summary>

**Hand check on the call records.** For count 1 subtract the saved mean 2.625, then divide by the saved scale 1.653595: about −0.982708. Separately, a min–max transformation fitted on 0 to 5 would turn the constructed probe 6 into 6/5 = 1.2.

From the course folder run `python projects/pre-call/course_cases.py scale`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (scale)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `standardized_one` = `-0.982708`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scale = run(["scale"])["scale"]
    print(round((1 - scale["saved_mean"]) / scale["saved_scale"], 6))

</details>

<a id="lesson-12-2-5-part-3"></a>

<p class="lesson-band"><strong>Section 12.2.5 / Steps 6–7 · Model and app · Which projection depends on observed training variance?</strong></p>

<a id="lesson-12-2-5-step-6"></a>

## 6. Show how to apply the concept to a model

A fixed random direction can be chosen without fitting. A variance-maximizing direction must be learned from the training customers alone.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-2-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

A variance-maximizing direction must be learned from the training customers alone.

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

<a id="quiz-12-2-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [2,1,1,0,0]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-2-5.md) · [Fresh retry](practice/12-2-5.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

[Measured fitting and transform times for a declared 500 × 20 / 100 × 20 workload](../evidence/projection-cost.json). These are local observations whose absolute values and ordering can change with hardware and library settings.

<a id="lesson-12-2-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A fixed random direction can be chosen without fitting. A variance-maximizing direction must be learned from the training customers alone.

**Check your understanding.** Which projection depends on observed training variance?

**Try it.** What must be persisted for a random projection versus a principal-component projection of call features?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-2-5)

**You’re ready to continue when you can name the fitted quantities needed to reproduce a projection** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.3 · Anomaly and Outlier Detection](../03-anomaly-detection/README.md#investigate-an-unusual-observation-before-acting). There you will interpret an anomaly alert as an invitation to inspect a record.

<!-- learning-navigation: start 12.2.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 15 of 23 in this chapter**
> 📍 Course step 233 of 579 · Current lesson 12.2.5
>
> **[Next → 12.3 Investigate an unusual observation before acting](../03-anomaly-detection/README.md#investigate-an-unusual-observation-before-acting)**
>
> [← Previous · 12.2.4 Identify the labels used by discriminant analysis](04-identify-the-labels-used-by-discriminant-analysis.md#identify-the-labels-used-by-discriminant-analysis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-2-5)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2-5.png)

<!-- learning-navigation: end 12.2.5 bottom -->
