<!-- node-id: 6.2.1; role: section -->
# Choose a plot that matches the kind of value

**By the end of this unit, you can distinguish a category, an ordered value and a measured quantity.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [6 Exploratory Data Analysis (EDA)](../README.md#exploratory-data-analysis) → [6.2 Understanding Data Types](README.md#give-each-field-a-meaning-before-converting-it) → 6.2.1 Statistical Data Types

**Before you begin.** [1.2.2 · Filter a DataFrame and preserve row identity](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/02-pandas-and-polars.md#select-rows-from-a-named-table) · [5.1.1 · Understand the use case and its baseline](../../05-problem-framing-and-data-collection/01-problem-definition/01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline) · [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job)

**Build on the parent lesson.** [6.2 · Understanding Data Types](README.md#give-each-field-a-meaning-before-converting-it) introduces how to choose an operation that respects what a column means.

**Before you start.** Exploring a dataset means counting, comparing or drawing its observed values before choosing a model. Keep the identity of each original row. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Choose a plot that matches the kind of value](#lesson-6-2-1-part-1) · [2. Work it out · Distinguish a category, an ordered value and a measured quantity](#lesson-6-2-1-part-2) · [3. Model and app · What belongs on the vertical axis of a chart of subscriptions by channel?](#lesson-6-2-1-part-3) · [Practice and answers](#lesson-6-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 6.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 5 of 10 in this chapter**
> 📍 Course step 97 of 579 · Current lesson 6.2.1
>
> **[Next → 6.2.2 Match a data issue to a checked action](02-issues-and-preprocessing.md#match-a-data-issue-to-a-checked-action)**
>
> [← Previous · 6.2 Give each field a meaning before converting it](README.md#give-each-field-a-meaning-before-converting-it)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-6-2-1)

<!-- learning-navigation: end 6.2.1 top -->

</details>

<a id="lesson-6-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 6.2.1 / Steps 1–3 · Choose a plot that matches the kind of value</strong></p>

<a id="lesson-6-2-1-step-1"></a>

## 1. Introduction: build intuition

What comparison can the values support?

Use bars or a count table for yes/no outcomes.

<a id="lesson-6-2-1-step-2"></a>

## 2. What it is and why it matters

A nominal channel supports counts. A parcel count supports arithmetic. A priority rank supports an order but its steps need not have equal cost.

Count the six web and six phone records. Their two names identify categories. For the twelve item counts, the minimum is one and maximum is twenty. The route distances are measurements in kilometres. Times can represent either absolute timestamps or durations and those roles need different conversions.

**In the shared project.** Exploring data means inspecting examples, counts, distributions and relationships before drawing conclusions. A distribution tells you which values occur and how often.

<a id="lesson-6-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use exploration to discover questions on development data. Use a fresh evaluation group to check claims chosen through exploration.

Choose a bar chart for unordered labels and a count distribution for ordered numerical measurements.

<a id="lesson-6-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 6.2.1 / Steps 4–5 · Work it out · Distinguish a category, an ordered value and a measured quantity</strong></p>

<a id="lesson-6-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Two subscriptions appear among four opportunities, and the same customer contributes two rows.

**Miniature example.**

![Choose a plot that matches the kind of value. Text consists of symbol sequences, images of spatial pixel arrays, audio of sampled waves and video of time-ordered frames.](../../assets/figures/06-exploratory-data-analysis-eda/02-understanding-data-types/figures/6.2.1.png)

Text consists of symbol sequences, images of spatial pixel arrays, audio of sampled waves and video of time-ordered frames. Geospatial coordinates carry a reference system. Graphs represent nodes and edges. Nested JSON/XML carries structure and keys. These types need contracts for encoding, shape, rate, coordinate system or schema before feature extraction. A numeric class code still denotes a category. Adding codes can create a meaningless calculation.

<a id="lesson-6-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Does email come before phone in a meaningful numerical order?

**Worked reasoning.** These are names. Count category frequencies without inventing a distance between the names.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 6.2.1.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>channel frequencies {&#x27;phone&#x27;: 6, &#x27;web&#x27;: 6}</code> |
| Terminal · final line | <code>item range 1 20</code> |

</details>

**Run the miniature calculation.**

## Run the matching profile

From the course folder, run `python 06-exploratory-data-analysis-eda/02-understanding-data-types/examples/6.2.1.py`. The [complete script](examples/6.2.1.py) imports the shared training loader, asserts the permitted rows and saves the displayed figure. The central calculation is

```python
from pathlib import Path
import sys
sys.path.insert(0,str(Path("06-exploratory-data-analysis-eda").resolve()))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
data=training()
print("channel frequencies",data.channel.value_counts().sort_index().to_dict())
print("item range",int(data["items"].min()),int(data["items"].max()))
fig,ax=plt.subplots(figsize=(5,3),layout="constrained")
data.channel.value_counts().sort_index().plot.bar(ax=ax,color="#42777c",rot=0)
ax.set(xlabel="Submission channel",ylabel="Training orders",title="Nominal categories have frequencies")
```

Expected output

```text
channel frequencies {'phone': 6, 'web': 6}
item range 1 20
```

The loader reads only data/train.csv. Square brackets select named fields, a dot selects a library method, and parentheses supply its inputs. Read each displayed count with its stated denominator. If the file cannot be found, return to the folder containing the course README and rerun the documented command. A missing import means the selected interpreter needs the [chapter requirements](../requirements.txt). Install them using `python -m pip install -r 06-exploratory-data-analysis-eda/requirements.txt`.

<details markdown="1"><summary>Shared project comparison · frequency</summary>

**Hand check on the call records.** Add the outcome flags: 1 + 0 + 0 + 1 = 2. Divide by four calls to get 0.5. Extending the same count to all training calls gives 28/96, about 0.292.

From the course folder run `python projects/pre-call/course_cases.py frequency`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (frequency)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `share` = `0.5`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    flags = [row["subscribed_within_7d"] for row in train[:4]]
    print(sum(flags), len(flags), sum(flags) / len(flags))

</details>

<a id="lesson-6-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 6.2.1 / Steps 6–7 · Model and app · What belongs on the vertical axis of a chart of subscriptions by channel?</strong></p>

<a id="lesson-6-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

Either the count of positives or the fraction of opportunities, explicitly labeled. Their denominators differ.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-6-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Use a numerical scale for a count that represents magnitude.

The displayed estimate is for the entered count and channel. To show a sample proportion instead you would need to define which historical calls belong in its denominator.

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

<a id="quiz-6-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Four requests use channels ['app','web','app','phone']. Write their frequencies and select a suitable plot. Explain why their average channel is undefined. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with a small table on paper. Keep every input row visible and write the unit beside each count.
</details>

[Worked answer](solutions/6.2.1.md) · [Fresh retry](practice/6.2.1.md)

You are ready when your output matches your hand calculation and your explanation respects the split and observation unit. If you got stuck, revisit the figure and try the fresh retry.

[Chapter and split contract](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-6-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Use bars or a count table for yes/no outcomes. Use a numerical scale for a count that represents magnitude.

**Check your understanding.** What belongs on the vertical axis of a chart of subscriptions by channel?

**Try it.** Choose plots for planned channel and measured earlier-contact count. What should each axis mean?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-6-2-1)

**You’re ready to continue when you can distinguish a category, an ordered value and a measured quantity** on the closing exercise and explain how you checked your answer.

**Next unit.** [6.2.2 · Data Types, Common Issues, and Preprocessing Techniques](02-issues-and-preprocessing.md#match-a-data-issue-to-a-checked-action). There you will choose a type-specific action for a missing or inconsistent value.

<!-- learning-navigation: start 6.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 5 of 10 in this chapter**
> 📍 Course step 97 of 579 · Current lesson 6.2.1
>
> **[Next → 6.2.2 Match a data issue to a checked action](02-issues-and-preprocessing.md#match-a-data-issue-to-a-checked-action)**
>
> [← Previous · 6.2 Give each field a meaning before converting it](README.md#give-each-field-a-meaning-before-converting-it)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-6-2-1)
> 🔎 [Open full-size figure](../../assets/figures/06-exploratory-data-analysis-eda/02-understanding-data-types/figures/6.2.1.png)

<!-- learning-navigation: end 6.2.1 bottom -->
