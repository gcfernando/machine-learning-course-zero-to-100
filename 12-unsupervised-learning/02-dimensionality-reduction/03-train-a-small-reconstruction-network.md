<!-- node-id: 12.2.3; role: section -->
# Train a small reconstruction network

**By the end of this unit, you can inspect reconstruction quality separately for different fields.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → [12.2 Dimensionality Reduction](README.md#separate-compression-from-grouping) → 12.2.3 Neural Methods

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12.2 · Dimensionality Reduction](README.md#separate-compression-from-grouping) introduces how to distinguish representing inputs with fewer numbers from assigning groups.

**Before you start.** A projection represents a point with coordinates along chosen directions. It can discard information. [Revisit 2.1.1 · Vectors and Matrices](../../02-mathematical-foundations/01-linear-algebra/01-vectors-and-matrices.md#vectors-and-matrices).

<!-- unit-reading-map -->

**In this unit**

[1. Train a small reconstruction network](#lesson-12-2-3-part-1) · [2. Work it out · Inspect reconstruction quality separately for different fields](#lesson-12-2-3-part-2) · [3. Model and app · Can a good reconstruction score certify a good subscription prediction?](#lesson-12-2-3-part-3) · [Practice and answers](#lesson-12-2-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 13 of 23 in this chapter**
> 📍 Course step 231 of 579 · Current lesson 12.2.3
>
> **[Next → 12.2.4 Identify the labels used by discriminant analysis](04-identify-the-labels-used-by-discriminant-analysis.md#identify-the-labels-used-by-discriminant-analysis)**
>
> [← Previous · 12.2.2 Treat a neighborhood embedding as a visualization](02-treat-a-neighborhood-embedding-as-a-visualization.md#treat-a-neighborhood-embedding-as-a-visualization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-2-3)

<!-- learning-navigation: end 12.2.3 top -->

</details>

<a id="lesson-12-2-3-part-1"></a>

<p class="lesson-band"><strong>Section 12.2.3 / Steps 1–3 · Train a small reconstruction network</strong></p>

<a id="lesson-12-2-3-step-1"></a>

## 1. Introduction: build intuition

A representation reproduces every count but drops the channel. What signal can train a network without external labels?

A reconstruction network could reproduce channel indicators accurately while learning nothing about the later subscription.

<a id="lesson-12-2-3-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What signal can train a network without external labels? An autoencoder uses the input itself as a reconstruction target, passing through a constrained representation. This is a self-supervised reconstruction task. A bottleneck may compress patterns, while overly expressive networks can copy data and provide little useful structure. Denoising, regularization and later task validation can change that behavior.

This small network learns to reconstruct two related values through one hidden unit. It is a CPU bridge to Chapter 18.6, where architecture and optimization receive fuller treatment. Train only on the supplied earlier range and inspect reconstruction on a new value. High reconstruction error can indicate novelty under the representation but can also reflect model failure. It requires a separately chosen alert policy and evaluation labels before an operational claim.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-2-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use fewer coordinates for representation or inspection. A good picture alone cannot establish predictive value or preserve every distance.

Try an autoencoder for nonlinear reconstruction and compare it with a simpler compression baseline.

<a id="lesson-12-2-3-part-2"></a>

<p class="lesson-band"><strong>Section 12.2.3 / Steps 4–5 · Work it out · Inspect reconstruction quality separately for different fields</strong></p>

<a id="lesson-12-2-3-step-4"></a>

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

![Input or setting - .5. Method - Train a small reconstruction network. Checked result - [[0.5061, 1.0136]].](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-2-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A representation reproduces every count but drops the channel. Use this case to inspect reconstruction quality separately for different fields.

**Worked reasoning.** A single average error can conceal the failed field. Compare reconstructed and original values column by column.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.2.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>query</code> | <code>0.5</code> |
| Line 7 · <code>raw</code> | <code>[[0.5, 1]]</code> |
| Line 8 · <code>reconstructed</code> | <code>[[0.506141, 1.01361]]</code> |
| Terminal · final line | <code>0.000112</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-2-3.py) contains

```python
import numpy as np
from sklearn.neural_network import MLPRegressor
query = .5
x=np.linspace(-1,1,20)
X=np.column_stack([x,2*x])
network=MLPRegressor(hidden_layer_sizes=(1,),activation="tanh",solver="lbfgs",random_state=0,max_iter=2000,tol=1e-8).fit(X,X)
raw=np.array([[query,2*query]])
reconstructed=network.predict(raw)
print(np.round(reconstructed,4).tolist())
print(round(float(np.mean((raw-reconstructed)**2)),6))
assert reconstructed.shape==raw.shape and np.isfinite(reconstructed).all()
```

Run

```text
python 12-unsupervised-learning/02-dimensionality-reduction/examples/12-2-3.py
```

Expected output

```text
[[0.5061, 1.0136]]
0.000112
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The bottleneck network is fitted on [-1,1]. A query beyond that range tests extrapolation and may have large reconstruction error. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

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

<a id="lesson-12-2-3-part-3"></a>

<p class="lesson-band"><strong>Section 12.2.3 / Steps 6–7 · Model and app · Can a good reconstruction score certify a good subscription prediction?</strong></p>

<a id="lesson-12-2-3-step-6"></a>

## 6. Show how to apply the concept to a model

A reconstruction network could reproduce channel indicators accurately while learning nothing about the later subscription.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-2-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

A reconstruction network could reproduce channel indicators accurately while learning nothing about the later subscription.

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

<a id="quiz-12-2-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = .75`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-2-3.md) · [Fresh retry](practice/12-2-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-12-2-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A reconstruction network could reproduce channel indicators accurately while learning nothing about the later subscription.

**Check your understanding.** Can a good reconstruction score certify a good subscription prediction?

**Try it.** An autoencoder reproduces the count accurately and loses the channel. What would an overall average reconstruction error conceal?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-2-3)

**You’re ready to continue when you can inspect reconstruction quality separately for different fields** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.2.4 · Supervised Dimensionality Reduction](04-identify-the-labels-used-by-discriminant-analysis.md#identify-the-labels-used-by-discriminant-analysis). There you will identify when a lower-dimensional representation used supervision.

<!-- learning-navigation: start 12.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 13 of 23 in this chapter**
> 📍 Course step 231 of 579 · Current lesson 12.2.3
>
> **[Next → 12.2.4 Identify the labels used by discriminant analysis](04-identify-the-labels-used-by-discriminant-analysis.md#identify-the-labels-used-by-discriminant-analysis)**
>
> [← Previous · 12.2.2 Treat a neighborhood embedding as a visualization](02-treat-a-neighborhood-embedding-as-a-visualization.md#treat-a-neighborhood-embedding-as-a-visualization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-2-3)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/02-dimensionality-reduction/figures/12-2-3.png)

<!-- learning-navigation: end 12.2.3 bottom -->
