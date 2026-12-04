<!-- node-id: 12.2.2; role: section -->
# Treat a neighborhood embedding as a visualization

**By the end of this unit, you can interpret a neighborhood visualization without overreading long distances.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → [12.2 Dimensionality Reduction](README.md#separate-compression-from-grouping) → 12.2.2 Manifold Learning and Visualization

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12.2 · Dimensionality Reduction](README.md#separate-compression-from-grouping) introduces how to distinguish representing inputs with fewer numbers from assigning groups.

**Before you start.** A projection represents a point with coordinates along chosen directions. It can discard information. [Revisit 2.1.1 · Vectors and Matrices](../../02-mathematical-foundations/01-linear-algebra/01-vectors-and-matrices.md#vectors-and-matrices).

<!-- unit-reading-map -->

**In this unit**

[1. Treat a neighborhood embedding as a visualization](#lesson-12-2-2-part-1) · [2. Work it out · Interpret a neighborhood visualization without overreading long distances](#lesson-12-2-2-part-2) · [3. Model and app · What would a neighborhood plot need to handle a new request?](#lesson-12-2-2-part-3) · [Practice and answers](#lesson-12-2-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 12 of 23 in this chapter**
> 📍 Course step 230 of 579 · Current lesson 12.2.2
>
> **[Next → 12.2.3 Train a small reconstruction network](03-train-a-small-reconstruction-network.md#train-a-small-reconstruction-network)**
>
> [← Previous · 12.2.1 Inspect a fitted linear decomposition](01-inspect-a-fitted-linear-decomposition.md#inspect-a-fitted-linear-decomposition)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-2-2)

<!-- learning-navigation: end 12.2.2 top -->

</details>

<a id="lesson-12-2-2-part-1"></a>

<p class="lesson-band"><strong>Section 12.2.2 / Steps 1–3 · Treat a neighborhood embedding as a visualization</strong></p>

<a id="lesson-12-2-2-step-1"></a>

## 1. Introduction: build intuition

Two points that stay neighbors in a display suggest local similarity. Can a two-dimensional plot establish how far two clusters are apart?

A two-dimensional plot of neighbors describes local relationships.

<a id="lesson-12-2-2-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Can a two-dimensional plot establish how far two clusters are apart? t-SNE emphasizes local neighbor relationships. Its perplexity, initialization and optimization can change the picture. Apparent inter-cluster distance, cluster area and density in the plot do not directly preserve the original geometry. A scikit-learn TSNE object has no general transform for new observations.

UMAP supports a learned transform and uses neighborhood structure with different objectives. Claims of speed or global geometry depend on settings and data. Isomap approximates geodesic distance along a neighborhood graph, Locally Linear Embedding preserves local reconstruction relationships and MDS fits pairwise dissimilarities. Inspect original-space relationships before interpreting an embedding. The fixture varies t-SNE perplexity on twenty synthetic points while keeping seed and iterations fixed. A resulting coordinate is a visualization artifact, not a feature with physical units.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-2-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use fewer coordinates for representation or inspection. A good picture alone cannot establish predictive value or preserve every distance.

Use neighborhood embeddings to explore local organization. Verify apparent global patterns in the original coordinates.

<a id="lesson-12-2-2-part-2"></a>

<p class="lesson-band"><strong>Section 12.2.2 / Steps 4–5 · Work it out · Interpret a neighborhood visualization without overreading long distances</strong></p>

<a id="lesson-12-2-2-step-4"></a>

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

![Input or setting - 4. Method - Treat a neighborhood embedding as a visualization. Checked result - 0.1046.](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-2-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two points that stay neighbors in a display suggest local similarity. Use this case to interpret a neighborhood visualization without overreading long distances.

**Worked reasoning.** A gap across the entire page need not preserve the original numerical distance.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.2.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>query</code> | <code>4</code> |
| Terminal · final line | <code>new data transform False</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-2-2.py) contains

```python
import numpy as np
from sklearn.manifold import TSNE
query = 4
rng=np.random.default_rng(7)
X=np.vstack([rng.normal(0,.1,(10,3)),rng.normal(2,.1,(10,3))])
model=TSNE(n_components=2,perplexity=query,random_state=0,max_iter=500,init="pca",learning_rate="auto")
embedding=model.fit_transform(X)
print(embedding.shape)
print(round(float(model.kl_divergence_),4))
print("new data transform",hasattr(model,"transform"))
assert np.isfinite(embedding).all()
```

Run

```text
python 12-unsupervised-learning/02-dimensionality-reduction/examples/12-2-2.py
```

Expected output

```text
(20, 2)
0.1046
new data transform False
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Perplexity is a development visualization setting. The embedding has no physical coordinate units and no fitted TSNE transform method for later rows. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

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

<a id="lesson-12-2-2-part-3"></a>

<p class="lesson-band"><strong>Section 12.2.2 / Steps 6–7 · Model and app · What would a neighborhood plot need to handle a new request?</strong></p>

<a id="lesson-12-2-2-step-6"></a>

## 6. Show how to apply the concept to a model

A two-dimensional plot of neighbors describes local relationships. A new customer needs a defined out-of-sample transformation to use it online.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-2-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

A new customer needs a defined out-of-sample transformation to use it online.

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

<a id="quiz-12-2-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 6`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-2-2.md) · [Fresh retry](practice/12-2-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-12-2-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A two-dimensional plot of neighbors describes local relationships. A new customer needs a defined out-of-sample transformation to use it online.

**Check your understanding.** What would a neighborhood plot need to handle a new request?

**Try it.** Two points appear far apart in a two-dimensional neighborhood embedding. May you use that screen distance as a calibrated measure of dissimilarity?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-2-2)

**You’re ready to continue when you can interpret a neighborhood visualization without overreading long distances** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.2.3 · Neural Methods](03-train-a-small-reconstruction-network.md#train-a-small-reconstruction-network). There you will inspect reconstruction quality separately for different fields.

<!-- learning-navigation: start 12.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 12 of 23 in this chapter**
> 📍 Course step 230 of 579 · Current lesson 12.2.2
>
> **[Next → 12.2.3 Train a small reconstruction network](03-train-a-small-reconstruction-network.md#train-a-small-reconstruction-network)**
>
> [← Previous · 12.2.1 Inspect a fitted linear decomposition](01-inspect-a-fitted-linear-decomposition.md#inspect-a-fitted-linear-decomposition)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-2-2)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2-2.png)

<!-- learning-navigation: end 12.2.2 bottom -->
