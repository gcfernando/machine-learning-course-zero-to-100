<!-- node-id: 4.4.2; role: section -->
# Compare training success with new cases

**By the end of this unit, you can design a check for whether a rule works on previously unseen customers.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [4 Machine Learning Fundamentals](../README.md#machine-learning-fundamentals) → [4.4 Core Concepts of Learning](README.md#separate-choosing-a-model-from-checking-it) → 4.4.2 Generalization

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule) · [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals)

**Build on the parent lesson.** [4.4 · Core Concepts of Learning](README.md#separate-choosing-a-model-from-checking-it) introduces how to assign distinct roles to the data used to choose and to judge a model.

**Before you start.** A feature is information available when predicting. A target is the answer the learner will later compare with the prediction. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Compare training success with new cases](#lesson-4-4-2-part-1) · [2. Work it out · Design a check for whether a rule works on previously unseen customers](#lesson-4-4-2-part-2) · [3. Model and app · How many out-of-fold predictions does each candidate make here?](#lesson-4-4-2-part-3) · [Practice and answers](#lesson-4-4-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 4.4.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 7 of 12 in this chapter**
> 📍 Course step 71 of 579 · Current lesson 4.4.2
>
> **[Next → 4.4.3 State the assumptions behind a successful learner](03-limits-and-principles.md#state-the-assumptions-behind-a-successful-learner)**
>
> [← Previous · 4.4.1 Name inputs, labels and the candidate family](01-formal-setup.md#name-inputs-labels-and-the-candidate-family)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-4-2)

<!-- learning-navigation: end 4.4.2 top -->

</details>

<a id="lesson-4-4-2-part-1"></a>

<p class="lesson-band"><strong>Section 4.4.2 / Steps 1–3 · Compare training success with new cases</strong></p>

<a id="lesson-4-4-2-step-1"></a>

## 1. Introduction: build intuition

A lookup table remembers each training call. Can a model remember examples perfectly and still fail on a new one?

Measure generalization with predictions on people absent from the fitting fold.

<a id="lesson-4-4-2-step-2"></a>

## 2. What it is and why it matters

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

Can a model remember examples perfectly and still fail on a new one? In this synthetic task, one, two and three items take two, four and six minutes. A memorizer stores those three exact pairs and guesses zero for any unfamiliar count. A fixed trend doubles the count. Both have zero error on the three recorded rows. On a previously hidden count of four, the known synthetic outcome is eight. The memorizer misses by eight and the trend matches it. The data generator defines this outcome; we declare the trend candidate before opening the new example.

**Generalization** is performance on new examples from the target setting. Training error measures the fitting sample. Test error estimates generalization for the test’s sampling conditions. A memorizer can **overfit**, following peculiarities in the fitting sample. A rigid rule can **underfit**, missing a meaningful relationship in both fitting and new data. **Capacity** describes how rich a model’s possible behaviors are. More capacity can help fit structure and can increase sensitivity to the fitting sample.

To understand the bias–variance picture, imagine repeating the entire collection and fitting procedure. For squared error at a fixed input, expected error decomposes into squared bias, variance of fitted predictions and noise variance, under the usual zero-mean noise setup. Bias compares the average fitted prediction with the true conditional mean. Variance measures how predictions change across fitting samples. Irreducible noise is variation in the outcome remaining after the available inputs are known. A single observed training/test gap cannot identify all three terms. The formula is specific to squared loss.

Modern over-parameterized models can exhibit **double descent** as capacity grows, with error rising near interpolation and falling again beyond it under some conditions. This behavior depends on data, optimization and model choice. It does not remove the need for a representative untouched test. Later model-training chapters revisit learning curves with repeated controlled runs.

**In the shared project.** A feature is information available when you make a prediction. A target is the later answer you want to predict. Training chooses a rule from examples; evaluation checks its predictions on other examples.

<a id="lesson-4-4-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use learned rules when past examples can inform future cases. Use a written rule directly for a fixed requirement such as rejecting negative counts.

Compare performance on new customers whenever the claim concerns future callers. A training score mainly describes fit.

<a id="lesson-4-4-2-part-2"></a>

<p class="lesson-band"><strong>Section 4.4.2 / Steps 4–5 · Work it out · Design a check for whether a rule works on previously unseen customers</strong></p>

<a id="lesson-4-4-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Both outcomes occur for the same two email features. A candidate that memorizes people can look stronger if their calls leak across folds.

![Each point gives one candidate’s held-out probability error](../../assets/figures/pre-call/candidate-errors.png)

*Each point gives one candidate’s held-out probability error.*

**Miniature example.**

![Training errors — both zero. New count 4 → true duration 8. Memory fallback 0 misses by 8; trend matches.](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-2.png)

 Read the top box first, then follow the arrows. Training errors — both zero. New count 4 → true duration 8. Memory fallback 0 misses by 8; trend matches. The boxes summarize the declared example; their size has no numerical scale.

<a id="lesson-4-4-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A lookup table remembers each training call. Use this case to design a check for whether a rule works on previously unseen customers.

**Worked reasoning.** Cover its IDs and offer a call from a new customer. Good recall of the original answers gives no answer to this new test.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 4.4.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 4 · <code>new_x</code> | <code>4</code> |
| Line 4 · <code>new_y</code> | <code>8</code> |
| Terminal · final line | <code>0</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-4-2.py) contains

```python
training = {1: 2, 2: 4, 3: 6}
print(sum(abs(y - training[x]) for x, y in training.items()))
print(sum(abs(y - 2*x) for x, y in training.items()))
new_x, new_y = 4, 8
print(abs(new_y - training.get(new_x, 0)))
print(abs(new_y - 2*new_x))
```

Run

```text
python 04-machine-learning-fundamentals/04-core-concepts/examples/4-4-2.py
```

Expected output

```text
0
0
8
0
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

<details markdown="1"><summary>Shared project comparison · candidates</summary>

**Hand check on the call records.** Partition the first 48 customers into three held-out groups of 16. In each round fit on 32 customers (64 calls), score the other 32 calls, and pool the 96 held-out predictions. Smaller mean squared probability error is better.

From the course folder run `python projects/pre-call/course_cases.py candidates`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (candidates)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    trial = run(["candidates"])["candidates"]
    print(trial["customers"], trial["folds"], trial["held_out_predictions_each"])
    for name, error in sorted(trial["brier"].items(), key=lambda item: item[1]):
        print(name, error)

</details>

<a id="lesson-4-4-2-part-3"></a>

<p class="lesson-band"><strong>Section 4.4.2 / Steps 6–7 · Model and app · How many out-of-fold predictions does each candidate make here?</strong></p>

<a id="lesson-4-4-2-step-6"></a>

## 6. Show how to apply the concept to a model

Ninety-six, one per earliest-cohort call. Each prediction comes from a fit excluding that customer.

In the training-only comparison, the three folds keep each customer together. Fit the imputer, scaler, encoder and candidate on the other two folds, then predict the held-out fold. [Scores for all nine fitted candidates](../../assets/figures/pre-call/candidate-errors.png)

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-4-4-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

A training accuracy alone cannot do this.

The client uses the one approved model version. Candidate predictions from the classroom comparison do not replace the live model or change the request schema.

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

<a id="quiz-4-4-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Keep the same training pairs and fixed candidate rules. Predict for a new count of five before opening its synthetic outcome of ten. Compare absolute errors and explain why zero training error did not decide between candidates. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-4-2.md) · [Fresh retry](practice/4-4-2.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)

<a id="lesson-4-4-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Measure generalization with predictions on people absent from the fitting fold. A training accuracy alone cannot do this.

**Check your understanding.** How many out-of-fold predictions does each candidate make here?

**Try it.** A rule memorizes call IDs and predicts every training outcome. How would you test its value for new customers?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-4-4-2)

**You’re ready to continue when you can design a check for whether a rule works on previously unseen customers** on the closing exercise and explain how you checked your answer.

**Next unit.** [4.4.3 · Fundamental Limits and Principles](03-limits-and-principles.md#state-the-assumptions-behind-a-successful-learner). There you will identify when a future request falls outside the evidence used for training.

<!-- learning-navigation: start 4.4.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 7 of 12 in this chapter**
> 📍 Course step 71 of 579 · Current lesson 4.4.2
>
> **[Next → 4.4.3 State the assumptions behind a successful learner](03-limits-and-principles.md#state-the-assumptions-behind-a-successful-learner)**
>
> [← Previous · 4.4.1 Name inputs, labels and the candidate family](01-formal-setup.md#name-inputs-labels-and-the-candidate-family)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-4-2)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-2.png)

<!-- learning-navigation: end 4.4.2 bottom -->
