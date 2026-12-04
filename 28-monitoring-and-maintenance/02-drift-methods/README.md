<!-- node-id: 28.2; role: topic -->
# Choose a drift comparison with assumptions

**By the end of this unit, you can design comparable windows for an input-drift check.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [28 Monitoring and Maintenance](../README.md#monitoring-and-maintenance) → 28.2 Drift Detection Methods

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [28 · Monitoring and Maintenance](../README.md#monitoring-and-maintenance) introduces how to separate immediately observable service signals from outcomes that arrive later.

**Before you start.** Monitoring records what a running service does. A label is the observed outcome, which may arrive days after a prediction. [Revisit 15.5 · Error Analysis](../../15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis).

<!-- unit-reading-map -->

**In this unit**

[1. Choose a drift comparison with assumptions](#lesson-28-2-part-1) · [2. Work it out · Design comparable windows for an input-drift check](#lesson-28-2-part-2) · [3. Model and app · What makes a drift reference population comparable?](#lesson-28-2-part-3) · [Practice and answers](#lesson-28-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 28.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 7 of 12 in this chapter**
> 📍 Course step 450 of 579 · Current lesson 28.2
>
> **[Next → 28.3 Tie alerts to an owner and a response](../03-alert-response/README.md#tie-alerts-to-an-owner-and-a-response)**
>
> [← Previous · 28.1.4 Match late outcomes to frozen prediction identities](../01-monitoring-signals/04-match-late-outcomes-to-frozen-prediction-identities.md#match-late-outcomes-to-frozen-prediction-identities)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-2)

<!-- learning-navigation: end 28.2 top -->

</details>

<a id="lesson-28-2-part-1"></a>

<p class="lesson-band"><strong>Topic 28.2 / Steps 1–3 · Choose a drift comparison with assumptions</strong></p>

<a id="lesson-28-2-step-1"></a>

## 1. Introduction: build intuition

A busy weekday and a quiet weekend may differ in size and composition. What does a distribution test establish?

Compare a declared reference cohort with a comparable current cohort.

<a id="lesson-28-2-step-2"></a>

## 2. What it is and why it matters

Kolmogorov–Smirnov compares empirical cumulative distributions for two independent continuous samples. Chi-square compares category counts under a declared expected distribution. Wasserstein distance measures transport between numeric distributions. Jensen–Shannon divergence compares probability vectors. PSI uses fixed bins and can be sensitive to binning and zeros.

Window selection,sample size,dependencies and repeated tests affect alerts. A tiny p-value can reflect large volume rather than an important operational change. Domain classifiers test whether features distinguish cohorts,using their own held-out evaluation. None of these directly establishes degradation on the prediction task. The example reports a numeric distance andKSstatistic separately from outcome performance.

**In the shared project.** Monitoring follows inputs, service behavior, decisions and outcomes over time. A cohort is a group defined in advance, for example by prediction date. A mature outcome is one whose observation window and reporting delay have passed.

<a id="lesson-28-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Monitor request behavior immediately. Wait for sufficiently mature, correctly linked outcomes before interpreting prediction error.

Choose drift measures suited to the feature type, scale and size of the comparison windows.

<a id="lesson-28-2-part-2"></a>

<p class="lesson-band"><strong>Topic 28.2 / Steps 4–5 · Work it out · Design comparable windows for an input-drift check</strong></p>

<a id="lesson-28-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The channel groups each contain a subscription and a non-subscription in this slice. Group size matters when comparing fractions.

**Miniature example.**

![Reference0,1,2,3. Current1,2,3,4. KSstatistic.25. Wasserstein distance1unit.](../../assets/figures/28-monitoring-and-maintenance/02-drift-methods/figures/28.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-28-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A busy weekday and a quiet weekend may differ in size and composition. Use this case to design comparable windows for an input-drift check.

**Worked reasoning.** Record window lengths, group sizes and the reference population before interpreting a drift statistic.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 28.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>reference</code> | <code>[0, 1, 2, 3]</code> |
| Line 3 · <code>current</code> | <code>[1, 2, 3, 4]</code> |
| Terminal · final line | <code>1.0</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.2.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/02-drift-methods/examples/28.2.py`.

```python
from scipy.stats import ks_2samp,wasserstein_distance
reference = [0.,1.,2.,3.]
current = [1.,2.,3.,4.]
result = ks_2samp(reference,current)
print(round(result.statistic,6),round(result.pvalue,6))
print(wasserstein_distance(reference,current))
```

Expected output

```text
0.25 1.0
1.0
```

**Read the result.** Shifting every value up by one yields a Wasserstein distance of one in the original units. The other test reports a maximum difference between cumulative fractions. The two numbers measure different properties.

<details markdown="1"><summary>Shared project comparison · groups</summary>

**Hand check on the call records.** On the full training cohort divide 15 subscriptions by 48 email calls and 13 by 48 phone calls. The rates are 31.25% and about 27.08%. The difference is about 4.17 percentage points.

From the course folder run `python projects/pre-call/course_cases.py groups`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (groups)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    for channel in ("email", "phone"):
        rows = [r for r in train if r["channel"] == channel]
        positives = sum(r["subscribed_within_7d"] for r in rows)
        print(channel, positives, len(rows), positives / len(rows))

</details>

<a id="lesson-28-2-part-3"></a>

<p class="lesson-band"><strong>Topic 28.2 / Steps 6–7 · Model and app · What makes a drift reference population comparable?</strong></p>

<a id="lesson-28-2-step-6"></a>

## 6. Show how to apply the concept to a model

Compare a declared reference cohort with a comparable current cohort. A shift in channel mix alone cannot establish declining accuracy.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-28-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

A shift in channel mix alone cannot establish declining accuracy.

The backend predicts for one call. Group rates belong in an evaluation report with denominators; the client should not label the current customer's outcome as a group fact.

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

<a id="quiz-28-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use current[0,1,2,3]. Compute both distances. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.2.md) · [Fresh retry](practice/28.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

<a id="lesson-28-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Compare a declared reference cohort with a comparable current cohort. A shift in channel mix alone cannot establish declining accuracy.

**Check your understanding.** What makes a drift reference population comparable?

**Try it.** A drift statistic changes when one window is much larger than another. Which design choices should you document before interpreting it?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-28-2)

**You’re ready to continue when you can design comparable windows for an input-drift check** on the closing exercise and explain how you checked your answer.

**Next unit.** [28.3 · Alerting and Response](../03-alert-response/README.md#tie-alerts-to-an-owner-and-a-response). There you will choose a first investigation for a monitoring alert.

<!-- learning-navigation: start 28.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 7 of 12 in this chapter**
> 📍 Course step 450 of 579 · Current lesson 28.2
>
> **[Next → 28.3 Tie alerts to an owner and a response](../03-alert-response/README.md#tie-alerts-to-an-owner-and-a-response)**
>
> [← Previous · 28.1.4 Match late outcomes to frozen prediction identities](../01-monitoring-signals/04-match-late-outcomes-to-frozen-prediction-identities.md#match-late-outcomes-to-frozen-prediction-identities)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-2)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/02-drift-methods/figures/28.2.png)

<!-- learning-navigation: end 28.2 bottom -->
