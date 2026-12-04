<!-- node-id: 8.2.2; role: section -->
# Reuse the training mean and spread

**By the end of this unit, you can measure a count’s distance from the training mean in standard deviations.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → [8.2 Feature Scaling and Transformation](README.md#choose-a-scale-in-the-fitting-partition) → 8.2.2 Z-Score Standardization (Standardization)

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8.2 · Feature Scaling and Transformation](README.md#choose-a-scale-in-the-fitting-partition) introduces how to compare distances in raw contacts and on a fitted scale.

**Before you start.** A scale specifies how far apart numbers appear. A fitted ruler takes its reference points from the training rows. [Revisit 2.1 · Linear Algebra](../../02-mathematical-foundations/01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements).

<!-- unit-reading-map -->

**In this unit**

[1. Reuse the training mean and spread](#lesson-8-2-2-part-1) · [2. Measure from the training average](#lesson-8-2-2-part-2) · [3. From the saved model to the browser](#lesson-8-2-2-part-3) · [Practice and answers](#lesson-8-2-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 9 of 31 in this chapter**
> 📍 Course step 144 of 579 · Current lesson 8.2.2
>
> **[Next → 8.2.3 State the logarithm base and its domain](03-state-the-logarithm-base-and-its-domain.md#state-the-logarithm-base-and-its-domain)**
>
> [← Previous · 8.2.1 Test min-max scaling beyond its fitted endpoints](01-test-min-max-scaling-beyond-its-fitted-endpoints.md#test-min-max-scaling-beyond-its-fitted-endpoints)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-2-2)

<!-- learning-navigation: end 8.2.2 top -->

</details>

<a id="lesson-8-2-2-part-1"></a>

<p class="lesson-band"><strong>Section 8.2.2 / Steps 1–3 · Reuse the training mean and spread</strong></p>

<a id="lesson-8-2-2-step-1"></a>

## 1. Introduction: build intuition

One previous contact is below the training average. Can you express just how far below without carrying contact units into the model?

<a id="lesson-8-2-2-step-2"></a>

## 2. What it is and why it matters

A standard score measures distance from the training mean in units of the training spread. Subtract the mean, then divide by the standard deviation. A negative coordinate places the count below the mean.

After filling the eight missing training counts with 3, the mean is 2.625 and the population standard deviation is about 1.653595 contacts. For one contact the difference is −1.625. Dividing by 1.653595 gives about −0.982708.

**Miniature example.** What does two standard deviations above the training mean mean? With mean fifty and standard deviation ten, seventy is twenty above the mean, so its standardized value is two. Subtract the training mean and divide by training spread. NumPy's population convention, also used by StandardScaler, divides squared deviations by the row count.

The training fixture [40,60] has mean fifty and population standard deviation ten. It becomes [-1,1]. Later values need not have zero mean or unit spread. Standardization leaves distribution shape unchanged and does not require normal data. A constant column is centered to zero with scale one in StandardScaler. Centering a sparse matrix usually destroys sparsity, so use with_mean=False where appropriate.

<a id="lesson-8-2-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Compare rulers when numerical distances or coefficient sizes matter. A scaling rule alone cannot decide whether a source measurement is wrong.

Use a training mean and spread for a coefficient or distance that should account for typical variation. Record them with the model. A request containing one event cannot tell you what the population spread is.

<a id="lesson-8-2-2-part-2"></a>

<p class="lesson-band"><strong>Section 8.2.2 / Steps 4–5 · Measure from the training average</strong></p>

<a id="lesson-8-2-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** These two events are in the earliest training cohort of the shared synthetic CSV. The counts and eventual outcomes were recorded for different customers. Neither row tells us the outcome of an invented request. [Data and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Source event | Earlier contacts (count) | Planned channel | Subscribed within 7 days |
|---|---:|---|---|
| call-0-01-0 | 1 | email | No |
| call-0-05-0 | 5 | email | Yes |

**Constructed probes.** In the boundary check, the training minimum is 0 and the maximum is 5. Six is a valid whole count beyond the maximum. A raw count of −1 would fail validation before any transformation.

![Three fitted rulers applied to the same contact counts.](../../assets/figures/pre-call/count-transformations.png)

*Executed on the probes. At six contacts the square-marked quantile line stays at 1, the round-marked min–max line reaches 1.2 and the triangular standard-score line reaches about 2.04. Each ruler was fitted on the same earlier customers.*

**Miniature example.**

![Input query → 70. Fitting and representation → Reuse the training mean and spread. Checked result → 2.0.](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-2-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose a training mean is two and its standard deviation is two contacts. Use this case to measure a count’s distance from the training mean in standard deviations.

**Worked reasoning.** Four contacts sits one standard deviation above that mean. Use the actual fitted values for the course calculation.

Work the calculation in step 2 before running the code. Fit the median replacement on the earliest 96 calls and reuse it wherever the count is blank. The experiment then applies the selected transformation to counts while preserving the ordered channel indicators.

**Executed before and after.** The third column lets you check whether this operation changes other positions in the input vector.

| Constructed request (email) | Transformed count coordinate | Email indicator after transformation |
|---|---|---|
| 0 earlier contacts | -1.587451 | 1 |
| 1 earlier contacts | -0.982708 | 1 |
| 3 earlier contacts | 0.226779 | 1 |
| 5 earlier contacts | 1.436265 | 1 |
| 6 earlier contacts | 2.041008 | 1 |

Run `python projects/pre-call/scaling_lab.py` from the course folder. For the shorter excerpt below, start Python in `projects/pre-call`. Each output row pairs one probe with its numerical model inputs. [Complete experiment and plotting code](../../projects/pre-call/scaling_lab.py)

    from scaling_lab import experiment

    results = experiment()
    counts = results["probe_counts"]
    vectors = results["methods"]["standard"]["probe_vectors"]
    for count, values in zip(counts, vectors):
        print(count, values)

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.2.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>70</code> |
| Terminal · final line | <code>[0.0, 1.0]</code> |

</details>

**Run the miniature calculation.**



## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-2-2.py) contains

```python
from sklearn.preprocessing import StandardScaler
query = 70
scaler=StandardScaler().fit([[40],[60]])
print(scaler.mean_.tolist(),scaler.scale_.tolist())
print(float(scaler.transform([[query]])[0,0]))
constant=StandardScaler().fit([[5],[5]])
print(constant.transform([[5],[6]]).ravel().tolist())
assert scaler.mean_[0]==50 and scaler.scale_[0]==10
```

Run

```text
python 08-feature-engineering-and-feature-selection/02-scaling-and-transformation/examples/8-2-2.py
```

Expected output

```text
[50.0] [10.0]
2.0
[0.0, 1.0]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The interpretation uses training standard-deviation units. New observations reuse the same statistics. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="lesson-8-2-2-part-3"></a>

<p class="lesson-band"><strong>Section 8.2.2 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-8-2-2-step-6"></a>

## 6. Show how to apply the concept to a model

Fit the same logistic classifier on the same 96 training calls for each ruler. A logistic classifier estimates a probability for a yes-or-no outcome. Evaluate each candidate on the next 96 calls from different customers. The Brier score averages squared differences between the estimated probabilities and the observed zeros or ones. For a probability of 0.3 and a subscription, one error term is (0.3 − 1)² = 0.49. Smaller averages mean estimates closer to the observed outcomes.

| Executed comparison | Development Brier score |
|---|---|
| Raw count and channel indicators | 0.222200 |
| Standard representation | 0.221657 |

These uncalibrated candidates answer a development question on fictional calls. The browser continues to use its separately calibrated, saved model with the training median, standardization constants and channel order stored together. [Candidate fits](../../projects/pre-call/scaling_lab.py) · [Training and final evaluation](../../projects/pre-call/evaluate.py) · [Saved model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-2-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

The form sends three original contacts. The backend performs the saved subtraction and division once, combines that coordinate with the email indicators, predicts and calibrates the probability.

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

<a id="quiz-8-2-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 30`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-2-2.md) · [Fresh retry](practice/8-2-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-8-2-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** The sign puts the count below the training mean. A negative coordinate is valid even though the raw count cannot be negative.

**Check your understanding.** What does the minus sign mean for the caller with one prior contact?

**Try it.** Compute the score for three contacts and compare it with the score for one.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-2-2)

**You’re ready to continue when you can measure a count’s distance from the training mean in standard deviations** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.2.3 · Log Transformation (Log Scaling)](03-state-the-logarithm-base-and-its-domain.md#state-the-logarithm-base-and-its-domain). There you will compare two equal raw increments after a logarithmic transformation.

<!-- learning-navigation: start 8.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 9 of 31 in this chapter**
> 📍 Course step 144 of 579 · Current lesson 8.2.2
>
> **[Next → 8.2.3 State the logarithm base and its domain](03-state-the-logarithm-base-and-its-domain.md#state-the-logarithm-base-and-its-domain)**
>
> [← Previous · 8.2.1 Test min-max scaling beyond its fitted endpoints](01-test-min-max-scaling-beyond-its-fitted-endpoints.md#test-min-max-scaling-beyond-its-fitted-endpoints)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-2-2)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-2.png)

<!-- learning-navigation: end 8.2.2 bottom -->
