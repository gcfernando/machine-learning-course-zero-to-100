<!-- node-id: 8.5.6; role: section -->
# Measure how a selected feature changes across folds

**By the end of this unit, you can summarize how consistently a feature is selected across folds.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → [8.5 Feature Selection](README.md#keep-a-feature-only-for-a-stated-reason) → 8.5.6 Measure Feature Stability Across Development Folds

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8.5 · Feature Selection](README.md#keep-a-feature-only-for-a-stated-reason) introduces how to decide whether a proposed feature can survive selection and deployment.

**Before you start.** Feature selection chooses which inputs a model may use. A held-out group consists of records excluded from fitting. [Revisit 4.4.2 · Generalization](../../04-machine-learning-fundamentals/04-core-concepts/02-generalization.md#compare-training-success-with-new-cases).

<!-- unit-reading-map -->

**In this unit**

[1. Measure how a selected feature changes across folds](#lesson-8-5-6-part-1) · [2. Work it out · Summarize how consistently a feature is selected across folds](#lesson-8-5-6-part-2) · [3. Model and app · Why vary the customers included when checking selection stability?](#lesson-8-5-6-part-3) · [Practice and answers](#lesson-8-5-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.5.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 28 of 31 in this chapter**
> 📍 Course step 163 of 579 · Current lesson 8.5.6
>
> **[Next → 8.6 Reduce dimensions without using future outcomes](../06-dimensionality-reduction/README.md#reduce-dimensions-without-using-future-outcomes)**
>
> [← Previous · 8.5.5 Read a feature comparison with its units](05-read-a-feature-comparison-with-its-units.md#read-a-feature-comparison-with-its-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-5-6)

<!-- learning-navigation: end 8.5.6 top -->

</details>

<a id="lesson-8-5-6-part-1"></a>

<p class="lesson-band"><strong>Section 8.5.6 / Steps 1–3 · Measure how a selected feature changes across folds</strong></p>

<a id="lesson-8-5-6-step-1"></a>

## 1. Introduction: build intuition

Mark yes, no, yes, yes for four folds. Would a slightly different development sample select the same column?

Repeat feature selection across appropriate training folds to see whether choices are stable.

<a id="lesson-8-5-6-step-2"></a>

## 2. What it is and why it matters

Stability is a property of the selection procedure and data, not just one final mask. In each valid development fold, fit preprocessing and feature selection on its fitting rows, fit the model there, then compute permutation importance on that fold’s held-out rows. Count how often each feature is selected and inspect coefficient variation in the same representation.

This artificial table has independent row units, one linear signal and an alternating nuisance feature. Three deterministic shuffled folds are appropriate for the declared i.i.d. exercise, while temporal or repeated-entity data need a different splitter. The example records the mask frequency and validation error per fold. Correlated substitutes could split credit and lower apparent single-column stability even when predictive performance is stable. Keep final-test outcomes outside this comparison.

**In the shared project.** Feature engineering builds useful inputs out of available measurements. Feature selection chooses which to keep. A transformation learned using later rows gives the model information it would not have had.

<a id="lesson-8-5-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Select inputs within development data. A useful-looking feature that arrives after the decision still fails the availability requirement.

Check selection stability across folds when features are correlated or the sample is small.

<a id="lesson-8-5-6-part-2"></a>

<p class="lesson-band"><strong>Section 8.5.6 / Steps 4–5 · Work it out · Summarize how consistently a feature is selected across folds</strong></p>

<a id="lesson-8-5-6-step-4"></a>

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

![Input query → [20,0]. Fitting and representation → Measure how a selected feature changes across folds. Checked result → [3, 0].](../../assets/figures/08-feature-engineering-and-feature-selection/05-feature-selection/figures/8-5-6.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-5-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Mark yes, no, yes, yes for four folds. Use this case to summarize how consistently a feature is selected across folds.

**Worked reasoning.** The selection frequency is three quarters. It describes stability across those fits, without proving causation.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.5.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 6 · <code>query</code> | <code>[20, 0]</code> |
| Line 9 · <code>selected</code> | <code>[0, 0]</code> |
| Terminal · final line | <code>39.9768</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-5-6.py) contains

```python
import numpy as np
from sklearn.model_selection import KFold
from sklearn.feature_selection import SelectKBest,f_regression
from sklearn.linear_model import LinearRegression
from sklearn.inspection import permutation_importance
query = [20,0]
X=np.array([[i,i%2] for i in range(15)],dtype=float)
y=2*X[:,0]+np.array([.1,-.1,0]*5)
selected=np.zeros(2,dtype=int)
for fit_ids,valid_ids in KFold(3,shuffle=True,random_state=7).split(X):
    selector=SelectKBest(f_regression,k=1).fit(X[fit_ids],y[fit_ids])
    selected+=selector.get_support()
    model=LinearRegression().fit(selector.transform(X[fit_ids]),y[fit_ids])
    held=selector.transform(X[valid_ids])
    imp=permutation_importance(model,held,y[valid_ids],n_repeats=3,random_state=0,scoring="neg_mean_absolute_error")
    assert imp.importances_mean[0]>0
    prediction=model.predict(held)
    validation_mae=float(np.mean(np.abs(y[valid_ids]-prediction)))
    print(selector.get_support().tolist(),np.round(model.coef_,4).tolist(),round(validation_mae,4),np.round(imp.importances_mean,4).tolist())
print(selected.tolist())
final_selector=SelectKBest(f_regression,k=1).fit(X,y)
final_model=LinearRegression().fit(final_selector.transform(X),y)
print(round(float(final_model.predict(final_selector.transform([query]))[0]),4))
```

Run

```text
python 08-feature-engineering-and-feature-selection/05-feature-selection/examples/8-5-6.py
```

Expected output

```text
[True, False] [1.9968] 0.0464 [5.8314]
[True, False] [2.0018] 0.0971 [8.992]
[True, False] [1.998] 0.0933 [4.989]
[3, 0]
39.9768
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

A selection count of three means the same feature was retained in all three development folds. It does not prove universal stability. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · uncertainty</summary>

**Hand check on the call records.** Draw 48 training customers with replacement, including both calls whenever a customer is picked. A draw still contains 96 events. Repeat 1,000 times with seed 42 and take the middle 95% of the resulting rates; the endpoints round to 0.2289 and 0.3646.

From the course folder run `python projects/pre-call/course_cases.py uncertainty`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (uncertainty)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    sample = run(["uncertainty"])["uncertainty"]
    print(sample["customers"], sample["resamples"], sample["percentile_interval"])

</details>

<a id="lesson-8-5-6-part-3"></a>

<p class="lesson-band"><strong>Section 8.5.6 / Steps 6–7 · Model and app · Why vary the customers included when checking selection stability?</strong></p>

<a id="lesson-8-5-6-step-6"></a>

## 6. Show how to apply the concept to a model

A feature chosen only for one customer mix may not be a reliable design choice for a new cohort.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-5-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Repeat feature selection across appropriate training folds to see whether choices are stable.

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

<a id="quiz-8-5-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [21,1]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-5-6.md) · [Fresh retry](practice/8-5-6.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-8-5-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Repeat feature selection across appropriate training folds to see whether choices are stable.

**Check your understanding.** Why vary the customers included when checking selection stability?

**Try it.** In an illustrative five-fold study, channel is selected in three folds. What does 3/5 tell you?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-5-6)

**You’re ready to continue when you can summarize how consistently a feature is selected across folds** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.6 · Dimensionality Reduction as Feature Engineering](../06-dimensionality-reduction/README.md#reduce-dimensions-without-using-future-outcomes). There you will fit a reduced-coordinate representation without borrowing future input data.

<!-- learning-navigation: start 8.5.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 28 of 31 in this chapter**
> 📍 Course step 163 of 579 · Current lesson 8.5.6
>
> **[Next → 8.6 Reduce dimensions without using future outcomes](../06-dimensionality-reduction/README.md#reduce-dimensions-without-using-future-outcomes)**
>
> [← Previous · 8.5.5 Read a feature comparison with its units](05-read-a-feature-comparison-with-its-units.md#read-a-feature-comparison-with-its-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-5-6)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/05-feature-selection/figures/8-5-6.png)

<!-- learning-navigation: end 8.5.6 bottom -->
