<!-- node-id: 13.1.4; role: section -->
# Audit continuous pseudo-labels in regression

**By the end of this unit, you can evaluate guessed numerical targets using independently observed values.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [13 Semi-Supervised and Self-Supervised Learning](../README.md#learn-with-scarce-labels-and-reusable-representations) → [13.1 Semi-Supervised Learning](README.md#learn-with-a-small-labeled-subset) → 13.1.4 Semi-Supervised Regression

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [13.1 · Semi-Supervised Learning](README.md#learn-with-a-small-labeled-subset) introduces how to distinguish a guessed training label from a verified outcome.

**Before you start.** A verified label is an observed answer. A pseudo-label is a guess offered as training information. [Revisit 10 · Supervised Learning](../../10-supervised-learning/README.md#supervised-learning).

<!-- unit-reading-map -->

**In this unit**

[1. Audit continuous pseudo-labels in regression](#lesson-13-1-4-part-1) · [2. Work it out · Evaluate guessed numerical targets using independently observed values](#lesson-13-1-4-part-2) · [3. Model and app · Does a confident pseudo-label become an observed subscription?](#lesson-13-1-4-part-3) · [Practice and answers](#lesson-13-1-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 13.1.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 6 of 14 in this chapter**
> 📍 Course step 247 of 579 · Current lesson 13.1.4
>
> **[Next → 13.2 Create supervision from the input itself](../02-self-supervised/README.md#create-supervision-from-the-input-itself)**
>
> [← Previous · 13.1.3 Use consistency without inventing target evidence](03-use-consistency-without-inventing-target-evidence.md#use-consistency-without-inventing-target-evidence)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-1-4)

<!-- learning-navigation: end 13.1.4 top -->

</details>

<a id="lesson-13-1-4-part-1"></a>

<p class="lesson-band"><strong>Section 13.1.4 / Steps 1–3 · Audit continuous pseudo-labels in regression</strong></p>

<a id="lesson-13-1-4-step-1"></a>

## 1. Introduction: build intuition

A teacher gives every unlabeled call the same estimated duration. Can a generated number harm an extrapolation?

A continuous pseudo-label is a guessed probability.

<a id="lesson-13-1-4-step-2"></a>

## 2. What it is and why it matters

Two human labels follow y=x at x=0 and1. A linear labeled-only regressor predicts four at x=4. A one-neighbor teacher labels unseen x=2 and3 as one because the nearest labeled point is x=1. Fitting a linear model to those pseudo-labels flattens the slope. The final row remains untouched until both procedures are declared.

Regression pseudo-labels are continuous and can propagate uncertainty rather than class confidence. Co-training regressors use different views; COREG is a regression-specific co-training method. Separate a method illustration from reproducing that algorithm. Our bounded fixture shows mismatch damage and preserves one labeled-only comparison. Evaluate uncertainty, acquisition and target coverage before adding pseudo-labels.

**In the shared project.** A label is a known target value. Semi-supervised learning uses labeled and unlabeled examples together. Self-supervised learning derives a practice target from the inputs, such as a deliberately hidden value.

<a id="lesson-13-1-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use extra input-only examples when their relationship to the labeled task is defensible. Keep genuine held-out answers for judging the result.

Compare regression pseudo-labels with a labeled-only baseline, especially beyond the teacher’s supported range.

<a id="lesson-13-1-4-part-2"></a>

<p class="lesson-band"><strong>Section 13.1.4 / Steps 4–5 · Work it out · Evaluate guessed numerical targets using independently observed values</strong></p>

<a id="lesson-13-1-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

An email after one prior contact led to two different outcomes in these rows. Probability can express that uncertainty.

**Miniature example.**

![Human labels(0,0),(1,1). Teacher pseudo(2,1),(3,1). Baseline at4 ->4. Augmented at4 ->1.5.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-13-1-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A teacher gives every unlabeled call the same estimated duration. Use this case to evaluate guessed numerical targets using independently observed values.

**Worked reasoning.** Comparing the student with the teacher only measures imitation. Use held-out measured durations to judge prediction quality.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 13.1.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 4 · <code>X</code> | <code>[[0], [1]]</code> |
| Line 5 · <code>y</code> | <code>[0, 1]</code> |
| Line 9 · <code>pseudo</code> | <code>[1, 1]</code> |
| Terminal · final line | <code>1.5 2.5</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.1.4.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/01-semi-supervised/examples/13.1.4.py`.

```python
from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsRegressor
import numpy as np
X = np.array([[0.],[1.]])
y = np.array([0.,1.])
baseline = LinearRegression().fit(X,y)
teacher = KNeighborsRegressor(n_neighbors=1).fit(X,y)
unlabeled = np.array([[2.],[3.]])
pseudo = teacher.predict(unlabeled)
augmented = LinearRegression().fit(np.vstack([X,unlabeled]),np.r_[y,pseudo])
print(pseudo.tolist())
for model in [baseline,augmented]:
    p = float(model.predict([[4.]])[0])
    print(round(p,6), round(abs(4-p),6))
```

Expected output

```text
[1.0, 1.0]
4.0 0.0
1.5 2.5
```

**Read the result.** The teacher assigns 1 to both unlabeled points. At input 4 the augmented line predicts 1.5, giving absolute error 2.5 against the known answer. More assigned labels can carry the teacher’s extrapolation error.

<details markdown="1"><summary>Shared project comparison · probability</summary>

**Hand check on the call records.** For this input the model returns about 0.330067. Multiply by 100 for 33.0% at one decimal place. If the answer is zero its squared probability error is about 0.108944; if one it is about 0.448811.

From the course folder run `python projects/pre-call/course_cases.py probability`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (probability)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `p` = `0.330067`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    p = run(["probability"])["probability"]["p"]
    print(round(100 * p, 1), round((p - 0) ** 2, 4), round((p - 1) ** 2, 4))

</details>

<a id="lesson-13-1-4-part-3"></a>

<p class="lesson-band"><strong>Section 13.1.4 / Steps 6–7 · Model and app · Does a confident pseudo-label become an observed subscription?</strong></p>

<a id="lesson-13-1-4-step-6"></a>

## 6. Show how to apply the concept to a model

A continuous pseudo-label is a guessed probability. Its precision in software does not turn it into an observed subscription.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-13-1-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Its precision in software does not turn it into an observed subscription.

The browser rounds only for display. The backend compares the unrounded probability to the saved cutoff before returning the action.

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

<a id="quiz-13-1-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Evaluate the frozen two models at x=5 with true y=5. Compare absolute errors and explain the source of the degradation. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.1.4.md) · [Fresh retry](practice/13.1.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-13-1-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A continuous pseudo-label is a guessed probability. Its precision in software does not turn it into an observed subscription.

**Check your understanding.** Does a confident pseudo-label become an observed subscription?

**Try it.** A teacher assigns two unlabeled duration examples the same value. What would reveal whether these pseudo-targets harm extrapolation?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-13-1-4)

**You’re ready to continue when you can evaluate guessed numerical targets using independently observed values** on the closing exercise and explain how you checked your answer.

**Next unit.** [13.2 · Self-Supervised Learning](../02-self-supervised/README.md#create-supervision-from-the-input-itself). There you will construct a training question from the observed inputs themselves.

<!-- learning-navigation: start 13.1.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 6 of 14 in this chapter**
> 📍 Course step 247 of 579 · Current lesson 13.1.4
>
> **[Next → 13.2 Create supervision from the input itself](../02-self-supervised/README.md#create-supervision-from-the-input-itself)**
>
> [← Previous · 13.1.3 Use consistency without inventing target evidence](03-use-consistency-without-inventing-target-evidence.md#use-consistency-without-inventing-target-evidence)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-1-4)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.4.png)

<!-- learning-navigation: end 13.1.4 bottom -->
