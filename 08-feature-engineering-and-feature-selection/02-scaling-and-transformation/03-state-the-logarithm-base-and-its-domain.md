<!-- node-id: 8.2.3; role: section -->
# State the logarithm base and its domain

**By the end of this unit, you can compare two equal raw increments after a logarithmic transformation.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → [8.2 Feature Scaling and Transformation](README.md#choose-a-scale-in-the-fitting-partition) → 8.2.3 Log Transformation (Log Scaling)

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8.2 · Feature Scaling and Transformation](README.md#choose-a-scale-in-the-fitting-partition) introduces how to compare distances in raw contacts and on a fitted scale.

**Before you start.** A scale specifies how far apart numbers appear. A fitted ruler takes its reference points from the training rows. [Revisit 2.1 · Linear Algebra](../../02-mathematical-foundations/01-linear-algebra/README.md#linear-algebra-calculate-with-ordered-measurements).

<!-- unit-reading-map -->

**In this unit**

[1. State the logarithm base and its domain](#lesson-8-2-3-part-1) · [2. Make small count changes visible](#lesson-8-2-3-part-2) · [3. From the saved model to the browser](#lesson-8-2-3-part-3) · [Practice and answers](#lesson-8-2-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 10 of 31 in this chapter**
> 📍 Course step 145 of 579 · Current lesson 8.2.3
>
> **[Next → 8.2.4 Measure robust scaling with an explicit quartile rule](04-measure-robust-scaling-with-an-explicit-quartile-rule.md#measure-robust-scaling-with-an-explicit-quartile-rule)**
>
> [← Previous · 8.2.2 Reuse the training mean and spread](02-reuse-the-training-mean-and-spread.md#reuse-the-training-mean-and-spread)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-2-3)

<!-- learning-navigation: end 8.2.3 top -->

</details>

<a id="lesson-8-2-3-part-1"></a>

<p class="lesson-band"><strong>Section 8.2.3 / Steps 1–3 · State the logarithm base and its domain</strong></p>

<a id="lesson-8-2-3-step-1"></a>

## 1. Introduction: build intuition

Would you describe the move from no previous contact to one the same way as the move from five contacts to six? Each adds one, yet the second is a much smaller relative change.

<a id="lesson-8-2-3-step-2"></a>

## 2. What it is and why it matters

A logarithm reverses exponentiation. The natural logarithm uses the base e, about 2.718. The rule here computes the logarithm of one plus the count, written ln(1 + count). The added one gives a defined result for zero contacts.

For zero contacts, ln(1 + 0) = 0. For one contact, ln(2) ≈ 0.693147. For three, ln(4) ≈ 1.386294. Doubling the quantity inside the logarithm adds the same distance. The model still learns its missing-count replacement on training customers.

**Miniature example.** Which operation produces zero,one,two,three from 1,10,100,1000? Base-ten log without an offset does. Adding one changes those values. Natural log of one plus x is called log1p and uses base e. Natural log1p at zero gives zero and is defined for x greater than negative one.

For counts or positive prices, a log can compress a long right tail and express multiplicative differences more gently. It need not make a distribution normal. Match base, offset and units across a figure and model. A model fitted to log targets needs inverse transformation and evaluation in original units when the project asks about currency errors; exponentiating a mean log prediction is not automatically an unbiased original-scale mean.

<a id="lesson-8-2-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Compare rulers when numerical distances or coefficient sizes matter. A scaling rule alone cannot decide whether a source measurement is wrong.

Use this fixed transformation when you want smaller gaps at larger counts and the raw domain permits it. Choosing a logarithm is a modeling decision. The observed contact counts run only from zero to five, so measure whether it helps.

<a id="lesson-8-2-3-part-2"></a>

<p class="lesson-band"><strong>Section 8.2.3 / Steps 4–5 · Make small count changes visible</strong></p>

<a id="lesson-8-2-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** These two events are in the earliest training cohort of the shared synthetic CSV. The counts and eventual outcomes were recorded for different customers. Neither row tells us the outcome of an invented request. [Data and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Source event | Earlier contacts (count) | Planned channel | Subscribed within 7 days |
|---|---:|---|---|
| call-0-01-0 | 1 | email | No |
| call-0-05-0 | 5 | email | Yes |

**Constructed probes.** In the boundary check, the training minimum is 0 and the maximum is 5. Six is a valid whole count beyond the maximum. A raw count of −1 would fail validation before any transformation.

**Miniature example.**

![Input query → 100. Fitting and representation → State the logarithm base and its domain. Checked result → 4.615.](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-2-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** On a log(1 + count) ruler, moving from zero to one doubles the quantity inside the logarithm. Use this case to compare two equal raw increments after a logarithmic transformation.

**Worked reasoning.** Moving from five to six changes it only from six to seven. The first step is larger.

Work the calculation in step 2 before running the code. Fit the median replacement on the earliest 96 calls and reuse it wherever the count is blank. The experiment then applies the selected transformation to counts while preserving the ordered channel indicators.

**Executed before and after.** The third column lets you check whether this operation changes other positions in the input vector.

| Constructed request (email) | Transformed count coordinate | Email indicator after transformation |
|---|---|---|
| 0 earlier contacts | 0 | 1 |
| 1 earlier contacts | 0.693147 | 1 |
| 3 earlier contacts | 1.386294 | 1 |
| 5 earlier contacts | 1.791759 | 1 |
| 6 earlier contacts | 1.94591 | 1 |

Run `python projects/pre-call/scaling_lab.py` from the course folder. For the shorter excerpt below, start Python in `projects/pre-call`. Each output row pairs one probe with its numerical model inputs. [Complete experiment and plotting code](../../projects/pre-call/scaling_lab.py)

    from scaling_lab import experiment

    results = experiment()
    counts = results["probe_counts"]
    vectors = results["methods"]["log1p"]["probe_vectors"]
    for count, values in zip(counts, vectors):
        print(count, values)

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.2.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>query</code> | <code>100</code> |
| Terminal · final line | <code>100.0</code> |

</details>

**Run the miniature calculation.**



## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-2-3.py) contains

```python
import math
query = 100
if query<=-1:
    raise ValueError("log1p needs x greater than -1")
print(round(math.log1p(query),3))
print(round(math.log10(query+1),3))
print(round(math.expm1(math.log1p(query)),6))
assert abs(math.expm1(math.log1p(query))-query)<1e-8
```

Run

```text
python 08-feature-engineering-and-feature-selection/02-scaling-and-transformation/examples/8-2-3.py
```

Expected output

```text
4.615
2.004
100.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Natural and base-ten logs differ. expm1 inverts log1p for this exact deterministic value; prediction bias is a separate question. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="lesson-8-2-3-part-3"></a>

<p class="lesson-band"><strong>Section 8.2.3 / Steps 6–7 · From the saved model to the browser</strong></p>

<a id="lesson-8-2-3-step-6"></a>

## 6. Show how to apply the concept to a model

Fit the same logistic classifier on the same 96 training calls for each ruler. A logistic classifier estimates a probability for a yes-or-no outcome. Evaluate each candidate on the next 96 calls from different customers. The Brier score averages squared differences between the estimated probabilities and the observed zeros or ones. For a probability of 0.3 and a subscription, one error term is (0.3 − 1)² = 0.49. Smaller averages mean estimates closer to the observed outcomes.

| Executed comparison | Development Brier score |
|---|---|
| Raw count and channel indicators | 0.222200 |
| Log1p representation | 0.220948 |

These uncalibrated candidates answer a development question on fictional calls. The browser continues to use its separately calibrated, saved model with the training median, standardization constants and channel order stored together. [Candidate fits](../../projects/pre-call/scaling_lab.py) · [Training and final evaluation](../../projects/pre-call/evaluate.py) · [Saved model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-2-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

The form sends 0 prior contacts and the name email. The log1p experiment runs offline. The browser backend always validates the raw values and applies its own stored standardization before predicting.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 0,
      "channel": "email"
    }

**Executed frozen scorer response**

    {
      "probability_subscribed": 0.34841506798386157,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

**Expected display from this response.** 34.8% estimated chance. The client also shows the contact action and the model version. A negative integer sent directly to the API returns HTTP 400. On a network failure the form clears the old estimate. [Architecture diagram](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [Client](../../projects/pre-call/index.html) · [FastAPI backend](../../projects/pre-call/browser_app.py)

<a id="quiz-8-2-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 10`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-2-3.md) · [Fresh retry](practice/8-2-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-8-2-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Adding one makes the logarithm’s input one when the count is zero. Its logarithm is zero.

**Check your understanding.** Why does a recorded zero work with log1p?

**Try it.** Calculate the gap from zero to one and the gap from five to six using the displayed coordinates.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-2-3)

**You’re ready to continue when you can compare two equal raw increments after a logarithmic transformation** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.2.4 · Robust Scaling (Median and IQR Scaling)](04-measure-robust-scaling-with-an-explicit-quartile-rule.md#measure-robust-scaling-with-an-explicit-quartile-rule). There you will calculate a coordinate using the training median and middle-half spread.

<!-- learning-navigation: start 8.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 10 of 31 in this chapter**
> 📍 Course step 145 of 579 · Current lesson 8.2.3
>
> **[Next → 8.2.4 Measure robust scaling with an explicit quartile rule](04-measure-robust-scaling-with-an-explicit-quartile-rule.md#measure-robust-scaling-with-an-explicit-quartile-rule)**
>
> [← Previous · 8.2.2 Reuse the training mean and spread](02-reuse-the-training-mean-and-spread.md#reuse-the-training-mean-and-spread)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-2-3)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-3.png)

<!-- learning-navigation: end 8.2.3 bottom -->
