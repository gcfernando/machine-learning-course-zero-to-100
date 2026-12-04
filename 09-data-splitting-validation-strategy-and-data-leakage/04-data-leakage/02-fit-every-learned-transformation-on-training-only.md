<!-- node-id: 9.4.2; role: section -->
# Fit every learned transformation on training only

**By the end of this unit, you can verify that later records cannot change the preprocessing learned earlier.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [9 Data Splitting, Validation Strategy, and Data Leakage](../README.md#split-data-for-the-question-you-will-answer) → [9.4 Data Leakage](README.md#recognize-an-unfair-look-at-the-answer) → 9.4.2 Prevention

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [9.4 · Data Leakage](README.md#recognize-an-unfair-look-at-the-answer) introduces how to trace a suspiciously accurate input back to when and how it was created.

**Before you start.** A split assigns different records to learning and checking. A fold is one temporary grouping used during repeated fitting and evaluation. [Revisit 5.1.5 · Draw the Prediction and Label Timeline](../../05-problem-framing-and-data-collection/01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline).

<!-- unit-reading-map -->

**In this unit**

[1. Fit every learned transformation on training only](#lesson-9-4-2-part-1) · [2. Work it out · Verify that later records cannot change the preprocessing learned earlier](#lesson-9-4-2-part-2) · [3. Model and app · What would a median calculated from the final cohort reveal during model training?](#lesson-9-4-2-part-3) · [Practice and answers](#lesson-9-4-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 9.4.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 15 of 17 in this chapter**
> 📍 Course step 181 of 579 · Current lesson 9.4.2
>
> **[Next → 9.4.3 Reserve calibration, policy and final cohorts](03-reserve-calibration-policy-and-final-cohorts.md#reserve-calibration-policy-and-final-cohorts)**
>
> [← Previous · 9.4.1 Trace leakage through data and identities](01-trace-leakage-through-data-and-identities.md#trace-leakage-through-data-and-identities)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-4-2)

<!-- learning-navigation: end 9.4.2 top -->

</details>

<a id="lesson-9-4-2-part-1"></a>

<p class="lesson-band"><strong>Section 9.4.2 / Steps 1–3 · Fit every learned transformation on training only</strong></p>

<a id="lesson-9-4-2-step-1"></a>

## 1. Introduction: build intuition

Which median fills a blank evaluation value?

Learn every statistical transformation using training data alone and apply it unchanged to held-out inputs.

<a id="lesson-9-4-2-step-2"></a>

## 2. What it is and why it matters

Training values two and four give median three. An evaluation value of100 must not move that rule. A SimpleImputer fitted on training fills its blank with three. Fitting on all observed values would use four, which leaks evaluation inputs even without looking at labels.

Apply the same discipline to scaling, encoders, feature selection, resampling and model parameters in every fold. A pipeline fits preprocessing using only the rows passed to its fit method. It cannot repair an already contaminated source table or invalid split. Point-in-time features and group/time boundaries remain separate contracts. Save the fitted transformer and schema for serving.

**In the shared project.** A split assigns records to different jobs such as fitting and testing. Leakage occurs when evaluation or future information helps choose a rule that was supposed to be learned earlier.

<a id="lesson-9-4-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a split that mimics the intended future use. Random row splits can give a misleading answer when calls from one customer depend on each other.

Fit every learned transformation on training rows and apply it unchanged to validation.

<a id="lesson-9-4-2-part-2"></a>

<p class="lesson-band"><strong>Section 9.4.2 / Steps 4–5 · Work it out · Verify that later records cannot change the preprocessing learned earlier</strong></p>

<a id="lesson-9-4-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |

The first two count cells are empty. A recorded count of one appears on the third row.

![A blank and the fitted replacement give the same phone estimate](../../assets/figures/pre-call/phone-probes.png)

*A blank and the fitted replacement give the same phone estimate.*

**Miniature example.**

![Training2,4,blank. Fit median3. Evaluation100,blank. Apply ->100,3.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/figures/9.4.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-9-4-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Replace a final-test count with a very large number on paper. Use this case to verify that later records cannot change the preprocessing learned earlier.

**Worked reasoning.** If that changes your training median, the final row entered the fit and must be removed from it.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 9.4.2.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>training median [3.0]</code> |
| Terminal · final line | <code>INVALID all-data median [4.0]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.4.2.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/examples/9.4.2.py`.

```python
import numpy as np
from sklearn.impute import SimpleImputer
train = np.array([[2.],[4.],[np.nan]])
evaluation = np.array([[100.],[np.nan]])
imputer = SimpleImputer(strategy="median").fit(train)
print("training median", imputer.statistics_.tolist())
print(imputer.transform(evaluation).ravel().tolist())
contaminated = SimpleImputer(strategy="median").fit(np.vstack([train,evaluation]))
print("INVALID all-data median", contaminated.statistics_.tolist())
assert imputer.statistics_[0] == 3
```

Expected output

```text
training median [3.0]
[100.0, 3.0]
INVALID all-data median [4.0]
```

**Read the result.** The training median is 3. It replaces a missing evaluation value while the observed 100 stays 100. The all-data median of 4 reveals exactly how looking ahead changes a preprocessing parameter.

<details markdown="1"><summary>Shared project comparison · missing</summary>

**Hand check on the call records.** Count the known training inputs: 96 − 8 = 88. Sort those 88 and average the two middle entries, both 3. Replace an unknown count with that saved 3. Preserve a recorded zero as zero.

From the course folder run `python projects/pre-call/course_cases.py missing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (missing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `stored_replacement` = `3.0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from statistics import median
    known = [r["prior_contacts"] for r in train if r["prior_contacts"] is not None]
    print(len(known), median(known))

</details>

<a id="lesson-9-4-2-part-3"></a>

<p class="lesson-band"><strong>Section 9.4.2 / Steps 6–7 · Model and app · What would a median calculated from the final cohort reveal during model training?</strong></p>

<a id="lesson-9-4-2-step-6"></a>

## 6. Show how to apply the concept to a model

It exposes the future cohort’s feature distribution and changes how blanks are filled.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-9-4-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Learn every statistical transformation using training data alone and apply it unchanged to held-out inputs.

Leave the count empty in the form. It becomes JSON null and the backend substitutes the frozen training median. Typing zero deliberately tests a different request.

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

<a id="quiz-9-4-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change the evaluation100 to1000. Show the valid median and filled evaluation blank. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.4.2.md) · [Fresh retry](practice/9.4.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-9-4-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Learn every statistical transformation using training data alone and apply it unchanged to held-out inputs.

**Check your understanding.** What would a median calculated from the final cohort reveal during model training?

**Try it.** If the final cohort changes tomorrow, should the training median stored in today’s model change?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-9-4-2)

**You’re ready to continue when you can verify that later records cannot change the preprocessing learned earlier** on the closing exercise and explain how you checked your answer.

**Next unit.** [9.4.3 · Allocate Data for Selection and Final Evaluation](03-reserve-calibration-policy-and-final-cohorts.md#reserve-calibration-policy-and-final-cohorts). There you will separate choosing a probability mapping from choosing an action threshold.

<!-- learning-navigation: start 9.4.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 15 of 17 in this chapter**
> 📍 Course step 181 of 579 · Current lesson 9.4.2
>
> **[Next → 9.4.3 Reserve calibration, policy and final cohorts](03-reserve-calibration-policy-and-final-cohorts.md#reserve-calibration-policy-and-final-cohorts)**
>
> [← Previous · 9.4.1 Trace leakage through data and identities](01-trace-leakage-through-data-and-identities.md#trace-leakage-through-data-and-identities)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-4-2)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/figures/9.4.2.png)

<!-- learning-navigation: end 9.4.2 bottom -->
