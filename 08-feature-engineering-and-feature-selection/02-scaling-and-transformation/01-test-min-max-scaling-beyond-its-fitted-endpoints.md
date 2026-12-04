<!-- node-id: 8.2.1; role: section -->
# Test min-max scaling beyond its fitted endpoints

**By the end of this unit, you can calculate a min–max coordinate and explain what happens beyond a fitted endpoint.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → [8.2 Feature Scaling and Transformation](README.md#choose-a-scale-in-the-fitting-partition) → 8.2.1 Min-Max Scaling (Normalization)

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8.2 · Feature Scaling and Transformation](README.md#choose-a-scale-in-the-fitting-partition) introduces how to compare distances in raw contacts and on a fitted scale.

**Before you start.** A scale specifies how far apart numbers appear. A fitted ruler takes its reference points from the training rows. [Revisit 2.1 · Linear Algebra](../../02-mathematical-foundations/01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements).

<!-- unit-reading-map -->

**In this unit**

[1. Read a fitted ruler](#lesson-8-2-1-part-1) · [2. Place six contacts on the zero-to-five scale](#lesson-8-2-1-part-2) · [3. Check what the browser does with six](#lesson-8-2-1-part-3) · [Practice and answers](#lesson-8-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 8 of 31 in this chapter**
> 📍 Course step 143 of 579 · Current lesson 8.2.1
>
> **[Next → 8.2.2 Reuse the training mean and spread](02-reuse-the-training-mean-and-spread.md#reuse-the-training-mean-and-spread)**
>
> [← Previous · 8.2 Choose a scale in the fitting partition](README.md#choose-a-scale-in-the-fitting-partition)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-2-1)

<!-- learning-navigation: end 8.2.1 top -->

</details>

<a id="lesson-8-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 8.2.1 / Steps 1–3 · Read a fitted ruler</strong></p>

<a id="lesson-8-2-1-step-1"></a>

## 1. Introduction: build intuition

Suppose a customer has had six earlier contacts. The highest count used for fitting was five. Six is an ordinary whole number. What should the same ruler say about it?

<a id="lesson-8-2-1-step-2"></a>

## 2. What it is and why it matters

The fitted minimum marks zero and the fitted maximum marks one. Subtract the minimum from the new count, then divide by the fitted width. Here the width is 5 − 0 = 5 contacts. Dividing contacts by contacts gives a unitless position.

The recorded count 1 maps to (1 − 0)/5 = 0.2. The recorded count 5 maps to 1. A constructed count of 6 maps to (6 − 0)/5 = 1.2. Keep the two fitted endpoints for all three calculations. If both endpoints coincide, the hand formula divides by zero; use the constant-column check in the miniature.

**Miniature example.** Does a fitted zero-to-one range force every future value inside it? Training [20,100] gives range eighty. For fifty, subtract twenty to get thirty, then divide by eighty to get 0.375. For 120 the result is 1.25. Clipping is an explicit additional policy, mapping that result to one. Inverse-transforming the clipped value recovers 100, so the original 120 is lost.

For endpoints a and b, add a to (b-a) times the zero-to-one result. The ordinary formula requires a nonzero fitted range. scikit-learn treats a zero fitted range with a unit scale denominator for that constant column; new values can still move away from the mapped fitting value. The script checks training constant five and novel six. Decide whether this library policy matches the feature contract. Outliers can enlarge a fitted range and squeeze ordinary observations.

<a id="lesson-8-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Compare rulers when numerical distances or coefficient sizes matter. A scaling rule alone cannot decide whether a source measurement is wrong.

Use a min–max ruler when distance relative to the training span is meaningful. Decide separately whether to extrapolate, clip or reject an input. Clipping both five and six to one loses the distinction between those customers.

| Decision at six contacts | Input the model would see | Consequence |
|---|---|---|
| Extend the fitted min–max ruler | 1.2 | Retains the extra contact beyond the training maximum. |
| Clip to the largest fitted coordinate | 1.0 | Five and six coincide on this axis. |
| Decline the request | No coordinate | Requires a separate application rule and a message to the user. |

<a id="lesson-8-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 8.2.1 / Steps 4–5 · Place six contacts on the zero-to-five scale</strong></p>

<a id="lesson-8-2-1-step-4"></a>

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

![Input query → 120. Fitting and representation → Test min-max scaling beyond its fitted endpoints. Checked result → 1.25 1.0.](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** The training ruler starts at zero and ends at five contacts. Where would six contacts land? Write the number before running Python.

**Worked reasoning.** Subtract zero and divide by five to get 6/5 = 1.2. The count is valid even though the coordinate exceeds one.

Work the calculation in step 2 before running the code. Fit the median replacement on the earliest 96 calls and reuse it wherever the count is blank. The experiment then applies the selected transformation to counts while preserving the ordered channel indicators.

**Executed before and after.** The third column lets you check whether this operation changes other positions in the input vector.

| Constructed request (email) | Transformed count coordinate | Email indicator after transformation |
|---|---|---|
| 0 earlier contacts | 0 | 1 |
| 1 earlier contacts | 0.2 | 1 |
| 3 earlier contacts | 0.6 | 1 |
| 5 earlier contacts | 1 | 1 |
| 6 earlier contacts | 1.2 | 1 |

Run `python projects/pre-call/scaling_lab.py` from the course folder. For the shorter excerpt below, start Python in `projects/pre-call`. Each output row pairs one probe with its numerical model inputs. [Complete experiment and plotting code](../../projects/pre-call/scaling_lab.py)

    from scaling_lab import experiment

    results = experiment()
    counts = results["probe_counts"]
    vectors = results["methods"]["minmax"]["probe_vectors"]
    for count, values in zip(counts, vectors):
        print(count, values)

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>120</code> |
| Line 5 · <code>a</code> | <code>[[1.25]]</code> |
| Line 6 · <code>b</code> | <code>[[1]]</code> |
| Terminal · final line | <code>[0.0, 1.0]</code> |

</details>

**Run the miniature calculation.**



## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-2-1.py) contains

```python
from sklearn.preprocessing import MinMaxScaler
query = 120
plain=MinMaxScaler().fit([[20],[100]])
clipped=MinMaxScaler(clip=True).fit([[20],[100]])
a=plain.transform([[query]])
b=clipped.transform([[query]])
print(round(float(a[0,0]),3),round(float(b[0,0]),3))
print(float(clipped.inverse_transform(b)[0,0]))
constant=MinMaxScaler().fit([[5],[5]])
print(constant.transform([[5],[6]]).ravel().tolist())
assert constant.transform([[5]])[0,0]==0
```

Run

```text
python 08-feature-engineering-and-feature-selection/02-scaling-and-transformation/examples/8-2-1.py
```

Expected output

```text
1.25 1.0
100.0
[0.0, 1.0]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The clipped inverse reconstructs the boundary for out-of-range data. Constant-feature behavior is checked separately instead of dividing by zero. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="lesson-8-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 8.2.1 / Steps 6–7 · Check what the browser does with six</strong></p>

<a id="lesson-8-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

Fit the same logistic classifier on the same 96 training calls for each ruler. A logistic classifier estimates a probability for a yes-or-no outcome. Evaluate each candidate on the next 96 calls from different customers. The Brier score averages squared differences between the estimated probabilities and the observed zeros or ones. For a probability of 0.3 and a subscription, one error term is (0.3 − 1)² = 0.49. Smaller averages mean estimates closer to the observed outcomes.

| Executed comparison | Development Brier score |
|---|---|
| Raw count and channel indicators | 0.222200 |
| Minmax representation | 0.217437 |

These uncalibrated candidates answer a development question on fictional calls. The browser continues to use its separately calibrated, saved model with the training median, standardization constants and channel order stored together. [Candidate fits](../../projects/pre-call/scaling_lab.py) · [Training and final evaluation](../../projects/pre-call/evaluate.py) · [Saved model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

The browser accepts six and transmits the original count. Its response has an unfamiliar-channel flag. It has no count-range flag. The printed boundary probe explains what this experiment can detect and what the current interface actually communicates.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 6,
      "channel": "email"
    }

**Executed frozen scorer response**

    {
      "probability_subscribed": 0.24652474020242285,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

**Expected display from this response.** 24.7% estimated chance. The client also shows the contact action and the model version. A negative integer sent directly to the API returns HTTP 400. On a network failure the form clears the old estimate. [Architecture diagram](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [FastAPI backend](../../projects/pre-call/browser_app.py)

<a id="quiz-8-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 50`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-2-1.md) · [Fresh retry](practice/8-2-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-8-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** The fitted maximum describes the training sample. The demo accepts a count of six and the min–max experiment places it at 6/5 = 1.2.

**Check your understanding.** How can a valid count produce a scaled value greater than one?

**Try it.** With the training endpoints held at 0 and 5, calculate the coordinates of probes 4 and 7, then repeat with clipping to [0, 1].

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-2-1)

**You’re ready to continue when you can calculate a min–max coordinate and explain what happens beyond a fitted endpoint** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.2.2 · Z-Score Standardization (Standardization)](02-reuse-the-training-mean-and-spread.md#reuse-the-training-mean-and-spread). There you will measure a count’s distance from the training mean in standard deviations.

<!-- learning-navigation: start 8.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 8 of 31 in this chapter**
> 📍 Course step 143 of 579 · Current lesson 8.2.1
>
> **[Next → 8.2.2 Reuse the training mean and spread](02-reuse-the-training-mean-and-spread.md#reuse-the-training-mean-and-spread)**
>
> [← Previous · 8.2 Choose a scale in the fitting partition](README.md#choose-a-scale-in-the-fitting-partition)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-2-1)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-1.png)

<!-- learning-navigation: end 8.2.1 bottom -->
