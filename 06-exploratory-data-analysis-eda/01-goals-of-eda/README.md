<!-- node-id: 6.1; role: topic -->
# Ask questions of the training records

**By the end of this unit, you can use an observation from a development table to plan a follow-up check.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [6 Exploratory Data Analysis (EDA)](../README.md#exploratory-data-analysis) → 6.1 Goals of EDA

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 6.1.1 | Section | [Profile a permitted fitting cohort](01-profile-development-data.md#profile-a-permitted-fitting-cohort) |

**Before you begin.** [1.2.2 · Filter a DataFrame and preserve row identity](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/02-pandas-and-polars.md#select-rows-from-a-named-table) · [5.1.1 · Understand the use case and its baseline](../../05-problem-framing-and-data-collection/01-problem-definition/01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline) · [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job)

**Build on the parent lesson.** [6 · Exploratory Data Analysis (EDA)](../README.md#exploratory-data-analysis) introduces how to use a small exploratory summary to ask a specific question about the calls.

**Before you start.** Exploring a dataset means counting, comparing or drawing its observed values before choosing a model. Keep the identity of each original row. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Ask questions of the training records](#lesson-6-1-part-1) · [2. Work it out · Use an observation from a development table to plan a follow-up check](#lesson-6-1-part-2) · [3. Model and app · How many positives occurred in each training channel?](#lesson-6-1-part-3) · [Practice and answers](#lesson-6-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 6.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 2 of 10 in this chapter**
> 📍 Course step 94 of 579 · Current lesson 6.1
>
> **[Next → 6.1.1 Profile a permitted fitting cohort](01-profile-development-data.md#profile-a-permitted-fitting-cohort)**
>
> [← Previous · 6 Exploratory data analysis](../README.md#exploratory-data-analysis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-6-1)

<!-- learning-navigation: end 6.1 top -->

</details>

<a id="lesson-6-1-part-1"></a>

<p class="lesson-band"><strong>Topic 6.1 / Steps 1–3 · Ask questions of the training records</strong></p>

<a id="lesson-6-1-step-1"></a>

## 1. Introduction: build intuition

A column contains many blanks. What could prevent these order records from supporting a useful prediction?

Write a question whose population and denominator are available in the training rows.

<a id="lesson-6-1-step-2"></a>

## 2. What it is and why it matters

You need Chapters 1 and 5, plus the split contract below. Exploratory data analysis means asking what a table contains and using evidence to decide what to investigate.

There are twelve training orders. One distance is blank and four orders were late. Count the fields available when an order is submitted separately from the answer learned later. A large item count of twenty may be a genuine bulk order. Put it on a source-review list before choosing a rule that changes it. Look for skew, clusters, trends, association and missingness. Repeated customer records, outcome recording errors and changing category spelling can create misleading patterns.

**In the shared project.** Exploring data means inspecting examples, counts, distributions and relationships before drawing conclusions. A distribution tells you which values occur and how often.

<a id="lesson-6-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use exploration to discover questions on development data. Use a fresh evaluation group to check claims chosen through exploration.

Start a profile with a question about a named field, unit and population before selecting a statistic or chart.

<a id="lesson-6-1-part-2"></a>

<p class="lesson-band"><strong>Topic 6.1 / Steps 4–5 · Work it out · Use an observation from a development table to plan a follow-up check</strong></p>

<a id="lesson-6-1-step-4"></a>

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

![Ask questions of the training records. Read the all-orders bar as the denominator twelve.](../../assets/figures/06-exploratory-data-analysis-eda/01-goals-of-eda/figures/6.1.png)

Read the all-orders bar as the denominator twelve. The other bars count properties of those orders and can overlap. A profile identifies questions; it cannot tell you whether the missing distance was missing at random. Record a hypothesis such as 'bulk orders may need a separate feature' and evaluate it using development data after defining the candidate. Keep the final test outside that choice.

<a id="lesson-6-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A column contains many blanks. Use this case to use an observation from a development table to plan a follow-up check.

**Worked reasoning.** Count them by channel before proposing a repair. An overall total could hide a collection problem specific to one channel.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 6.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 9 · <code>counts</code> | <code>[12, 1, 4]</code> |
| Terminal · final line | <code>orders, blank distances, late [12, 1, 4]</code> |

</details>

**Run the miniature calculation.**

## Run the matching profile

From the course folder, run `python 06-exploratory-data-analysis-eda/01-goals-of-eda/examples/6.1.py`. The [complete script](examples/6.1.py) imports the shared training loader, asserts the permitted rows and saves the displayed figure. The central calculation is

```python
from pathlib import Path
import sys
sys.path.insert(0,str(Path("06-exploratory-data-analysis-eda").resolve()))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
data=training()
counts=[len(data),int(data.distance_km.isna().sum()),int(data.late.sum())]
print("orders, blank distances, late",counts)
fig,ax=plt.subplots(figsize=(6,3),layout="constrained")
ax.bar(["All orders","Blank distance","Late"],counts,color="#42777c")
ax.set(ylabel="Training records",ylim=(0,13),title="Training data questions")
for i,value in enumerate(counts):ax.text(i,value+.15,str(value),ha="center")
```

Expected output

```text
orders, blank distances, late [12, 1, 4]
```

The loader reads only data/train.csv. Square brackets select named fields, a dot selects a library method, and parentheses supply its inputs. Read each displayed count with its stated denominator. If the file cannot be found, return to the folder containing the course README and rerun the documented command. A missing import means the selected interpreter needs the [chapter requirements](../requirements.txt). Install them using `python -m pip install -r 06-exploratory-data-analysis-eda/requirements.txt`.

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

<a id="lesson-6-1-part-3"></a>

<p class="lesson-band"><strong>Topic 6.1 / Steps 6–7 · Model and app · How many positives occurred in each training channel?</strong></p>

<a id="lesson-6-1-step-6"></a>

## 6. Show how to apply the concept to a model

Email has 15 of 48 and phone has 13 of 48. This is a training description, not a causal comparison.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-6-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Write a question whose population and denominator are available in the training rows.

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

<a id="quiz-6-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> On a copy of the training frame, set the first distance to missing too. Predict the three counts and explain which denominator changes. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with a small table on paper. Keep every input row visible and write the unit beside each count.
</details>

[Worked answer](solutions/6.1.md) · [Fresh retry](practice/6.1.md)

You are ready when your output matches your hand calculation and your explanation respects the split and observation unit. If you got stuck, revisit the figure and try the fresh retry.

[Chapter and split contract](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [01-profile-development-data](01-profile-development-data.md)

<a id="lesson-6-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Write a question whose population and denominator are available in the training rows.

**Check your understanding.** How many positives occurred in each training channel?

**Try it.** What profiling question would reveal whether missing counts are concentrated in one planned channel?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-6-1)

**You’re ready to continue when you can use an observation from a development table to plan a follow-up check** on the closing exercise and explain how you checked your answer.

**Next unit.** [6.1.1 · Profile Development Data](01-profile-development-data.md#profile-a-permitted-fitting-cohort). There you will profile development rows without using the final group to make choices.

<!-- learning-navigation: start 6.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 2 of 10 in this chapter**
> 📍 Course step 94 of 579 · Current lesson 6.1
>
> **[Next → 6.1.1 Profile a permitted fitting cohort](01-profile-development-data.md#profile-a-permitted-fitting-cohort)**
>
> [← Previous · 6 Exploratory data analysis](../README.md#exploratory-data-analysis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-6-1)
> 🔎 [Open full-size figure](../../assets/figures/06-exploratory-data-analysis-eda/01-goals-of-eda/figures/6.1.png)

<!-- learning-navigation: end 6.1 bottom -->
