<!-- node-id: 4.5; role: topic -->
# Put the evaluation boundary into the workflow

**By the end of this unit, you can keep model selection separate from final evaluation throughout a project.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [4 Machine Learning Fundamentals](../README.md#machine-learning-fundamentals) → 4.5 The Machine Learning Lifecycle

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 4.5.1 | Section | [Write a decision brief before fitting](01-decide-if-ml-is-needed.md#write-a-decision-brief-before-fitting) |

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule) · [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals)

**Build on the parent lesson.** [4 · Machine Learning Fundamentals](../README.md#machine-learning-fundamentals) introduces how to compare a learned prediction rule against a simple baseline on fresh calls.

**Before you start.** A feature is information available when predicting. A target is the answer the learner will later compare with the prediction. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Put the evaluation boundary into the workflow](#lesson-4-5-part-1) · [2. Work it out · Keep model selection separate from final evaluation throughout a project](#lesson-4-5-part-2) · [3. Model and app · Which tempting shortcut would make the model impossible to use before a call?](#lesson-4-5-part-3) · [Practice and answers](#lesson-4-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 4.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 11 of 12 in this chapter**
> 📍 Course step 75 of 579 · Current lesson 4.5
>
> **[Next → 4.5.1 Write a decision brief before fitting](01-decide-if-ml-is-needed.md#write-a-decision-brief-before-fitting)**
>
> [← Previous · 4.4.5 Choose an action using expected loss](../04-core-concepts/05-risk-and-decisions.md#choose-an-action-using-expected-loss)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-5)

<!-- learning-navigation: end 4.5 top -->

</details>

<a id="lesson-4-5-part-1"></a>

<p class="lesson-band"><strong>Topic 4.5 / Steps 1–3 · Put the evaluation boundary into the workflow</strong></p>

<a id="lesson-4-5-step-1"></a>

## 1. Introduction: build intuition

If a final-test score persuaded you to change the inputs, the test has influenced the new model. Which steps may inspect final-test outcomes?

Write a timeline that allows only observations available at the moment of prediction.

<a id="lesson-4-5-step-2"></a>

## 2. What it is and why it matters

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

Which steps may inspect final-test outcomes? Begin with a measurable project goal, collect records under a documented contract, and define the observation unit, prediction cutoff, label horizon and label delay. Perform predeclared schema, identifier and unit checks before forming a split that matches deployment. Freeze group and time boundaries before decision-driving exploration. A random row split can mix dependent customers or future information.

Use a tiny cleaning example. Training counts are two and six, while a later order has a blank count. The training-only replacement is four, the midpoint between two and six. Freeze it and apply it to the later row. Fitting a replacement after looking at later values would mix development with evaluation.

| Stage | What to keep and check |
|---|---|
| Problem definition | Decision, task, metric, action constraints and simple baseline. |
| Data collection | Source, rights, metadata, times and known limits. |
| Integrity and partitioning | Schema, units, identities and declared group/time split. |
| Development EDA | Inspect distributions and quality using permitted development records. |
| Cleaning | Fit imputers and encoders only in the fitting partition of each fold. |
| Feature engineering | Derive permitted features and fit selection within that same boundary. |
| Model development | Compare baseline/candidates, tune parameters and validate without final-test choices. |
| Final evaluation | Freeze the workflow, open final outcomes once and report metrics/uncertainty. |
| Deployment | Package versioned artifacts, validate requests and define recovery. |
| Monitoring | Check data quality, outcome coverage, utility and incidents with named ownership. |

Predeclared stratified sampling may use labels for allocation. That does not grant permission to inspect held-out outcomes to tune the workflow. Deterministic format checks have a different role from learned transformations. Keep learned scaling, imputation, feature selection, resampling, fitting, calibration and threshold choice on their permitted cohorts. Monitoring can lead back to problem framing or collection. A changed design needs fresh evaluation. CRISP-DM and Microsoft TDSP provide related ways to organize iterative work; this chapter's boundary contract determines what information each step may use.

**In the shared project.** A feature is information available when you make a prediction. A target is the later answer you want to predict. Training chooses a rule from examples; evaluation checks its predictions on other examples.

<a id="lesson-4-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use learned rules when past examples can inform future cases. Use a written rule directly for a fixed requirement such as rejecting negative counts.

Draw the final evaluation boundary before exploring features, tuning parameters or choosing thresholds.

<a id="lesson-4-5-part-2"></a>

<p class="lesson-band"><strong>Topic 4.5 / Steps 4–5 · Work it out · Keep model selection separate from final evaluation throughout a project</strong></p>

<a id="lesson-4-5-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

**Miniature example.**

![Training 2 and 6 → saved replacement 4. Later blank and 100 → 4 and 100. Final outcomes stay outside workflow choices.](../../assets/figures/04-machine-learning-fundamentals/05-lifecycle/figures/4-5.png)

 Read the top box first, then follow the arrows. Training 2 and 6 → saved replacement 4. Later blank and 100 → 4 and 100. Final outcomes stay outside workflow choices. The boxes summarize the declared example; their size has no numerical scale.

<a id="lesson-4-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If a final-test score persuaded you to change the inputs, the test has influenced the new model. Use this case to keep model selection separate from final evaluation throughout a project.

**Worked reasoning.** A fresh unused evaluation is needed for an independent result.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 4.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>training</code> | <code>[2, 6]</code> |
| Line 2 · <code>saved_replacement</code> | <code>4</code> |
| Line 5 · <code>cleaned</code> | <code>[4, 100]</code> |
| Terminal · final line | <code>4.0</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-5.py) contains

```python
training = [2, 6]
saved_replacement = sum(training) / len(training)
print(saved_replacement)
later = [None, 100]
cleaned = [saved_replacement if x is None else x for x in later]
print(cleaned)
print(saved_replacement)
```

Run

```text
python 04-machine-learning-fundamentals/05-lifecycle/examples/4-5.py
```

Expected output

```text
4.0
[4.0, 100]
4.0
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

<details markdown="1"><summary>Shared project comparison · timing</summary>

**Hand check on the call records.** Start at January 1. Its seven-day outcome is recorded on January 11. At prediction time pass only earlier contact count and planned channel, then join the eventual answer using the event ID.

From the course folder run `python projects/pre-call/course_cases.py timing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `outcome_available_after_days` = `10`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from datetime import datetime
    row = train[0]
    start = datetime.fromisoformat(row["prediction_time_utc"])
    available = datetime.fromisoformat(row["label_available_at_utc"])
    print((available - start).days)

</details>

<a id="lesson-4-5-part-3"></a>

<p class="lesson-band"><strong>Topic 4.5 / Steps 6–7 · Model and app · Which tempting shortcut would make the model impossible to use before a call?</strong></p>

<a id="lesson-4-5-step-6"></a>

## 6. Show how to apply the concept to a model

Using eventual duration. The browser cannot supply it truthfully before the call starts.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-4-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Write a timeline that allows only observations available at the moment of prediction.

Submit the request before contact begins. The browser has no field for eventual duration or subscription, and the backend rejects extra fields.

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

<a id="quiz-4-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Fit a replacement from training counts four and eight. Apply it to later [None,50]. Record the saved value before and after. Name two operations that must stay inside the fitting fold. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-5.md) · [Fresh retry](practice/4-5.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)

## Sections

- [4.5.1 — Write a decision brief before fitting](01-decide-if-ml-is-needed.md)

<a id="lesson-4-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Write a timeline that allows only observations available at the moment of prediction.

**Check your understanding.** Which tempting shortcut would make the model impossible to use before a call?

**Try it.** An analyst looks at the final cohort to decide which input to drop. Which workflow boundary did they cross?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-4-5)

**You’re ready to continue when you can keep model selection separate from final evaluation throughout a project** on the closing exercise and explain how you checked your answer.

**Next unit.** [4.5.1 · Decide Whether ML Is Needed](01-decide-if-ml-is-needed.md#write-a-decision-brief-before-fitting). There you will write a decision brief identifying who acts, when they act and what outcome matters.

<!-- learning-navigation: start 4.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 11 of 12 in this chapter**
> 📍 Course step 75 of 579 · Current lesson 4.5
>
> **[Next → 4.5.1 Write a decision brief before fitting](01-decide-if-ml-is-needed.md#write-a-decision-brief-before-fitting)**
>
> [← Previous · 4.4.5 Choose an action using expected loss](../04-core-concepts/05-risk-and-decisions.md#choose-an-action-using-expected-loss)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-5)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/05-lifecycle/figures/4-5.png)

<!-- learning-navigation: end 4.5 bottom -->
