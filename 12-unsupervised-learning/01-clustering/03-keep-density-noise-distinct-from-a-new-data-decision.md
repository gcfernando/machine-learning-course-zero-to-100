<!-- node-id: 12.1.3; role: section -->
# Keep density noise distinct from a new-data decision

**By the end of this unit, you can distinguish a density-based noise label from a serving decision.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → [12.1 Clustering](README.md#look-for-groups-without-outcome-labels) → 12.1.3 Density-Based Clustering

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12.1 · Clustering](README.md#look-for-groups-without-outcome-labels) introduces how to group observations using chosen inputs and explain what the grouping means.

**Before you start.** Unsupervised methods use patterns in input fields without a reference answer for every row. Distance depends on how those fields are represented. [Revisit 6.4 · Bivariate and Multivariate Analysis](../../06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause).

<!-- unit-reading-map -->

**In this unit**

[1. Keep density noise distinct from a new-data decision](#lesson-12-1-3-part-1) · [2. Work it out · Distinguish a density-based noise label from a serving decision](#lesson-12-1-3-part-2) · [3. Model and app · Does a training noise label define what to do with a new channel?](#lesson-12-1-3-part-3) · [Practice and answers](#lesson-12-1-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 5 of 23 in this chapter**
> 📍 Course step 223 of 579 · Current lesson 12.1.3
>
> **[Next → 12.1.4 Read soft assignments from a mixture](04-read-soft-assignments-from-a-mixture.md#read-soft-assignments-from-a-mixture)**
>
> [← Previous · 12.1.2 Inspect how a hierarchy joins nearby groups](02-inspect-how-a-hierarchy-joins-nearby-groups.md#inspect-how-a-hierarchy-joins-nearby-groups)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-1-3)

<!-- learning-navigation: end 12.1.3 top -->

</details>

<a id="lesson-12-1-3-part-1"></a>

<p class="lesson-band"><strong>Section 12.1.3 / Steps 1–3 · Keep density noise distinct from a new-data decision</strong></p>

<a id="lesson-12-1-3-step-1"></a>

## 1. Introduction: build intuition

A training point has too few close neighbors to join a dense group. Which points have enough neighbors?

An unseen channel needs an explicit serving policy.

<a id="lesson-12-1-3-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Which points have enough neighbors? In [0,0.1,0.2,3,3.1,3.2,9], a radius of 0.25 and minimum neighborhood size three creates two dense groups and leaves nine as noise. DBSCAN counts the point itself among its neighbors. The radius is eps and the required count is min_samples.

Density clusters can have curved shapes, but a single global eps can miss varying densities. HDBSCAN studies a hierarchy of density-connected groups, OPTICS records a reachability ordering and Mean Shift follows density modes using a bandwidth. Noise is a model label for sparse regions under this setup. A rare but valid event may be noise. DBSCAN’s fitted labels concern the supplied sample and do not provide a standard future predict method. Investigate rather than deleting sparse observations automatically.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-1-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use such methods to describe or flag patterns. If your claim is about subscribers, evaluate it separately against recorded subscription outcomes.

Use density clustering for irregular groups and sparse regions. Define a separate policy for new requests if needed.

<a id="lesson-12-1-3-part-2"></a>

<p class="lesson-band"><strong>Section 12.1.3 / Steps 4–5 · Work it out · Distinguish a density-based noise label from a serving decision</strong></p>

<a id="lesson-12-1-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The two recorded names identify categories. The letters in their names imply neither distance nor rank.

**Miniature example.**

![Input or setting - .25. Method - Keep density noise distinct from a new-data decision. Checked result - noise 1.](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-1-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A training point has too few close neighbors to join a dense group. Use this case to distinguish a density-based noise label from a serving decision.

**Worked reasoning.** This labels its position in that fit. Handling a new browser input still needs a defined rule.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.1.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>0.25</code> |
| Line 3 · <code>points</code> | <code>[[0], [0.1], [0.2], [3], [3.1], [3.2], [9]]</code> |
| Terminal · final line | <code>noise 1</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-1-3.py) contains

```python
from sklearn.cluster import DBSCAN
query = .25
points=[[0],[.1],[.2],[3],[3.1],[3.2],[9]]
labels=DBSCAN(eps=query,min_samples=3).fit_predict(points)
print(labels.tolist())
print("noise",int((labels==-1).sum()))
assert len(labels)==len(points)
```

Run

```text
python 12-unsupervised-learning/01-clustering/examples/12-1-3.py
```

Expected output

```text
[0, 0, 0, 1, 1, 1, -1]
noise 1
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Changing the radius changes the definition of density. A noise count is a property of the settings and sample, not a confirmed count of bad records. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · category</summary>

**Hand check on the call records.** Make two columns in the saved order email, phone. Encode email as (1,0) and phone as (0,1). The deliberately unseen probe post receives (0,0) and raises the unknown-channel flag.

From the course folder run `python projects/pre-call/course_cases.py category`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (category)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `vectors` = `{"email": [1, 0], "phone": [0, 1], "post": [0, 0]}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    order = run(["category"])["category"]["fitted_order"]
    for channel in ("email", "phone", "post"):
        print(channel, [int(channel == category) for category in order])

</details>

<a id="lesson-12-1-3-part-3"></a>

<p class="lesson-band"><strong>Section 12.1.3 / Steps 6–7 · Model and app · Does a training noise label define what to do with a new channel?</strong></p>

<a id="lesson-12-1-3-step-6"></a>

## 6. Show how to apply the concept to a model

An unseen channel needs an explicit serving policy. A density algorithm's noise label on training data alone supplies none.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-1-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

A density algorithm's noise label on training data alone supplies none.

Try the constructed channel post. The server keeps both fitted indicator positions at zero and the browser presents an unfamiliar-channel warning.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 3,
      "channel": "post"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.2948506288508253,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": true
    }

The client displays **29.5%** and the contact decision. It also displays a warning about the unseen channel. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-12-1-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = .15`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-1-3.md) · [Fresh retry](practice/12-1-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-12-1-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** An unseen channel needs an explicit serving policy. A density algorithm's noise label on training data alone supplies none.

**Check your understanding.** Does a training noise label define what to do with a new channel?

**Try it.** A training call receives a density-clustering noise label. Does that define how a new browser request must be assigned?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-1-3)

**You’re ready to continue when you can distinguish a density-based noise label from a serving decision** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.1.4 · Probabilistic Clustering](04-read-soft-assignments-from-a-mixture.md#read-soft-assignments-from-a-mixture). There you will interpret the component weights assigned by a mixture model.

<!-- learning-navigation: start 12.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 5 of 23 in this chapter**
> 📍 Course step 223 of 579 · Current lesson 12.1.3
>
> **[Next → 12.1.4 Read soft assignments from a mixture](04-read-soft-assignments-from-a-mixture.md#read-soft-assignments-from-a-mixture)**
>
> [← Previous · 12.1.2 Inspect how a hierarchy joins nearby groups](02-inspect-how-a-hierarchy-joins-nearby-groups.md#inspect-how-a-hierarchy-joins-nearby-groups)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-1-3)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-3.png)

<!-- learning-navigation: end 12.1.3 bottom -->
