<!-- node-id: 4.4; role: topic -->
# Separate choosing a model from checking it

**By the end of this unit, you can assign distinct roles to the data used to choose and to judge a model.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [4 Machine Learning Fundamentals](../README.md#machine-learning-fundamentals) → 4.4 Core Concepts of Learning

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 4.4.1 | Section | [Name inputs, labels and the candidate family](01-formal-setup.md#name-inputs-labels-and-the-candidate-family) |
| 4.4.2 | Section | [Compare training success with new cases](02-generalization.md#compare-training-success-with-new-cases) |
| 4.4.3 | Section | [State the assumptions behind a successful learner](03-limits-and-principles.md#state-the-assumptions-behind-a-successful-learner) |
| 4.4.4 | Section | [Compare fixed parameters with stored examples](04-parametric-and-non-parametric.md#compare-fixed-parameters-with-stored-examples) |
| 4.4.5 | Section | [Choose an action using expected loss](05-risk-and-decisions.md#choose-an-action-using-expected-loss) |

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule) · [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals)

**Build on the parent lesson.** [4 · Machine Learning Fundamentals](../README.md#machine-learning-fundamentals) introduces how to compare a learned prediction rule against a simple baseline on fresh calls.

**Before you start.** A feature is information available when predicting. A target is the answer the learner will later compare with the prediction. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Separate choosing a model from checking it](#lesson-4-4-part-1) · [2. Work it out · Assign distinct roles to the data used to choose and to judge a model](#lesson-4-4-part-2) · [3. Model and app · Which group may choose the action cutoff?](#lesson-4-4-part-3) · [Practice and answers](#lesson-4-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 4.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 5 of 12 in this chapter**
> 📍 Course step 69 of 579 · Current lesson 4.4
>
> **[Next → 4.4.1 Name inputs, labels and the candidate family](01-formal-setup.md#name-inputs-labels-and-the-candidate-family)**
>
> [← Previous · 4.3 Choose what form the prediction must take](../03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-4)

<!-- learning-navigation: end 4.4 top -->

</details>

<a id="lesson-4-4-part-1"></a>

<p class="lesson-band"><strong>Topic 4.4 / Steps 1–3 · Separate choosing a model from checking it</strong></p>

<a id="lesson-4-4-step-1"></a>

## 1. Introduction: build intuition

If you choose whichever rule wins on a set of calls, its winning score helped make your choice. What evidence belongs in a model choice?

Assign different jobs to training, calibration, policy selection and final checking before comparing candidates.

<a id="lesson-4-4-step-2"></a>

## 2. What it is and why it matters

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

What evidence belongs in a model choice? A model turns inputs into an output through a rule. The rule may contain fitted values called parameters. Training chooses those values from permitted examples. Validation compares choices during development. A final test estimates performance after the workflow and action policy have been fixed. A later change needs a fresh test for claims about the changed design.

Suppose we compare two constant guesses for earlier packing times 2, 4 and 6 minutes. Guessing four misses by 2, 0 and 2 minutes. Guessing six misses by 4, 2 and 0. Mean absolute error adds those distances and divides by three. Four therefore has training error 4/3 minutes. Six has error two minutes. Choose four before opening a later time of five minutes. Its later absolute error is one minute.

The candidate family is small and easy to explain. It may underfit real variation. Its training success alone says little about new times. Expanding the candidates after seeing a failure spends that evidence in development. More flexible models, different distributions and unequal action costs need the formal setup and risk lessons below. Use the same observation unit and prediction horizon across comparisons.

**In the shared project.** A feature is information available when you make a prediction. A target is the later answer you want to predict. Training chooses a rule from examples; evaluation checks its predictions on other examples.

<a id="lesson-4-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use learned rules when past examples can inform future cases. Use a written rule directly for a fixed requirement such as rejecting negative counts.

Separate candidate selection from evaluation whenever you compare alternatives. The data used to choose the winner are development data.

<a id="lesson-4-4-part-2"></a>

<p class="lesson-band"><strong>Topic 4.4 / Steps 4–5 · Work it out · Assign distinct roles to the data used to choose and to judge a model</strong></p>

<a id="lesson-4-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![Guess 4 — total error 4 over 3 rows. Guess 6 — total error 6 over 3 rows. Frozen guess 4 — later error 1 minute.](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4.png)

 Read the top box first, then follow the arrows. Guess 4 — total error 4 over 3 rows. Guess 6 — total error 6 over 3 rows. Frozen guess 4 — later error 1 minute. The boxes summarize the declared example; their size has no numerical scale.

<a id="lesson-4-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If you choose whichever rule wins on a set of calls, its winning score helped make your choice. Use this case to assign distinct roles to the data used to choose and to judge a model.

**Worked reasoning.** Reserve a fresh group for the final check.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 4.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>training</code> | <code>[2, 4, 6]</code> |
| Line 5 · <code>chosen</code> | <code>4</code> |
| Terminal · final line | <code>1</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-4.py) contains

```python
training = [2, 4, 6]
for guess in [4, 6]:
    errors = [abs(y - guess) for y in training]
    print(guess, sum(errors), len(errors))
chosen = 4
print(abs(5 - chosen))
```

Run

```text
python 04-machine-learning-fundamentals/04-core-concepts/examples/4-4.py
```

Expected output

```text
4 4 3
6 6 3
1
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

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

<a id="lesson-4-4-part-3"></a>

<p class="lesson-band"><strong>Topic 4.4 / Steps 6–7 · Model and app · Which group may choose the action cutoff?</strong></p>

<a id="lesson-4-4-step-6"></a>

## 6. Show how to apply the concept to a model

The third group. The fourth remains separate until the model and cutoff are fixed.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-4-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Assign different jobs to training, calibration, policy selection and final checking before comparing candidates.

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

<a id="quiz-4-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Compare guesses five and seven using training times 3,5,7. Freeze the lower-error guess, then check a later time of eight. Show total and mean training error and later error. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-4.md) · [Fresh retry](practice/4-4.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)

## Sections

- [4.4.1 — Name inputs, labels and the candidate family](01-formal-setup.md)
- [4.4.2 — Compare training success with new cases](02-generalization.md)
- [4.4.3 — State the assumptions behind a successful learner](03-limits-and-principles.md)
- [4.4.4 — Compare fixed parameters with stored examples](04-parametric-and-non-parametric.md)
- [4.4.5 — Choose an action using expected loss](05-risk-and-decisions.md)

<a id="lesson-4-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Assign different jobs to training, calibration, policy selection and final checking before comparing candidates.

**Check your understanding.** Which group may choose the action cutoff?

**Try it.** Two candidates have already been compared on a validation cohort. Which observations should supply the final performance figure?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-4-4)

**You’re ready to continue when you can assign distinct roles to the data used to choose and to judge a model** on the closing exercise and explain how you checked your answer.

**Next unit.** [4.4.1 · Formal Setup](01-formal-setup.md#name-inputs-labels-and-the-candidate-family). There you will identify the input, target and family of rules in one prediction problem.

<!-- learning-navigation: start 4.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 5 of 12 in this chapter**
> 📍 Course step 69 of 579 · Current lesson 4.4
>
> **[Next → 4.4.1 Name inputs, labels and the candidate family](01-formal-setup.md#name-inputs-labels-and-the-candidate-family)**
>
> [← Previous · 4.3 Choose what form the prediction must take](../03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-4)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4.png)

<!-- learning-navigation: end 4.4 bottom -->
