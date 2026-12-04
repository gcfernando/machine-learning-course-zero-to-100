<!-- node-id: 5.1; role: topic -->
# Define the decision before fitting a model

**By the end of this unit, you can describe the user, action and deadline for a proposed prediction.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [5 Problem Framing and Data Collection](../README.md#problem-framing-and-data-collection) → 5.1 Problem Definition

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 5.1.1 | Section | [Understand the use case and its baseline](01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline) |
| 5.1.2 | Section | [Choose a task, target and observation unit](02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit) |
| 5.1.3 | Section | [Connect model errors to decision costs](03-connect-model-errors-to-decision-costs.md#connect-model-errors-to-decision-costs) |
| 5.1.4 | Section | [Make constraints measurable](04-make-constraints-measurable.md#make-constraints-measurable) |
| 5.1.5 | Section | [Draw the prediction and label timeline](05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [5 · Problem Framing and Data Collection](../README.md#problem-framing-and-data-collection) introduces how to recognize fields that would give a pre-call prediction information from the future.

**Before you start.** The decision time is the moment an operator must act. Inputs must be available by that time, even when the answer comes much later. [Revisit 4.5 · The Machine Learning Lifecycle](../../04-machine-learning-fundamentals/05-lifecycle/README.md#put-the-evaluation-boundary-into-the-workflow).

<!-- unit-reading-map -->

**In this unit**

[1. Define the decision before fitting a model](#lesson-5-1-part-1) · [2. Work it out · Describe the user, action and deadline for a proposed prediction](#lesson-5-1-part-2) · [3. Model and app · Does “contact” mean that a subscription was observed?](#lesson-5-1-part-3) · [Practice and answers](#lesson-5-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 2 of 16 in this chapter**
> 📍 Course step 78 of 579 · Current lesson 5.1
>
> **[Next → 5.1.1 Understand the use case and its baseline](01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline)**
>
> [← Previous · 5 Problem framing and data collection](../README.md#problem-framing-and-data-collection)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-1)

<!-- learning-navigation: end 5.1 top -->

</details>

<a id="lesson-5-1-part-1"></a>

<p class="lesson-band"><strong>Topic 5.1 / Steps 1–3 · Define the decision before fitting a model</strong></p>

<a id="lesson-5-1-step-1"></a>

## 1. Introduction: build intuition

If the operator has already finished the call, can a score guide whether to start it?

Separate the decision to make contact from the uncertainty about a future subscription.

<a id="lesson-5-1-step-2"></a>

## 2. What it is and why it matters

A dispatcher can call at most two customers before departure. The useful output is an ordered queue of orders likely to need attention. Record who decides, what they can change and when. A score has value only through a permitted action and its consequences. Calling everyone would violate the capacity limit even if it found every delayed order.

Our fictional project predicts whether an order arrives more than one day after its promise. Item count is known when the order is submitted. Actual delivery time is learned later. Begin with the current process as a comparison. We will separate describing a risk from proving that a call prevents a delay.

**In the shared project.** The observation is one contact opportunity. The prediction time is the moment a decision must be made. A data contract describes exactly which facts can be used then, their units and what counts as an answer.

<a id="lesson-5-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the decision and time window to choose data. A field that describes the later outcome can be useful for evaluation and still be unsuitable as input.

Specify who acts, when and under what capacity before optimizing any score.

<a id="lesson-5-1-part-2"></a>

<p class="lesson-band"><strong>Topic 5.1 / Steps 4–5 · Work it out · Describe the user, action and deadline for a proposed prediction</strong></p>

<a id="lesson-5-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

An email after one prior contact led to two different outcomes in these rows. Probability can express that uncertainty.

**Miniature example.**

![Decision owner: dispatcher. Capacity: 2 calls. Scores A .2, B .8, C .5. Queue B, C.](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-5-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If the operator has already finished the call, can a score guide whether to start it?

**Worked reasoning.** State the decision time before selecting inputs.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 5.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>scores</code> | <code>[[&#x27;A&#x27;, 0.2], [&#x27;B&#x27;, 0.8], [&#x27;C&#x27;, 0.5]]</code> |
| Line 2 · <code>capacity</code> | <code>2</code> |
| Line 3 · <code>queue</code> | <code>[[&#x27;B&#x27;, 0.8], [&#x27;C&#x27;, 0.5]]</code> |
| Terminal · final line | <code>[&#x27;B&#x27;, &#x27;C&#x27;]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.1.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/01-problem-definition/examples/5.1.py`.

```python
scores = [("A", .2), ("B", .8), ("C", .5)]
capacity = 2
queue = sorted(scores, key=lambda row: (-row[1], row[0]))[:capacity]
print([order for order, score in queue])
```

Expected output

```text
['B', 'C']
```

**Read the result.** B and C are the two records selected for action. A list of names is already a decision rule you can compare with a future model.

**Experimentation.** Freeze the comparison before collecting outcomes. If a new dispatch rule is tested on all busy Mondays and the old rule on quiet Tuesdays, weekday and rule are confounded. Randomize comparable units when feasible.

<details markdown="1"><summary>Shared project comparison · probability</summary>

**Hand check on the call records.** For this input the model returns about 0.330067. Multiply by 100 for 33.0% at one decimal place. If the answer is zero its squared probability error is about 0.108944; if one it is about 0.448811.

From the course folder run `python projects/pre-call/course_cases.py probability`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (probability)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `p` = `0.330067`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    p = run(["probability"])["probability"]["p"]
    print(round(100 * p, 1), round((p - 0) ** 2, 4), round((p - 1) ** 2, 4))

</details>

<a id="lesson-5-1-part-3"></a>

<p class="lesson-band"><strong>Topic 5.1 / Steps 6–7 · Model and app · Does “contact” mean that a subscription was observed?</strong></p>

<a id="lesson-5-1-step-6"></a>

## 6. Show how to apply the concept to a model

It means the model’s estimate reached the stored cutoff. A later observation supplies the target.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-5-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Separate the decision to make contact from the uncertainty about a future subscription.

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

<a id="quiz-5-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Capacity falls to one. Select the order and explain what operational assumption changed. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.1.md) · [Fresh retry](practice/5.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [5.1.1 Understand the use case and its baseline](01-understand-the-use-case-and-its-baseline.md)
- [5.1.2 Choose a task, target and observation unit](02-choose-a-task-target-and-observation-unit.md)
- [5.1.3 Connect model errors to decision costs](03-connect-model-errors-to-decision-costs.md)
- [5.1.4 Make constraints measurable](04-make-constraints-measurable.md)
- [5.1.5 Draw the prediction and label timeline](05-draw-the-prediction-and-label-timeline.md)

<a id="lesson-5-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Separate the decision to make contact from the uncertainty about a future subscription.

**Check your understanding.** Does “contact” mean that a subscription was observed?

**Try it.** Who uses the pre-call estimate, what can they do with it, and by when must it arrive?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-5-1)

**You’re ready to continue when you can describe the user, action and deadline for a proposed prediction** on the closing exercise and explain how you checked your answer.

**Next unit.** [5.1.1 · Understanding the Problem](01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline). There you will construct a simple baseline for comparison with a learned model.

<!-- learning-navigation: start 5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 2 of 16 in this chapter**
> 📍 Course step 78 of 579 · Current lesson 5.1
>
> **[Next → 5.1.1 Understand the use case and its baseline](01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline)**
>
> [← Previous · 5 Problem framing and data collection](../README.md#problem-framing-and-data-collection)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-1)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/01-problem-definition/figures/5.1.png)

<!-- learning-navigation: end 5.1 bottom -->
