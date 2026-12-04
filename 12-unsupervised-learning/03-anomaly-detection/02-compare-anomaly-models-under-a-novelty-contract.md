<!-- node-id: 12.3.2; role: section -->
# Compare anomaly models under a novelty contract

**By the end of this unit, you can score a candidate against a boundary learned before that candidate arrived.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [12 Unsupervised Learning](../README.md#unsupervised-learning) → [12.3 Anomaly and Outlier Detection](README.md#investigate-an-unusual-observation-before-acting) → 12.3.2 Machine Learning Methods

**Before you begin.** [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [8.7.1 · Trace feature names, unknowns and schema at inference](../../08-feature-engineering-and-feature-selection/07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)

**Build on the parent lesson.** [12.3 · Anomaly and Outlier Detection](README.md#investigate-an-unusual-observation-before-acting) introduces how to interpret an anomaly alert as an invitation to inspect a record.

**Before you start.** Unsupervised methods use patterns in input fields without a reference answer for every row. Distance depends on how those fields are represented. [Revisit 6.4 · Bivariate and Multivariate Analysis](../../06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause).

<!-- unit-reading-map -->

**In this unit**

[1. Compare anomaly models under a novelty contract](#lesson-12-3-2-part-1) · [2. Work it out · Score a candidate against a boundary learned before that candidate arrived](#lesson-12-3-2-part-2) · [3. Model and app · What does the unknown-category warning establish?](#lesson-12-3-2-part-3) · [Practice and answers](#lesson-12-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 18 of 23 in this chapter**
> 📍 Course step 236 of 579 · Current lesson 12.3.2
>
> **[Next → 12.3.3 Report alert precision with its denominator](03-report-alert-precision-with-its-denominator.md#report-alert-precision-with-its-denominator)**
>
> [← Previous · 12.3.1 Use a covariance-aware distance with its assumptions](01-use-a-covariance-aware-distance-with-its-assumptions.md#use-a-covariance-aware-distance-with-its-assumptions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-3-2)

<!-- learning-navigation: end 12.3.2 top -->

</details>

<a id="lesson-12-3-2-part-1"></a>

<p class="lesson-band"><strong>Section 12.3.2 / Steps 1–3 · Compare anomaly models under a novelty contract</strong></p>

<a id="lesson-12-3-2-step-1"></a>

## 1. Introduction: build intuition

If you add a new call before fitting the boundary, it can alter the very definition of familiar. What kind of normality does each detector learn?

A previously unobserved category is a novelty for the encoder.

<a id="lesson-12-3-2-step-2"></a>

## 2. What it is and why it matters

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What kind of normality does each detector learn? Isolation Forest scores points by ease of isolation through random partitions. One-Class SVM fits a kernel boundary around reference data and is sensitive to scaling and parameters. Local Outlier Factor compares local densities with neighboring densities. Autoencoder reconstruction error adds a representation-learning alternative developed in Chapter 18.6. Time-dependent anomalies require sequence context in Chapter 19.6.

LOF normally provides fit_predict for outlier detection on its fitting sample. With novelty=True it offers predict and scoring for new unseen rows. Do not use that mode’s new-data score on the fitting rows and assume it matches ordinary LOF. The fixture uses a clean training reference and a distinct new query, holding model settings fixed.

**In the shared project.** Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

<a id="lesson-12-3-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use such methods to describe or flag patterns. If your claim is about subscribers, evaluate it separately against recorded subscription outcomes.

Fit novelty detectors on reference data when evaluating genuinely new inputs.

<a id="lesson-12-3-2-part-2"></a>

<p class="lesson-band"><strong>Section 12.3.2 / Steps 4–5 · Work it out · Score a candidate against a boundary learned before that candidate arrived</strong></p>

<a id="lesson-12-3-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The two recorded names identify categories. The letters in their names imply neither distance nor rank.

**Miniature example.**

![Input or setting - 40. Method - Compare anomaly models under a novelty contract. Checked result - IsolationForest -1.](../../assets/figures/12-unsupervised-learning/03-anomaly-detection/figures/12-3-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-12-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If you add a new call before fitting the boundary, it can alter the very definition of familiar. Use this case to score a candidate against a boundary learned before that candidate arrived.

**Worked reasoning.** Freeze the reference fit first and score the candidate afterward.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 12.3.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 4 · <code>query</code> | <code>40</code> |
| Line 5 · <code>training</code> | <code>[[10], [12], [14], [16], [18], [13], [15], [11]]</code> |
| Terminal · final line | <code>LocalOutlierFactor -1</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-3-2.py) contains

```python
from sklearn.ensemble import IsolationForest
from sklearn.svm import OneClassSVM
from sklearn.neighbors import LocalOutlierFactor
query = 40
training=[[10],[12],[14],[16],[18],[13],[15],[11]]
models=[IsolationForest(random_state=0,contamination=.1),OneClassSVM(gamma=.05,nu=.1),LocalOutlierFactor(n_neighbors=3,novelty=True,contamination=.1)]
for model in models:
    model.fit(training)
    print(type(model).__name__,int(model.predict([[query]])[0]))
```

Run

```text
python 12-unsupervised-learning/03-anomaly-detection/examples/12-3-2.py
```

Expected output

```text
IsolationForest -1
OneClassSVM -1
LocalOutlierFactor -1
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The detectors can disagree because they encode different reference geometries. Investigate those assumptions before choosing from observed final outcomes. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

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

<a id="lesson-12-3-2-part-3"></a>

<p class="lesson-band"><strong>Section 12.3.2 / Steps 6–7 · Model and app · What does the unknown-category warning establish?</strong></p>

<a id="lesson-12-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

A previously unobserved category is a novelty for the encoder. Whether it warrants an alert requires a separate criterion.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Whether it warrants an alert requires a separate criterion.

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

<a id="quiz-12-3-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 14`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-3-2.md) · [Fresh retry](practice/12-3-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-12-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A previously unobserved category is a novelty for the encoder. Whether it warrants an alert requires a separate criterion.

**Check your understanding.** What does the unknown-category warning establish?

**Try it.** When testing a novelty detector, should the candidate call be used to fit the boundary before it is scored?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-12-3-2)

**You’re ready to continue when you can score a candidate against a boundary learned before that candidate arrived** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.3.3 · Evaluating Anomaly Detectors](03-report-alert-precision-with-its-denominator.md#report-alert-precision-with-its-denominator). There you will compute alert precision and identify an unanswered evaluation question.

<!-- learning-navigation: start 12.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 18 of 23 in this chapter**
> 📍 Course step 236 of 579 · Current lesson 12.3.2
>
> **[Next → 12.3.3 Report alert precision with its denominator](03-report-alert-precision-with-its-denominator.md#report-alert-precision-with-its-denominator)**
>
> [← Previous · 12.3.1 Use a covariance-aware distance with its assumptions](01-use-a-covariance-aware-distance-with-its-assumptions.md#use-a-covariance-aware-distance-with-its-assumptions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-3-2)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/03-anomaly-detection/figures/12-3-2.png)

<!-- learning-navigation: end 12.3.2 bottom -->
