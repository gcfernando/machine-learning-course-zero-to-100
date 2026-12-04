<!-- node-id: 8.2.4; role: section -->
# Measure robust scaling with an explicit quartile rule

**By the end of this unit, you can calculate a coordinate using the training median and middle-half spread.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → [8.2 Feature Scaling and Transformation](README.md#choose-a-scale-in-the-fitting-partition) → 8.2.4 Robust Scaling (Median and IQR Scaling)

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8.2 · Feature Scaling and Transformation](README.md#choose-a-scale-in-the-fitting-partition) introduces how to compare distances in raw contacts and on a fitted scale.

**Before you start.** A scale specifies how far apart numbers appear. A fitted ruler takes its reference points from the training rows. [Revisit 2.1 · Linear Algebra](../../02-mathematical-foundations/01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements).

<!-- unit-reading-map -->

**In this unit**

[1. Measure robust scaling with an explicit quartile rule](#lesson-8-2-4-part-1) · [2. Use the middle of the counts](#lesson-8-2-4-part-2) · [3. From the saved model to the browser](#lesson-8-2-4-part-3) · [Practice and answers](#lesson-8-2-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.2.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 11 of 31 in this chapter**
> 📍 Course step 146 of 579 · Current lesson 8.2.4
>
> **[Next → 8.2.5 Fit a power transform inside training](05-fit-a-power-transform-inside-training.md#fit-a-power-transform-inside-training)**
>
> [← Previous · 8.2.3 State the logarithm base and its domain](03-state-the-logarithm-base-and-its-domain.md#state-the-logarithm-base-and-its-domain)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-2-4)

<!-- learning-navigation: end 8.2.4 top -->

</details>

<a id="lesson-8-2-4-part-1"></a>

<p class="lesson-band"><strong>Section 8.2.4 / Steps 1–3 · Measure robust scaling with an explicit quartile rule</strong></p>

<a id="lesson-8-2-4-step-1"></a>

## 1. Introduction: build intuition

One unusually large count can move a mean. What would a ruler built from the middle half of the training counts look like?

<a id="lesson-8-2-4-step-2"></a>

## 2. What it is and why it matters

Sort the filled training counts. The median is the middle value. Quartiles mark the lower and upper quarters. Their difference, the interquartile range or IQR, measures how wide the middle half is. Robust scaling subtracts the median and divides by this width.

On the 96 filled training counts the middle value is 3 and the IQR is 3 contacts. A count of 1 becomes (1 − 3)/3 ≈ −0.666667. A count of 5 becomes (5 − 3)/3 ≈ 0.666667. Both original counts remain visible in the source.

**Miniature example.** What remains when a large value is scaled robustly? For [10,15,20,1000], the median is 17.5. With linearly interpolated quartiles the first quartile is 13.75 and the third is 265. The IQR is 251.25, so the extreme value still affects the small sample's fitted scale. Subtract the median and divide by IQR. Robust scaling preserves the unusual value for investigation.

This method is less sensitive to extremes than mean/standard-deviation scaling, while its behavior still depends on the distribution and quantile convention. A zero IQR requires an explicit library policy. RobustScaler uses scale one for a constant feature in this fixture. Fitting on later readings would change the comparison group and violate the contract.

<a id="lesson-8-2-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Compare rulers when numerical distances or coefficient sizes matter. A scaling rule alone cannot decide whether a source measurement is wrong.

Use this ruler when the middle of a distribution is a sensible reference. Small samples and repeated values can make an IQR unstable or zero. Inspect it before applying the hand calculation.

<a id="lesson-8-2-4-part-2"></a>

<p class="lesson-band"><strong>Section 8.2.4 / Steps 4–5 · Use the middle of the counts</strong></p>

<a id="lesson-8-2-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** These two events are in the earliest training cohort of the shared synthetic CSV. The counts and eventual outcomes were recorded for different customers. Neither row tells us the outcome of an invented request. [Data and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Source event | Earlier contacts (count) | Planned channel | Subscribed within 7 days |
|---|---:|---|---|
| call-0-01-0 | 1 | email | No |
| call-0-05-0 | 5 | email | Yes |

**Constructed probes.** In the boundary check, the training minimum is 0 and the maximum is 5. Six is a valid whole count beyond the maximum. A raw count of −1 would fail validation before any transformation.

**Miniature example.**

![Input query → 1000. Fitting and representation → Measure robust scaling with an explicit quartile rule. Checked result → 3.9104.](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-4.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-2-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If the median is 3 and the middle spread is 3, six contacts is one spread above the median. Use this case to calculate a coordinate using the training median and middle-half spread.

**Worked reasoning.** Subtract first, then divide.

Work the calculation in step 2 before running the code. Fit the median replacement on the earliest 96 calls and reuse it wherever the count is blank. The experiment then applies the selected transformation to counts while preserving the ordered channel indicators.

**Executed before and after.** The third column lets you check whether this operation changes other positions in the input vector.

| Constructed request (email) | Transformed count coordinate | Email indicator after transformation |
|---|---|---|
| 0 earlier contacts | -1 | 1 |
| 1 earlier contacts | -0.666667 | 1 |
| 3 earlier contacts | 0 | 1 |
| 5 earlier contacts | 0.666667 | 1 |
| 6 earlier contacts | 1 | 1 |

Run `python projects/pre-call/scaling_lab.py` from the course folder. For the shorter excerpt below, start Python in `projects/pre-call`. Each output row pairs one probe with its numerical model inputs. [Complete experiment and plotting code](../../projects/pre-call/scaling_lab.py)

    from scaling_lab import experiment

    results = experiment()
    counts = results["probe_counts"]
    vectors = results["methods"]["robust"]["probe_vectors"]
    for count, values in zip(counts, vectors):
        print(count, values)

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.2.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>1000</code> |
| Terminal · final line | <code>3.9104</code> |

</details>

**Run the miniature calculation.**



## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-2-4.py) contains

```python
from sklearn.preprocessing import RobustScaler
query = 1000
scaler=RobustScaler().fit([[10],[15],[20],[1000]])
print(scaler.center_.tolist(),scaler.scale_.tolist())
print(round(float(scaler.transform([[query]])[0,0]),4))
assert scaler.center_[0]==17.5 and scaler.scale_[0]==251.25
```

Run

```text
python 08-feature-engineering-and-feature-selection/02-scaling-and-transformation/examples/8-2-4.py
```

Expected output

```text
[17.5] [251.25]
3.9104
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The raw extreme remains extreme relative to the fitted center. Robust scaling is a representation change, not deletion. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="lesson-8-2-4-part-3"></a>

<p class="lesson-band"><strong>Section 8.2.4 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-8-2-4-step-6"></a>

## 6. Show how to apply the concept to a model

Fit the same logistic classifier on the same 96 training calls for each ruler. A logistic classifier estimates a probability for a yes-or-no outcome. Evaluate each candidate on the next 96 calls from different customers. The Brier score averages squared differences between the estimated probabilities and the observed zeros or ones. For a probability of 0.3 and a subscription, one error term is (0.3 − 1)² = 0.49. Smaller averages mean estimates closer to the observed outcomes.

| Executed comparison | Development Brier score |
|---|---|
| Raw count and channel indicators | 0.222200 |
| Robust representation | 0.220060 |

These uncalibrated candidates answer a development question on fictional calls. The browser continues to use its separately calibrated, saved model with the training median, standardization constants and channel order stored together. [Candidate fits](../../projects/pre-call/scaling_lab.py) · [Training and final evaluation](../../projects/pre-call/evaluate.py) · [Saved model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-2-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

The form sends 5 prior contacts and the name email. The robust experiment runs offline. The browser backend always validates the raw values and applies its own stored standardization before predicting.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 5,
      "channel": "email"
    }

**Executed frozen scorer response**

    {
      "probability_subscribed": 0.2620455546213145,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

**Expected display from this response.** 26.2% estimated chance. The client also shows the contact action and the model version. A negative integer sent directly to the API returns HTTP 400. On a network failure the form clears the old estimate. [Architecture diagram](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [FastAPI backend](../../projects/pre-call/browser_app.py)

<a id="quiz-8-2-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 20`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-2-4.md) · [Fresh retry](practice/8-2-4.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-8-2-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Each count is two contacts from the median of three, on opposite sides. The same IQR divides both distances.

**Check your understanding.** Why do counts one and five have equal magnitude on this ruler?

**Try it.** Calculate the robust coordinate of a constructed count of six.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-2-4)

**You’re ready to continue when you can calculate a coordinate using the training median and middle-half spread** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.2.5 · Power Transformations (Box-Cox and Yeo-Johnson)](05-fit-a-power-transform-inside-training.md#fit-a-power-transform-inside-training). There you will read a fitted power transformation and compare its output gaps.

<!-- learning-navigation: start 8.2.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 11 of 31 in this chapter**
> 📍 Course step 146 of 579 · Current lesson 8.2.4
>
> **[Next → 8.2.5 Fit a power transform inside training](05-fit-a-power-transform-inside-training.md#fit-a-power-transform-inside-training)**
>
> [← Previous · 8.2.3 State the logarithm base and its domain](03-state-the-logarithm-base-and-its-domain.md#state-the-logarithm-base-and-its-domain)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-2-4)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-4.png)

<!-- learning-navigation: end 8.2.4 bottom -->
