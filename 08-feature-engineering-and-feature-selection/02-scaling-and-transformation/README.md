<!-- node-id: 8.2; role: topic -->
# Choose a scale in the fitting partition

**By the end of this unit, you can compare distances in raw contacts and on a fitted scale.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → 8.2 Feature Scaling and Transformation

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 8.2.1 | Section | [Test min-max scaling beyond its fitted endpoints](01-test-min-max-scaling-beyond-its-fitted-endpoints.md#test-min-max-scaling-beyond-its-fitted-endpoints) |
| 8.2.2 | Section | [Reuse the training mean and spread](02-reuse-the-training-mean-and-spread.md#reuse-the-training-mean-and-spread) |
| 8.2.3 | Section | [State the logarithm base and its domain](03-state-the-logarithm-base-and-its-domain.md#state-the-logarithm-base-and-its-domain) |
| 8.2.4 | Section | [Measure robust scaling with an explicit quartile rule](04-measure-robust-scaling-with-an-explicit-quartile-rule.md#measure-robust-scaling-with-an-explicit-quartile-rule) |
| 8.2.5 | Section | [Fit a power transform inside training](05-fit-a-power-transform-inside-training.md#fit-a-power-transform-inside-training) |
| 8.2.6 | Section | [Inspect rank mapping and boundary behavior](06-inspect-rank-mapping-and-boundary-behavior.md#inspect-rank-mapping-and-boundary-behavior) |
| 8.2.7 | Section | [Distinguish column scaling from row normalization](07-distinguish-column-scaling-from-row-normalization.md#distinguish-column-scaling-from-row-normalization) |

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8 · Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) introduces how to turn the available call fields into an ordered row a model can use.

**Before you start.** A scale specifies how far apart numbers appear. A fitted ruler takes its reference points from the training rows. [Revisit 2.1 · Linear Algebra](../../02-mathematical-foundations/01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements).

<!-- unit-reading-map -->

**In this unit**

[1. Choose a scale in the fitting partition](#lesson-8-2-part-1) · [2. Give the count a ruler](#lesson-8-2-part-2) · [3. From the saved model to the browser](#lesson-8-2-part-3) · [Practice and answers](#lesson-8-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 7 of 31 in this chapter**
> 📍 Course step 142 of 579 · Current lesson 8.2
>
> **[Next → 8.2.1 Test min-max scaling beyond its fitted endpoints](01-test-min-max-scaling-beyond-its-fitted-endpoints.md#test-min-max-scaling-beyond-its-fitted-endpoints)**
>
> [← Previous · 8.1.4 Control a growing category vocabulary](../01-categorical-encoding/04-control-a-growing-category-vocabulary.md#control-a-growing-category-vocabulary)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-2)

<!-- learning-navigation: end 8.2 top -->

</details>

<a id="lesson-8-2-part-1"></a>

<p class="lesson-band"><strong>Topic 8.2 / Steps 1–3 · Choose a scale in the fitting partition</strong></p>

<a id="lesson-8-2-step-1"></a>

## 1. Introduction: build intuition

A caller with five earlier contacts and a caller with one are four contacts apart. Is that a large difference next to a switch from email to phone? Your choice of ruler determines how a model sees the gap.

<a id="lesson-8-2-step-2"></a>

## 2. What it is and why it matters

One input column records counts; the other is a name. Encode the name, then decide how to measure count differences. On the observed training range from 0 to 5, one extra contact spans one fifth of the range. On the original scale it spans one count.

Read the two email rows from left to right. Their counts differ by 5 − 1 = 4. With the training minimum 0 and maximum 5, that gap becomes 4/5 = 0.8. Both calculations describe exactly the same two events.

**Miniature example.** Would a thousand-unit feature dominate a distance calculation? Scaling changes the numerical representation so an algorithm can use meaningful relative distances. Compare training values 20 and 100. Their midpoint is 60. Subtracting the minimum and dividing by the range gives 0.5. A new value 120 becomes 1.25 under the same frozen mapping.

KNN, K-Means, RBF SVMs, regularized linear models, gradient-based networks and PCA can be sensitive to scale. Comparable ranges do not guarantee equal model contribution. Decision-tree threshold order is largely preserved by strictly monotonic scaling; numerical implementation details can still matter. Standardization, min-max, robust, log, power and quantile transformations impose different geometries. Choose using the algorithm, data contract and development results, with the final test outside the choice.

<a id="lesson-8-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Compare rulers when numerical distances or coefficient sizes matter. A scaling rule alone cannot decide whether a source measurement is wrong.

Compare rules on the same held-out calls when the model uses distances or penalizes large coefficients. A tree split such as “count at most two” can choose the same division after a strictly increasing transformation.

| Decision at six contacts | Input the model would see | Consequence |
|---|---|---|
| Extend the fitted min–max ruler | 1.2 | Retains the extra contact beyond the training maximum. |
| Clip to the largest fitted coordinate | 1.0 | Five and six coincide on this axis. |
| Decline the request | No coordinate | Requires a separate application rule and a message to the user. |

<a id="lesson-8-2-part-2"></a>

<p class="lesson-band"><strong>Topic 8.2 / Steps 4–5 · Give the count a ruler</strong></p>

<a id="lesson-8-2-step-4"></a>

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

![Input query → 60. Fitting and representation → Choose a scale in the fitting partition. Checked result → 0.5.](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** The distance from one to three contacts is two contacts. Use this case to compare distances in raw contacts and on a fitted scale.

**Worked reasoning.** On a ruler spanning five contacts it occupies two fifths of the range.

Work the calculation in step 2 before running the code. Fit the median replacement on the earliest 96 calls and reuse it wherever the count is blank. The experiment then applies the selected transformation to counts while preserving the ordered channel indicators.

**Executed before and after.** The third column lets you check whether this operation changes other positions in the input vector.

| Constructed request (email) | Transformed count coordinate | Email indicator after transformation |
|---|---|---|
| 0 earlier contacts | 0 | 1 |
| 1 earlier contacts | 1 | 1 |
| 3 earlier contacts | 3 | 1 |
| 5 earlier contacts | 5 | 1 |
| 6 earlier contacts | 6 | 1 |

Run `python projects/pre-call/scaling_lab.py` from the course folder. For the shorter excerpt below, start Python in `projects/pre-call`. Each output row pairs one probe with its numerical model inputs. [Complete experiment and plotting code](../../projects/pre-call/scaling_lab.py)

    from scaling_lab import experiment

    results = experiment()
    counts = results["probe_counts"]
    vectors = results["methods"]["raw"]["probe_vectors"]
    for count, values in zip(counts, vectors):
        print(count, values)

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>60</code> |
| Terminal · final line | <code>[20.0] [100.0]</code> |

</details>

**Run the miniature calculation.**



## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-2.py) contains

```python
from sklearn.preprocessing import MinMaxScaler
query = 60
scaler=MinMaxScaler().fit([[20],[100]])
print(round(float(scaler.transform([[query]])[0,0]),3))
print(scaler.data_min_.tolist(),scaler.data_max_.tolist())
assert scaler.data_min_[0]==20 and scaler.data_max_[0]==100
```

Run

```text
python 08-feature-engineering-and-feature-selection/02-scaling-and-transformation/examples/8-2.py
```

Expected output

```text
0.5
[20.0] [100.0]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The saved endpoints remain 20 and 100. Novel values can lie beyond the fitted range. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="lesson-8-2-part-3"></a>

<p class="lesson-band"><strong>Topic 8.2 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-8-2-step-6"></a>

## 6. Show how to apply the concept to a model

Fit the same logistic classifier on the same 96 training calls for each ruler. A logistic classifier estimates a probability for a yes-or-no outcome. Evaluate each candidate on the next 96 calls from different customers. The Brier score averages squared differences between the estimated probabilities and the observed zeros or ones. For a probability of 0.3 and a subscription, one error term is (0.3 − 1)² = 0.49. Smaller averages mean estimates closer to the observed outcomes.

| Executed comparison | Development Brier score |
|---|---|
| Raw count and channel indicators | 0.222200 |
| Min–max representation | 0.217437 |

These uncalibrated candidates answer a development question on fictional calls. The browser continues to use its separately calibrated, saved model with the training median, standardization constants and channel order stored together. [Candidate fits](../../projects/pre-call/scaling_lab.py) · [Training and final evaluation](../../projects/pre-call/evaluate.py) · [Saved model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

The form sends 1 prior contacts and the name email. The raw experiment runs offline. The browser backend always validates the raw values and applies its own stored standardization before predicting.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 1,
      "channel": "email"
    }

**Executed frozen scorer response**

    {
      "probability_subscribed": 0.3300667101918393,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

**Expected display from this response.** 33.0% estimated chance. The client also shows the contact action and the model version. A negative integer sent directly to the API returns HTTP 400. On a network failure the form clears the old estimate. [Architecture diagram](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [FastAPI backend](../../projects/pre-call/browser_app.py)

<a id="quiz-8-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 50`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-2.md) · [Fresh retry](practice/8-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

## Sections

- [8.2.1 — Test min-max scaling beyond its fitted endpoints](01-test-min-max-scaling-beyond-its-fitted-endpoints.md)
- [8.2.2 — Reuse the training mean and spread](02-reuse-the-training-mean-and-spread.md)
- [8.2.3 — State the logarithm base and its domain](03-state-the-logarithm-base-and-its-domain.md)
- [8.2.4 — Measure robust scaling with an explicit quartile rule](04-measure-robust-scaling-with-an-explicit-quartile-rule.md)
- [8.2.5 — Fit a power transform inside training](05-fit-a-power-transform-inside-training.md)
- [8.2.6 — Inspect rank mapping and boundary behavior](06-inspect-rank-mapping-and-boundary-behavior.md)
- [8.2.7 — Distinguish column scaling from row normalization](07-distinguish-column-scaling-from-row-normalization.md)

<a id="lesson-8-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** The original records still express counts in contacts. The binary subscription target and the displayed probability retain their meanings.

**Check your understanding.** Which quantities keep their original units after scaling the count?

**Try it.** Calculate the distance between counts 1 and 3 first in contacts and then as a share of the training range.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-2)

**You’re ready to continue when you can compare distances in raw contacts and on a fitted scale** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.2.1 · Min-Max Scaling (Normalization)](01-test-min-max-scaling-beyond-its-fitted-endpoints.md#test-min-max-scaling-beyond-its-fitted-endpoints). There you will calculate a min–max coordinate and explain what happens beyond a fitted endpoint.

<!-- learning-navigation: start 8.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 7 of 31 in this chapter**
> 📍 Course step 142 of 579 · Current lesson 8.2
>
> **[Next → 8.2.1 Test min-max scaling beyond its fitted endpoints](01-test-min-max-scaling-beyond-its-fitted-endpoints.md#test-min-max-scaling-beyond-its-fitted-endpoints)**
>
> [← Previous · 8.1.4 Control a growing category vocabulary](../01-categorical-encoding/04-control-a-growing-category-vocabulary.md#control-a-growing-category-vocabulary)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-2)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2.png)

<!-- learning-navigation: end 8.2 bottom -->
