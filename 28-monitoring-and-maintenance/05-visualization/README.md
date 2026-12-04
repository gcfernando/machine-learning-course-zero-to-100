<!-- node-id: 28.5; role: topic -->
# Draw a dashboard with honest denominators

**By the end of this unit, you can explain changes in a dashboard as new outcomes become available.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [28 Monitoring and Maintenance](../README.md#monitoring-and-maintenance) → 28.5 Visualization for Monitoring

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [28 · Monitoring and Maintenance](../README.md#monitoring-and-maintenance) introduces how to separate immediately observable service signals from outcomes that arrive later.

**Before you start.** Monitoring records what a running service does. A label is the observed outcome, which may arrive days after a prediction. [Revisit 15.5 · Error Analysis](../../15-model-evaluation-selection-and-comparison/05-error-analysis/README.md#error-analysis).

<!-- unit-reading-map -->

**In this unit**

[1. Draw a dashboard with honest denominators](#lesson-28-5-part-1) · [2. Work it out · Explain changes in a dashboard as new outcomes become available](#lesson-28-5-part-2) · [3. Model and app · Which counts belong next to rates on a monitoring dashboard?](#lesson-28-5-part-3) · [Practice and answers](#lesson-28-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 28.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 11 of 12 in this chapter**
> 📍 Course step 454 of 579 · Current lesson 28.5
>
> **[Next → 28.6 Choose tools around evidence and ownership](../06-tools/README.md#choose-tools-around-evidence-and-ownership)**
>
> [← Previous · 28.4 Validate a replacement before promotion](../04-maintenance/README.md#validate-a-replacement-before-promotion)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-5)

<!-- learning-navigation: end 28.5 top -->

</details>

<a id="lesson-28-5-part-1"></a>

<p class="lesson-band"><strong>Topic 28.5 / Steps 1–3 · Draw a dashboard with honest denominators</strong></p>

<a id="lesson-28-5-step-1"></a>

## 1. Introduction: build intuition

Yesterday an average used two labels. Can the reader see which result is pending?

Show calls and known outcomes beside each rate.

<a id="lesson-28-5-step-2"></a>

## 2. What it is and why it matters

A monitoring dashboard should put prediction volume,label coverage,performance date,model version anduncertainty near the displayed score. Use axis units,time windows andslice support. A sudden performance line jump can merely reflect a change in which labels arrived.

Grafana,Tableau,PowerBI andapplication frameworks support interactive dashboards. Matplotlib andSeaborn suit saved offline reports. The small series separates known andpending cases rather than plotting missing outcomes as zero error. A real-time display needs data refresh,permission,retention andstale-data behavior in addition to a chart.

**In the shared project.** Monitoring follows inputs, service behavior, decisions and outcomes over time. A cohort is a group defined in advance, for example by prediction date. A mature outcome is one whose observation window and reporting delay have passed.

<a id="lesson-28-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Monitor request behavior immediately. Wait for sufficiently mature, correctly linked outcomes before interpreting prediction error.

Show numerators, denominators, window and label maturity whenever coverage is incomplete.

<a id="lesson-28-5-part-2"></a>

<p class="lesson-band"><strong>Topic 28.5 / Steps 4–5 · Work it out · Explain changes in a dashboard as new outcomes become available</strong></p>

<a id="lesson-28-5-step-4"></a>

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

![Day0known0,pending6. Day1known4,pending2. Day2known5,pending1. Display coverage beside score.](../../assets/figures/28-monitoring-and-maintenance/05-visualization/figures/28.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-28-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Yesterday an average used two labels. Use this case to explain changes in a dashboard as new outcomes become available.

**Worked reasoning.** Today a third arrives. Show the numerator, denominator and observation window so the reader can distinguish new evidence from a changed model.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 28.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>days</code> | <code>[0, 1, 2]</code> |
| Line 2 · <code>known</code> | <code>[0, 4, 5]</code> |
| Line 3 · <code>total</code> | <code>6</code> |
| Terminal · final line | <code>2 5 1 0.833333</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.5.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/05-visualization/examples/28.5.py`.

```python
days = [0,1,2]
known = [0,4,5]
total = 6
for day,count in zip(days,known):
    print(day,count,total-count,round(count/total,6))
```

Expected output

```text
0 0 6 0.0
1 4 2 0.666667
2 5 1 0.833333
```

**Read the result.** Use six predictions as the fixed starting cohort. Four matched outcomes give coverage 4/6; five give 5/6. Keeping pending cases visible prevents partial coverage from looking complete.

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

<a id="lesson-28-5-part-3"></a>

<p class="lesson-band"><strong>Topic 28.5 / Steps 6–7 · Model and app · Which counts belong next to rates on a monitoring dashboard?</strong></p>

<a id="lesson-28-5-step-6"></a>

## 6. Show how to apply the concept to a model

Show calls and known outcomes beside each rate. The channel name alone does not tell a reader how many observations underlie the number.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-28-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

The channel name alone does not tell a reader how many observations underlie the number.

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

<a id="quiz-28-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use known[0,3,6]. Report coverage andpending values for each day. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.5.md) · [Fresh retry](practice/28.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

<a id="lesson-28-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Show calls and known outcomes beside each rate. The channel name alone does not tell a reader how many observations underlie the number.

**Check your understanding.** Which counts belong next to rates on a monitoring dashboard?

**Try it.** Label coverage changes from 4/6 to 5/6 overnight. How should the dashboard show why the error changed?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-28-5)

**You’re ready to continue when you can explain changes in a dashboard as new outcomes become available** on the closing exercise and explain how you checked your answer.

**Next unit.** [28.6 · Monitoring Tools](../06-tools/README.md#choose-tools-around-evidence-and-ownership). There you will choose useful aggregate monitoring labels with bounded numbers of values.

<!-- learning-navigation: start 28.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 11 of 12 in this chapter**
> 📍 Course step 454 of 579 · Current lesson 28.5
>
> **[Next → 28.6 Choose tools around evidence and ownership](../06-tools/README.md#choose-tools-around-evidence-and-ownership)**
>
> [← Previous · 28.4 Validate a replacement before promotion](../04-maintenance/README.md#validate-a-replacement-before-promotion)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-5)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/05-visualization/figures/28.5.png)

<!-- learning-navigation: end 28.5 bottom -->
