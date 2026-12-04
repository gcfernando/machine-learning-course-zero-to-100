<!-- node-id: 17.2.1; role: section -->
# Locate bias through the full data lifecycle

**By the end of this unit, you can locate a possible source of bias before model training begins.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [17 Responsible AI: Fairness, Privacy, and Security](../README.md#responsible-ai-fairness-privacy-and-security) → [17.2 Fairness and Bias](README.md#compare-harms-using-an-explicit-decision-policy) → 17.2.1 Sources of Bias

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [17.2 · Fairness and Bias](README.md#compare-harms-using-an-explicit-decision-policy) introduces how to define the group, outcome and denominator before interpreting a fairness difference.

**Before you start.** A selection rate divides selected people or cases by the eligible people or cases in a group. A true-positive rate uses only actual positives. [Revisit 15.1 · Classification Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/README.md#classification-metrics).

<!-- unit-reading-map -->

**In this unit**

[1. Locate bias through the full data lifecycle](#lesson-17-2-1-part-1) · [2. Work it out · Locate a possible source of bias before model training begins](#lesson-17-2-1-part-2) · [3. Model and app · Which sources of missing outcomes should a data-collection audit examine?](#lesson-17-2-1-part-3) · [Practice and answers](#lesson-17-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 17.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 4 of 11 in this chapter**
> 📍 Course step 309 of 579 · Current lesson 17.2.1
>
> **[Next → 17.2.2 Name the denominator in each fairness definition](02-name-the-denominator-in-each-fairness-definition.md#name-the-denominator-in-each-fairness-definition)**
>
> [← Previous · 17.2 Compare harms using an explicit decision policy](README.md#compare-harms-using-an-explicit-decision-policy)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-2-1)

<!-- learning-navigation: end 17.2.1 top -->

</details>

<a id="lesson-17-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 17.2.1 / Steps 1–3 · Locate bias through the full data lifecycle</strong></p>

<a id="lesson-17-2-1-step-1"></a>

## 1. Introduction: build intuition

Suppose only customers who previously answered appear in the training file. Which people never entered the table?

A missing outcome can arise after collection or from an unfinished observation window.

<a id="lesson-17-2-1-step-2"></a>

## 2. What it is and why it matters

Historical decisions can encode earlier exclusion. A sample can underrepresent a group even when every collected record is accurate. Measurement can differ across devices or languages. Labels can reflect reviewer judgments or an intervention's effects. One model pooled across groups can hide meaningful differences, and deployment feedback can determine which later outcomes are observed.

Count representation before fitting, then audit how the source collected each field and label. A selection ratio flags coverage to investigate; it does not identify a causal discrimination mechanism. Removing an explicit group column does not remove correlated proxies or historic selection.

**In the shared project.** A policy maps a score to an action. A harm is an adverse consequence of an action or error. To evaluate harm across groups, specify whose decisions are counted and which outcomes are observable.

<a id="lesson-17-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Declare the group and the decision before comparing rates. Different denominators answer different fairness questions.

Investigate bias from collection and labeling onward, including people who never enter the dataset.

<a id="lesson-17-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 17.2.1 / Steps 4–5 · Work it out · Locate a possible source of bias before model training begins</strong></p>

<a id="lesson-17-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

**Miniature example.**

![Target A80%,B20%. Observed sample A90%,B10%. B coverage falls. Investigate selection process.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-17-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose only customers who previously answered appear in the training file. Use this case to locate a possible source of bias before model training begins.

**Worked reasoning.** A later model cannot evaluate everyone else using outcomes that were never collected.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 17.2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>population</code> | <code>{&#x27;A&#x27;: 80, &#x27;B&#x27;: 20}</code> |
| Line 2 · <code>sample</code> | <code>{&#x27;A&#x27;: 90, &#x27;B&#x27;: 10}</code> |
| Terminal · final line | <code>B 0.1 0.2</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.2.1.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/02-fairness/examples/17.2.1.py`.

```python
population = {"A": 80,"B": 20}
sample = {"A": 90,"B": 10}
for group in population:
    print(group, sample[group]/sum(sample.values()), population[group]/sum(population.values()))
```

Expected output

```text
A 0.9 0.8
B 0.1 0.2
```

**Read the result.** Group B accounts for 10% of the sample and 20% of the reference population. Comparing those shares locates a representation difference before any model is trained.

<details markdown="1"><summary>Shared project comparison · timing</summary>

**Hand check on the call records.** Start at January 1. Its seven-day outcome is recorded on January 11. At prediction time pass only earlier contact count and planned channel, then join the eventual answer using the event ID.

From the course folder run `python projects/pre-call/course_cases.py timing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `outcome_available_after_days` = `10`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from datetime import datetime
    row = train[0]
    start = datetime.fromisoformat(row["prediction_time_utc"])
    available = datetime.fromisoformat(row["label_available_at_utc"])
    print((available - start).days)

</details>

<a id="lesson-17-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 17.2.1 / Steps 6–7 · Model and app · Which sources of missing outcomes should a data-collection audit examine?</strong></p>

<a id="lesson-17-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

A missing outcome can arise after collection or from an unfinished observation window. Check both before declaring a group difference.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-17-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Check both before declaring a group difference.

Submit the request before contact begins. The browser has no field for eventual duration or subscription, and the backend rejects extra fields.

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

<a id="quiz-17-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use sample counts A=95,B=5. Compare sample and target shares. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.2.1.md) · [Fresh retry](practice/17.2.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-17-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A missing outcome can arise after collection or from an unfinished observation window. Check both before declaring a group difference.

**Check your understanding.** Which sources of missing outcomes should a data-collection audit examine?

**Try it.** A source omits customers who never answered earlier calls. At what stage can bias enter, even before training?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-17-2-1)

**You’re ready to continue when you can locate a possible source of bias before model training begins** on the closing exercise and explain how you checked your answer.

**Next unit.** [17.2.2 · Fairness Definitions](02-name-the-denominator-in-each-fairness-definition.md#name-the-denominator-in-each-fairness-definition). There you will calculate group-specific rates and state what each denominator represents.

<!-- learning-navigation: start 17.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 4 of 11 in this chapter**
> 📍 Course step 309 of 579 · Current lesson 17.2.1
>
> **[Next → 17.2.2 Name the denominator in each fairness definition](02-name-the-denominator-in-each-fairness-definition.md#name-the-denominator-in-each-fairness-definition)**
>
> [← Previous · 17.2 Compare harms using an explicit decision policy](README.md#compare-harms-using-an-explicit-decision-policy)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-2-1)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.1.png)

<!-- learning-navigation: end 17.2.1 bottom -->
