<!-- node-id: 12.1.4; role: section -->
# Read soft assignments from a mixture

**By the end of this unit, you can interpret the component weights assigned by a mixture model.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → [12.1 Clustering](README.md#look-for-groups-without-outcome-labels) → 12.1.4 Probabilistic Clustering

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12.1 · Clustering](README.md#look-for-groups-without-outcome-labels) introduces how to group observations using chosen inputs and explain what the grouping means.

**Before you start.** Unsupervised methods use patterns in input fields without a reference answer for every row. Distance depends on how those fields are represented. [Revisit 6.4 · Bivariate and Multivariate Analysis](../../06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause).

<!-- unit-reading-map -->

**In this unit**

[1. Read soft assignments from a mixture](#lesson-12-1-4-part-1) · [2. Work it out · Interpret the component weights assigned by a mixture model](#lesson-12-1-4-part-2) · [3. Model and app · What event does a mixture membership probability describe?](#lesson-12-1-4-part-3) · [Practice and answers](#lesson-12-1-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.1.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 6 of 23 in this chapter**
> 📍 Course step 224 of 579 · Current lesson 12.1.4
>
> **[Next → 12.1.5 Choose a clustering geometry before interpreting it](05-choose-a-clustering-geometry-before-interpreting-it.md#choose-a-clustering-geometry-before-interpreting-it)**
>
> [← Previous · 12.1.3 Keep density noise distinct from a new-data decision](03-keep-density-noise-distinct-from-a-new-data-decision.md#keep-density-noise-distinct-from-a-new-data-decision)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-1-4)

<!-- learning-navigation: end 12.1.4 top -->

</details>

<a id="lesson-12-1-4-part-1"></a>

<p class="lesson-band"><strong>Section 12.1.4 / Steps 1–3 · Read soft assignments from a mixture</strong></p>

<a id="lesson-12-1-4-step-1"></a>

## 1. Introduction: build intuition

Membership weights of 0.6 and 0.4 describe two possible source groups for the input. Can a point plausibly belong to two groups?

A mixture component probability describes membership in a fitted group.

<a id="lesson-12-1-4-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Can a point plausibly belong to two groups? A Gaussian mixture models observations with weighted component densities. The responsibility of a component is its posterior share for an observation under the fitted model. The responsibilities sum to one. A point between separated fitted means can have uncertain membership even when a hard label must choose one.

Expectation-Maximization alternates computing responsibilities and updating component weights, means and covariances. It can reach a local optimum and needs regularization for degenerate covariances. Compare candidate component/covariance structures with development evidence and criteria such as AIC/BIC. These trade likelihood against model complexity under assumptions. A mixture is also a density estimate; its component labels need domain interpretation.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-1-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use such methods to describe or flag patterns. If your claim is about subscribers, evaluate it separately against recorded subscription outcomes.

Use a mixture when overlapping groups are plausible and soft membership is more useful than one hard assignment.

<a id="lesson-12-1-4-part-2"></a>

<p class="lesson-band"><strong>Section 12.1.4 / Steps 4–5 · Work it out · Interpret the component weights assigned by a mixture model</strong></p>

<a id="lesson-12-1-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Two calls by one person can be related. There are fewer independently sampled people than call records.

**Miniature example.**

![Input or setting - 5. Method - Read soft assignments from a mixture. Checked result - [0.5, 0.5].](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-4.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-1-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Membership weights of 0.6 and 0.4 describe two possible source groups for the input. Use this case to interpret the component weights assigned by a mixture model.

**Worked reasoning.** They concern component identity, whereas the app’s probability concerns subscription.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.1.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>query</code> | <code>5</code> |
| Line 5 · <code>prob</code> | <code>[0.5, 0.5]</code> |
| Line 6 · <code>order</code> | <code>[0, 1]</code> |
| Terminal · final line | <code>31.872</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-1-4.py) contains

```python
import numpy as np
from sklearn.mixture import GaussianMixture
query = 5
model=GaussianMixture(n_components=2,random_state=7,n_init=5,reg_covar=.01).fit([[0],[1],[2],[8],[9],[10]])
prob=model.predict_proba([[query]])[0]
order=np.argsort(model.means_.ravel())
print(np.round(model.means_.ravel()[order],3).tolist())
print(np.round(prob[order],4).tolist())
print(round(float(model.bic(np.array([[0],[1],[2],[8],[9],[10]]))),3))
assert np.isclose(prob.sum(),1)
```

Run

```text
python 12-unsupervised-learning/01-clustering/examples/12-1-4.py
```

Expected output

```text
[1.0, 9.0]
[0.5, 0.5]
31.872
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The ordered responsibilities describe the fitted mixture’s uncertainty, not a calibrated probability of a real-world customer type. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · uncertainty</summary>

**Hand check on the call records.** Draw 48 training customers with replacement, including both calls whenever a customer is picked. A draw still contains 96 events. Repeat 1,000 times with seed 42 and take the middle 95% of the resulting rates; the endpoints round to 0.2289 and 0.3646.

From the course folder run `python projects/pre-call/course_cases.py uncertainty`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (uncertainty)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    sample = run(["uncertainty"])["uncertainty"]
    print(sample["customers"], sample["resamples"], sample["percentile_interval"])

</details>

<a id="lesson-12-1-4-part-3"></a>

<p class="lesson-band"><strong>Section 12.1.4 / Steps 6–7 · Model and app · What event does a mixture membership probability describe?</strong></p>

<a id="lesson-12-1-4-step-6"></a>

## 6. Show how to apply the concept to a model

A mixture component probability describes membership in a fitted group. Its denominator differs from the subscription probability in the browser.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-1-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Its denominator differs from the subscription probability in the browser.

The displayed number is a single calibrated estimate. The separate resampling interval measures uncertainty about a group rate and has no field in this response.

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

<a id="quiz-12-1-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 3`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-1-4.md) · [Fresh retry](practice/12-1-4.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-12-1-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A mixture component probability describes membership in a fitted group. Its denominator differs from the subscription probability in the browser.

**Check your understanding.** What event does a mixture membership probability describe?

**Try it.** A fitted two-component mixture assigns an opportunity weights 0.7 and 0.3. Are those two possible subscription probabilities?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-1-4)

**You’re ready to continue when you can interpret the component weights assigned by a mixture model** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.1.5 · Other Clustering Methods](05-choose-a-clustering-geometry-before-interpreting-it.md#choose-a-clustering-geometry-before-interpreting-it). There you will predict how weighting a distance changes which observations appear similar.

<!-- learning-navigation: start 12.1.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 6 of 23 in this chapter**
> 📍 Course step 224 of 579 · Current lesson 12.1.4
>
> **[Next → 12.1.5 Choose a clustering geometry before interpreting it](05-choose-a-clustering-geometry-before-interpreting-it.md#choose-a-clustering-geometry-before-interpreting-it)**
>
> [← Previous · 12.1.3 Keep density noise distinct from a new-data decision](03-keep-density-noise-distinct-from-a-new-data-decision.md#keep-density-noise-distinct-from-a-new-data-decision)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-1-4)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/01-clustering/figures/12-1-4.png)

<!-- learning-navigation: end 12.1.4 bottom -->
