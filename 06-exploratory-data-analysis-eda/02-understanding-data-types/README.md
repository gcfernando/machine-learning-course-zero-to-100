<!-- node-id: 6.2; role: topic -->
# Give each field a meaning before converting it

**By the end of this unit, you can choose an operation that respects what a column means.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [6 Exploratory Data Analysis (EDA)](../README.md#exploratory-data-analysis) → 6.2 Understanding Data Types

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 6.2.1 | Section | [Choose a plot that matches the kind of value](01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value) |
| 6.2.2 | Section | [Match a data issue to a checked action](02-issues-and-preprocessing.md#match-a-data-issue-to-a-checked-action) |

**Before you begin.** [1.2.2 · Filter a DataFrame and preserve row identity](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/02-pandas-and-polars.md#select-rows-from-a-named-table) · [5.1.1 · Understand the use case and its baseline](../../05-problem-framing-and-data-collection/01-problem-definition/01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline) · [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job)

**Build on the parent lesson.** [6 · Exploratory Data Analysis (EDA)](../README.md#exploratory-data-analysis) introduces how to use a small exploratory summary to ask a specific question about the calls.

**Before you start.** Exploring a dataset means counting, comparing or drawing its observed values before choosing a model. Keep the identity of each original row. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Give each field a meaning before converting it](#lesson-6-2-part-1) · [2. Work it out · Choose an operation that respects what a column means](#lesson-6-2-part-2) · [3. Model and app · Should the digits inside a call ID be treated as a measured quantity?](#lesson-6-2-part-3) · [Practice and answers](#lesson-6-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 6.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 4 of 10 in this chapter**
> 📍 Course step 96 of 579 · Current lesson 6.2
>
> **[Next → 6.2.1 Choose a plot that matches the kind of value](01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value)**
>
> [← Previous · 6.1.1 Profile a permitted fitting cohort](../01-goals-of-eda/01-profile-development-data.md#profile-a-permitted-fitting-cohort)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-6-2)

<!-- learning-navigation: end 6.2 top -->

</details>

<a id="lesson-6-2-part-1"></a>

<p class="lesson-band"><strong>Topic 6.2 / Steps 1–3 · Give each field a meaning before converting it</strong></p>

<a id="lesson-6-2-step-1"></a>

## 1. Introduction: build intuition

Does an integer column always measure a quantity?

Give each column a meaning and a time of availability before converting its type.

<a id="lesson-6-2-step-2"></a>

## 2. What it is and why it matters

The text identifier T01 names an order. Its digits do not express how large the order is.

Read a row as one submitted order. items counts parcels, distance_km measures route length, channel names the submission route and late records a later binary outcome. A timestamp locates an event in time. Keep the prediction-time fields separate from the outcome and its availability date.

**In the shared project.** Exploring data means inspecting examples, counts, distributions and relationships before drawing conclusions. A distribution tells you which values occur and how often.

<a id="lesson-6-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use exploration to discover questions on development data. Use a fresh evaluation group to check claims chosen through exploration.

Define field meaning before type conversion. An identifier, measured zero and empty cell have distinct roles.

<a id="lesson-6-2-part-2"></a>

<p class="lesson-band"><strong>Topic 6.2 / Steps 4–5 · Work it out · Choose an operation that respects what a column means</strong></p>

<a id="lesson-6-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![Give each field a meaning before converting it. The values stored by a library and the statistical meaning are separate decisions.](../../assets/figures/06-exploratory-data-analysis-eda/02-understanding-data-types/figures/6.2.png)

The values stored by a library and the statistical meaning are separate decisions. A postal code can be text even when it uses only digits. An ordered category has a meaningful order, while a nominal category has names without a natural ranking. Preserve units and category definitions in the data contract.

<a id="lesson-6-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Both a call ID and a count can contain digits. Use this case to choose an operation that respects what a column means.

**Worked reasoning.** Averaging the count has a meaning. Averaging identifiers does not describe any call.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 6.2.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>{&#x27;items&#x27;: &#x27;discrete count&#x27;, &#x27;distance_km&#x27;: &#x27;continuous measurement&#x27;, &#x27;channel&#x27;: &#x27;nominal category&#x27;, &#x27;late&#x27;: &#x27;binary outcome&#x27;}</code> |
| Terminal · final line | <code>rows 12 unique order IDs 12</code> |

</details>

**Run the miniature calculation.**

## Run the matching profile

From the course folder, run `python 06-exploratory-data-analysis-eda/02-understanding-data-types/examples/6.2.py`. The [complete script](examples/6.2.py) imports the shared training loader, asserts the permitted rows and saves the displayed figure. The central calculation is

```python
from pathlib import Path
import sys
sys.path.insert(0,str(Path("06-exploratory-data-analysis-eda").resolve()))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
data=training()
roles={"items":"discrete count","distance_km":"continuous measurement","channel":"nominal category","late":"binary outcome"}
print(roles)
print("rows",len(data),"unique order IDs",data.order_id.nunique())
fig,ax=plt.subplots(figsize=(7,3),layout="constrained")
ax.axis("off")
for i,(field,role) in enumerate(roles.items()):ax.text(.02,.85-i*.22,field+"  ->  "+role,fontsize=12)
ax.set_title("One row is one submitted order")
```

Expected output

```text
{'items': 'discrete count', 'distance_km': 'continuous measurement', 'channel': 'nominal category', 'late': 'binary outcome'}
rows 12 unique order IDs 12
```

The loader reads only data/train.csv. Square brackets select named fields, a dot selects a library method, and parentheses supply its inputs. Read each displayed count with its stated denominator. If the file cannot be found, return to the folder containing the course README and rerun the documented command. A missing import means the selected interpreter needs the [chapter requirements](../requirements.txt). Install them using `python -m pip install -r 06-exploratory-data-analysis-eda/requirements.txt`.

<details markdown="1"><summary>Shared project comparison · metadata</summary>

**Hand check on the call records.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from orientation import inputs
    row = train[2]
    print(sorted(row))
    print(inputs(row))

</details>

<a id="lesson-6-2-part-3"></a>

<p class="lesson-band"><strong>Topic 6.2 / Steps 6–7 · Model and app · Should the digits inside a call ID be treated as a measured quantity?</strong></p>

<a id="lesson-6-2-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

Give each column a meaning and a time of availability before converting its type.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-6-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Give each column a meaning and a time of availability before converting its type.

The two form inputs cannot carry a document, recording, image or later outcome. A technique requiring additional observations needs its own data and contract before it could enter this flow.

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

<a id="quiz-6-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A supplier has product_code='0012', count=12 and priority='high'. Name a suitable meaning and representation for each before loading it. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with a small table on paper. Keep every input row visible and write the unit beside each count.
</details>

[Worked answer](solutions/6.2.md) · [Fresh retry](practice/6.2.md)

You are ready when your output matches your hand calculation and your explanation respects the split and observation unit. If you got stuck, revisit the figure and try the fresh retry.

[Chapter and split contract](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

## Sections

- [01-statistical-data-types](01-statistical-data-types.md)
- [02-issues-and-preprocessing](02-issues-and-preprocessing.md)

<a id="lesson-6-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Give each column a meaning and a time of availability before converting its type.

**Check your understanding.** Should the digits inside a call ID be treated as a measured quantity?

**Try it.** How do you preserve the distinction between the CSV strings “0” and an empty cell when reading prior_contacts?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-6-2)

**You’re ready to continue when you can choose an operation that respects what a column means** on the closing exercise and explain how you checked your answer.

**Next unit.** [6.2.1 · Statistical Data Types](01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value). There you will distinguish a category, an ordered value and a measured quantity.

<!-- learning-navigation: start 6.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 4 of 10 in this chapter**
> 📍 Course step 96 of 579 · Current lesson 6.2
>
> **[Next → 6.2.1 Choose a plot that matches the kind of value](01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value)**
>
> [← Previous · 6.1.1 Profile a permitted fitting cohort](../01-goals-of-eda/01-profile-development-data.md#profile-a-permitted-fitting-cohort)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-6-2)
> 🔎 [Open full-size figure](../../assets/figures/06-exploratory-data-analysis-eda/02-understanding-data-types/figures/6.2.png)

<!-- learning-navigation: end 6.2 bottom -->
