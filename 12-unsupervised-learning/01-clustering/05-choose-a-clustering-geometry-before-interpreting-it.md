<!-- node-id: 12.1.5; role: section -->
# Choose a clustering geometry before interpreting it

**By the end of this unit, you can predict how weighting a distance changes which observations appear similar.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → [12.1 Clustering](README.md#look-for-groups-without-outcome-labels) → 12.1.5 Other Clustering Methods

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12.1 · Clustering](README.md#look-for-groups-without-outcome-labels) introduces how to group observations using chosen inputs and explain what the grouping means.

**Before you start.** Unsupervised methods use patterns in input fields without a reference answer for every row. Distance depends on how those fields are represented. [Revisit 6.4 · Bivariate and Multivariate Analysis](../../06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause).

<!-- unit-reading-map -->

**In this unit**

[1. Choose a clustering geometry before interpreting it](#lesson-12-1-5-part-1) · [2. Work it out · Predict how weighting a distance changes which observations appear similar](#lesson-12-1-5-part-2) · [3. Model and app · Which trade-off defines the distance between two call records?](#lesson-12-1-5-part-3) · [Practice and answers](#lesson-12-1-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.1.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 7 of 23 in this chapter**
> 📍 Course step 225 of 579 · Current lesson 12.1.5
>
> **[Next → 12.1.6 Measure separation and agreement without confusing them](06-measure-separation-and-agreement-without-confusing-them.md#measure-separation-and-agreement-without-confusing-them)**
>
> [← Previous · 12.1.4 Read soft assignments from a mixture](04-read-soft-assignments-from-a-mixture.md#read-soft-assignments-from-a-mixture)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-1-5)

<!-- learning-navigation: end 12.1.5 top -->

</details>

<a id="lesson-12-1-5-part-1"></a>

<p class="lesson-band"><strong>Section 12.1.5 / Steps 1–3 · Choose a clustering geometry before interpreting it</strong></p>

<a id="lesson-12-1-5-step-1"></a>

## 1. Introduction: build intuition

Give a channel mismatch a larger cost. Which similarity graph or summary should define a group?

Choose whether two additional contacts should outweigh a change of channel before interpreting distance-based groups.

<a id="lesson-12-1-5-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Which similarity graph or summary should define a group? Spectral clustering forms a similarity graph and uses a graph-Laplacian representation to reveal groups. Its result depends on affinity construction and connectivity. Affinity propagation exchanges messages to choose exemplars, with preferences influencing group count. BIRCH incrementally summarizes data into clustering-feature subclusters and can apply a final clustering stage. Its threshold and branching configuration affect compression.

The fixture runs BIRCH on the same six separated scalar measurements. The threshold is chosen before fitting. Inspect how many subcluster centers the summary retains as it changes, and compare the final grouping. Summaries reduce storage while approximating the structure. A compressed representation can lose distinctions that matter for a downstream domain decision.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-1-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use such methods to describe or flag patterns. If your claim is about subscribers, evaluate it separately against recorded subscription outcomes.

Choose distance, scaling and categorical representation before interpreting cluster membership.

<a id="lesson-12-1-5-part-2"></a>

<p class="lesson-band"><strong>Section 12.1.5 / Steps 4–5 · Work it out · Predict how weighting a distance changes which observations appear similar</strong></p>

<a id="lesson-12-1-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-05-0 | 5 | email | 1 |

One earlier contact and five earlier contacts have the same unit. Their numerical distance depends on the scale chosen for analysis.

**Miniature example.**

![Input or setting - .5. Method - Choose a clustering geometry before interpreting it. Checked result - 4.](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-5.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-1-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Give a channel mismatch a larger cost. Use this case to predict how weighting a distance changes which observations appear similar.

**Worked reasoning.** Two same-channel calls keep their channel contribution of zero. Calls from different channels grow farther apart.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.1.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>0.5</code> |
| Terminal · final line | <code>4</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-1-5.py) contains

```python
from sklearn.cluster import Birch
query = .5
model=Birch(threshold=query,n_clusters=2).fit([[0],[1],[2],[8],[9],[10]])
print(model.labels_.tolist())
print(len(model.subcluster_centers_))
assert len(model.labels_)==6
```

Run

```text
python 12-unsupervised-learning/01-clustering/examples/12-1-5.py
```

Expected output

```text
[1, 1, 1, 0, 0, 0]
4
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Compression settings and final group count are separate choices. Inspect subclusters as well as final nominal tags. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · scale</summary>

**Hand check on the call records.** For count 1 subtract the saved mean 2.625, then divide by the saved scale 1.653595: about −0.982708. Separately, a min–max transformation fitted on 0 to 5 would turn the constructed probe 6 into 6/5 = 1.2.

From the course folder run `python projects/pre-call/course_cases.py scale`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (scale)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `standardized_one` = `-0.982708`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scale = run(["scale"])["scale"]
    print(round((1 - scale["saved_mean"]) / scale["saved_scale"], 6))

</details>

<a id="lesson-12-1-5-part-3"></a>

<p class="lesson-band"><strong>Section 12.1.5 / Steps 6–7 · Model and app · Which trade-off defines the distance between two call records?</strong></p>

<a id="lesson-12-1-5-step-6"></a>

## 6. Show how to apply the concept to a model

Choose whether two additional contacts should outweigh a change of channel before interpreting distance-based groups.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-1-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Choose whether two additional contacts should outweigh a change of channel before interpreting distance-based groups.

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

<a id="quiz-12-1-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 1.0`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-1-5.md) · [Fresh retry](practice/12-1-5.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-12-1-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Choose whether two additional contacts should outweigh a change of channel before interpreting distance-based groups.

**Check your understanding.** Which trade-off defines the distance between two call records?

**Try it.** You increase the weight of the channel mismatch in a distance function. Which call pairs can move farther apart?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-1-5)

**You’re ready to continue when you can predict how weighting a distance changes which observations appear similar** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.1.6 · Evaluating Clusters](06-measure-separation-and-agreement-without-confusing-them.md#measure-separation-and-agreement-without-confusing-them). There you will choose a cluster evaluation that reflects the intended use.

<!-- learning-navigation: start 12.1.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 7 of 23 in this chapter**
> 📍 Course step 225 of 579 · Current lesson 12.1.5
>
> **[Next → 12.1.6 Measure separation and agreement without confusing them](06-measure-separation-and-agreement-without-confusing-them.md#measure-separation-and-agreement-without-confusing-them)**
>
> [← Previous · 12.1.4 Read soft assignments from a mixture](04-read-soft-assignments-from-a-mixture.md#read-soft-assignments-from-a-mixture)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-1-5)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-5.png)

<!-- learning-navigation: end 12.1.5 bottom -->
