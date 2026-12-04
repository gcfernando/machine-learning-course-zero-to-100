<!-- node-id: 12.1.2; role: section -->
# Inspect how a hierarchy joins nearby groups

**By the end of this unit, you can identify the first merge in a simple hierarchical clustering.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → [12.1 Clustering](README.md#look-for-groups-without-outcome-labels) → 12.1.2 Hierarchical Clustering

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12.1 · Clustering](README.md#look-for-groups-without-outcome-labels) introduces how to group observations using chosen inputs and explain what the grouping means.

**Before you start.** Unsupervised methods use patterns in input fields without a reference answer for every row. Distance depends on how those fields are represented. [Revisit 6.4 · Bivariate and Multivariate Analysis](../../06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause).

<!-- unit-reading-map -->

**In this unit**

[1. Inspect how a hierarchy joins nearby groups](#lesson-12-1-2-part-1) · [2. Work it out · Identify the first merge in a simple hierarchical clustering](#lesson-12-1-2-part-2) · [3. Model and app · Why are some early hierarchy joins tied?](#lesson-12-1-2-part-3) · [Practice and answers](#lesson-12-1-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 4 of 23 in this chapter**
> 📍 Course step 222 of 579 · Current lesson 12.1.2
>
> **[Next → 12.1.3 Keep density noise distinct from a new-data decision](03-keep-density-noise-distinct-from-a-new-data-decision.md#keep-density-noise-distinct-from-a-new-data-decision)**
>
> [← Previous · 12.1.1 Trace a K-Means assignment and center update](01-trace-a-k-means-assignment-and-center-update.md#trace-a-k-means-assignment-and-center-update)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-1-2)

<!-- learning-navigation: end 12.1.2 top -->

</details>

<a id="lesson-12-1-2-part-1"></a>

<p class="lesson-band"><strong>Section 12.1.2 / Steps 1–3 · Inspect how a hierarchy joins nearby groups</strong></p>

<a id="lesson-12-1-2-step-1"></a>

## 1. Introduction: build intuition

Put counts 1, 2 and 8 on a line. Which observations merge first?

A hierarchy of the four channel vectors joins identical rows first.

<a id="lesson-12-1-2-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Which observations merge first? For one-dimensional values zero,one,seven,eight, the nearest pairs are zero/one and seven/eight. Agglomerative clustering starts with individual observations and joins groups. A dendrogram records merge order and height. Divisive clustering begins with a larger group and splits it.

Single linkage uses the nearest pair between clusters and can chain through bridges. Complete linkage uses the farthest pair, average linkage averages pair distances and Ward chooses merges minimizing the increase in within-cluster squared error. Ward requires Euclidean geometry. Cutting a fitted hierarchy at two clusters is a chosen resolution. AgglomerativeClustering does not provide a general predict method for unseen rows. A new-data assignment rule needs separate design and validation.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-1-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use such methods to describe or flag patterns. If your claim is about subscribers, evaluate it separately against recorded subscription outcomes.

Use hierarchical clustering when nested similarity matters or several cut levels deserve inspection.

<a id="lesson-12-1-2-part-2"></a>

<p class="lesson-band"><strong>Section 12.1.2 / Steps 4–5 · Work it out · Identify the first merge in a simple hierarchical clustering</strong></p>

<a id="lesson-12-1-2-step-4"></a>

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

![Input or setting - "complete". Method - Inspect how a hierarchy joins nearby groups. Checked result - [[0, 1], [2, 3], [4, 5]].](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-1-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Put counts 1, 2 and 8 on a line. Use this case to identify the first merge in a simple hierarchical clustering.

**Worked reasoning.** The smallest initial gap is between one and two, so that pair merges first under ordinary distance.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.1.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>&#x27;complete&#x27;</code> |
| Terminal · final line | <code>[np.float64(1.0), np.float64(1.0), np.float64(8.0)]</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-1-2.py) contains

```python
from sklearn.cluster import AgglomerativeClustering
query = "complete"
model=AgglomerativeClustering(n_clusters=2,linkage=query,compute_distances=True).fit([[0],[1],[7],[8]])
print(model.labels_.tolist())
print(model.children_.tolist())
print([round(x,3) for x in model.distances_])
assert len(set(model.labels_))==2
```

Run

```text
python 12-unsupervised-learning/01-clustering/examples/12-1-2.py
```

Expected output

```text
[1, 1, 0, 0]
[[0, 1], [2, 3], [4, 5]]
[np.float64(1.0), np.float64(1.0), np.float64(8.0)]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Merge heights express the selected linkage geometry. Cluster numbers are arbitrary; compare membership and merge structure. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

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

<a id="lesson-12-1-2-part-3"></a>

<p class="lesson-band"><strong>Section 12.1.2 / Steps 6–7 · Model and app · Why are some early hierarchy joins tied?</strong></p>

<a id="lesson-12-1-2-step-6"></a>

## 6. Show how to apply the concept to a model

A hierarchy of the four channel vectors joins identical rows first. Ties within a channel leave multiple equally valid early joins.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-1-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Ties within a channel leave multiple equally valid early joins.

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

<a id="quiz-12-1-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "single"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-1-2.md) · [Fresh retry](practice/12-1-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-12-1-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A hierarchy of the four channel vectors joins identical rows first. Ties within a channel leave multiple equally valid early joins.

**Check your understanding.** Why are some early hierarchy joins tied?

**Try it.** For counts 0, 1 and 5, which pair would agglomerative clustering merge first using ordinary distance?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-1-2)

**You’re ready to continue when you can identify the first merge in a simple hierarchical clustering** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.1.3 · Density-Based Clustering](03-keep-density-noise-distinct-from-a-new-data-decision.md#keep-density-noise-distinct-from-a-new-data-decision). There you will distinguish a density-based noise label from a serving decision.

<!-- learning-navigation: start 12.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 4 of 23 in this chapter**
> 📍 Course step 222 of 579 · Current lesson 12.1.2
>
> **[Next → 12.1.3 Keep density noise distinct from a new-data decision](03-keep-density-noise-distinct-from-a-new-data-decision.md#keep-density-noise-distinct-from-a-new-data-decision)**
>
> [← Previous · 12.1.1 Trace a K-Means assignment and center update](01-trace-a-k-means-assignment-and-center-update.md#trace-a-k-means-assignment-and-center-update)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-1-2)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-2.png)

<!-- learning-navigation: end 12.1.2 bottom -->
