<!-- node-id: 4.1; role: topic -->
# Decide whether examples should choose the rule

**By the end of this unit, you can decide which parts of an application need a learned rule.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [4 Machine Learning Fundamentals](../README.md#machine-learning-fundamentals) → 4.1 What Is Machine Learning?

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule) · [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals)

**Build on the parent lesson.** [4 · Machine Learning Fundamentals](../README.md#machine-learning-fundamentals) introduces how to compare a learned prediction rule against a simple baseline on fresh calls.

**Before you start.** A feature is information available when predicting. A target is the answer the learner will later compare with the prediction. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Decide whether examples should choose the rule](#lesson-4-1-part-1) · [2. Work it out · Decide which parts of an application need a learned rule](#lesson-4-1-part-2) · [3. Model and app · What evidence would support keeping the constant predictor in this exercise?](#lesson-4-1-part-3) · [Practice and answers](#lesson-4-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 2 of 12 in this chapter**
> 📍 Course step 66 of 579 · Current lesson 4.1
>
> **[Next → 4.2 Match the learning setting to the available feedback](../02-learning-paradigms/README.md#match-the-learning-setting-to-the-available-feedback)**
>
> [← Previous · 4 Machine learning fundamentals](../README.md#machine-learning-fundamentals)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-1)

<!-- learning-navigation: end 4.1 top -->

</details>

<a id="lesson-4-1-part-1"></a>

<p class="lesson-band"><strong>Topic 4.1 / Steps 1–3 · Decide whether examples should choose the rule</strong></p>

<a id="lesson-4-1-step-1"></a>

## 1. Introduction: build intuition

A count of minus one is impossible by definition. Will a parcel order arrive late?

Choose learning when examples can improve a rule and outcomes will arrive for checking.

<a id="lesson-4-1-step-2"></a>

## 2. What it is and why it matters

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

Will a parcel order arrive late? You already used a cutoff in Chapter 32. A cutoff chosen by a person is a hand-written rule. A learning procedure compares candidate rules using recorded examples and selects one by a declared criterion. The task is predicting lateness. Experience consists of earlier orders with known outcomes. Performance here means the number of incorrect predictions on separate future orders.

Use training counts 1, 2, 4 and 5, with outcomes No, No, Yes and Yes. A cutoff of three predicts No, No, Yes, Yes and makes zero training mistakes. A cutoff of five misses the four-item late order and makes one mistake. Choose cutoff three using those training outcomes alone. Open the two evaluation orders only after that choice is fixed. Their counts are three and six, both late. Both predictions are Yes. Two examples give a small check and considerable uncertainty about future deliveries.

**Artificial intelligence (AI)** is the broader study of systems that perform tasks involving capabilities such as reasoning, perception or planning. **Machine learning (ML)** fits behavior using data and a learning criterion. **Deep learning** uses neural networks with multiple representation layers. **Data science** includes framing questions, collecting and analyzing data, communicating evidence and building useful systems. These activities overlap. A sorting algorithm can support an AI system without learning. A rule can be the appropriate tool when the decision is fully specified or data are sparse.

Common applications include predicting a number, choosing a category, ordering search results, grouping similar records, generating text or images, and controlling actions over time. Each needs its own meaningful check. A lawful shipping fee formula should usually be implemented directly. A forecast may need historical examples because the future outcome is uncertain.

**In the shared project.** A feature is information available when you make a prediction. A target is the later answer you want to predict. Training chooses a rule from examples; evaluation checks its predictions on other examples.

<a id="lesson-4-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use learned rules when past examples can inform future cases. Use a written rule directly for a fixed requirement such as rejecting negative counts.

Start with a specified rule when the correct decision is already defined. Compare a learned rule when the relationship must be estimated.

<a id="lesson-4-1-part-2"></a>

<p class="lesson-band"><strong>Topic 4.1 / Steps 4–5 · Work it out · Decide which parts of an application need a learned rule</strong></p>

<a id="lesson-4-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

**Miniature example.**

![Training cutoff 3 — 0 mistakes. Training cutoff 5 — 1 mistake. Frozen cutoff 3 — 0 of 2 evaluation mistakes.](../../assets/figures/04-machine-learning-fundamentals/01-what-is-machine-learning/figures/4-1.png)

 Read the top box first, then follow the arrows. Training cutoff 3 — 0 mistakes. Training cutoff 5 — 1 mistake. Frozen cutoff 3 — 0 of 2 evaluation mistakes. The boxes summarize the declared example; their size has no numerical scale.

<a id="lesson-4-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A count of minus one is impossible by definition. Use this case to decide which parts of an application need a learned rule.

**Worked reasoning.** Reject it with a fixed rule. Predicting a future subscription requires evidence from calls with known outcomes.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 4.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>training</code> | <code>[[1, False], [2, False], [4, True], [5, True]]</code> |
| Line 5 · <code>chosen</code> | <code>3</code> |
| Line 6 · <code>evaluation</code> | <code>[[3, True], [6, True]]</code> |
| Terminal · final line | <code>0</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-1.py) contains

```python
training = [(1, False), (2, False), (4, True), (5, True)]
for cutoff in [3, 5]:
    mistakes = sum((count >= cutoff) != late for count, late in training)
    print(cutoff, mistakes)
chosen = 3
evaluation = [(3, True), (6, True)]
print(sum((count >= chosen) != late for count, late in evaluation))
```

Run

```text
python 04-machine-learning-fundamentals/01-what-is-machine-learning/examples/4-1.py
```

Expected output

```text
3 0
5 1
0
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

**Relationships and differences between these disciplines.** A fixed rule can route a parcel without learning. A fitted classifier learns where to route it from examples. A neural classifier is one kind of fitted classifier. Data science also covers measuring how well either approach works. A generative model could instead write a proposed delivery note.

<details markdown="1"><summary>Shared project comparison · compare</summary>

**Hand check on the call records.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

</details>

<a id="lesson-4-1-part-3"></a>

<p class="lesson-band"><strong>Topic 4.1 / Steps 6–7 · Model and app · What evidence would support keeping the constant predictor in this exercise?</strong></p>

<a id="lesson-4-1-step-6"></a>

## 6. Show how to apply the concept to a model

Its held-out error is lower, and both frozen policies take the same actions. Replacing it would need another stated benefit.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-4-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

A measured baseline is a valid result.

The published form always uses the approved artifact. The baseline is an offline comparison and is documented beside the evaluated model.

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

<a id="quiz-4-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A store charges exactly two currency units per parcel by policy. Another wants to predict tomorrow’s demand from historical demand. Decide which question warrants learning. For training rows (1,No), (3,Yes), (4,Yes), compare cutoffs two and four and freeze your choice. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-1.md) · [Fresh retry](practice/4-1.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)

<a id="lesson-4-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Choose learning when examples can improve a rule and outcomes will arrive for checking. A measured baseline is a valid result.

**Check your understanding.** What evidence would support keeping the constant predictor in this exercise?

**Try it.** Which part of the call app can you specify without learning: rejecting a count of −1 or estimating subscription from an accepted count?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-4-1)

**You’re ready to continue when you can decide which parts of an application need a learned rule** on the closing exercise and explain how you checked your answer.

**Next unit.** [4.2 · Learning Paradigms](../02-learning-paradigms/README.md#match-the-learning-setting-to-the-available-feedback). There you will choose a learning task from the information available in a table.

<!-- learning-navigation: start 4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 2 of 12 in this chapter**
> 📍 Course step 66 of 579 · Current lesson 4.1
>
> **[Next → 4.2 Match the learning setting to the available feedback](../02-learning-paradigms/README.md#match-the-learning-setting-to-the-available-feedback)**
>
> [← Previous · 4 Machine learning fundamentals](../README.md#machine-learning-fundamentals)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-1)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/01-what-is-machine-learning/figures/4-1.png)

<!-- learning-navigation: end 4.1 bottom -->
