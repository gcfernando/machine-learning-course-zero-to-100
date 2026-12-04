<!-- node-id: 4.4.1; role: section -->
# Name inputs, labels and the candidate family

**By the end of this unit, you can identify the input, target and family of rules in one prediction problem.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [4 Machine Learning Fundamentals](../README.md#machine-learning-fundamentals) → [4.4 Core Concepts of Learning](README.md#separate-choosing-a-model-from-checking-it) → 4.4.1 Formal Setup

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule) · [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals)

**Build on the parent lesson.** [4.4 · Core Concepts of Learning](README.md#separate-choosing-a-model-from-checking-it) introduces how to assign distinct roles to the data used to choose and to judge a model.

**Before you start.** A feature is information available when predicting. A target is the answer the learner will later compare with the prediction. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Name inputs, labels and the candidate family](#lesson-4-4-1-part-1) · [2. Work it out · Identify the input, target and family of rules in one prediction problem](#lesson-4-4-1-part-2) · [3. Model and app · Is call duration a permissible feature just because it has a numeric type?](#lesson-4-4-1-part-3) · [Practice and answers](#lesson-4-4-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 4.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 6 of 12 in this chapter**
> 📍 Course step 70 of 579 · Current lesson 4.4.1
>
> **[Next → 4.4.2 Compare training success with new cases](02-generalization.md#compare-training-success-with-new-cases)**
>
> [← Previous · 4.4 Separate choosing a model from checking it](README.md#separate-choosing-a-model-from-checking-it)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-4-1)

<!-- learning-navigation: end 4.4.1 top -->

</details>

<a id="lesson-4-4-1-part-1"></a>

<p class="lesson-band"><strong>Section 4.4.1 / Steps 1–3 · Name inputs, labels and the candidate family</strong></p>

<a id="lesson-4-4-1-step-1"></a>

## 1. Introduction: build intuition

Before a call, underline facts already known and circle the answer learned later. What does one row represent?

Write down a feature, target and candidate family before choosing a library.

<a id="lesson-4-4-1-step-2"></a>

## 2. What it is and why it matters

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

What does one row represent? An **instance** or sample is one order observed at submission. Its **feature** is the number of items known at that moment. Its **target**, also called its label, says whether it was late after the delivery window ended. An input discovered after that moment cannot help a real prediction made earlier.

Our **hypothesis space** is the set of all rules under consideration. Here it contains two cutoffs, three and five. A **model** is one rule from that space. Its cutoff is a parameter when training selects it. A **hyperparameter** sets how the learning procedure searches or represents rules, such as a tree’s maximum depth. A project may choose candidate cutoffs manually, so record which choice was learned and which was fixed in advance.

Use training rows (1,No), (4,Yes), (6,Yes). Under cutoff three, all agree. Under five, four is wrongly predicted No. **Loss** measures the mistake on one example. Zero-one loss is zero for agreement and one for error. **Empirical risk** is the average loss on the fitting sample. Minimizing it over the declared candidate family is empirical risk minimization. Three has empirical risk zero and five has risk one third.

In notation, x names an input, y the observed answer and h(x) the rule’s output. “h of x” means apply h to x. The average loss is the sum of row losses divided by the row count. The i.i.d. assumption says observations are independent and follow the same underlying distribution. Repeated customers, nearby times or changing operating conditions can violate it. Later chapters select group/time splits to reflect the deployment question. Three rows cannot establish the assumption.

**In the shared project.** A feature is information available when you make a prediction. A target is the later answer you want to predict. Training chooses a rule from examples; evaluation checks its predictions on other examples.

<a id="lesson-4-4-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use learned rules when past examples can inform future cases. Use a written rule directly for a fixed requirement such as rejecting negative counts.

Define the target and prediction time before deciding what counts as an input or which model family can learn from it.

<a id="lesson-4-4-1-part-2"></a>

<p class="lesson-band"><strong>Section 4.4.1 / Steps 4–5 · Work it out · Identify the input, target and family of rules in one prediction problem</strong></p>

<a id="lesson-4-4-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![Instance — one order at submission. Feature count → cutoff rule → predicted label. Observed outcome arrives after the horizon.](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-1.png)

 Read the top box first, then follow the arrows. Instance — one order at submission. Feature count → cutoff rule → predicted label. Observed outcome arrives after the horizon. The boxes summarize the declared example; their size has no numerical scale.

<a id="lesson-4-4-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Before a call, underline facts already known and circle the answer learned later. Use this case to identify the input, target and family of rules in one prediction problem.

**Worked reasoning.** The contact count is an input. Subscription is the later answer. A classifier supplies candidate prediction rules.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 4.4.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>rows</code> | <code>[[1, False], [4, True], [6, True]]</code> |
| Terminal · final line | <code>5 [0, 1, 0] 0.333</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-4-1.py) contains

```python
rows = [(1, False), (4, True), (6, True)]
for cutoff in [3, 5]:
    losses = [int((x >= cutoff) != y) for x, y in rows]
    print(cutoff, losses, round(sum(losses) / len(losses), 3))
```

Run

```text
python 04-machine-learning-fundamentals/04-core-concepts/examples/4-4-1.py
```

Expected output

```text
3 [0, 0, 0] 0.0
5 [0, 1, 0] 0.333
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

<details markdown="1"><summary>Shared project comparison · metadata</summary>

**Hand check on the call records.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from orientation import inputs
    row = train[2]
    print(sorted(row))
    print(inputs(row))

</details>

<a id="lesson-4-4-1-part-3"></a>

<p class="lesson-band"><strong>Section 4.4.1 / Steps 6–7 · Model and app · Is call duration a permissible feature just because it has a numeric type?</strong></p>

<a id="lesson-4-4-1-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

Write down a feature, target and candidate family before choosing a library.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-4-4-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Write down a feature, target and candidate family before choosing a library.

The two form inputs cannot carry a document, recording, image or later outcome. A technique requiring additional observations needs its own data and contract before it could enter this flow.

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

<a id="quiz-4-4-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> For (2,No), (3,Yes), (7,Yes), calculate zero-one losses for cutoffs three and five. Name the feature, target and two-rule hypothesis space. Explain why delivery duration is forbidden as a pre-delivery feature. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-4-1.md) · [Fresh retry](practice/4-4-1.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)

<a id="lesson-4-4-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Write down a feature, target and candidate family before choosing a library.

**Check your understanding.** Is call duration a permissible feature just because it has a numeric type?

**Try it.** Assign three roles to prior_contacts, subscribed_within_7d and a logistic classifier.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-4-4-1)

**You’re ready to continue when you can identify the input, target and family of rules in one prediction problem** on the closing exercise and explain how you checked your answer.

**Next unit.** [4.4.2 · Generalization](02-generalization.md#compare-training-success-with-new-cases). There you will design a check for whether a rule works on previously unseen customers.

<!-- learning-navigation: start 4.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 6 of 12 in this chapter**
> 📍 Course step 70 of 579 · Current lesson 4.4.1
>
> **[Next → 4.4.2 Compare training success with new cases](02-generalization.md#compare-training-success-with-new-cases)**
>
> [← Previous · 4.4 Separate choosing a model from checking it](README.md#separate-choosing-a-model-from-checking-it)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-4-1)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-1.png)

<!-- learning-navigation: end 4.4.1 bottom -->
