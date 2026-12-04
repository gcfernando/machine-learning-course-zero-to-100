<!-- node-id: 4.3; role: topic -->
# Choose what form the prediction must take

**By the end of this unit, you can distinguish a predicted chance from the action taken at a cutoff.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [4 Machine Learning Fundamentals](../README.md#machine-learning-fundamentals) → 4.3 Supervised Task Types

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule) · [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals)

**Build on the parent lesson.** [4 · Machine Learning Fundamentals](../README.md#machine-learning-fundamentals) introduces how to compare a learned prediction rule against a simple baseline on fresh calls.

**Before you start.** A feature is information available when predicting. A target is the answer the learner will later compare with the prediction. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Choose what form the prediction must take](#lesson-4-3-part-1) · [2. Work it out · Distinguish a predicted chance from the action taken at a cutoff](#lesson-4-3-part-2) · [3. Model and app · What would disappear if the form displayed only “contact”?](#lesson-4-3-part-3) · [Practice and answers](#lesson-4-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 4.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 4 of 12 in this chapter**
> 📍 Course step 68 of 579 · Current lesson 4.3
>
> **[Next → 4.4 Separate choosing a model from checking it](../04-core-concepts/README.md#separate-choosing-a-model-from-checking-it)**
>
> [← Previous · 4.2 Match the learning setting to the available feedback](../02-learning-paradigms/README.md#match-the-learning-setting-to-the-available-feedback)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-3)

<!-- learning-navigation: end 4.3 top -->

</details>

<a id="lesson-4-3-part-1"></a>

<p class="lesson-band"><strong>Topic 4.3 / Steps 1–3 · Choose what form the prediction must take</strong></p>

<a id="lesson-4-3-step-1"></a>

## 1. Introduction: build intuition

Two operators see the same chance of 0.3. What exactly must your program output?

Match the output type to the user’s question.

<a id="lesson-4-3-step-2"></a>

## 2. What it is and why it matters

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

What exactly must your program output? A **regression** target is a numerical quantity such as tomorrow’s temperature or sale price. Its errors have units. Predicting 12 minutes when the actual duration is 15 misses by three minutes. A **classification** target chooses categories. Binary classification has two categories such as late/on time. Multiclass classification chooses one among several categories. Multilabel classification can attach several tags to the same record.

An **ordinal** target has an order, such as ratings one through five. A mistake from five to four may have a different consequence than five to one. Define the cost before treating class steps as equal. **Ranking** outputs an ordering, such as documents from most to least useful for a query. Its unit of evaluation is often a query and its candidate list. **Structured prediction** outputs related parts, such as a sequence of entity tags or one category per image pixel. Correctness depends on the structure and label contract.

Here a parcel record needs three outputs for different questions. Twelve minutes is a duration. The string “late” is one binary outcome. The pair fragile and refrigerated contains two independent tags. These target forms require distinct data and evaluation rules. Decide which fields are available when the prediction is made and when the answer can be observed.

**In the shared project.** A feature is information available when you make a prediction. A target is the later answer you want to predict. Training chooses a rule from examples; evaluation checks its predictions on other examples.

<a id="lesson-4-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use learned rules when past examples can inform future cases. Use a written rule directly for a fixed requirement such as rejecting negative counts.

Choose the output from the user’s decision: a probability for uncertainty, a category for a label and a separate rule for action.

<a id="lesson-4-3-part-2"></a>

<p class="lesson-band"><strong>Topic 4.3 / Steps 4–5 · Work it out · Distinguish a predicted chance from the action taken at a cutoff</strong></p>

<a id="lesson-4-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

An email after one prior contact led to two different outcomes in these rows. Probability can express that uncertainty.

**Miniature example.**

![Duration — error 3 minutes. Classification — late. Multilabel — fragile + refrigerated.](../../assets/figures/04-machine-learning-fundamentals/03-supervised-task-types/figures/4-3.png)

 Compare the three kinds of prediction. Duration — error 3 minutes. Classification — late. Multilabel — fragile + refrigerated. The boxes summarize the declared example; their size has no numerical scale.

<a id="lesson-4-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two operators see the same chance of 0.3. Use this case to distinguish a predicted chance from the action taken at a cutoff.

**Worked reasoning.** With cutoffs of 0.2 and 0.4 they can choose different actions while agreeing about the prediction.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 4.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>predicted_minutes</code> | <code>12</code> |
| Line 2 · <code>actual_minutes</code> | <code>15</code> |
| Terminal · final line | <code>[&#x27;fragile&#x27;, &#x27;refrigerated&#x27;]</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-3.py) contains

```python
predicted_minutes = 12
actual_minutes = 15
print(abs(actual_minutes - predicted_minutes))
print("late")
print(["fragile", "refrigerated"])
```

Run

```text
python 04-machine-learning-fundamentals/03-supervised-task-types/examples/4-3.py
```

Expected output

```text
3
late
['fragile', 'refrigerated']
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

<details markdown="1"><summary>Shared project comparison · probability</summary>

**Hand check on the call records.** For this input the model returns about 0.330067. Multiply by 100 for 33.0% at one decimal place. If the answer is zero its squared probability error is about 0.108944; if one it is about 0.448811.

From the course folder run `python projects/pre-call/course_cases.py probability`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (probability)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `p` = `0.330067`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    p = run(["probability"])["probability"]["p"]
    print(round(100 * p, 1), round((p - 0) ** 2, 4), round((p - 1) ** 2, 4))

</details>

<a id="lesson-4-3-part-3"></a>

<p class="lesson-band"><strong>Topic 4.3 / Steps 6–7 · Model and app · What would disappear if the form displayed only “contact”?</strong></p>

<a id="lesson-4-3-step-6"></a>

## 6. Show how to apply the concept to a model

The user would lose the estimated chance. Different probabilities can cross the same threshold.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-4-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

A probability gives a graded estimate and a threshold supplies an action.

The browser rounds only for display. The backend compares the unrounded probability to the saved cutoff before returning the action.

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

<a id="quiz-4-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> For a new order predict 9 minutes when the actual duration is 13. Calculate the absolute error with its unit. Explain whether selecting one service tier from economy/standard/express is multiclass or multilabel. Specify the target for ordering three search hits. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-3.md) · [Fresh retry](practice/4-3.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)

<a id="lesson-4-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Match the output type to the user’s question. A probability gives a graded estimate and a threshold supplies an action.

**Check your understanding.** What would disappear if the form displayed only “contact”?

**Try it.** The browser must display a chance and a contact recommendation. What two different outputs does that require?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-4-3)

**You’re ready to continue when you can distinguish a predicted chance from the action taken at a cutoff** on the closing exercise and explain how you checked your answer.

**Next unit.** [4.4 · Core Concepts of Learning](../04-core-concepts/README.md#separate-choosing-a-model-from-checking-it). There you will assign distinct roles to the data used to choose and to judge a model.

<!-- learning-navigation: start 4.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 4 of 12 in this chapter**
> 📍 Course step 68 of 579 · Current lesson 4.3
>
> **[Next → 4.4 Separate choosing a model from checking it](../04-core-concepts/README.md#separate-choosing-a-model-from-checking-it)**
>
> [← Previous · 4.2 Match the learning setting to the available feedback](../02-learning-paradigms/README.md#match-the-learning-setting-to-the-available-feedback)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-3)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/03-supervised-task-types/figures/4-3.png)

<!-- learning-navigation: end 4.3 bottom -->
