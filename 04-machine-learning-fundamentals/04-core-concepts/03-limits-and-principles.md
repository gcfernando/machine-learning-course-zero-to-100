<!-- node-id: 4.4.3; role: section -->
# State the assumptions behind a successful learner

**By the end of this unit, you can identify when a future request falls outside the evidence used for training.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [4 Machine Learning Fundamentals](../README.md#machine-learning-fundamentals) → [4.4 Core Concepts of Learning](README.md#separate-choosing-a-model-from-checking-it) → 4.4.3 Fundamental Limits and Principles

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule) · [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals)

**Build on the parent lesson.** [4.4 · Core Concepts of Learning](README.md#separate-choosing-a-model-from-checking-it) introduces how to assign distinct roles to the data used to choose and to judge a model.

**Before you start.** A feature is information available when predicting. A target is the answer the learner will later compare with the prediction. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. State the assumptions behind a successful learner](#lesson-4-4-3-part-1) · [2. Work it out · Identify when a future request falls outside the evidence used for training](#lesson-4-4-3-part-2) · [3. Model and app · Which one-contact input has no exact phone example in training?](#lesson-4-4-3-part-3) · [Practice and answers](#lesson-4-4-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 4.4.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 8 of 12 in this chapter**
> 📍 Course step 72 of 579 · Current lesson 4.4.3
>
> **[Next → 4.4.4 Compare fixed parameters with stored examples](04-parametric-and-non-parametric.md#compare-fixed-parameters-with-stored-examples)**
>
> [← Previous · 4.4.2 Compare training success with new cases](02-generalization.md#compare-training-success-with-new-cases)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-4-3)

<!-- learning-navigation: end 4.4.3 top -->

</details>

<a id="lesson-4-4-3-part-1"></a>

<p class="lesson-band"><strong>Section 4.4.3 / Steps 1–3 · State the assumptions behind a successful learner</strong></p>

<a id="lesson-4-4-3-step-1"></a>

## 1. Introduction: build intuition

If the training list contains only email and phone, where could a model have learned about postal contacts?

Describe how the future input mix could differ from the examples that taught the rule.

<a id="lesson-4-4-3-step-2"></a>

## 2. What it is and why it matters

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

Why can a method work well on one task and poorly on another? Suppose an input can be A or B and its outcome is either zero or one. There are four possible complete labelings: 00, 01, 10 and 11. Seeing that A has label zero leaves two possibilities for B. A learner needs an assumption to prefer one. That preference is an **inductive bias**. Favoring simpler rules is one such preference, often associated with Occam’s razor. Simplicity must still be checked on the actual task.

The **No Free Lunch** idea concerns averaging performance across all possible labelings under particular uniform assumptions. It prevents claiming a universally superior learner without specifying task structure. Real problems have structure, which is exactly why domain assumptions can help. A method’s success still needs task-specific evidence.

The **curse of dimensionality** describes difficulties that arise as the number of input directions grows. If each direction has ten intervals, a grid with one direction has ten cells, two has one hundred, and six has one million. Keeping equal coverage by this grid requires far more observations. A real problem with low-dimensional structure may avoid that worst-case burden. Distances can also lose useful contrast in high dimensions. Feature selection and representation learning impose further assumptions to make estimation feasible.

Advanced bridge. **PAC learning** asks for probably approximately correct performance under a declared distribution and hypothesis class. Its probability qualifier concerns the random fitting sample, and its approximation qualifier concerns risk. **VC dimension** describes the largest point set on which a class can realize every binary labeling, called shattering. A class that realizes all four labelings on these two distinct points shatters them. This finite example alone does not determine its behavior on larger sets. Generalization bounds link sample size, confidence and class complexity under stated assumptions; they are usually bounds rather than exact forecasts of practical accuracy.

**In the shared project.** A feature is information available when you make a prediction. A target is the later answer you want to predict. Training chooses a rule from examples; evaluation checks its predictions on other examples.

<a id="lesson-4-4-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use learned rules when past examples can inform future cases. Use a written rule directly for a fixed requirement such as rejecting negative counts.

Test whether new requests resemble the fitting population before relying on learned patterns under a new channel or policy.

<a id="lesson-4-4-3-part-2"></a>

<p class="lesson-band"><strong>Section 4.4.3 / Steps 4–5 · Work it out · Identify when a future request falls outside the evidence used for training</strong></p>

<a id="lesson-4-4-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |
| call-0-02-0 | 2 | phone | 0 |

The recorded channel describes what happened. It supplies no probability for how that contact choice was assigned.

![The zero cells identify input combinations absent from training](../../assets/figures/pre-call/observed-inputs.png)

*The zero cells identify input combinations absent from training.*

**Miniature example.**

![Two points — 4 possible binary labelings. One observed label leaves 2 possible completions. Ten bins in each of six dimensions give 10⁶ = 1,000,000 cells.](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-3.png)

 Read the top box first, then follow the arrows. Two points — 4 possible binary labelings. One observed label leaves 2 possible completions. Ten bins in each of six dimensions give 10⁶ = 1,000,000 cells. The boxes summarize the declared example; their size has no numerical scale.

<a id="lesson-4-4-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If the training list contains only email and phone, where could a model have learned about postal contacts?

**Worked reasoning.** Acceptance of a new value by software does not establish accuracy on that value.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 4.4.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>labelings</code> | <code>[[0, 0], [0, 1], [1, 0], [1, 1]]</code> |
| Terminal · final line | <code>6 1000000</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-4-3.py) contains

```python
labelings = [(0, 0), (0, 1), (1, 0), (1, 1)]
print([pair for pair in labelings if pair[0] == 0])
for dimensions in [1, 2, 6]:
    print(dimensions, 10 ** dimensions)
```

Run

```text
python 04-machine-learning-fundamentals/04-core-concepts/examples/4-4-3.py
```

Expected output

```text
[(0, 0), (0, 1)]
1 10
2 100
6 1000000
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

<details markdown="1"><summary>Shared project comparison · support</summary>

**Hand check on the call records.** Count training calls with one prior contact and email: 14. With one prior contact and phone: zero. A comparison of outcomes between these two observed groups has an empty denominator on the phone side.

From the course folder run `python projects/pre-call/course_cases.py support`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (support)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `count1_phone` = `0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from collections import Counter
    pairs = Counter((r["prior_contacts"], r["channel"]) for r in train)
    print(pairs[1, "email"], pairs[1, "phone"])

</details>

<a id="lesson-4-4-3-part-3"></a>

<p class="lesson-band"><strong>Section 4.4.3 / Steps 6–7 · Model and app · Which one-contact input has no exact phone example in training?</strong></p>

<a id="lesson-4-4-3-step-6"></a>

## 6. Show how to apply the concept to a model

One prior contact with phone. The model can produce a number there, but that combination lacks direct training support.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-4-4-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Describe how the future input mix could differ from the examples that taught the rule.

A valid input can lie in an unobserved part of the training table. An unknown-channel warning checks the name only and cannot certify support for every count-channel combination.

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

<a id="quiz-4-4-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Now A has label one. List the remaining possibilities for B. With five bins in each of four directions, calculate the number of cells. Explain which assumption would let you prefer one completion. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-4-3.md) · [Fresh retry](practice/4-4-3.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)

<a id="lesson-4-4-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Describe how the future input mix could differ from the examples that taught the rule.

**Check your understanding.** Which one-contact input has no exact phone example in training?

**Try it.** A model fitted on email and phone now sees a new channel. Which training assumption is in doubt?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-4-4-3)

**You’re ready to continue when you can identify when a future request falls outside the evidence used for training** on the closing exercise and explain how you checked your answer.

**Next unit.** [4.4.4 · Parametric vs. Non-Parametric Models](04-parametric-and-non-parametric.md#compare-fixed-parameters-with-stored-examples). There you will distinguish a fixed set of learned coefficients from a method that stores examples.

<!-- learning-navigation: start 4.4.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 8 of 12 in this chapter**
> 📍 Course step 72 of 579 · Current lesson 4.4.3
>
> **[Next → 4.4.4 Compare fixed parameters with stored examples](04-parametric-and-non-parametric.md#compare-fixed-parameters-with-stored-examples)**
>
> [← Previous · 4.4.2 Compare training success with new cases](02-generalization.md#compare-training-success-with-new-cases)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-4-3)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-3.png)

<!-- learning-navigation: end 4.4.3 bottom -->
