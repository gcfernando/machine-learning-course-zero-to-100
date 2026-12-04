<!-- node-id: 8.5.3; role: section -->
# Inspect selection inside model fitting

**By the end of this unit, you can fit feature selection inside each training fold.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → [8.5 Feature Selection](README.md#keep-a-feature-only-for-a-stated-reason) → 8.5.3 Embedded Methods

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8.5 · Feature Selection](README.md#keep-a-feature-only-for-a-stated-reason) introduces how to decide whether a proposed feature can survive selection and deployment.

**Before you start.** Feature selection chooses which inputs a model may use. A held-out group consists of records excluded from fitting. [Revisit 4.4.2 · Generalization](../../04-machine-learning-fundamentals/04-core-concepts/02-generalization.md#compare-training-success-with-new-cases).

<!-- unit-reading-map -->

**In this unit**

[1. Inspect selection inside model fitting](#lesson-8-5-3-part-1) · [2. Work it out · Fit feature selection inside each training fold](#lesson-8-5-3-part-2) · [3. Model and app · Is a coefficient that shrinks to zero proof a field is irrelevant to all customers?](#lesson-8-5-3-part-3) · [Practice and answers](#lesson-8-5-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.5.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 25 of 31 in this chapter**
> 📍 Course step 160 of 579 · Current lesson 8.5.3
>
> **[Next → 8.5.4 Measure importance on a held-out development set](04-measure-importance-on-a-held-out-development-set.md#measure-importance-on-a-held-out-development-set)**
>
> [← Previous · 8.5.2 Compare feature subsets within development](02-compare-feature-subsets-within-development.md#compare-feature-subsets-within-development)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-5-3)

<!-- learning-navigation: end 8.5.3 top -->

</details>

<a id="lesson-8-5-3-part-1"></a>

<p class="lesson-band"><strong>Section 8.5.3 / Steps 1–3 · Inspect selection inside model fitting</strong></p>

<a id="lesson-8-5-3-step-1"></a>

## 1. Introduction: build intuition

A selection rule uses labels to decide which input survives. Can fitting itself shrink coefficients to zero?

A model can select variables while fitting; the choice depends on penalty, data and representation.

<a id="lesson-8-5-3-step-2"></a>

## 2. What it is and why it matters

L1 regularization penalizes the sum of absolute coefficients. With a suitable penalty it can set some fitted weights to zero. Scaling matters because the penalty acts on coefficient magnitudes. Fit the scale and penalty choice within development. A zero coefficient in one sample does not establish that the raw feature has no relationship in the population.

Tree impurity importance assigns credit to splits and can favor high-cardinality inputs. It reflects how the fitted model uses features under its construction. Compare against held-out permutation importance, stability and costs. The fixture uses a centered numerical input related to the target and an irrelevant alternating column. The Lasso penalty is fixed in advance.

**In the shared project.** Feature engineering builds useful inputs out of available measurements. Feature selection chooses which to keep. A transformation learned using later rows gives the model information it would not have had.

<a id="lesson-8-5-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Select inputs within development data. A useful-looking feature that arrives after the decision still fails the availability requirement.

Fit any outcome-aware or distribution-aware selection step within each training fold.

<a id="lesson-8-5-3-part-2"></a>

<p class="lesson-band"><strong>Section 8.5.3 / Steps 4–5 · Work it out · Fit feature selection inside each training fold</strong></p>

<a id="lesson-8-5-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Both outcomes occur for the same two email features. A candidate that memorizes people can look stronger if their calls leak across folds.

![Each point gives one candidate’s held-out probability error](../../assets/figures/pre-call/candidate-errors.png)

*Each point gives one candidate’s held-out probability error.*

**Miniature example.**

![Input query → [5,1]. Fitting and representation → Inspect selection inside model fitting. Checked result → [5.6446, 0.0].](../../assets/figures/08-feature-engineering-and-feature-selection/05-feature-selection/figures/8-5-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-5-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A selection rule uses labels to decide which input survives. Use this case to fit feature selection inside each training fold.

**Worked reasoning.** If a held-out label enters that decision, evaluation already influenced the model. Relearn selection on each fold’s training rows.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.5.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 5 · <code>query</code> | <code>[5, 1]</code> |
| Line 7 · <code>target</code> | <code>[0, 2, 4, 6, 8, 10, 12, 14, 16, 18]</code> |
| Line 9 · <code>coefs</code> | <code>[5.64456, 0]</code> |
| Terminal · final line | <code>9.9826</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-5-3.py) contains

```python
import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Lasso
query = [5,1]
training=np.array([[i,i%2] for i in range(10)],dtype=float)
target=2*training[:,0]
model=make_pipeline(StandardScaler(),Lasso(alpha=.1,max_iter=10000)).fit(training,target)
coefs=model[-1].coef_
print(np.round(coefs,4).tolist())
print(round(float(model.predict([query])[0]),4))
assert abs(coefs[1])<1e-8
```

Run

```text
python 08-feature-engineering-and-feature-selection/05-feature-selection/examples/8-5-3.py
```

Expected output

```text
[5.6446, 0.0]
9.9826
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The coefficient belongs to the standardized feature space. The penalty shrinks predictions toward the fitted center. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · candidates</summary>

**Hand check on the call records.** Partition the first 48 customers into three held-out groups of 16. In each round fit on 32 customers (64 calls), score the other 32 calls, and pool the 96 held-out predictions. Smaller mean squared probability error is better.

From the course folder run `python projects/pre-call/course_cases.py candidates`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (candidates)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    trial = run(["candidates"])["candidates"]
    print(trial["customers"], trial["folds"], trial["held_out_predictions_each"])
    for name, error in sorted(trial["brier"].items(), key=lambda item: item[1]):
        print(name, error)

</details>

<a id="lesson-8-5-3-part-3"></a>

<p class="lesson-band"><strong>Section 8.5.3 / Steps 6–7 · Model and app · Is a coefficient that shrinks to zero proof a field is irrelevant to all customers?</strong></p>

<a id="lesson-8-5-3-step-6"></a>

## 6. Show how to apply the concept to a model

No. It concerns a particular fitted representation, penalty and sample.

In the training-only comparison, the three folds keep each customer together. Fit the imputer, scaler, encoder and candidate on the other two folds, then predict the held-out fold. [Scores for all nine fitted candidates](../../assets/figures/pre-call/candidate-errors.png)

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-5-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

A model can select variables while fitting; the choice depends on penalty, data and representation.

The client uses the one approved model version. Candidate predictions from the classroom comparison do not replace the live model or change the request schema.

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

<a id="quiz-8-5-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [6,0]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-5-3.md) · [Fresh retry](practice/8-5-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-8-5-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A model can select variables while fitting; the choice depends on penalty, data and representation.

**Check your understanding.** Is a coefficient that shrinks to zero proof a field is irrelevant to all customers?

**Try it.** A selector saw outcomes from the entire CSV before cross-validation began. Where should it be moved?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-5-3)

**You’re ready to continue when you can fit feature selection inside each training fold** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.5.4 · Model-Agnostic Importance](04-measure-importance-on-a-held-out-development-set.md#measure-importance-on-a-held-out-development-set). There you will measure how shuffling a feature changes held-out performance.

<!-- learning-navigation: start 8.5.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 25 of 31 in this chapter**
> 📍 Course step 160 of 579 · Current lesson 8.5.3
>
> **[Next → 8.5.4 Measure importance on a held-out development set](04-measure-importance-on-a-held-out-development-set.md#measure-importance-on-a-held-out-development-set)**
>
> [← Previous · 8.5.2 Compare feature subsets within development](02-compare-feature-subsets-within-development.md#compare-feature-subsets-within-development)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-5-3)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/05-feature-selection/figures/8-5-3.png)

<!-- learning-navigation: end 8.5.3 bottom -->
