<!-- node-id: 5.1.1; role: section -->
# Understand the use case and its baseline

**By the end of this unit, you can construct a simple baseline for comparison with a learned model.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [5 Problem Framing and Data Collection](../README.md#problem-framing-and-data-collection) → [5.1 Problem Definition](README.md#define-the-decision-before-fitting-a-model) → 5.1.1 Understanding the Problem

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [5.1 · Problem Definition](README.md#define-the-decision-before-fitting-a-model) introduces how to describe the user, action and deadline for a proposed prediction.

**Before you start.** The decision time is the moment an operator must act. Inputs must be available by that time, even when the answer comes much later. [Revisit 4.5 · The Machine Learning Lifecycle](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow).

<!-- unit-reading-map -->

**In this unit**

[1. Understand the use case and its baseline](#lesson-5-1-1-part-1) · [2. Work it out · Construct a simple baseline for comparison with a learned model](#lesson-5-1-1-part-2) · [3. Model and app · Where does the constant probability come from?](#lesson-5-1-1-part-3) · [Practice and answers](#lesson-5-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 5.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 3 of 16 in this chapter**
> 📍 Course step 79 of 579 · Current lesson 5.1.1
>
> **[Next → 5.1.2 Choose a task, target and observation unit](02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit)**
>
> [← Previous · 5.1 Define the decision before fitting a model](README.md#define-the-decision-before-fitting-a-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-1-1)

<!-- learning-navigation: end 5.1.1 top -->

</details>

<a id="lesson-5-1-1-part-1"></a>

<p class="lesson-band"><strong>Section 5.1.1 / Steps 1–3 · Understand the use case and its baseline</strong></p>

<a id="lesson-5-1-1-step-1"></a>

## 1. Introduction: build intuition

With one yes among four training calls, a constant baseline can return one quarter for every new call. Could a simple checklist solve the problem?

Ask whether a constant rate or existing rule already meets the stated need before adding an estimator.

<a id="lesson-5-1-1-step-2"></a>

## 2. What it is and why it matters

The warehouse already marks large orders for inspection. Keep this rule as the baseline before training a model. A baseline can be the current process, a constant prediction or a transparent heuristic. Ask a domain expert whether inspection happens early enough to change the outcome, whether workers can handle the queue and what harm a false alarm causes.

A machine learning project needs a recurring decision, usable historical examples and an evaluation that represents the intended use. A deterministic rule can remain the final solution when it meets the stated need. Count the baseline's proposed work on the same records and within the same capacity and observation window as later candidates.

**In the shared project.** The observation is one contact opportunity. The prediction time is the moment a decision must be made. A data contract describes exactly which facts can be used then, their units and what counts as an answer.

<a id="lesson-5-1-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the decision and time window to choose data. A field that describes the later outcome can be useful for evaluation and still be unsuitable as input.

Compare against the current process or a training-only constant before investing in a more complicated candidate.

<a id="lesson-5-1-1-part-2"></a>

<p class="lesson-band"><strong>Section 5.1.1 / Steps 4–5 · Work it out · Construct a simple baseline for comparison with a learned model</strong></p>

<a id="lesson-5-1-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

**Miniature example.**

![Current rule: items >= 4. Order counts 1,4,5. Review B and C. Baseline workload 2.](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-5-1-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** With one yes among four training calls, a constant baseline can return one quarter for every new call. Use this case to construct a simple baseline for comparison with a learned model.

**Worked reasoning.** It needs the training fraction but no details about the next caller.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 5.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>orders</code> | <code>{&#x27;A&#x27;: 1, &#x27;B&#x27;: 4, &#x27;C&#x27;: 5}</code> |
| Line 2 · <code>flagged</code> | <code>[&#x27;B&#x27;, &#x27;C&#x27;]</code> |
| Terminal · final line | <code>work items 2</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.1.1.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/01-problem-definition/examples/5.1.1.py`.

```python
orders = {"A": 1, "B": 4, "C": 5}
flagged = [key for key, items in orders.items() if items >= 4]
print(flagged)
print("work items", len(flagged))
```

Expected output

```text
['B', 'C']
work items 2
```

**Read the result.** Count the identifiers in the result. B and C generate two work items. That count is the workload of the baseline and gives a new policy a concrete comparison.

<details markdown="1"><summary>Shared project comparison · compare</summary>

**Hand check on the call records.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

</details>

<a id="lesson-5-1-1-part-3"></a>

<p class="lesson-band"><strong>Section 5.1.1 / Steps 6–7 · Model and app · Where does the constant probability come from?</strong></p>

<a id="lesson-5-1-1-step-6"></a>

## 6. Show how to apply the concept to a model

Only the first 96 calls supply its 28 positives. Future outcomes may evaluate this baseline but cannot set it.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-5-1-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Ask whether a constant rate or existing rule already meets the stated need before adding an estimator.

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

<a id="quiz-5-1-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change the review threshold to five. Which order remains? Name one question for a dispatcher before adopting that change. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.1.1.md) · [Fresh retry](practice/5.1.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-5-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Ask whether a constant rate or existing rule already meets the stated need before adding an estimator.

**Check your understanding.** Where does the constant probability come from?

**Try it.** Propose a baseline that can score a new call with no customer details and explain how you would fit it.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-5-1-1)

**You’re ready to continue when you can construct a simple baseline for comparison with a learned model** on the closing exercise and explain how you checked your answer.

**Next unit.** [5.1.2 · Framing the ML Task](02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit). There you will count prediction opportunities separately from the number of people.

<!-- learning-navigation: start 5.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 3 of 16 in this chapter**
> 📍 Course step 79 of 579 · Current lesson 5.1.1
>
> **[Next → 5.1.2 Choose a task, target and observation unit](02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit)**
>
> [← Previous · 5.1 Define the decision before fitting a model](README.md#define-the-decision-before-fitting-a-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-1-1)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.1.png)

<!-- learning-navigation: end 5.1.1 bottom -->
