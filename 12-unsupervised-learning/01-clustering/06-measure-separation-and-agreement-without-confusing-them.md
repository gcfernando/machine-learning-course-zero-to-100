<!-- node-id: 12.1.6; role: section -->
# Measure separation and agreement without confusing them

**By the end of this unit, you can choose a cluster evaluation that reflects the intended use.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → [12.1 Clustering](README.md#look-for-groups-without-outcome-labels) → 12.1.6 Evaluating Clusters

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12.1 · Clustering](README.md#look-for-groups-without-outcome-labels) introduces how to group observations using chosen inputs and explain what the grouping means.

**Before you start.** Unsupervised methods use patterns in input fields without a reference answer for every row. Distance depends on how those fields are represented. [Revisit 6.4 · Bivariate and Multivariate Analysis](../../06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause).

<!-- unit-reading-map -->

**In this unit**

[1. Measure separation and agreement without confusing them](#lesson-12-1-6-part-1) · [2. Work it out · Choose a cluster evaluation that reflects the intended use](#lesson-12-1-6-part-2) · [3. Model and app · Can two well-separated clusters both contain subscribers and non-subscribers?](#lesson-12-1-6-part-3) · [Practice and answers](#lesson-12-1-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.1.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 8 of 23 in this chapter**
> 📍 Course step 226 of 579 · Current lesson 12.1.6
>
> **[Next → 12.1.7 Hand-trace a responsibility and inspect stability](07-hand-trace-a-responsibility-and-inspect-stability.md#hand-trace-a-responsibility-and-inspect-stability)**
>
> [← Previous · 12.1.5 Choose a clustering geometry before interpreting it](05-choose-a-clustering-geometry-before-interpreting-it.md#choose-a-clustering-geometry-before-interpreting-it)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-1-6)

<!-- learning-navigation: end 12.1.6 top -->

</details>

<a id="lesson-12-1-6-part-1"></a>

<p class="lesson-band"><strong>Section 12.1.6 / Steps 1–3 · Measure separation and agreement without confusing them</strong></p>

<a id="lesson-12-1-6-step-1"></a>

## 1. Introduction: build intuition

Groups may be far apart in contact count while each contains both outcomes. What does a cluster score measure?

Good separation between channels can coexist with both channels containing subscriptions and non-subscriptions.

<a id="lesson-12-1-6-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What does a cluster score measure? Silhouette compares average within-group distance with distance to the nearest other group. It ranges from minus one to one and needs at least two groups and fewer groups than samples. Davies–Bouldin favors compact, well-separated groups with lower scores. Calinski–Harabasz compares between/within dispersion, with larger scores indicating stronger separation under that geometry.

When independent reference labels exist, Adjusted Rand Index measures pairwise agreement adjusted for chance and Normalized Mutual Information measures shared label information. Reference labels should not quietly become targets used to tune a supposedly blind discovery workflow. Stability under seeds/resampling and domain validity answer additional questions. No single score proves the groups are useful.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-1-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use such methods to describe or flag patterns. If your claim is about subscribers, evaluate it separately against recorded subscription outcomes.

Use separation for geometric structure and independent labels for agreement with a known grouping.

<a id="lesson-12-1-6-part-2"></a>

<p class="lesson-band"><strong>Section 12.1.6 / Steps 4–5 · Work it out · Choose a cluster evaluation that reflects the intended use</strong></p>

<a id="lesson-12-1-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The channel groups each contain a subscription and a non-subscription in this slice. Group size matters when comparing fractions.

**Miniature example.**

![Input or setting - 2. Method - Measure separation and agreement without confusing them. Checked result - 0.8313.](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-6.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-1-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Groups may be far apart in contact count while each contains both outcomes. Use this case to choose a cluster evaluation that reflects the intended use.

**Worked reasoning.** Separation supports a description of inputs. Test a subscription objective separately.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.1.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>query</code> | <code>2</code> |
| Line 4 · <code>X</code> | <code>[[0], [1], [2], [8], [9], [10]]</code> |
| Terminal · final line | <code>1.0</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-1-6.py) contains

```python
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score,davies_bouldin_score,calinski_harabasz_score,adjusted_rand_score
query = 2
X=[[0],[1],[2],[8],[9],[10]]
labels=KMeans(n_clusters=query,n_init=10,random_state=0).fit_predict(X)
print(round(silhouette_score(X,labels),4))
print(round(davies_bouldin_score(X,labels),4))
print(round(calinski_harabasz_score(X,labels),4))
print(round(adjusted_rand_score([0,0,0,1,1,1],labels),4))
```

Run

```text
python 12-unsupervised-learning/01-clustering/examples/12-1-6.py
```

Expected output

```text
0.8313
0.1667
96.0
1.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Scores use different criteria and directions. Compare the same representation and state which external labels were available only for evaluation. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · groups</summary>

**Hand check on the call records.** On the full training cohort divide 15 subscriptions by 48 email calls and 13 by 48 phone calls. The rates are 31.25% and about 27.08%. The difference is about 4.17 percentage points.

From the course folder run `python projects/pre-call/course_cases.py groups`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (groups)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    for channel in ("email", "phone"):
        rows = [r for r in train if r["channel"] == channel]
        positives = sum(r["subscribed_within_7d"] for r in rows)
        print(channel, positives, len(rows), positives / len(rows))

</details>

<a id="lesson-12-1-6-part-3"></a>

<p class="lesson-band"><strong>Section 12.1.6 / Steps 6–7 · Model and app · Can two well-separated clusters both contain subscribers and non-subscribers?</strong></p>

<a id="lesson-12-1-6-step-6"></a>

## 6. Show how to apply the concept to a model

Good separation between channels can coexist with both channels containing subscriptions and non-subscriptions. Compare the two questions separately.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-1-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Compare the two questions separately.

The backend predicts for one call. Group rates belong in an evaluation report with denominators; the client should not label the current customer's outcome as a group fact.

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

<a id="quiz-12-1-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 3`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-1-6.md) · [Fresh retry](practice/12-1-6.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-12-1-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Good separation between channels can coexist with both channels containing subscriptions and non-subscriptions. Compare the two questions separately.

**Check your understanding.** Can two well-separated clusters both contain subscribers and non-subscribers?

**Try it.** A clustering has clear geometric separation but both groups contain subscribers and nonsubscribers. Which claim is justified?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-1-6)

**You’re ready to continue when you can choose a cluster evaluation that reflects the intended use** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.1.7 · Inspect Soft Assignments and Clustering Stability](07-hand-trace-a-responsibility-and-inspect-stability.md#hand-trace-a-responsibility-and-inspect-stability). There you will combine mixture weights and likelihoods to interpret a soft assignment.

<!-- learning-navigation: start 12.1.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 8 of 23 in this chapter**
> 📍 Course step 226 of 579 · Current lesson 12.1.6
>
> **[Next → 12.1.7 Hand-trace a responsibility and inspect stability](07-hand-trace-a-responsibility-and-inspect-stability.md#hand-trace-a-responsibility-and-inspect-stability)**
>
> [← Previous · 12.1.5 Choose a clustering geometry before interpreting it](05-choose-a-clustering-geometry-before-interpreting-it.md#choose-a-clustering-geometry-before-interpreting-it)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-1-6)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-6.png)

<!-- learning-navigation: end 12.1.6 bottom -->
