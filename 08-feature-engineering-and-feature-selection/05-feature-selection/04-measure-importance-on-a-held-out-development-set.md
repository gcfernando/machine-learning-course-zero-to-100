<!-- node-id: 8.5.4; role: section -->
# Measure importance on a held-out development set

**By the end of this unit, you can measure how shuffling a feature changes held-out performance.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → [8.5 Feature Selection](README.md#keep-a-feature-only-for-a-stated-reason) → 8.5.4 Model-Agnostic Importance

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8.5 · Feature Selection](README.md#keep-a-feature-only-for-a-stated-reason) introduces how to decide whether a proposed feature can survive selection and deployment.

**Before you start.** Feature selection chooses which inputs a model may use. A held-out group consists of records excluded from fitting. [Revisit 4.4.2 · Generalization](../../04-machine-learning-fundamentals/04-core-concepts/02-generalization.md#compare-training-success-with-new-cases).

<!-- unit-reading-map -->

**In this unit**

[1. Measure importance on a held-out development set](#lesson-8-5-4-part-1) · [2. Work it out · Measure how shuffling a feature changes held-out performance](#lesson-8-5-4-part-2) · [3. Model and app · What does shuffling the channel column actually test?](#lesson-8-5-4-part-3) · [Practice and answers](#lesson-8-5-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.5.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 26 of 31 in this chapter**
> 📍 Course step 161 of 579 · Current lesson 8.5.4
>
> **[Next → 8.5.5 Read a feature comparison with its units](05-read-a-feature-comparison-with-its-units.md#read-a-feature-comparison-with-its-units)**
>
> [← Previous · 8.5.3 Inspect selection inside model fitting](03-inspect-selection-inside-model-fitting.md#inspect-selection-inside-model-fitting)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-5-4)

<!-- learning-navigation: end 8.5.4 top -->

</details>

<a id="lesson-8-5-4-part-1"></a>

<p class="lesson-band"><strong>Section 8.5.4 / Steps 1–3 · Measure importance on a held-out development set</strong></p>

<a id="lesson-8-5-4-step-1"></a>

## 1. Introduction: build intuition

Keep each held-out outcome fixed and permute the channel column. What changes when a feature’s values are shuffled?

Measure permutation importance on held-out development rows while respecting dependencies.

<a id="lesson-8-5-4-step-2"></a>

## 2. What it is and why it matters

Permutation importance compares a frozen model’s validation score with its score after breaking one feature’s link to the outcome. A large drop indicates that the model relied on that feature for those cases. It is not a causal effect. Correlated substitute features can mask each other because another column still carries the signal.

Fit a linear model using development-training x and an unrelated alternating feature. The target is twice x. Keep a distinct validation cohort, compute importance there with fixed repeated permutations, and report score units and variation. SHAP is another attribution framework whose interpretation depends on the background distribution and dependence assumptions, developed in Chapter 16. Do not select or explain with final outcomes and then claim those same outcomes are an untouched test.

**In the shared project.** Feature engineering builds useful inputs out of available measurements. Feature selection chooses which to keep. A transformation learned using later rows gives the model information it would not have had.

<a id="lesson-8-5-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Select inputs within development data. A useful-looking feature that arrives after the decision still fails the availability requirement.

Measure permutation importance on held-out data when the question concerns dependence of a frozen model on a feature.

<a id="lesson-8-5-4-part-2"></a>

<p class="lesson-band"><strong>Section 8.5.4 / Steps 4–5 · Work it out · Measure how shuffling a feature changes held-out performance</strong></p>

<a id="lesson-8-5-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

**Miniature example.**

![Input query → [12,0]. Fitting and representation → Measure importance on a held-out development set. Checked result → [6.4, 0.0].](../../assets/figures/08-feature-engineering-and-feature-selection/05-feature-selection/figures/8-5-4.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-5-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Keep each held-out outcome fixed and permute the channel column. Use this case to measure how shuffling a feature changes held-out performance.

**Worked reasoning.** Score the same frozen model again. The difference measures sensitivity to breaking the association in that sample.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.5.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 4 · <code>query</code> | <code>[12, 0]</code> |
| Line 6 · <code>y</code> | <code>[0, 2, 4, 6, 8, 10, 12, 14, 16, 18]</code> |
| Line 8 · <code>y_validation</code> | <code>[20, 22, 24, 26, 28, 30, 32, 34, 36, 38]</code> |
| Terminal · final line | <code>24.0</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-5-4.py) contains

```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.inspection import permutation_importance
query = [12,0]
train=np.array([[i,i%2] for i in range(10)],dtype=float)
y=2*train[:,0]
validation=np.array([[i,i%2] for i in range(10,20)],dtype=float)
y_validation=2*validation[:,0]
model=LinearRegression().fit(train,y)
importance=permutation_importance(model,validation,y_validation,n_repeats=5,random_state=0,scoring="neg_mean_absolute_error")
print(np.round(importance.importances_mean,4).tolist())
print(round(float(model.predict([query])[0]),4))
assert importance.importances_mean[0]>importance.importances_mean[1]
```

Run

```text
python 08-feature-engineering-and-feature-selection/05-feature-selection/examples/8-5-4.py
```

Expected output

```text
[6.4, 0.0]
24.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Importance is the increase in validation absolute error in target units. Repeated permutations quantify algorithmic variation, not full sampling uncertainty. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · compare</summary>

**Hand check on the call records.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

</details>

<a id="lesson-8-5-4-part-3"></a>

<p class="lesson-band"><strong>Section 8.5.4 / Steps 6–7 · Model and app · What does shuffling the channel column actually test?</strong></p>

<a id="lesson-8-5-4-step-6"></a>

## 6. Show how to apply the concept to a model

It measures how the chosen model’s metric changes under that perturbation. Implausible count/channel combinations can complicate interpretation.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-5-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Measure permutation importance on held-out development rows while respecting dependencies.

The published form always uses the approved artifact. The baseline is an offline comparison and is documented beside the evaluated model.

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

<a id="quiz-8-5-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [13,1]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-5-4.md) · [Fresh retry](practice/8-5-4.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-8-5-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Measure permutation importance on held-out development rows while respecting dependencies.

**Check your understanding.** What does shuffling the channel column actually test?

**Try it.** To measure the importance of channel, where would you shuffle it and what quantity would you observe?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-5-4)

**You’re ready to continue when you can measure how shuffling a feature changes held-out performance** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.5.5 · Visualization for Feature Engineering and Selection](05-read-a-feature-comparison-with-its-units.md#read-a-feature-comparison-with-its-units). There you will interpret feature importance with its scale and units visible.

<!-- learning-navigation: start 8.5.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 26 of 31 in this chapter**
> 📍 Course step 161 of 579 · Current lesson 8.5.4
>
> **[Next → 8.5.5 Read a feature comparison with its units](05-read-a-feature-comparison-with-its-units.md#read-a-feature-comparison-with-its-units)**
>
> [← Previous · 8.5.3 Inspect selection inside model fitting](03-inspect-selection-inside-model-fitting.md#inspect-selection-inside-model-fitting)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-5-4)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/05-feature-selection/figures/8-5-4.png)

<!-- learning-navigation: end 8.5.4 bottom -->
