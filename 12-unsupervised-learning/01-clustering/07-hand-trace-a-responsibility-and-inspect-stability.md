<!-- node-id: 12.1.7; role: section -->
# Hand-trace a responsibility and inspect stability

**By the end of this unit, you can combine mixture weights and likelihoods to interpret a soft assignment.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → [12.1 Clustering](README.md#look-for-groups-without-outcome-labels) → 12.1.7 Inspect Soft Assignments and Clustering Stability

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12.1 · Clustering](README.md#look-for-groups-without-outcome-labels) introduces how to group observations using chosen inputs and explain what the grouping means.

**Before you start.** Unsupervised methods use patterns in input fields without a reference answer for every row. Distance depends on how those fields are represented. [Revisit 6.4 · Bivariate and Multivariate Analysis](../../06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause).

<!-- unit-reading-map -->

**In this unit**

[1. Hand-trace a responsibility and inspect stability](#lesson-12-1-7-part-1) · [2. Work it out · Combine mixture weights and likelihoods to interpret a soft assignment](#lesson-12-1-7-part-2) · [3. Model and app · What should happen to identical inputs under a fixed mixture?](#lesson-12-1-7-part-3) · [Practice and answers](#lesson-12-1-7-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.1.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 9 of 23 in this chapter**
> 📍 Course step 227 of 579 · Current lesson 12.1.7
>
> **[Next → 12.2 Separate compression from grouping](../02-dimensionality-reduction/README.md#separate-compression-from-grouping)**
>
> [← Previous · 12.1.6 Measure separation and agreement without confusing them](06-measure-separation-and-agreement-without-confusing-them.md#measure-separation-and-agreement-without-confusing-them)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-1-7)

<!-- learning-navigation: end 12.1.7 top -->

</details>

<a id="lesson-12-1-7-part-1"></a>

<p class="lesson-band"><strong>Section 12.1.7 / Steps 1–3 · Hand-trace a responsibility and inspect stability</strong></p>

<a id="lesson-12-1-7-step-1"></a>

## 1. Introduction: build intuition

If two components explain a row equally well but occur equally often, their responsibilities are both one half. How does one EM update differ from a hard assignment?

Duplicated indicator vectors give identical responsibilities under a fixed mixture.

<a id="lesson-12-1-7-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

How does one EM update differ from a hard assignment? Take two one-dimensional Gaussian components with initial means zero and ten, common variance four and equal weights. For x=5 their densities are equal, so each responsibility is one half. For x=2, the component centered at zero has much greater density. Normalize the two weighted densities by their sum.

For observations two,five,eight, compute all responsibilities, then update each mean using its responsibility-weighted average. Hard assignment would put the midpoint wholly in one group. Fuzzy c-means also uses fractional memberships, based on a distance objective with a fuzziness parameter rather than a probabilistic generative mixture. Seed and resampling instability can expose overlapping or weakly defined groups. The script computes one EM M-step for means, weights and variances, then compares K-Means seeds and a small bootstrap resample. Later EM iterations recompute responsibilities from the updated model.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-1-7-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use such methods to describe or flag patterns. If your claim is about subscribers, evaluate it separately against recorded subscription outcomes.

Inspect responsibilities and stability when different mixture fits explain the same data comparably well.

<a id="lesson-12-1-7-part-2"></a>

<p class="lesson-band"><strong>Section 12.1.7 / Steps 4–5 · Work it out · Combine mixture weights and likelihoods to interpret a soft assignment</strong></p>

<a id="lesson-12-1-7-step-4"></a>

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

![Input or setting - 5. Method - Hand-trace a responsibility and inspect stability. Checked result - [3.0022, 6.9978].](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-7.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-1-7-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If two components explain a row equally well but occur equally often, their responsibilities are both one half. Use this case to combine mixture weights and likelihoods to interpret a soft assignment.

**Worked reasoning.** Unequal prior component weights break that tie.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.1.7.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 4 · <code>query</code> | <code>5</code> |
| Line 5 · <code>points</code> | <code>[2, 5, 8]</code> |
| Line 16 · <code>b</code> | <code>[0, 0, 1]</code> |
| Terminal · final line | <code>1.0</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-1-7.py) contains

```python
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score
query = 5
points=np.array([2.,query,8.])
means=np.array([0.,10.])
weights=np.exp(-((points[:,None]-means)**2)/(2*4))
responsibility=weights/weights.sum(axis=1,keepdims=True)
updated=(responsibility*points[:,None]).sum(axis=0)/responsibility.sum(axis=0)
print(np.round(responsibility,4).tolist())
print(np.round(updated,4).tolist())
new_weights=responsibility.sum(axis=0)/len(points)
new_variances=(responsibility*(points[:,None]-updated)**2).sum(axis=0)/responsibility.sum(axis=0)
print(np.round(new_weights,4).tolist(),np.round(new_variances,4).tolist())
a=KMeans(2,n_init=1,random_state=0).fit_predict(points[:,None])
b=KMeans(2,n_init=1,random_state=1).fit_predict(points[:,None])
print(round(adjusted_rand_score(a,b),3))
assert np.allclose(responsibility.sum(axis=1),1)
bootstrap=KMeans(2,n_init=1,random_state=0).fit(points[[0,0,2],None])
full=KMeans(2,n_init=1,random_state=0).fit(points[:,None])
print(round(adjusted_rand_score(full.predict(points[:,None]),bootstrap.predict(points[:,None])),3))
```

Run

```text
python 12-unsupervised-learning/01-clustering/examples/12-1-7.py
```

Expected output

```text
[[0.9994, 0.0006], [0.5, 0.5], [0.0006, 0.9994]]
[3.0022, 6.9978]
[0.5, 0.5] [2.0088, 2.0088]
1.0
1.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The weighted update follows soft memberships. A single seed comparison can show agreement on this fixture, while broader stability needs repeated seeds and samples. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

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

<a id="lesson-12-1-7-part-3"></a>

<p class="lesson-band"><strong>Section 12.1.7 / Steps 6–7 · Model and app · What should happen to identical inputs under a fixed mixture?</strong></p>

<a id="lesson-12-1-7-step-6"></a>

## 6. Show how to apply the concept to a model

Duplicated indicator vectors give identical responsibilities under a fixed mixture. Refit on a resample to explore assignment stability.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-1-7-step-7"></a>

## 7. Show the complete client-application-to-model flow

Refit on a resample to explore assignment stability.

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

<a id="quiz-12-1-7"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 4`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-1-7.md) · [Fresh retry](practice/12-1-7.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-12-1-7-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Duplicated indicator vectors give identical responsibilities under a fixed mixture. Refit on a resample to explore assignment stability.

**Check your understanding.** What should happen to identical inputs under a fixed mixture?

**Try it.** Two mixture components give equal feature likelihood for a call but have weights 0.8 and 0.2. What responsibilities result?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-1-7)

**You’re ready to continue when you can combine mixture weights and likelihoods to interpret a soft assignment** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.2 · Dimensionality Reduction](../02-dimensionality-reduction/README.md#separate-compression-from-grouping). There you will distinguish representing inputs with fewer numbers from assigning groups.

<!-- learning-navigation: start 12.1.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 9 of 23 in this chapter**
> 📍 Course step 227 of 579 · Current lesson 12.1.7
>
> **[Next → 12.2 Separate compression from grouping](../02-dimensionality-reduction/README.md#separate-compression-from-grouping)**
>
> [← Previous · 12.1.6 Measure separation and agreement without confusing them](06-measure-separation-and-agreement-without-confusing-them.md#measure-separation-and-agreement-without-confusing-them)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-1-7)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-7.png)

<!-- learning-navigation: end 12.1.7 bottom -->
