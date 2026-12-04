<!-- node-id: 6.4; role: topic -->
# Describe association without claiming its cause

**By the end of this unit, you can compare two variables without treating an association as proof of cause.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [6 Exploratory Data Analysis (EDA)](../README.md#exploratory-data-analysis) → 6.4 Bivariate and Multivariate Analysis

**Before you begin.** [1.2.2 · Filter a DataFrame and preserve row identity](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/02-pandas-and-polars.md#select-rows-from-a-named-table) · [5.1.1 · Understand the use case and its baseline](../../05-problem-framing-and-data-collection/01-problem-definition/01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline) · [9.1 · Give every split a declared job](../../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md#give-every-split-a-declared-job)

**Build on the parent lesson.** [6 · Exploratory Data Analysis (EDA)](../README.md#exploratory-data-analysis) introduces how to use a small exploratory summary to ask a specific question about the calls.

**Before you start.** Exploring a dataset means counting, comparing or drawing its observed values before choosing a model. Keep the identity of each original row. [Revisit 5.1.2 · Framing the ML Task](../../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Describe association without claiming its cause](#lesson-6-4-part-1) · [2. Work it out · Compare two variables without treating an association as proof of cause](#lesson-6-4-part-2) · [3. Model and app · Does the higher observed email rate prove that sending email improves subscriptions?](#lesson-6-4-part-3) · [Practice and answers](#lesson-6-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 6.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 8 of 10 in this chapter**
> 📍 Course step 100 of 579 · Current lesson 6.4
>
> **[Next → 6.5 Respect order, space and representation](../05-specialized-eda/README.md#respect-order-space-and-representation)**
>
> [← Previous · 6.3 Inspect one distribution at a time](../03-univariate-analysis/README.md#inspect-one-distribution-at-a-time)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-6-4)

<!-- learning-navigation: end 6.4 top -->

</details>

<a id="lesson-6-4-part-1"></a>

<p class="lesson-band"><strong>Topic 6.4 / Steps 1–3 · Describe association without claiming its cause</strong></p>

<a id="lesson-6-4-step-1"></a>

## 1. Introduction: build intuition

Two channels have different observed subscription rates. Do more parcels cause later arrival?

Compare conditional rates before investigating explanations, then examine how the records were generated.

<a id="lesson-6-4-step-2"></a>

## 2. What it is and why it matters

A scatter plot shows observed co-occurrence. It cannot isolate traffic, distance or dispatch decisions.

Place items on the horizontal axis and route length on the vertical axis. Each mark is one training order with both measurements. The blank distance excludes one row from this plot, so the plotted denominator is eleven. Pearson correlation measures linear association; Spearman compares ranks and can reveal a monotonic pattern. A point-biserial correlation compares a numerical variable and a binary indicator and equals Pearson on the zero/one coding.

**In the shared project.** Exploring data means inspecting examples, counts, distributions and relationships before drawing conclusions. A distribution tells you which values occur and how often.

<a id="lesson-6-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use exploration to discover questions on development data. Use a fresh evaluation group to check claims chosen through exploration.

Use association to generate hypotheses. Strong evidence about a cause requires an appropriate design and comparison.

<a id="lesson-6-4-part-2"></a>

<p class="lesson-band"><strong>Topic 6.4 / Steps 4–5 · Work it out · Compare two variables without treating an association as proof of cause</strong></p>

<a id="lesson-6-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Filtering to email leaves two events here, with different outcomes. Filtering to subscriptions leaves one phone and one email event.

**Miniature example.**

![Describe association without claiming its cause. Cramer's V measures association between categories, using a contingency table; sparse tables make inferred significance unstable.](../../assets/figures/06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/figures/6.4.png)

Cramer's V measures association between categories, using a contingency table; sparse tables make inferred significance unstable. Cross-tabulate channel and late to count every combination. Stacked bars can show totals or proportions, so label the denominator. Pair plots repeat scatter plots across numerical pairs. Grouped boxes or violins compare numerical distributions by category; violin widths are estimated densities. Multicollinearity means predictors have redundant linear information. For a predictor's variance inflation factor, fit it from the other predictors and calculate 1/(1-R-squared). Exact redundancy makes the denominator zero. Inspect a duplicated items-times-two feature as an example and remove the duplicate by design. Correlations and VIF describe this training data and depend on chosen predictors.

<a id="lesson-6-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two channels have different observed subscription rates. Use this case to compare two variables without treating an association as proof of cause.

**Worked reasoning.** Compare their group sizes and earlier-contact histories before attributing the difference to channel.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 6.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 17 · <code>chi2</code> | <code>6</code> |
| Line 18 · <code>v</code> | <code>0.707107</code> |
| Terminal · final line | <code>Cramer V 0.707</code> |

</details>

**Run the miniature calculation.**

## Run the matching profile

From the course folder, run `python 06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/examples/6.4.py`. The [complete script](examples/6.4.py) imports the shared training loader, asserts the permitted rows and saves the displayed figure. The central calculation is

```python
from pathlib import Path
import sys
sys.path.insert(0,str(Path("06-exploratory-data-analysis-eda").resolve()))
from eda import training, wilson
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
data=training()
from scipy.stats import pearsonr,spearmanr,pointbiserialr,chi2_contingency
import numpy as np
paired=data[["items","distance_km","late"]].dropna()
print("paired rows",len(paired))
print("Pearson",round(pearsonr(paired["items"],paired.distance_km).statistic,3))
print("Spearman",round(spearmanr(paired["items"],paired.distance_km).statistic,3))
print("point biserial",round(pointbiserialr(paired.late,paired["items"]).statistic,3))
table=__import__("pandas").crosstab(data.channel,data.late)
chi2=chi2_contingency(table,correction=False).statistic
v=np.sqrt(chi2/(table.to_numpy().sum()*min(table.shape[0]-1,table.shape[1]-1)))
print("Cramer V",round(v,3))
fig,axes=plt.subplots(1,2,figsize=(8,3),layout="constrained")
axes[0].scatter(paired["items"],paired.distance_km,marker="x",color="#18363c")
axes[0].set(xlabel="Items",ylabel="Distance (km)",title="Eleven complete pairs")
corr=paired.corr()
image=axes[1].imshow(corr,vmin=-1,vmax=1,cmap="coolwarm")
for row in range(3):
    for col in range(3):
        axes[1].text(col,row,f"{corr.iloc[row,col]:.2f}",ha="center",va="center",color="black")
axes[1].set(xticks=range(3),yticks=range(3),xticklabels=corr.columns,yticklabels=corr.columns,title="Pearson correlations")
fig.colorbar(image,ax=axes[1],label="Correlation")
```

Expected output

```text
paired rows 11
Pearson 0.729
Spearman 0.991
point biserial 0.496
Cramer V 0.707
```

The loader reads only data/train.csv. Square brackets select named fields, a dot selects a library method, and parentheses supply its inputs. Read each displayed count with its stated denominator. If the file cannot be found, return to the folder containing the course README and rerun the documented command. A missing import means the selected interpreter needs the [chapter requirements](../requirements.txt). Install them using `python -m pip install -r 06-exploratory-data-analysis-eda/requirements.txt`.

<details markdown="1"><summary>Shared project comparison · conditional</summary>

**Hand check on the call records.** In the entire training group, 15 of 48 emails led to a subscription. The fraction is 15/48 = 0.3125. Among all 28 subscriptions, the fraction from email is 15/28 ≈ 0.536.

From the course folder run `python projects/pre-call/course_cases.py conditional`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (conditional)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `positive_given_email` = `0.3125`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    email = [r for r in train if r["channel"] == "email"]
    positive = [r for r in train if r["subscribed_within_7d"] == 1]
    both = sum(r["subscribed_within_7d"] for r in email)
    print(both / len(email), both / len(positive))

</details>

<a id="lesson-6-4-part-3"></a>

<p class="lesson-band"><strong>Topic 6.4 / Steps 6–7 · Model and app · Does the higher observed email rate prove that sending email improves subscriptions?</strong></p>

<a id="lesson-6-4-step-6"></a>

## 6. Show how to apply the concept to a model

The artificial generator assigns channel and outcome by index-based rules. The two rates describe associations only.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-6-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Compare conditional rates before investigating explanations, then examine how the records were generated.

Selecting email changes a model input. The answer is the estimate for this count and channel, not the fraction of subscribers who happened to use email.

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

<a id="quiz-6-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> For x=[1,2,3,4] and y=[2,4,6,8], compute both Pearson and Spearman using SciPy. Explain the effect of adding a second predictor equal to 2*x. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Start with a small table on paper. Keep every input row visible and write the unit beside each count.
</details>

[Worked answer](solutions/6.4.md) · [Fresh retry](practice/6.4.md)

You are ready when your output matches your hand calculation and your explanation respects the split and observation unit. If you got stuck, revisit the figure and try the fresh retry.

[Chapter and split contract](../README.md) · [Course home](../../README.md) · [Sources](../sources.md)

<a id="lesson-6-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Compare conditional rates before investigating explanations, then examine how the records were generated.

**Check your understanding.** Does the higher observed email rate prove that sending email improves subscriptions?

**Try it.** Phone and email have different observed subscription rates. Give one reason that difference could arise without a channel effect.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-6-4)

**You’re ready to continue when you can compare two variables without treating an association as proof of cause** on the closing exercise and explain how you checked your answer.

**Next unit.** [6.5 · Specialized EDA](../05-specialized-eda/README.md#respect-order-space-and-representation). There you will choose an exploratory view that respects time or another structure in the data.

<!-- learning-navigation: start 6.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 8 of 10 in this chapter**
> 📍 Course step 100 of 579 · Current lesson 6.4
>
> **[Next → 6.5 Respect order, space and representation](../05-specialized-eda/README.md#respect-order-space-and-representation)**
>
> [← Previous · 6.3 Inspect one distribution at a time](../03-univariate-analysis/README.md#inspect-one-distribution-at-a-time)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-6-4)
> 🔎 [Open full-size figure](../../assets/figures/06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/figures/6.4.png)

<!-- learning-navigation: end 6.4 bottom -->
