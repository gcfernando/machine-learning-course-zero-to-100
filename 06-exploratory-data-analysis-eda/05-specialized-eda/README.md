<!-- node-id: 6.5; role: topic -->
# Respect order, space and representation

**By the end of this unit, you can choose an exploratory view that respects time or another structure in the data.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [6 Exploratory Data Analysis (EDA)](../README.md#exploratory-data-analysis) → 6.5 Specialized EDA

**Before you begin.** [1.2.2 · Filter a DataFrame and preserve row identity](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/02-pandas-and-polars.md#select-rows-from-a-named-table) · [5.1.1 · Understand the use case and its baseline](../../05-problem-framing-and-data-collection/01-problem-definition/01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline) · [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job)

**Build on the parent lesson.** [6 · Exploratory Data Analysis (EDA)](../README.md#exploratory-data-analysis) introduces how to use a small exploratory summary to ask a specific question about the calls.

**Before you start.** Exploring a dataset means counting, comparing or drawing its observed values before choosing a model. Keep the identity of each original row. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Respect order, space and representation](#lesson-6-5-part-1) · [2. Work it out · Choose an exploratory view that respects time or another structure in the data](#lesson-6-5-part-2) · [3. Model and app · Why can source row position be a poor substitute for calendar order?](#lesson-6-5-part-3) · [Practice and answers](#lesson-6-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 6.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 9 of 10 in this chapter**
> 📍 Course step 101 of 579 · Current lesson 6.5
>
> **[Next → 6.6 Turn a profile into a reproducible question log](../06-eda-tooling/README.md#turn-a-profile-into-a-reproducible-question-log)**
>
> [← Previous · 6.4 Describe association without claiming its cause](../04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-6-5)

<!-- learning-navigation: end 6.5 top -->

</details>

<a id="lesson-6-5-part-1"></a>

<p class="lesson-band"><strong>Topic 6.5 / Steps 1–3 · Respect order, space and representation</strong></p>

<a id="lesson-6-5-step-1"></a>

## 1. Introduction: build intuition

Which parts of a record disappear in an ordinary table summary?

Preserve time and grouping when exploring a sequence.

<a id="lesson-6-5-step-2"></a>

## 2. What it is and why it matters

Time order, image layout, text sequence, location and graph edges carry information.

Plot the twelve training item counts by submission date. The last large value is a single event and cannot establish seasonality. Count the two-word notes and their word frequencies. A small image grid reveals orientation and channel mistakes before a model sees pixels. A coordinate plot requires a coordinate system, valid bounds and appropriate scales.

**In the shared project.** Exploring data means inspecting examples, counts, distributions and relationships before drawing conclusions. A distribution tells you which values occur and how often.

<a id="lesson-6-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use exploration to discover questions on development data. Use a fresh evaluation group to check claims chosen through exploration.

Order by event time for temporal questions. CSV order is useful for tracing ingestion but can group unrelated dates together.

<a id="lesson-6-5-part-2"></a>

<p class="lesson-band"><strong>Topic 6.5 / Steps 4–5 · Work it out · Choose an exploratory view that respects time or another structure in the data</strong></p>

<a id="lesson-6-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-0-01-0 | 2025-01-02 | 1 | email | 2025-01-12 |

Rows are ordered by customer in the CSV. Reading down the file is different from sorting calls by time.

**Miniature example.**

![Respect order, space and representation. For time series, inspect missing timestamps, trend and seasonal cycles.](../../assets/figures/06-exploratory-data-analysis-eda/05-specialized-eda/figures/6.5.png)

For time series, inspect missing timestamps, trend and seasonal cycles. Decomposition needs enough cycles and an appropriate period. Autocorrelation compares a series with its lagged copies; partial autocorrelation asks what remains after intervening lags. Temporal dependence changes splitting and uncertainty. For text, tokenization determines word and n-gram counts. For images compare class counts, sample grids, width, height and aspect ratio; duplicates or patient identity can leak across splits. Geospatial density maps depend on projection and sampling coverage, and nearby locations may need spatial holdouts. High-dimensional projections such as PCA, t-SNE and UMAP simplify structure. Fit PCA preprocessing on training data. t-SNE/UMAP neighborhoods depend on parameters and seeds, and two-dimensional clusters alone do not prove distinct populations. This tiny PCA demonstration reports eleven rows by one component after dropping one incomplete row.

<a id="lesson-6-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two months have the same overall average. Use this case to choose an exploratory view that respects time or another structure in the data.

**Worked reasoning.** Plot the observations in time order. Reversing a rising series preserves its average but changes the pattern.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 6.5.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>word frequencies {&#x27;fragile&#x27;: 4, &#x27;ordinary&#x27;: 8, &#x27;parcel&#x27;: 12}</code> |
| Terminal · final line | <code>PCA shape (11, 1)</code> |

</details>

**Run the miniature calculation.**

## Run the matching profile

From the course folder, run `python 06-exploratory-data-analysis-eda/05-specialized-eda/examples/6.5.py`. The [complete script](examples/6.5.py) imports the shared training loader, asserts the permitted rows and saves the displayed figure. The central calculation is

```python
from pathlib import Path
import sys
sys.path.insert(0,str(Path("06-exploratory-data-analysis-eda").resolve()))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
data=training()
from collections import Counter
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
print("word frequencies",dict(sorted(Counter(" ".join(data.note).split()).items())))
lengths=data.note.str.split().str.len()
print("note lengths",sorted(lengths.unique().tolist()))
matrix=data[["items","distance_km"]].dropna()
projected=PCA(n_components=1).fit_transform(StandardScaler().fit_transform(matrix))
print("PCA shape",projected.shape)
fig,axes=plt.subplots(1,3,figsize=(10,3),layout="constrained")
axes[0].plot(range(1,13),data["items"],marker="o")
axes[0].set(xlabel="Training day (January 2026)",ylabel="Items",title="Order retained")
axes[1].hist(lengths,bins=[1.5,2.5,3.5],edgecolor="black",color="#42777c")
axes[1].set(xlabel="Words per note",ylabel="Notes",title="Text length")
axes[2].imshow(np.array([[0,1],[1,0]]),vmin=0,vmax=1,cmap="gray")
axes[2].set(xlabel="Column (pixel)",ylabel="Row (pixel)",title="Declared 2 by 2 image")
```

Expected output

```text
word frequencies {'fragile': 4, 'ordinary': 8, 'parcel': 12}
note lengths [2]
PCA shape (11, 1)
```

The loader reads only data/train.csv. Square brackets select named fields, a dot selects a library method, and parentheses supply its inputs. Read each displayed count with its stated denominator. If the file cannot be found, return to the folder containing the course README and rerun the documented command. A missing import means the selected interpreter needs the [chapter requirements](../requirements.txt). Install them using `python -m pip install -r 06-exploratory-data-analysis-eda/requirements.txt`.

<details markdown="1"><summary>Shared project comparison · timeline</summary>

**Hand check on the call records.** Choose January 8 as the simulated date when a forecast is issued. Even the earliest answer is released January 11, so zero outcomes are available. Five calls occurred on January 1; counts of opportunities and known outcomes are different series.

From the course folder run `python projects/pre-call/course_cases.py timeline`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timeline)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `known_outcomes_at_origin` = `0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    cutoff_day = "2025-01-08"
    known = [r for r in train if r["label_available_at_utc"][:10] <= cutoff_day]
    print(len(known), min(r["label_available_at_utc"][:10] for r in train))

</details>

<a id="lesson-6-5-part-3"></a>

<p class="lesson-band"><strong>Topic 6.5 / Steps 6–7 · Model and app · Why can source row position be a poor substitute for calendar order?</strong></p>

<a id="lesson-6-5-step-6"></a>

## 6. Show how to apply the concept to a model

The generator stores two calls per customer together. A later row may have an earlier prediction timestamp.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-6-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Sorting a copy of the table can reveal gaps.

Today's browser result is immediately available. Any report about its actual error must wait for the outcome window and reporting delay.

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

<a id="quiz-6-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use notes ['red parcel','red crate','blue crate']. Count words and two-word sequences. Explain why removing order before forming bigrams loses information. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with a small table on paper. Keep every input row visible and write the unit beside each count.
</details>

[Worked answer](solutions/6.5.md) · [Fresh retry](practice/6.5.md)

You are ready when your output matches your hand calculation and your explanation respects the split and observation unit. If you got stuck, revisit the figure and try the fresh retry.

[Chapter and split contract](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-6-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Preserve time and grouping when exploring a sequence. Sorting a copy of the table can reveal gaps.

**Check your understanding.** Why can source row position be a poor substitute for calendar order?

**Try it.** The CSV is grouped by customer. Which field should order a chart of daily opportunities?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-6-5)

**You’re ready to continue when you can choose an exploratory view that respects time or another structure in the data** on the closing exercise and explain how you checked your answer.

**Next unit.** [6.6 · EDA Tooling](../06-eda-tooling/README.md#turn-a-profile-into-a-reproducible-question-log). There you will choose a reproducible way to summarize and visualize a table.

<!-- learning-navigation: start 6.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 9 of 10 in this chapter**
> 📍 Course step 101 of 579 · Current lesson 6.5
>
> **[Next → 6.6 Turn a profile into a reproducible question log](../06-eda-tooling/README.md#turn-a-profile-into-a-reproducible-question-log)**
>
> [← Previous · 6.4 Describe association without claiming its cause](../04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-6-5)
> 🔎 [Open full-size figure](../../assets/figures/06-exploratory-data-analysis-eda/05-specialized-eda/figures/6.5.png)

<!-- learning-navigation: end 6.5 bottom -->
