<!-- node-id: 1.2.4; role: section -->
# Choose a library around a checked interface
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [1 Prerequisites: Programming and Tooling](../README.md#programming-and-tooling) → [1.2 Core Scientific Libraries](README.md#choose-a-tool-for-a-small-table) → 1.2.4 Machine Learning Libraries

**Learning map** · [All seven-step lessons and planned units](../../docs/seven-step-coverage.md) → 1.2.4 · Machine Learning Libraries.

Start after the [orientation](../../00-start-here-and-choose-a-learning-path/README.md). If running a script is new, use [the setup walkthrough](../../projects/pre-call/lesson.md#run-the-project).

<!-- unit-reading-map -->

**In this unit**

[1. Choose a library around a checked interface](#lesson-1-2-4-part-1) · [2. Work through the example](#lesson-1-2-4-part-2) · [3. Follow the prediction to the client](#lesson-1-2-4-part-3) · [Practice and answers](#lesson-1-2-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 1.2.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 01 · 10 of 17 in this chapter**
> 📍 Course step 18 of 579 · Current lesson 1.2.4
>
> **[Next → 1.2.5 Trace shape, ownership and memory](05-array-and-table-operations.md#trace-shape-ownership-and-memory)**
>
> [← Previous · 1.2.3 Create axes with correct units and input values](03-visualization-libraries.md#save-a-labeled-parcel-plot)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-1-2-4)

<!-- learning-navigation: end 1.2.4 top -->

</details>

<a id="lesson-1-2-4-part-1"></a>

<p class="lesson-band"><strong>Section 1.2.4 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-1-2-4-step-1"></a>

## 1. Introduction: build intuition

Think of a model as two linked calculations: one understands incoming fields, the other scores their numbers. If they disagree about how an email is represented, a correct classifier can receive the wrong input. You’ll check the interface between them.

<a id="lesson-1-2-4-step-2"></a>

## 2. What it is and why it matters

A transformer changes the representation of inputs. An estimator learns from examples. A pipeline joins them in order so the same fitted transformations can prepare a future input. Here the classifier uses a scaled count followed by two channel indicators.

<a id="lesson-1-2-4-step-3"></a>

## 3. When and where to use it

Use scikit-learn’s pipeline when a transformation needs training data. A fixed rule such as rejecting negative contacts belongs at the input boundary. A change to a fixed validation rule needs its own tests even when no training is involved.

<a id="lesson-1-2-4-part-2"></a>

<p class="lesson-band"><strong>Section 1.2.4 / Steps 4–5 · Work through the shared example</strong></p>

<a id="lesson-1-2-4-step-4"></a>

## 4. Show the problem using the messy dataset

| Call ID | Prior contacts (count) | Planned channel | Subscribed within 7 days (0 = no, 1 = yes) |
|---|---:|---|---:|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

There are blank counts and two named channels in the slice. The raw name phone cannot be multiplied directly by a numerical model coefficient. Choosing a replacement independently for each request would also move the input scale. [Actual source rows, CSV lines 2–5](../../projects/pre-call/data/raw.csv)

<a id="lesson-1-2-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

Start with blank/phone. The fitted replacement is 3, and the saved category list is [email, phone]. The indicators become [0, 1]. Check those two learned objects before checking the final probability. The notebook-free training example saves them inside the same approved JSON as the classifier.

The following lines come from the complete program. Run `python projects/pre-call/programming.py` from the course root and find the output beginning with **1.2.4**. Its setup loads the same four rows and imports the libraries used below. [Complete Python program](../../projects/pre-call/programming.py)

    model = trusted_load(ROOT / "evidence/approved-model.json", TRUSTED_SHA256)
    print("1.2.4 learned categories and median:", model["categories"], model["median"])

### Miniature worked example and further practice

Which part of an analysis prepares inputs, and which part learns a prediction rule? Complete arrays and tables first. Fitting chooses values from training examples. Predicting applies the saved choice to new inputs.

Training pairs (1,3), (2,5), (3,7) follow the rule two times input plus one. For a new input four, the prediction is nine. A baseline can instead always return the mean training answer five. Two held-out examples are a demonstration check, so do not select a new candidate after reading their answers.

![Training x      1   2   3. Training y      3   5   7. Frozen rule     y = 2*x + 1. New x = 4       prediction 9](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1.2.4.png)

Read the rows from top to bottom. The printed values are the text equivalent of the diagram. You can compare them with the output below.

## Run the calculation

Use the course folder as your working directory. Install the packages from [the chapter requirements](../requirements.txt) with `python -m pip install -r 01-prerequisites-programming-and-tooling/requirements.txt`. Save or open [the example](examples/1.2.4.py), then run

```powershell
python 01-prerequisites-programming-and-tooling/02-core-scientific-libraries/examples/1.2.4.py
```

```python
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold, cross_val_score
from scipy import stats

x = np.array([[1.0], [2.0], [3.0]])
y = np.array([3.0, 5.0, 7.0])
prepare = ColumnTransformer([("number", StandardScaler(), [0])])
model = make_pipeline(prepare, LinearRegression())
model.fit(x, y)
print(model.predict([[4.0]]).round(6).tolist())
print(prepare.transform(x).shape)
cv = KFold(n_splits=3)
scores = cross_val_score(model, x, y, cv=cv, scoring="neg_mean_absolute_error")
print(np.abs(scores).round(6).tolist())
print("baseline", float(y.mean()))
print("training mean", float(stats.describe(y).mean))
```

Expected output

```text
[9.0]
(3, 1)
[0.0, 0.0, 0.0]
baseline 5.0
training mean 5.0
```

`fit` learns the scaler and regression from the three training rows. `transform` applies the stored preparation. `predict` returns the response. ColumnTransformer selects columns for different transformations. Pipeline keeps that preparation inside each cross-validation fitting fold. The reported cross-validation score is negative absolute error because this interface treats larger scores as better. These perfectly generated rows say little about future noisy data. The [library families guide](library-families.md) places boosting, neural, statistical and text libraries beside this interface.

**Follow the worked program for 1.2.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 9 · <code>x</code> | <code>[[1], [2], [3]]</code> |
| Line 10 · <code>y</code> | <code>[3, 5, 7]</code> |
| Line 17 · <code>scores</code> | <code>[-8.88178e-16, -0, -8.88178e-16]</code> |
| Terminal · final line | <code>training mean 5.0</code> |

<a id="lesson-1-2-4-part-3"></a>

<p class="lesson-band"><strong>Section 1.2.4 / Steps 6–7 · From the model to the application</strong></p>

<a id="lesson-1-2-4-step-6"></a>

## 6. Show how to apply the concept to a model

The training cohort fits the input pipeline, then the separate calibration cohort adjusts scores. Verify parity by comparing the frozen export with scikit-learn on the same inputs. That checks the interface even when outcome data are unavailable. [Shared training, split, evaluation and persistence](../../projects/pre-call/lesson.md#training-and-evaluation) · [Complete fitting code](../../projects/pre-call/evaluate.py)

<a id="lesson-1-2-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

If the same blank/phone request yields 29.5% on the browser and the approved unrounded probability on the server, the saved path agrees for this case. An unknown channel produces both zero indicators and a warning; exercise it separately. [Sequence diagram and complete example request and response](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [Backend](../../projects/pre-call/browser_app.py) · [Preprocessing and prediction](../../projects/pre-call/service.py)

<a id="lesson-1-2-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Start with blank/phone.

**Check your understanding.** Why save the learned category order with the coefficients?

**Try it.** List the saved value needed for a blank count and the two indicators for a phone call. Name the data group allowed to learn them.

[Check the shared-project answers](../shared-project-answers.md#answer-1-2-4)

<a id="quiz-1-2-4"></a>

## Practical quiz

> [!TIP]
> Using training inputs [1,2,3] and answers [4,7,10], predict input four before running. Report the constant baseline too. Attempt this before opening the worked answer.

<details><summary><strong>Optional hint</strong></summary>

Change the input data first. Trace the expression one step at a time, then compare your prediction with the program.
</details>

[Worked answer](solutions/1.2.4.md) · [Fresh retry](practice/1.2.4.md)

You are ready when your changed program runs and you can explain its result. If it differs, revisit the hand calculation, fix one cause and try the fresh retry.

[Topic](README.md) · [Chapter](../README.md) · [Course home](../../README.md)

[Chapter completion sources](../completion-sources.md)

Next, [keep experimental array edits separate from source inputs](05-array-and-table-operations.md#trace-shape-ownership-and-memory).

<!-- learning-navigation: start 1.2.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 01 · 10 of 17 in this chapter**
> 📍 Course step 18 of 579 · Current lesson 1.2.4
>
> **[Next → 1.2.5 Trace shape, ownership and memory](05-array-and-table-operations.md#trace-shape-ownership-and-memory)**
>
> [← Previous · 1.2.3 Create axes with correct units and input values](03-visualization-libraries.md#save-a-labeled-parcel-plot)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-01) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-1-2-4)
> 🔎 [Open full-size figure](../../assets/figures/01-prerequisites-programming-and-tooling/02-core-scientific-libraries/figures/1.2.4.png)

<!-- learning-navigation: end 1.2.4 bottom -->
