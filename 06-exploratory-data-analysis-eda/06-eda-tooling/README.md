<!-- node-id: 6.6; role: topic -->
# Turn a profile into a reproducible question log

**By the end of this unit, you can choose a reproducible way to summarize and visualize a table.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [6 Exploratory Data Analysis (EDA)](../README.md#exploratory-data-analysis) → 6.6 EDA Tooling

**Before you begin.** [1.2.2 · Filter a DataFrame and preserve row identity](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/02-pandas-and-polars.md#select-rows-from-a-named-table) · [5.1.1 · Understand the use case and its baseline](../../05-problem-framing-and-data-collection/01-problem-definition/01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline) · [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job)

**Build on the parent lesson.** [6 · Exploratory Data Analysis (EDA)](../README.md#exploratory-data-analysis) introduces how to use a small exploratory summary to ask a specific question about the calls.

**Before you start.** Exploring a dataset means counting, comparing or drawing its observed values before choosing a model. Keep the identity of each original row. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Turn a profile into a reproducible question log](#lesson-6-6-part-1) · [2. Work it out · Choose a reproducible way to summarize and visualize a table](#lesson-6-6-part-2) · [3. Model and app · What minimal evidence supports the claim that two rows are replays?](#lesson-6-6-part-3) · [Practice and answers](#lesson-6-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 6.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 10 of 10 in this chapter**
> 📍 Course step 102 of 579 · Current lesson 6.6
>
> **[Next → 7 Data cleaning and preprocessing](../../07-data-cleaning-and-preprocessing/README.md#data-cleaning-and-preprocessing)**
>
> [← Previous · 6.5 Respect order, space and representation](../05-specialized-eda/README.md#respect-order-space-and-representation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-6-6)

<!-- learning-navigation: end 6.6 top -->

</details>

<a id="lesson-6-6-part-1"></a>

<p class="lesson-band"><strong>Topic 6.6 / Steps 1–3 · Turn a profile into a reproducible question log</strong></p>

<a id="lesson-6-6-step-1"></a>

## 1. Introduction: build intuition

Can a successful automated profile establish that your data is suitable?

Record an exploratory question, input version, operation and result so another learner can check the answer.

<a id="lesson-6-6-step-2"></a>

## 2. What it is and why it matters

It can report patterns and enforce selected constraints, but business meaning needs a recorded contract.

Save a repeatable profile from the training table. Check row count, unique identities, a nonnegative parcel domain and missingness. A declaration such as 'twelve expected rows' is a fixture check. A decision such as 'use the median distance for missing values' is learned preparation that needs a training-only fit.

**In the shared project.** Exploring data means inspecting examples, counts, distributions and relationships before drawing conclusions. A distribution tells you which values occur and how often.

<a id="lesson-6-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use exploration to discover questions on development data. Use a fresh evaluation group to check claims chosen through exploration.

Log a profile when it will justify a later cleaning or modeling choice. Preserve the exact data slice and denominator.

<a id="lesson-6-6-part-2"></a>

<p class="lesson-band"><strong>Topic 6.6 / Steps 4–5 · Work it out · Choose a reproducible way to summarize and visualize a table</strong></p>

<a id="lesson-6-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| malformed-1 | yesterday | blank | phone | 2025-01-11 |
| malformed-2 | 2025-01-01 | -3 | phone | 2025-01-11 |

The first event appears twice with the same ID. The last two records violate different field rules.

![The audit reconciles all incoming records](../../assets/figures/pre-call/intake.png)

*The audit reconciles all incoming records.*

**Miniature example.**

![Turn a profile into a reproducible question log. pandas summarizes tables, Seaborn maps statistical plots and Plotly saves interactive charts.](../../assets/figures/06-exploratory-data-analysis-eda/06-eda-tooling/figures/6.6.png)

pandas summarizes tables, Seaborn maps statistical plots and Plotly saves interactive charts. Automated tools such as ydata-profiling and Sweetviz can generate broad reports, but automatically inspecting final-test outcomes can influence choices and consume that holdout. Pandera expresses table schemas. Great Expectations organizes data assertions, execution and validation results. A passed assertion says its declared condition held for those inputs. It does not show that the labels are correct or the rows represent the target population. The executable chapter uses explicit pandas assertions as its CPU validation alternative. Record input hashes, commands, plots, observations, hypotheses and resulting decisions in the [train-only notebook](../training-profile.ipynb).

<a id="lesson-6-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A chart counts six records while the summary counts five. Use this case to choose a reproducible way to summarize and visualize a table.

**Worked reasoning.** Check that the two tools received the same filtered rows before interpreting the bars.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 6.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 9 · <code>profile</code> | <code>{&#x27;rows&#x27;: 12, &#x27;unique_orders&#x27;: 12, &#x27;missing_distance&#x27;: 1, &#x27;negative_items&#x27;: 0}</code> |
| Terminal · final line | <code>{&#x27;rows&#x27;: 12, &#x27;unique_orders&#x27;: 12, &#x27;missing_distance&#x27;: 1, &#x27;negative_items&#x27;: 0}</code> |

</details>

**Run the miniature calculation.**

## Run the matching profile

From the course folder, run `python 06-exploratory-data-analysis-eda/06-eda-tooling/examples/6.6.py`. The [complete script](examples/6.6.py) imports the shared training loader, asserts the permitted rows and saves the displayed figure. The central calculation is

```python
from pathlib import Path
import sys
sys.path.insert(0,str(Path("06-exploratory-data-analysis-eda").resolve()))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
data=training()
profile={"rows":len(data),"unique_orders":int(data.order_id.nunique()),"missing_distance":int(data.distance_km.isna().sum()),"negative_items":int((data["items"]<0).sum())}
assert profile=={"rows":12,"unique_orders":12,"missing_distance":1,"negative_items":0}
print(profile)
fig,ax=plt.subplots(figsize=(7,3),layout="constrained")
ax.axis("off")
for i,(key,value) in enumerate(profile.items()):ax.text(.03,.85-i*.22,key+" = "+str(value),fontsize=12)
ax.set_title("Checks answer declared questions")
```

Expected output

```text
{'rows': 12, 'unique_orders': 12, 'missing_distance': 1, 'negative_items': 0}
```

The loader reads only data/train.csv. Square brackets select named fields, a dot selects a library method, and parentheses supply its inputs. Read each displayed count with its stated denominator. If the file cannot be found, return to the folder containing the course README and rerun the documented command. A missing import means the selected interpreter needs the [chapter requirements](../requirements.txt). Install them using `python -m pip install -r 06-exploratory-data-analysis-eda/requirements.txt`.

<details markdown="1"><summary>Shared project comparison · intake</summary>

**Hand check on the call records.** Keep one copy of the replay. Put the unparseable date and negative count in the rejection report. Reconcile all 388 source rows as 384 accepted + 2 replays + 2 rejected.

From the course folder run `python projects/pre-call/course_cases.py intake`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (intake)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `disposition` = `{"accepted": 384, "duplicate": 2, "quarantine": 2}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from collections import Counter
    from contract import clean
    from orientation import read_calls
    accepted, audit, rejected = clean(read_calls())
    print(len(accepted), Counter(row["status"] for row in audit), len(rejected))

</details>

<a id="lesson-6-6-part-3"></a>

<p class="lesson-band"><strong>Topic 6.6 / Steps 6–7 · Model and app · What minimal evidence supports the claim that two rows are replays?</strong></p>

<a id="lesson-6-6-step-6"></a>

## 6. Show how to apply the concept to a model

The raw call IDs, matching payloads and audit dispositions identify the copies. A bar chart alone cannot verify identity.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-6-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Record an exploratory question, input version, operation and result so another learner can check the answer.

The form submits one new opportunity. Offline deduplication uses event IDs in the source file; the scoring form needs only its two inputs.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": null,
      "channel": "phone"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.29489906679966865,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **29.5%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-6-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A profile has ten rows, ten unique order IDs, two missing distances and zero negative counts. Write assertions for those observations. Add a check rejecting a duplicated order. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with a small table on paper. Keep every input row visible and write the unit beside each count.
</details>

[Worked answer](solutions/6.6.md) · [Fresh retry](practice/6.6.md)

You are ready when your output matches your hand calculation and your explanation respects the split and observation unit. If you got stuck, revisit the figure and try the fresh retry.

[Chapter and split contract](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-6-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Record an exploratory question, input version, operation and result so another learner can check the answer.

**Check your understanding.** What minimal evidence supports the claim that two rows are replays?

**Try it.** Write a reproducible log entry for a question about missing counts.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-6-6)

**You’re ready to continue when you can choose a reproducible way to summarize and visualize a table** on the closing exercise and explain how you checked your answer.

**Next unit.** [7 · Data Cleaning and Preprocessing](../../07-data-cleaning-and-preprocessing/README.md#data-cleaning-and-preprocessing). There you will choose how to handle a replay, a missing count and an invalid count.

<!-- learning-navigation: start 6.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 10 of 10 in this chapter**
> 📍 Course step 102 of 579 · Current lesson 6.6
>
> **[Next → 7 Data cleaning and preprocessing](../../07-data-cleaning-and-preprocessing/README.md#data-cleaning-and-preprocessing)**
>
> [← Previous · 6.5 Respect order, space and representation](../05-specialized-eda/README.md#respect-order-space-and-representation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-6-6)
> 🔎 [Open full-size figure](../../assets/figures/06-exploratory-data-analysis-eda/06-eda-tooling/figures/6.6.png)

<!-- learning-navigation: end 6.6 bottom -->
