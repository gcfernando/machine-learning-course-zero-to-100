<!-- node-id: 8.5.1; role: section -->
# Match a filter statistic to its inputs

**By the end of this unit, you can choose a feature-screening statistic that respects the meaning of its values.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [8 Feature Engineering and Feature Selection](../README.md#feature-engineering-and-feature-selection) → [8.5 Feature Selection](README.md#keep-a-feature-only-for-a-stated-reason) → 8.5.1 Filter Methods

**Before you begin.** [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column) · [4.5 · Put the evaluation boundary into the workflow](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow) · [40.3.1 · Apply the saved contract without fitting again](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md#apply-the-saved-contract-without-fitting-again)

**Build on the parent lesson.** [8.5 · Feature Selection](README.md#keep-a-feature-only-for-a-stated-reason) introduces how to decide whether a proposed feature can survive selection and deployment.

**Before you start.** Feature selection chooses which inputs a model may use. A held-out group consists of records excluded from fitting. [Revisit 4.4.2 · Generalization](../../04-machine-learning-fundamentals/04-core-concepts/02-generalization.md#compare-training-success-with-new-cases).

<!-- unit-reading-map -->

**In this unit**

[1. Match a filter statistic to its inputs](#lesson-8-5-1-part-1) · [2. Work it out · Choose a feature-screening statistic that respects the meaning of its values](#lesson-8-5-1-part-2) · [3. Model and app · What makes a two-by-two count table useful for channel and subscription?](#lesson-8-5-1-part-3) · [Practice and answers](#lesson-8-5-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 8.5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 23 of 31 in this chapter**
> 📍 Course step 158 of 579 · Current lesson 8.5.1
>
> **[Next → 8.5.2 Compare feature subsets within development](02-compare-feature-subsets-within-development.md#compare-feature-subsets-within-development)**
>
> [← Previous · 8.5 Keep a feature only for a stated reason](README.md#keep-a-feature-only-for-a-stated-reason)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-5-1)

<!-- learning-navigation: end 8.5.1 top -->

</details>

<a id="lesson-8-5-1-part-1"></a>

<p class="lesson-band"><strong>Section 8.5.1 / Steps 1–3 · Match a filter statistic to its inputs</strong></p>

<a id="lesson-8-5-1-step-1"></a>

## 1. Introduction: build intuition

Swap arbitrary numeric codes for email and phone. Which association statistic matches the target and feature domain?

Match a filter statistic to the input and target types and inspect the underlying counts.

<a id="lesson-8-5-1-step-2"></a>

## 2. What it is and why it matters

Variance filtering detects nearly constant columns without using targets. Correlation filtering can remove redundant numerical columns, although nonlinear dependence can be missed. ANOVA F-tests compare a numerical feature across categorical-target groups. F-regression or Pearson correlation assess linear association with numerical targets. Chi-square feature scores need nonnegative input, such as counts. Mutual information can detect broader dependence but its estimates depend on sample size and estimator settings.

The fixture gives count [1,2,3,4,5,6], a constant feature and target [2,4,6,8,10,12]. Keep the varying feature before applying a target-aware statistic. This code focuses on the nonnegative-domain contract for chi-square. Its score does not prove a causal relationship or a useful decision rule. Fit selection in the training fold and compare task performance on development validation data.

**In the shared project.** Feature engineering builds useful inputs out of available measurements. Feature selection chooses which to keep. A transformation learned using later rows gives the model information it would not have had.

<a id="lesson-8-5-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Select inputs within development data. A useful-looking feature that arrives after the decision still fails the availability requirement.

Match filter statistics to feature and target types. Arbitrary numeric codes can manufacture an ordered relationship.

<a id="lesson-8-5-1-part-2"></a>

<p class="lesson-band"><strong>Section 8.5.1 / Steps 4–5 · Work it out · Choose a feature-screening statistic that respects the meaning of its values</strong></p>

<a id="lesson-8-5-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Filtering to email leaves two events here, with different outcomes. Filtering to subscriptions leaves one phone and one email event.

**Miniature example.**

![Input query → [3,0]. Fitting and representation → Match a filter statistic to its inputs. Checked result → [2.6667, 0.0] 0.](../../assets/figures/08-feature-engineering-and-feature-selection/05-feature-selection/figures/8-5-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

<a id="lesson-8-5-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Swap arbitrary numeric codes for email and phone. Use this case to choose a feature-screening statistic that respects the meaning of its values.

**Worked reasoning.** A numeric correlation changes sign even though the categories did not change. Check the representation before interpreting the statistic.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 8.5.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 3 · <code>query</code> | <code>[3, 0]</code> |
| Line 4 · <code>training</code> | <code>[[0, 1], [1, 1], [2, 1], [3, 1]]</code> |
| Line 7 · <code>selected</code> | <code>0</code> |
| Terminal · final line | <code>3</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-5-1.py) contains

```python
import numpy as np
from sklearn.feature_selection import chi2
query = [3,0]
training=np.array([[0,1],[1,1],[2,1],[3,1]])
labels=[0,0,1,1]
scores,_=chi2(training,labels)
selected=int(np.argmax(scores))
print(np.round(scores,4).tolist(),selected)
print(query[selected])
assert np.all(training>=0) and selected==0
```

Run

```text
python 08-feature-engineering-and-feature-selection/05-feature-selection/examples/8-5-1.py
```

Expected output

```text
[2.6667, 0.0] 0
3
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The first count feature has the larger chi-square score. Negative transformed counts would violate this statistic’s input contract. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<details markdown="1"><summary>Shared project comparison · conditional</summary>

**Hand check on the call records.** In the entire training group, 15 of 48 emails led to a subscription. The fraction is 15/48 = 0.3125. Among all 28 subscriptions, the fraction from email is 15/28 ≈ 0.536.

From the course folder run `python projects/pre-call/course_cases.py conditional`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (conditional)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `positive_given_email` = `0.3125`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    email = [r for r in train if r["channel"] == "email"]
    positive = [r for r in train if r["subscribed_within_7d"] == 1]
    both = sum(r["subscribed_within_7d"] for r in email)
    print(both / len(email), both / len(positive))

</details>

<a id="lesson-8-5-1-part-3"></a>

<p class="lesson-band"><strong>Section 8.5.1 / Steps 6–7 · Model and app · What makes a two-by-two count table useful for channel and subscription?</strong></p>

<a id="lesson-8-5-1-step-6"></a>

## 6. Show how to apply the concept to a model

Both fields are categorical. The table exposes the marginal and joint counts behind an association measure.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-8-5-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Match a filter statistic to the input and target types and inspect the underlying counts.

Selecting email changes a model input. The answer is the estimate for this count and channel, not the fraction of subscribers who happened to use email.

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

<a id="quiz-8-5-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [5,1]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-5-1.md) · [Fresh retry](practice/8-5-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

<a id="lesson-8-5-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Match a filter statistic to the input and target types and inspect the underlying counts.

**Check your understanding.** What makes a two-by-two count table useful for channel and subscription?

**Try it.** Why would you avoid ranking channel names by their correlation with the target after arbitrarily numbering the channels?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-8-5-1)

**You’re ready to continue when you can choose a feature-screening statistic that respects the meaning of its values** on the closing exercise and explain how you checked your answer.

**Next unit.** [8.5.2 · Wrapper Methods](02-compare-feature-subsets-within-development.md#compare-feature-subsets-within-development). There you will compare feature subsets on the same development examples.

<!-- learning-navigation: start 8.5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 23 of 31 in this chapter**
> 📍 Course step 158 of 579 · Current lesson 8.5.1
>
> **[Next → 8.5.2 Compare feature subsets within development](02-compare-feature-subsets-within-development.md#compare-feature-subsets-within-development)**
>
> [← Previous · 8.5 Keep a feature only for a stated reason](README.md#keep-a-feature-only-for-a-stated-reason)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-5-1)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/05-feature-selection/figures/8-5-1.png)

<!-- learning-navigation: end 8.5.1 bottom -->
