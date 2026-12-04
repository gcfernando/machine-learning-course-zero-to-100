<!-- node-id: 4.4.4; role: section -->
# Compare fixed parameters with stored examples

**By the end of this unit, you can distinguish a fixed set of learned coefficients from a method that stores examples.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [4 Machine Learning Fundamentals](../README.md#machine-learning-fundamentals) → [4.4 Core Concepts of Learning](README.md#separate-choosing-a-model-from-checking-it) → 4.4.4 Parametric vs. Non-Parametric Models

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule) · [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals)

**Build on the parent lesson.** [4.4 · Core Concepts of Learning](README.md#separate-choosing-a-model-from-checking-it) introduces how to assign distinct roles to the data used to choose and to judge a model.

**Before you start.** A feature is information available when predicting. A target is the answer the learner will later compare with the prediction. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Compare fixed parameters with stored examples](#lesson-4-4-4-part-1) · [2. Work it out · Distinguish a fixed set of learned coefficients from a method that stores examples](#lesson-4-4-4-part-2) · [3. Model and app · Why does a neighbor model care about a change of count scale?](#lesson-4-4-4-part-3) · [Practice and answers](#lesson-4-4-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 4.4.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 9 of 12 in this chapter**
> 📍 Course step 73 of 579 · Current lesson 4.4.4
>
> **[Next → 4.4.5 Choose an action using expected loss](05-risk-and-decisions.md#choose-an-action-using-expected-loss)**
>
> [← Previous · 4.4.3 State the assumptions behind a successful learner](03-limits-and-principles.md#state-the-assumptions-behind-a-successful-learner)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-4-4)

<!-- learning-navigation: end 4.4.4 top -->

</details>

<a id="lesson-4-4-4-part-1"></a>

<p class="lesson-band"><strong>Section 4.4.4 / Steps 1–3 · Compare fixed parameters with stored examples</strong></p>

<a id="lesson-4-4-4-step-1"></a>

## 1. Introduction: build intuition

Imagine closing the training table after fitting. What grows when more fitting data arrives?

Compare a stored-neighbor rule with a compact fitted equation on the same customer folds.

<a id="lesson-4-4-4-step-2"></a>

## 2. What it is and why it matters

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

What grows when more fitting data arrives? A **parametric** family has a fixed number of fitted parameters once its representation is fixed. A straight line has an intercept and slope whether fitted on ten rows or ten thousand. A **non-parametric** method can increase its effective complexity with data. A nearest-neighbor method stores fitting examples, a tree can grow additional leaves and a kernel method can use additional data-dependent basis functions. Software settings can constrain their growth. Non-parametric does not mean assumption-free.

Our line predicts two minutes per item with zero setup. A nearest-neighbor predictor stores (1,2), (3,6) and (7,14), where each pair is items and minutes. For query four it selects the closest recorded input, three, and returns six. The line returns eight. They make different assumptions about how answers vary between observed inputs. A tied neighbor needs a declared tie rule. The code chooses the smaller input when distances tie. The example uses fixed synthetic parameters to inspect the representations, not to compare real-world quality.

A **discriminative** probability model describes the answer conditional on the input, written P(y given x), or directly fits a decision boundary. A **generative** model describes a joint distribution P(x,y), or the input distribution P(x). For classification, a generative model may combine class frequencies and within-class input probabilities to obtain P(y given x). The ability to generate text or images is a related application, while “generative classifier” specifically describes the probability factorization. Generative and parametric are separate distinctions.

For a tiny Bayes calculation, suppose the prior late probability is 0.25, the chance of a red tag among late orders is 0.8, and among on-time orders it is 0.2. The joint late-and-red mass is 0.20. On-time-and-red mass is 0.15. Among red tags the late probability is 0.20 divided by 0.35, about 0.571. These probabilities are declared fixture values, and actual estimates need representative data.

**In the shared project.** A feature is information available when you make a prediction. A target is the later answer you want to predict. Training chooses a rule from examples; evaluation checks its predictions on other examples.

<a id="lesson-4-4-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use learned rules when past examples can inform future cases. Use a written rule directly for a fixed requirement such as rejecting negative counts.

Use stored neighbors when example-based similarity is meaningful. A compact parameter model is easier to serve when storing reference records is unsuitable.

<a id="lesson-4-4-4-part-2"></a>

<p class="lesson-band"><strong>Section 4.4.4 / Steps 4–5 · Work it out · Distinguish a fixed set of learned coefficients from a method that stores examples</strong></p>

<a id="lesson-4-4-4-step-4"></a>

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

![Query 4 → nearest stored input 3 → 6 minutes. Fixed line at query 4 → 8 minutes. Red-tag probability of late → 0.571.](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-4.png)

 Compare the three model outputs at the values shown. Query 4 → nearest stored input 3 → 6 minutes. Fixed line at query 4 → 8 minutes. Red-tag probability of late → 0.571. The boxes summarize the declared example; their size has no numerical scale.

<a id="lesson-4-4-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Imagine closing the training table after fitting. Use this case to distinguish a fixed set of learned coefficients from a method that stores examples.

**Worked reasoning.** A saved line can score a point using its slope and intercept. A nearest-neighbor method also needs the stored neighbors.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 4.4.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>stored</code> | <code>[[1, 2], [3, 6], [7, 14]]</code> |
| Line 2 · <code>query</code> | <code>4</code> |
| Line 7 · <code>on_time_red</code> | <code>0.15</code> |
| Terminal · final line | <code>0.571</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-4-4.py) contains

```python
stored = [(1, 2), (3, 6), (7, 14)]
query = 4
nearest = min(stored, key=lambda row: (abs(row[0]-query), row[0]))
print(nearest[1])
print(2 * query)
late_red = 0.25 * 0.8
on_time_red = 0.75 * 0.2
print(round(late_red / (late_red + on_time_red), 3))
```

Run

```text
python 04-machine-learning-fundamentals/04-core-concepts/examples/4-4-4.py
```

Expected output

```text
6
8
0.571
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

<a id="lesson-4-4-4-part-3"></a>

<p class="lesson-band"><strong>Section 4.4.4 / Steps 6–7 · Model and app · Why does a neighbor model care about a change of count scale?</strong></p>

<a id="lesson-4-4-4-step-6"></a>

## 6. Show how to apply the concept to a model

Neighbor selection uses distance. Fit its numerical scale on training rows and reuse it when comparing a request with stored examples.

In the training-only comparison, the three folds keep each customer together. Fit the imputer, scaler, encoder and candidate on the other two folds, then predict the held-out fold. [Scores for all nine fitted candidates](../../assets/figures/pre-call/candidate-errors.png)

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-4-4-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Compare a stored-neighbor rule with a compact fitted equation on the same customer folds.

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

<a id="quiz-4-4-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Using the same stored pairs and tie rule, predict at query five with nearest neighbor and the fixed line. Explain what happens to the two representations if you add an example at input five with time eleven. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-4-4.md) · [Fresh retry](practice/4-4-4.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)

<a id="lesson-4-4-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Compare a stored-neighbor rule with a compact fitted equation on the same customer folds.

**Check your understanding.** Why does a neighbor model care about a change of count scale?

**Try it.** If training examples were withheld after fitting, which could still score a new call: a saved coefficient model or nearest-neighbor lookup with no stored examples?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-4-4-4)

**You’re ready to continue when you can distinguish a fixed set of learned coefficients from a method that stores examples** on the closing exercise and explain how you checked your answer.

**Next unit.** [4.4.5 · Expected Risk, Decisions and Learning Theory](05-risk-and-decisions.md#choose-an-action-using-expected-loss). There you will compare actions by combining outcome probabilities with their costs.

<!-- learning-navigation: start 4.4.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 9 of 12 in this chapter**
> 📍 Course step 73 of 579 · Current lesson 4.4.4
>
> **[Next → 4.4.5 Choose an action using expected loss](05-risk-and-decisions.md#choose-an-action-using-expected-loss)**
>
> [← Previous · 4.4.3 State the assumptions behind a successful learner](03-limits-and-principles.md#state-the-assumptions-behind-a-successful-learner)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-4-4)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-4.png)

<!-- learning-navigation: end 4.4.4 bottom -->
