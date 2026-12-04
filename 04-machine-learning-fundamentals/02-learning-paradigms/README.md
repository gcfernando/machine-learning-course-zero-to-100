<!-- node-id: 4.2; role: topic -->
# Match the learning setting to the available feedback

**By the end of this unit, you can choose a learning task from the information available in a table.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [4 Machine Learning Fundamentals](../README.md#machine-learning-fundamentals) → 4.2 Learning Paradigms

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule) · [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals)

**Build on the parent lesson.** [4 · Machine Learning Fundamentals](../README.md#machine-learning-fundamentals) introduces how to compare a learned prediction rule against a simple baseline on fresh calls.

**Before you start.** A feature is information available when predicting. A target is the answer the learner will later compare with the prediction. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Match the learning setting to the available feedback](#lesson-4-2-part-1) · [2. Work it out · Choose a learning task from the information available in a table](#lesson-4-2-part-2) · [3. Model and app · Which feedback does this file provide for supervised learning?](#lesson-4-2-part-3) · [Practice and answers](#lesson-4-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 4.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 3 of 12 in this chapter**
> 📍 Course step 67 of 579 · Current lesson 4.2
>
> **[Next → 4.3 Choose what form the prediction must take](../03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take)**
>
> [← Previous · 4.1 Decide whether examples should choose the rule](../01-what-is-machine-learning/README.md#decide-whether-examples-should-choose-the-rule)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-2)

<!-- learning-navigation: end 4.2 top -->

</details>

<a id="lesson-4-2-part-1"></a>

<p class="lesson-band"><strong>Topic 4.2 / Steps 1–3 · Match the learning setting to the available feedback</strong></p>

<a id="lesson-4-2-step-1"></a>

## 1. Introduction: build intuition

Cover the subscription column. What feedback can a learner use?

Distinguish learning from recorded answers, learning patterns without answers and learning from action feedback.

<a id="lesson-4-2-step-2"></a>

## 2. What it is and why it matters

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

What feedback can a learner use? Start with four parcel counts and two recorded outcomes. In **supervised learning**, each fitting example has an input and a label, the answer to predict. Linear or logistic regression, trees, random forests, SVMs, nearest neighbors, Naive Bayes and boosting are examples. Chapter 10 teaches their assumptions.

In **unsupervised learning**, examples have no target labels for the structure being explored. Clustering groups records, dimensionality reduction represents them with fewer coordinates, and anomaly detection finds unusual cases. Examples include K-Means, DBSCAN, hierarchical clustering, Gaussian mixtures, PCA, t-SNE, Isolation Forest, One-Class SVM and Apriori association rules. Chapter 12 explains their different objectives. A discovered group needs interpretation and validation.

**Semi-supervised learning** combines a few labeled examples with additional unlabeled ones. Self-training, co-training and label propagation depend on assumptions linking unlabeled structure to the target. An incorrect pseudo-label can reinforce itself. **Self-supervised learning** derives a training task from the data itself, such as hiding a word and predicting it, predicting the next token, or comparing related views. Chapter 13 develops representation learning before adaptation to a labeled task.

**Reinforcement learning** learns a policy, a rule for choosing actions, from interactions and rewards over time. A delivery robot may receive rewards for safe arrival and costs for collisions. Q-learning, DQN and policy gradients learn from such feedback. Monte Carlo Tree Search is a planning procedure that can use a learned model or value estimate. Chapter 24 distinguishes planning from learning. Immediate reward alone can miss delayed consequences.

Batch learning fits on a fixed dataset. Online learning updates as examples arrive. Transfer learning reuses learned information for a new task. Multi-task learning fits related tasks jointly. Active learning selects examples whose labels should be requested. Federated learning coordinates fitting across data held at separate sites. It needs explicit privacy and security controls because shared updates can expose information.

In the code, None marks an outcome not yet supplied. Two labeled rows can support a tiny supervised exercise. The two unlabeled rows do not become known answers merely because a model guesses them.

**In the shared project.** A feature is information available when you make a prediction. A target is the later answer you want to predict. Training chooses a rule from examples; evaluation checks its predictions on other examples.

<a id="lesson-4-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use learned rules when past examples can inform future cases. Use a written rule directly for a fixed requirement such as rejecting negative counts.

Use supervised learning with observed outcomes and input-only methods for structure when labels are missing. Keep their evaluation goals distinct.

<a id="lesson-4-2-part-2"></a>

<p class="lesson-band"><strong>Topic 4.2 / Steps 4–5 · Work it out · Choose a learning task from the information available in a table</strong></p>

<a id="lesson-4-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

One customer contributes a first and a second opportunity. Hiding an outcome for practice must leave it distinct from a recorded zero.

**Miniature example.**

![Known outcomes — 2. Unlabeled records — 2. Hidden-word target — the.](../../assets/figures/04-machine-learning-fundamentals/02-learning-paradigms/figures/4-2.png)

 Compare the three learning settings. Known outcomes — 2. Unlabeled records — 2. Hidden-word target — the. The boxes summarize the declared example; their size has no numerical scale.

<a id="lesson-4-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Cover the subscription column. Use this case to choose a learning task from the information available in a table.

**Worked reasoning.** You can still group similar calls using their inputs. Checking a prediction against the actual subscription now requires recovering the covered answer.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 4.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>outcomes</code> | <code>[False, True, None, None]</code> |
| Line 4 · <code>words</code> | <code>[&#x27;deliver&#x27;, &#x27;the&#x27;, &#x27;parcel&#x27;]</code> |
| Terminal · final line | <code>the</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-2.py) contains

```python
outcomes = [False, True, None, None]
print(sum(value is not None for value in outcomes))
print(sum(value is None for value in outcomes))
words = ["deliver", "the", "parcel"]
print(words[1])
```

Run

```text
python 04-machine-learning-fundamentals/02-learning-paradigms/examples/4-2.py
```

Expected output

```text
2
2
the
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

<details markdown="1"><summary>Shared project comparison · labels</summary>

**Hand check on the call records.** For this constructed experiment reveal the first of each customer's two labels. This leaves 48 visible and 48 hidden labels, with all 96 input rows still present. Fourteen of the visible outcomes are positive.

From the course folder run `python projects/pre-call/course_cases.py labels`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (labels)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `visible_labels` = `48`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    visible = [r for r in train if r["call_id"].endswith("-0")]
    print(len(visible), len(train) - len(visible))
    print(sum(r["subscribed_within_7d"] for r in visible))

</details>

<a id="lesson-4-2-part-3"></a>

<p class="lesson-band"><strong>Topic 4.2 / Steps 6–7 · Model and app · Which feedback does this file provide for supervised learning?</strong></p>

<a id="lesson-4-2-step-6"></a>

## 6. Show how to apply the concept to a model

It records a seven-day yes/no answer per historical opportunity. It does not record rewards for actions the app chose.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-4-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Distinguish learning from recorded answers, learning patterns without answers and learning from action feedback.

The form accepts predictors only. The actual seven-day outcome is recorded later and cannot be supplied as a substitute for an input.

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

<a id="quiz-4-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> You have outcomes [Yes,None,No,None,None]. Count known and missing labels. A second job hides the middle word in “pack this box.” Name both settings and identify where the second target comes from. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-2.md) · [Fresh retry](practice/4-2.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)

<a id="lesson-4-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Distinguish learning from recorded answers, learning patterns without answers and learning from action feedback.

**Check your understanding.** Which feedback does this file provide for supervised learning?

**Try it.** If the subscription column disappeared, which task could still use the same inputs: predicting a labeled outcome or grouping similar opportunities?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-4-2)

**You’re ready to continue when you can choose a learning task from the information available in a table** on the closing exercise and explain how you checked your answer.

**Next unit.** [4.3 · Supervised Task Types](../03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take). There you will distinguish a predicted chance from the action taken at a cutoff.

<!-- learning-navigation: start 4.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 3 of 12 in this chapter**
> 📍 Course step 67 of 579 · Current lesson 4.2
>
> **[Next → 4.3 Choose what form the prediction must take](../03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take)**
>
> [← Previous · 4.1 Decide whether examples should choose the rule](../01-what-is-machine-learning/README.md#decide-whether-examples-should-choose-the-rule)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-2)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/02-learning-paradigms/figures/4-2.png)

<!-- learning-navigation: end 4.2 bottom -->
