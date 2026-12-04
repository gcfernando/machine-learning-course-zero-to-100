<!-- node-id: 6.1.1; role: section -->
# Profile a permitted fitting cohort

**By the end of this unit, you can profile development rows without using the final group to make choices.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [6 Exploratory Data Analysis (EDA)](../README.md#exploratory-data-analysis) → [6.1 Goals of EDA](README.md#ask-questions-of-the-training-records) → 6.1.1 Profile Development Data

**Before you begin.** [1.2.2 · Filter a DataFrame and preserve row identity](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/02-pandas-and-polars.md#select-rows-from-a-named-table) · [5.1.1 · Understand the use case and its baseline](../../05-problem-framing-and-data-collection/01-problem-definition/01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline) · [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job)

**Build on the parent lesson.** [6.1 · Goals of EDA](README.md#ask-questions-of-the-training-records) introduces how to use an observation from a development table to plan a follow-up check.

**Before you start.** Exploring a dataset means counting, comparing or drawing its observed values before choosing a model. Keep the identity of each original row. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Profile a permitted fitting cohort](#lesson-6-1-1-part-1) · [2. Work it out · Profile development rows without using the final group to make choices](#lesson-6-1-1-part-2) · [3. Model and app · Why avoid inspecting final outcomes when choosing an exploratory feature?](#lesson-6-1-1-part-3) · [Practice and answers](#lesson-6-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 6.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 3 of 10 in this chapter**
> 📍 Course step 95 of 579 · Current lesson 6.1.1
>
> **[Next → 6.2 Give each field a meaning before converting it](../02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it)**
>
> [← Previous · 6.1 Ask questions of the training records](README.md#ask-questions-of-the-training-records)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-6-1-1)

<!-- learning-navigation: end 6.1.1 top -->

</details>

<a id="lesson-6-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 6.1.1 / Steps 1–3 · Profile a permitted fitting cohort</strong></p>

<a id="lesson-6-1-1-step-1"></a>

## 1. Introduction: build intuition

Which table should suggest a new cleaning rule?

Freeze which rows may inform exploration before looking for useful patterns.

<a id="lesson-6-1-1-step-2"></a>

## 2. What it is and why it matters

Start with counts and a declared split. Both groups here contain six training orders.

Count the late orders in each channel. Web has zero late orders out of six and phone has four out of six. Divide by six to get observed rates zero and about 0.667. A small sample leaves considerable uncertainty. The bars below add approximate 95% Wilson intervals under an independent Bernoulli sampling model. The real process may have group or time dependence, which would require a different uncertainty method.

**In the shared project.** Exploring data means inspecting examples, counts, distributions and relationships before drawing conclusions. A distribution tells you which values occur and how often.

<a id="lesson-6-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use exploration to discover questions on development data. Use a fresh evaluation group to check claims chosen through exploration.

Declare the fitting cutoff and customer groups before calculating a profile that will inform preprocessing.

<a id="lesson-6-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 6.1.1 / Steps 4–5 · Work it out · Profile development rows without using the final group to make choices</strong></p>

<a id="lesson-6-1-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![Profile a permitted fitting cohort. Intervals describe the assumed sampling procedure.](../../assets/figures/06-exploratory-data-analysis-eda/01-goals-of-eda/figures/6.1.1.png)

Intervals describe the assumed sampling procedure. They do not assign a probability that one observed order will be late. Channel and other features can be related, so association alone does not establish a causal channel effect. The synthetic rows deliberately place all late events in one channel. Keep the decision in the notebook's decision log as a hypothesis. Confirm which fields exist at submission before using them. Customer disjointness and label maturity are split integrity checks. Choosing a feature after viewing labels is a model decision and belongs inside development.

<a id="lesson-6-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Which table should suggest a new cleaning rule?

**Worked reasoning.** Inspect the development records, record the rule, and leave the final group for its independent check.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 6.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 12 · <code>intervals</code> | <code>[[0.299988, 0.903231], [0, 0.390343]]</code> |
| Terminal · final line | <code>Wilson95 [[0.3, 0.903], [0.0, 0.39]]</code> |

</details>

**Run the miniature calculation.**

## Run the matching profile

From the course folder, run `python 06-exploratory-data-analysis-eda/01-goals-of-eda/examples/6.1.1.py`. The [complete script](examples/6.1.1.py) imports the shared training loader, asserts the permitted rows and saves the displayed figure. The central calculation is

```python
from pathlib import Path
import sys
sys.path.insert(0,str(Path("06-exploratory-data-analysis-eda").resolve()))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
data=training()
groups=data.groupby("channel",sort=True).late.agg(["sum","count"])
print(groups.to_dict("index"))
rates=groups["sum"]/groups["count"]
intervals=[wilson(int(row["sum"]),int(row["count"])) for _,row in groups.iterrows()]
print("Wilson95",[[round(x,3) for x in pair] for pair in intervals])
fig,ax=plt.subplots(figsize=(6,3),layout="constrained")
ax.bar(groups.index,rates,color="#42777c")
ax.errorbar(range(2),rates,yerr=[[p-lo for p,(lo,hi) in zip(rates,intervals)],[hi-p for p,(lo,hi) in zip(rates,intervals)]],fmt="none",ecolor="black",capsize=5)
ax.set(ylabel="Late orders / observed training orders",ylim=(0,1),title="Two small channel groups")
```

Expected output

```text
{'phone': {'sum': 4, 'count': 6}, 'web': {'sum': 0, 'count': 6}}
Wilson95 [[0.3, 0.903], [0.0, 0.39]]
```

The loader reads only data/train.csv. Square brackets select named fields, a dot selects a library method, and parentheses supply its inputs. Read each displayed count with its stated denominator. If the file cannot be found, return to the folder containing the course README and rerun the documented command. A missing import means the selected interpreter needs the [chapter requirements](../requirements.txt). Install them using `python -m pip install -r 06-exploratory-data-analysis-eda/requirements.txt`.

<details markdown="1"><summary>Shared project comparison · split</summary>

**Hand check on the call records.** Keep each customer's events together. Compare the latest training label, January 27, with the first calibration call, February 5. All 96 training answers are available before calibration begins.

From the course folder run `python projects/pre-call/course_cases.py split`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (split)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `sizes` = `[96, 96, 96, 96]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    split = run(["split"])["split"]
    print(list(zip(split["roles"], split["sizes"])))
    print(split["last_earliest_cohort_label"] < split["first_calibration_prediction"])

</details>

<a id="lesson-6-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 6.1.1 / Steps 6–7 · Model and app · Why avoid inspecting final outcomes when choosing an exploratory feature?</strong></p>

<a id="lesson-6-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

A choice guided by those outcomes consumes the independence needed for the final estimate.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-6-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Freeze which rows may inform exploration before looking for useful patterns.

The server loads parameters learned earlier. A new prediction request belongs to none of the fitting or calibration jobs and cannot update their constants.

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

<a id="quiz-6-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use a fresh comparison with one late order in four web orders and two in four phone orders. Compute both rates and Wilson intervals using the helper. Explain why eight orders alone do not identify a causal effect. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with a small table on paper. Keep every input row visible and write the unit beside each count.
</details>

[Worked answer](solutions/6.1.1.md) · [Fresh retry](practice/6.1.1.md)

You are ready when your output matches your hand calculation and your explanation respects the split and observation unit. If you got stuck, revisit the figure and try the fresh retry.

[Chapter and split contract](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-6-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Freeze which rows may inform exploration before looking for useful patterns.

**Check your understanding.** Why avoid inspecting final outcomes when choosing an exploratory feature?

**Try it.** Why would using the final 96 calls to choose a missing-value rule invalidate a fitting-only profile?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-6-1-1)

**You’re ready to continue when you can profile development rows without using the final group to make choices** on the closing exercise and explain how you checked your answer.

**Next unit.** [6.2 · Understanding Data Types](../02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it). There you will choose an operation that respects what a column means.

<!-- learning-navigation: start 6.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 3 of 10 in this chapter**
> 📍 Course step 95 of 579 · Current lesson 6.1.1
>
> **[Next → 6.2 Give each field a meaning before converting it](../02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it)**
>
> [← Previous · 6.1 Ask questions of the training records](README.md#ask-questions-of-the-training-records)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-6-1-1)
> 🔎 [Open full-size figure](../../assets/figures/06-exploratory-data-analysis-eda/01-goals-of-eda/figures/6.1.1.png)

<!-- learning-navigation: end 6.1.1 bottom -->
