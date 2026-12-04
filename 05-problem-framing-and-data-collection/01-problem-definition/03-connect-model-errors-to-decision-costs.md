<!-- node-id: 5.1.3; role: section -->
# Connect model errors to decision costs

**By the end of this unit, you can translate different kinds of decision mistakes into a common cost.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [5 Problem Framing and Data Collection](../README.md#problem-framing-and-data-collection) → [5.1 Problem Definition](README.md#define-the-decision-before-fitting-a-model) → 5.1.3 Success Metrics

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [5.1 · Problem Definition](README.md#define-the-decision-before-fitting-a-model) introduces how to describe the user, action and deadline for a proposed prediction.

**Before you start.** The decision time is the moment an operator must act. Inputs must be available by that time, even when the answer comes much later. [Revisit 4.5 · The Machine Learning Lifecycle](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow).

<!-- unit-reading-map -->

**In this unit**

[1. Connect model errors to decision costs](#lesson-5-1-3-part-1) · [2. Work it out · Translate different kinds of decision mistakes into a common cost](#lesson-5-1-3-part-2) · [3. Model and app · Why can two models with different probability errors earn identical utility?](#lesson-5-1-3-part-3) · [Practice and answers](#lesson-5-1-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 5.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 5 of 16 in this chapter**
> 📍 Course step 81 of 579 · Current lesson 5.1.3
>
> **[Next → 5.1.4 Make constraints measurable](04-make-constraints-measurable.md#make-constraints-measurable)**
>
> [← Previous · 5.1.2 Choose a task, target and observation unit](02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-1-3)

<!-- learning-navigation: end 5.1.3 top -->

</details>

<a id="lesson-5-1-3-part-1"></a>

<p class="lesson-band"><strong>Section 5.1.3 / Steps 1–3 · Connect model errors to decision costs</strong></p>

<a id="lesson-5-1-3-step-1"></a>

## 1. Introduction: build intuition

If an unwanted contact costs two units and a missed opportunity costs five, one of each costs seven. Which mistakes consume the budget?

Describe each action/outcome combination in units meaningful to the decision maker.

<a id="lesson-5-1-3-step-2"></a>

## 2. What it is and why it matters

Predicting a delay for an on-time order is a false positive, costing an unnecessary two-unit inspection. Missing a truly delayed order costs eight units. These are declared educational costs, not measured business effects. Two systems with the same accuracy can have different costs. Specify the positive outcome, denominators, capacity and minimum acceptable improvement before comparing them.

Accuracy counts correct labels; RMSE measures numeric error in the target's units; F1 combines precision and recall and depends on a chosen threshold. Ranking AUC evaluates score ordering. A business metric such as money saved or customer waiting time additionally depends on which actions help. Validate that link using suitable operational evidence. Keep a final test separate from metric, threshold and cost-policy selection.

**In the shared project.** The observation is one contact opportunity. The prediction time is the moment a decision must be made. A data contract describes exactly which facts can be used then, their units and what counts as an answer.

<a id="lesson-5-1-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the decision and time window to choose data. A field that describes the later outcome can be useful for evaluation and still be unsuitable as input.

Use an error-cost table when misses and false alarms have different consequences. Use an unweighted count only if equal costs serve the decision.

<a id="lesson-5-1-3-part-2"></a>

<p class="lesson-band"><strong>Section 5.1.3 / Steps 4–5 · Work it out · Translate different kinds of decision mistakes into a common cost</strong></p>

<a id="lesson-5-1-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-3-00-0 | blank | phone | 0 |
| call-3-00-1 | blank | phone | 1 |
| call-3-01-0 | 1 | email | 0 |

These are later evaluation opportunities. A contact recommendation can be followed by either outcome.

**Miniature example.**

![Truth 0,1,1,0. Predictions 1,0,1,0. FP 1; FN 1. Cost 2 + 8 = 10.](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-5-1-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If an unwanted contact costs two units and a missed opportunity costs five, one of each costs seven. Use this case to translate different kinds of decision mistakes into a common cost.

**Worked reasoning.** Count each mistake before multiplying by its own cost.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 5.1.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>truth</code> | <code>[0, 1, 1, 0]</code> |
| Line 2 · <code>predicted</code> | <code>[1, 0, 1, 0]</code> |
| Line 4 · <code>false_negative</code> | <code>1</code> |
| Terminal · final line | <code>cost units 10</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.1.3.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/01-problem-definition/examples/5.1.3.py`.

```python
truth = [0, 1, 1, 0]
predicted = [1, 0, 1, 0]
false_positive = sum(y == 0 and p == 1 for y, p in zip(truth, predicted))
false_negative = sum(y == 1 and p == 0 for y, p in zip(truth, predicted))
print(false_positive, false_negative)
print("cost units", 2*false_positive + 8*false_negative)
```

Expected output

```text
1 1
cost units 10
```

**Read the result.** One error of each kind gives two mistakes. The total cost is ten units because the two mistakes carry different consequences. To reproduce it, multiply each error count by its assigned cost before adding.

<details markdown="1"><summary>Shared project comparison · policy</summary>

**Hand check on the call records.** At cutoff 0.1 all 96 final calls are marked for contact. The 29 subscriptions earn 29 × 5 points and 67 non-subscriptions cost 67 × 2. The total is 145 − 134 = 11 points.

From the course folder run `python projects/pre-call/course_cases.py policy`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (policy)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `marked_for_contact` = `96`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    counts = run(["policy"])["policy"]["model"]["confusion"]
    print(5 * counts["tp"] - 2 * counts["fp"])

</details>

<a id="lesson-5-1-3-part-3"></a>

<p class="lesson-band"><strong>Section 5.1.3 / Steps 6–7 · Model and app · Why can two models with different probability errors earn identical utility?</strong></p>

<a id="lesson-5-1-3-step-6"></a>

## 6. Show how to apply the concept to a model

They can make identical threshold decisions. In the final cohort both policies contact every opportunity.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-5-1-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Describe each action/outcome combination in units meaningful to the decision maker.

Read both response fields. The contact flag determines the action wording; the numerical probability supplies the percentage.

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

<a id="quiz-5-1-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use predictions [0,0,1,0]. Compute accuracy and decision cost. Explain the differing improvements. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.1.3.md) · [Fresh retry](practice/5.1.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-5-1-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Describe each action/outcome combination in units meaningful to the decision maker.

**Check your understanding.** Why can two models with different probability errors earn identical utility?

**Try it.** Under illustrative costs of two units per unwanted contact and five per missed positive, what do three unwanted contacts and one missed positive cost?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-5-1-3)

**You’re ready to continue when you can translate different kinds of decision mistakes into a common cost** on the closing exercise and explain how you checked your answer.

**Next unit.** [5.1.4 · Constraints and Assumptions](04-make-constraints-measurable.md#make-constraints-measurable). There you will turn a vague expectation into a measurable acceptance condition.

<!-- learning-navigation: start 5.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 5 of 16 in this chapter**
> 📍 Course step 81 of 579 · Current lesson 5.1.3
>
> **[Next → 5.1.4 Make constraints measurable](04-make-constraints-measurable.md#make-constraints-measurable)**
>
> [← Previous · 5.1.2 Choose a task, target and observation unit](02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-1-3)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.3.png)

<!-- learning-navigation: end 5.1.3 bottom -->
