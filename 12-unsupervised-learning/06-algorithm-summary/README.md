<!-- node-id: 12.6; role: topic -->
# Select the unsupervised task before the algorithm

**By the end of this unit, you can match an unlabeled-data objective to a fitting method.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → 12.6 Unsupervised Algorithm Summary

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12 · Unsupervised Learning](../README.md#unsupervised-learning) introduces how to select a useful question that can be studied without subscription labels.

**Before you start.** Unsupervised methods use patterns in input fields without a reference answer for every row. Distance depends on how those fields are represented. [Revisit 6.4 · Bivariate and Multivariate Analysis](../../06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause).

<!-- unit-reading-map -->

**In this unit**

[1. Select the unsupervised task before the algorithm](#lesson-12-6-part-1) · [2. Work it out · Match an unlabeled-data objective to a fitting method](#lesson-12-6-part-2) · [3. Model and app · When would you choose counting over a geometric clustering method?](#lesson-12-6-part-3) · [Practice and answers](#lesson-12-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 23 of 23 in this chapter**
> 📍 Course step 241 of 579 · Current lesson 12.6
>
> **[Next → 13 Learn with scarce labels and reusable representations](../../13-semi-supervised-and-self-supervised-learning/README.md#learn-with-scarce-labels-and-reusable-representations)**
>
> [← Previous · 12.5 Fit a density and keep its units](../05-density-estimation/README.md#fit-a-density-and-keep-its-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-6)

<!-- learning-navigation: end 12.6 top -->

</details>

<a id="lesson-12-6-part-1"></a>

<p class="lesson-band"><strong>Topic 12.6 / Steps 1–3 · Select the unsupervised task before the algorithm</strong></p>

<a id="lesson-12-6-step-1"></a>

## 1. Introduction: build intuition

A shorter representation calls for dimensionality reduction. Are you seeking groups, compressed coordinates or an investigation queue?

Use occurrence counts for frequent combinations, distances for geometry and delayed labels for prediction.

<a id="lesson-12-6-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Are you seeking groups, compressed coordinates or an investigation queue? Start from the intended output. Customer segmentation needs groups with a defensible distance, compression needs a representation and reconstruction/downstream check, anomaly screening needs scores plus a review policy, baskets need itemset counts, and likelihood estimation needs a density with units.

K-Means, hierarchical methods, density clustering, mixtures and spectral models offer different grouping assumptions. PCA/SVD/ICA/NMF, manifold maps and autoencoders provide different representations. Isolation, covariance, One-Class SVM and LOF define different normality regions. Apriori/FP-Growth/Eclat discover transactions patterns. KDE, mixtures and flows estimate density. Every case requires its own boundary and validation plan. A projection does not become a cluster assignment merely because its plot shows islands. Clustering scores do not establish deployment utility.

The local dispatcher below makes that output contract visible for the same tiny input. Choose grouping, compression or screening, run it and describe what the output means before using it in a project.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use such methods to describe or flag patterns. If your claim is about subscribers, evaluate it separately against recorded subscription outcomes.

Decide whether the goal is representation, grouping, retrieval or alerting before choosing an unsupervised algorithm.

<a id="lesson-12-6-part-2"></a>

<p class="lesson-band"><strong>Topic 12.6 / Steps 4–5 · Work it out · Match an unlabeled-data objective to a fitting method</strong></p>

<a id="lesson-12-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |
| call-0-02-0 | 2 | phone | 0 |

The recorded channel describes what happened. It supplies no probability for how that contact choice was assigned.

![The zero cells identify input combinations absent from training](../../assets/figures/pre-call/observed-inputs.png)

*The zero cells identify input combinations absent from training.*

**Miniature example.**

![Input or setting - "group". Method - Select the unsupervised task before the algorithm. Checked result - [1, 1, 1, 0, 0, 0].](../../assets/figures/12-unsupervised-learning/06-algorithm-summary/figures/12-6.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A shorter representation calls for dimensionality reduction. Use this case to match an unlabeled-data objective to a fitting method.

**Worked reasoning.** Grouping similar callers calls for clustering. Flagging a rare pattern calls for anomaly detection.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 4 · <code>query</code> | <code>&#x27;group&#x27;</code> |
| Line 5 · <code>X</code> | <code>[[0, 0], [0.1, 0.2], [0.2, 0.1], [3, 3], [3.1, 3.2], [3.2, 3.1]]</code> |
| Terminal · final line | <code>[1, 1, 1, 0, 0, 0]</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-6.py) contains

```python
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.ensemble import IsolationForest
query = "group"
X=[[0,0],[.1,.2],[.2,.1],[3,3],[3.1,3.2],[3.2,3.1]]
if query=="group":
    result=KMeans(2,n_init=10,random_state=0).fit_predict(X).tolist()
elif query=="compress":
    result=PCA(1).fit_transform(X).round(3).tolist()
elif query=="screen":
    result=IsolationForest(contamination=.2,random_state=0).fit_predict(X).tolist()
else:
    raise ValueError("choose group, compress or screen")
print(query)
print(result)
assert len(result)==len(X)
```

Run

```text
python 12-unsupervised-learning/06-algorithm-summary/examples/12-6.py
```

Expected output

```text
group
[1, 1, 1, 0, 0, 0]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Each branch returns a different kind of evidence: nominal labels, continuous coordinates or model-defined flags. Match interpretation and evaluation to that output. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · support</summary>

**Hand check on the call records.** Count training calls with one prior contact and email: 14. With one prior contact and phone: zero. A comparison of outcomes between these two observed groups has an empty denominator on the phone side.

From the course folder run `python projects/pre-call/course_cases.py support`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (support)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `count1_phone` = `0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from collections import Counter
    pairs = Counter((r["prior_contacts"], r["channel"]) for r in train)
    print(pairs[1, "email"], pairs[1, "phone"])

</details>

<a id="lesson-12-6-part-3"></a>

<p class="lesson-band"><strong>Topic 12.6 / Steps 6–7 · Model and app · When would you choose counting over a geometric clustering method?</strong></p>

<a id="lesson-12-6-step-6"></a>

## 6. Show how to apply the concept to a model

Use occurrence counts for frequent combinations, distances for geometry and delayed labels for prediction. The table supports different questions.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

The table supports different questions.

A valid input can lie in an unobserved part of the training table. An unknown-channel warning checks the name only and cannot certify support for every count-channel combination.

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

<a id="quiz-12-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "compress"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-6.md) · [Fresh retry](practice/12-6.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-12-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Use occurrence counts for frequent combinations, distances for geometry and delayed labels for prediction. The table supports different questions.

**Check your understanding.** When would you choose counting over a geometric clustering method?

**Try it.** Match three aims to a task: compress a feature vector, find similar callers, and flag an unfamiliar request.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-6)

**You’re ready to continue when you can match an unlabeled-data objective to a fitting method** on the closing exercise and explain how you checked your answer.

**Next unit.** [13 · Semi-Supervised and Self-Supervised Learning](../../13-semi-supervised-and-self-supervised-learning/README.md#learn-with-scarce-labels-and-reusable-representations). There you will design a label-scarce experiment while preserving genuine outcomes for evaluation.

<!-- learning-navigation: start 12.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 23 of 23 in this chapter**
> 📍 Course step 241 of 579 · Current lesson 12.6
>
> **[Next → 13 Learn with scarce labels and reusable representations](../../13-semi-supervised-and-self-supervised-learning/README.md#learn-with-scarce-labels-and-reusable-representations)**
>
> [← Previous · 12.5 Fit a density and keep its units](../05-density-estimation/README.md#fit-a-density-and-keep-its-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-6)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/06-algorithm-summary/figures/12-6.png)

<!-- learning-navigation: end 12.6 bottom -->
