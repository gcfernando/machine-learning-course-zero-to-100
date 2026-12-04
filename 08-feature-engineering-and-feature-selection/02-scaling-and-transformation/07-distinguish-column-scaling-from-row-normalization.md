<!-- node-id: 8.2.7; role: section -->
# Distinguish column scaling from row normalization

**By the end of this unit, you can distinguish scaling each feature from normalizing one complete row.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → [8.2 Feature Scaling and Transformation](README.md#choose-a-scale-in-the-fitting-partition) → 8.2.7 Other Scalers

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8.2 · Feature Scaling and Transformation](README.md#choose-a-scale-in-the-fitting-partition) introduces how to compare distances in raw contacts and on a fitted scale.

**Before you start.** A scale specifies how far apart numbers appear. A fitted ruler takes its reference points from the training rows. [Revisit 2.1 · Linear Algebra](../../02-mathematical-foundations/01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements).

<!-- unit-reading-map -->

**In this unit**

[1. Distinguish column scaling from row normalization](#lesson-8-2-7-part-1) · [2. Give a whole request unit length](#lesson-8-2-7-part-2) · [3. From the saved model to the browser](#lesson-8-2-7-part-3) · [Practice and answers](#lesson-8-2-7-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.2.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 14 of 31 in this chapter**
> 📍 Course step 149 of 579 · Current lesson 8.2.7
>
> **[Next → 8.3 Build a feature that exists at prediction time](../03-feature-construction/README.md#build-a-feature-that-exists-at-prediction-time)**
>
> [← Previous · 8.2.6 Inspect rank mapping and boundary behavior](06-inspect-rank-mapping-and-boundary-behavior.md#inspect-rank-mapping-and-boundary-behavior)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-2-7)

<!-- learning-navigation: end 8.2.7 top -->

</details>

<a id="lesson-8-2-7-part-1"></a>

<p class="lesson-band"><strong>Section 8.2.7 / Steps 1–3 · Distinguish column scaling from row normalization</strong></p>

<a id="lesson-8-2-7-step-1"></a>

## 1. Introduction: build intuition

Suppose one email after one earlier contact becomes the vector (1, 1, 0). What happens if you divide the entire row by its length instead of rescaling the count column?

<a id="lesson-8-2-7-step-2"></a>

## 2. What it is and why it matters

The first position is the prior count; the other two indicate email and phone. A row’s Euclidean length is the square root of the sum of its squared entries. Dividing each entry by that length keeps the direction and removes the overall magnitude.

For one earlier contact by email the length is √(1² + 1² + 0²) = √2. Division gives approximately (0.707107, 0.707107, 0). For zero by email, (0, 1, 0) already has length one.

**Miniature example.** Should the whole row have length one? MaxAbsScaler divides each column by its largest fitted absolute value and preserves zeros, useful for sparse matrices. A row Normalizer instead divides each sample vector by its own length. For [3,4], the Euclidean length is the square root of nine plus sixteen, or five. Dividing by five yields [0.6,0.8].

Unit-length vectors support cosine comparisons such as text similarity. They discard the original row magnitude, so ten repeated events can become indistinguishable from one when all proportions are the same. The zero vector stays zero under sklearn's L2 normalizer. Say which kind of normalization is being used because min-max, row norm and neural layer normalization solve different problems.

<a id="lesson-8-2-7-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Compare rulers when numerical distances or coefficient sizes matter. A scaling rule alone cannot decide whether a source measurement is wrong.

Use row normalization when direction is the intended comparison. Where each column has a different physical meaning, inspect which information this removes. For this task an earlier contact count has a useful magnitude of its own.

<a id="lesson-8-2-7-part-2"></a>

<p class="lesson-band"><strong>Section 8.2.7 / Steps 4–5 · Give a whole request unit length</strong></p>

<a id="lesson-8-2-7-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** These two events are in the earliest training cohort of the shared synthetic CSV. The counts and eventual outcomes were recorded for different customers. Neither row tells us the outcome of an invented request. [Data and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Source event | Earlier contacts (count) | Planned channel | Subscribed within 7 days |
|---|---:|---|---|
| call-0-01-0 | 1 | email | No |
| call-0-05-0 | 5 | email | Yes |

**Constructed probes.** In the boundary check, the training minimum is 0 and the maximum is 5. Six is a valid whole count beyond the maximum. A raw count of −1 would fail validation before any transformation.

**Miniature example.**

![Input query → [3,4]. Fitting and representation → Distinguish column scaling from row normalization. Checked result → [[0.6, 0.8]].](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-7.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-2-7-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For an illustrative row [3, 4], its Euclidean length is five. Use this case to distinguish scaling each feature from normalizing one complete row.

**Worked reasoning.** Divide both entries by five to obtain [0.6, 0.8]. This operation depends on the other entry in the same row.

Work the calculation in step 2 before running the code. Fit the median replacement on the earliest 96 calls and reuse it wherever the count is blank. The experiment then applies the selected transformation to counts while preserving the ordered channel indicators until it normalizes each entire row.

**Executed before and after.** The third column lets you check whether this operation changes other positions in the input vector.

| Constructed request (email) | Transformed count coordinate | Email indicator after transformation |
|---|---|---|
| 0 earlier contacts | 0 | 1 |
| 1 earlier contacts | 0.707107 | 0.707107 |
| 3 earlier contacts | 0.948683 | 0.316228 |
| 5 earlier contacts | 0.980581 | 0.196116 |
| 6 earlier contacts | 0.986394 | 0.164399 |

Run `python projects/pre-call/scaling_lab.py` from the course folder. For the shorter excerpt below, start Python in `projects/pre-call`. Each output row pairs one probe with its numerical model inputs. [Complete experiment and plotting code](../../projects/pre-call/scaling_lab.py)

    from scaling_lab import experiment

    results = experiment()
    counts = results["probe_counts"]
    vectors = results["methods"]["row_norm"]["probe_vectors"]
    for count, values in zip(counts, vectors):
        print(count, values)

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.2.7.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>query</code> | <code>[3, 4]</code> |
| Line 4 · <code>row</code> | <code>[[3, 4]]</code> |
| Line 5 · <code>normalized</code> | <code>[[0.6, 0.8]]</code> |
| Terminal · final line | <code>[[0.5, 1.0]]</code> |

</details>

**Run the miniature calculation.**



## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-2-7.py) contains

```python
import numpy as np
from sklearn.preprocessing import Normalizer,MaxAbsScaler
query = [3,4]
row=np.asarray([query],dtype=float)
normalized=Normalizer().transform(row)
print(np.round(normalized,3).tolist())
assert np.isclose(np.linalg.norm(normalized),1) or np.linalg.norm(row)==0
scaler=MaxAbsScaler().fit([[0,4],[-6,2]])
print(np.round(scaler.transform(row),3).tolist())
```

Run

```text
python 08-feature-engineering-and-feature-selection/02-scaling-and-transformation/examples/8-2-7.py
```

Expected output

```text
[[0.6, 0.8]]
[[0.5, 1.0]]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Row normalization uses the query row length. MaxAbs uses training column extrema. They preserve different information. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="lesson-8-2-7-part-3"></a>

<p class="lesson-band"><strong>Section 8.2.7 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-8-2-7-step-6"></a>

## 6. Show how to apply the concept to a model

Fit the same logistic classifier on the same 96 training calls for each ruler. A logistic classifier estimates a probability for a yes-or-no outcome. Evaluate each candidate on the next 96 calls from different customers. The Brier score averages squared differences between the estimated probabilities and the observed zeros or ones. For a probability of 0.3 and a subscription, one error term is (0.3 − 1)² = 0.49. Smaller averages mean estimates closer to the observed outcomes.

| Executed comparison | Development Brier score |
|---|---|
| Raw count and channel indicators | 0.222200 |
| Row norm representation | 0.217790 |

These uncalibrated candidates answer a development question on fictional calls. The browser continues to use its separately calibrated, saved model with the training median, standardization constants and channel order stored together. [Candidate fits](../../projects/pre-call/scaling_lab.py) · [Training and final evaluation](../../projects/pre-call/evaluate.py) · [Saved model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-2-7-step-7"></a>

## 7. Show the complete client-application-to-model flow

The form sends 3 prior contacts and the name email. The row norm experiment runs offline. The browser backend always validates the raw values and applies its own stored standardization before predicting.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 3,
      "channel": "email"
    }

**Executed frozen scorer response**

    {
      "probability_subscribed": 0.29491658858375774,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

**Expected display from this response.** 29.5% estimated chance. The client also shows the contact action and the model version. A negative integer sent directly to the API returns HTTP 400. On a network failure the form clears the old estimate. [Architecture diagram](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [FastAPI backend](../../projects/pre-call/browser_app.py)

<a id="quiz-8-2-7"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [6,8]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-2-7.md) · [Fresh retry](practice/8-2-7.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-8-2-7-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** All three entries share the same denominator. A larger count changes the length of the entire vector.

**Check your understanding.** Why does changing the count change the email coordinate under row normalization?

**Try it.** For a constructed email with three earlier contacts, calculate the first two coordinates.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-2-7)

**You’re ready to continue when you can distinguish scaling each feature from normalizing one complete row** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.3 · Feature Construction](../03-feature-construction/README.md#build-a-feature-that-exists-at-prediction-time). There you will construct a derived input using only information available before contact.

<!-- learning-navigation: start 8.2.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 14 of 31 in this chapter**
> 📍 Course step 149 of 579 · Current lesson 8.2.7
>
> **[Next → 8.3 Build a feature that exists at prediction time](../03-feature-construction/README.md#build-a-feature-that-exists-at-prediction-time)**
>
> [← Previous · 8.2.6 Inspect rank mapping and boundary behavior](06-inspect-rank-mapping-and-boundary-behavior.md#inspect-rank-mapping-and-boundary-behavior)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-2-7)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-7.png)

<!-- learning-navigation: end 8.2.7 bottom -->
