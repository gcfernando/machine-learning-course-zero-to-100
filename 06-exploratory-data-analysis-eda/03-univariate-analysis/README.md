<!-- node-id: 6.3; role: topic -->
# Inspect one distribution at a time

**By the end of this unit, you can describe one variable using its distribution and a typical value.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [6 Exploratory Data Analysis (EDA)](../README.md#exploratory-data-analysis) → 6.3 Univariate Analysis

**Before you begin.** [1.2.2 · Filter a DataFrame and preserve row identity](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/02-pandas-and-polars.md#select-rows-from-a-named-table) · [5.1.1 · Understand the use case and its baseline](../../05-problem-framing-and-data-collection/01-problem-definition/01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline) · [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job)

**Build on the parent lesson.** [6 · Exploratory Data Analysis (EDA)](../README.md#exploratory-data-analysis) introduces how to use a small exploratory summary to ask a specific question about the calls.

**Before you start.** Exploring a dataset means counting, comparing or drawing its observed values before choosing a model. Keep the identity of each original row. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Inspect one distribution at a time](#lesson-6-3-part-1) · [2. Work it out · Describe one variable using its distribution and a typical value](#lesson-6-3-part-2) · [3. Model and app · Is six prior contacts an invalid request because the training maximum was five?](#lesson-6-3-part-3) · [Practice and answers](#lesson-6-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 6.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 7 of 10 in this chapter**
> 📍 Course step 99 of 579 · Current lesson 6.3
>
> **[Next → 6.4 Describe association without claiming its cause](../04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause)**
>
> [← Previous · 6.2.2 Match a data issue to a checked action](../02-understanding-data-types/02-issues-and-preprocessing.md#match-a-data-issue-to-a-checked-action)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-6-3)

<!-- learning-navigation: end 6.3 top -->

</details>

<a id="lesson-6-3-part-1"></a>

<p class="lesson-band"><strong>Topic 6.3 / Steps 1–3 · Inspect one distribution at a time</strong></p>

<a id="lesson-6-3-step-1"></a>

## 1. Introduction: build intuition

What does the typical parcel count hide?

Inspect the spread of observed training counts before deciding whether an unusual value is impossible.

<a id="lesson-6-3-step-2"></a>

## 2. What it is and why it matters

The twelve counts sum to 61. Their mean is about 5.083 parcels. Sorting them gives middle values four and four, so the median is four. The twenty-parcel order extends the right tail.

Look first at the histogram. Its bins count observations in stated item ranges. Changing a bin boundary can change the apparent shape. The box plot marks the median and quartile spread under its plotting convention. Points beyond whiskers invite investigation. The channel bars give counts, with twelve as the total denominator.

**In the shared project.** Exploring data means inspecting examples, counts, distributions and relationships before drawing conclusions. A distribution tells you which values occur and how often.

<a id="lesson-6-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use exploration to discover questions on development data. Use a fresh evaluation group to check claims chosen through exploration.

Inspect an individual feature’s spread and missing count before studying relationships between features.

<a id="lesson-6-3-part-2"></a>

<p class="lesson-band"><strong>Topic 6.3 / Steps 4–5 · Work it out · Describe one variable using its distribution and a typical value</strong></p>

<a id="lesson-6-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-05-0 | 5 | email | 1 |

One earlier contact and five earlier contacts have the same unit. Their numerical distance depends on the scale chosen for analysis.

**Miniature example.**

![Inspect one distribution at a time. A distribution is the pattern of frequencies across possible values.](../../assets/figures/06-exploratory-data-analysis-eda/03-univariate-analysis/figures/6.3.png)

A distribution is the pattern of frequencies across possible values. Skew refers to asymmetry and a heavy tail to relatively frequent extreme observations under a specified comparison. Multiple modes are peaks, but a small sample can create unstable apparent peaks. A KDE smooths observations under a chosen bandwidth. Narrow bandwidths can invent noisy peaks and broad ones can hide structure. Kernel density may extend beyond possible values. For integer counts use discrete-aware bins and investigate before inferring a continuous distribution. describe reports count, mean, standard deviation, min, quartiles and max; missing values are excluded from numerical summaries.

<a id="lesson-6-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For illustrative counts 0, 0, 1, 5, tally the frequencies before averaging. Use this case to describe one variable using its distribution and a typical value.

**Worked reasoning.** Zero is the most frequent value even though the arithmetic mean is positive.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 6.3.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>items total,mean,median 61 5.083 4.0</code> |
| Terminal · final line | <code>unique item values 7</code> |

</details>

**Run the miniature calculation.**

## Run the matching profile

From the course folder, run `python 06-exploratory-data-analysis-eda/03-univariate-analysis/examples/6.3.py`. The [complete script](examples/6.3.py) imports the shared training loader, asserts the permitted rows and saves the displayed figure. The central calculation is

```python
from pathlib import Path
import sys
sys.path.insert(0,str(Path("06-exploratory-data-analysis-eda").resolve()))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
data=training()
print("items total,mean,median",int(data["items"].sum()),round(data["items"].mean(),3),float(data["items"].median()))
print("unique item values",data["items"].nunique())
fig,axes=plt.subplots(1,3,figsize=(10,3),layout="constrained")
axes[0].hist(data["items"],bins=[0,5,10,15,20,25],edgecolor="black",color="#42777c")
axes[0].set(xlabel="Items per order",ylabel="Orders",title="Stated five-item bins")
axes[1].boxplot(data["items"])
axes[1].set(ylabel="Items per order",xticks=[1],xticklabels=["Training"],title="Quartiles and tail")
data.channel.value_counts().sort_index().plot.bar(ax=axes[2],color="#42777c",rot=0)
axes[2].set(ylabel="Orders",title="Channel frequencies")
```

Expected output

```text
items total,mean,median 61 5.083 4.0
unique item values 7
```

The loader reads only data/train.csv. Square brackets select named fields, a dot selects a library method, and parentheses supply its inputs. Read each displayed count with its stated denominator. If the file cannot be found, return to the folder containing the course README and rerun the documented command. A missing import means the selected interpreter needs the [chapter requirements](../requirements.txt). Install them using `python -m pip install -r 06-exploratory-data-analysis-eda/requirements.txt`.

<details markdown="1"><summary>Shared project comparison · scale</summary>

**Hand check on the call records.** For count 1 subtract the saved mean 2.625, then divide by the saved scale 1.653595: about −0.982708. Separately, a min–max transformation fitted on 0 to 5 would turn the constructed probe 6 into 6/5 = 1.2.

From the course folder run `python projects/pre-call/course_cases.py scale`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (scale)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `standardized_one` = `-0.982708`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scale = run(["scale"])["scale"]
    print(round((1 - scale["saved_mean"]) / scale["saved_scale"], 6))

</details>

<a id="lesson-6-3-part-3"></a>

<p class="lesson-band"><strong>Topic 6.3 / Steps 6–7 · Model and app · Is six prior contacts an invalid request because the training maximum was five?</strong></p>

<a id="lesson-6-3-step-6"></a>

## 6. Show how to apply the concept to a model

Six is an allowed nonnegative integer. It is outside this training range and deserves different interpretation from an invalid value.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-6-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Inspect the spread of observed training counts before deciding whether an unusual value is impossible.

The user enters a whole contact count. The backend performs the saved subtraction and division once. Sending a pre-scaled decimal breaches the raw-input contract.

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

<a id="quiz-6-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use fresh item counts [1,2,2,3,12]. Compute sum, mean and median, then draw bars at the observed values and explain the tail. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with a small table on paper. Keep every input row visible and write the unit beside each count.
</details>

[Worked answer](solutions/6.3.md) · [Fresh retry](practice/6.3.md)

You are ready when your output matches your hand calculation and your explanation respects the split and observation unit. If you got stuck, revisit the figure and try the fresh retry.

[Chapter and split contract](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-6-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Inspect the spread of observed training counts before deciding whether an unusual value is impossible.

**Check your understanding.** Is six prior contacts an invalid request because the training maximum was five?

**Try it.** Would you include eight unmeasured counts as zeros when plotting the distribution of observed contacts?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-6-3)

**You’re ready to continue when you can describe one variable using its distribution and a typical value** on the closing exercise and explain how you checked your answer.

**Next unit.** [6.4 · Bivariate and Multivariate Analysis](../04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause). There you will compare two variables without treating an association as proof of cause.

<!-- learning-navigation: start 6.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 7 of 10 in this chapter**
> 📍 Course step 99 of 579 · Current lesson 6.3
>
> **[Next → 6.4 Describe association without claiming its cause](../04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause)**
>
> [← Previous · 6.2.2 Match a data issue to a checked action](../02-understanding-data-types/02-issues-and-preprocessing.md#match-a-data-issue-to-a-checked-action)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-6-3)
> 🔎 [Open full-size figure](../../assets/figures/06-exploratory-data-analysis-eda/03-univariate-analysis/figures/6.3.png)

<!-- learning-navigation: end 6.3 bottom -->
