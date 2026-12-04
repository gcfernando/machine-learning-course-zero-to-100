<!-- node-id: 4.5.1; role: section -->
# Write a decision brief before fitting

**By the end of this unit, you can write a decision brief identifying who acts, when they act and what outcome matters.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [4 Machine Learning Fundamentals](../README.md#machine-learning-fundamentals) → [4.5 The Machine Learning Lifecycle](README.md#put-the-evaluation-boundary-into-the-workflow) → 4.5.1 Decide Whether ML Is Needed

**Before you begin.** [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule) · [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [1.1.1 · Use Python values, containers and reusable calculations](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md#language-fundamentals)

**Build on the parent lesson.** [4.5 · The Machine Learning Lifecycle](README.md#put-the-evaluation-boundary-into-the-workflow) introduces how to keep model selection separate from final evaluation throughout a project.

**Before you start.** A feature is information available when predicting. A target is the answer the learner will later compare with the prediction. [Revisit 0 · Start Here and Choose a Learning Path](../../00-start-here-and-choose-a-learning-path/README.md#start-here-and-choose-a-learning-path).

<!-- unit-reading-map -->

**In this unit**

[1. Write a decision brief before fitting](#lesson-4-5-1-part-1) · [2. Work it out · Write a decision brief identifying who acts, when they act and what outcome matters](#lesson-4-5-1-part-2) · [3. Model and app · What time window must the result label on the form mention?](#lesson-4-5-1-part-3) · [Practice and answers](#lesson-4-5-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 4.5.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 12 of 12 in this chapter**
> 📍 Course step 76 of 579 · Current lesson 4.5.1
>
> **[Next → 5 Problem framing and data collection](../../05-problem-framing-and-data-collection/README.md#problem-framing-and-data-collection)**
>
> [← Previous · 4.5 Put the evaluation boundary into the workflow](README.md#put-the-evaluation-boundary-into-the-workflow)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-5-1)

<!-- learning-navigation: end 4.5.1 top -->

</details>

<a id="lesson-4-5-1-part-1"></a>

<p class="lesson-band"><strong>Section 4.5.1 / Steps 1–3 · Write a decision brief before fitting</strong></p>

<a id="lesson-4-5-1-step-1"></a>

## 1. Introduction: build intuition

A dispatcher must act before a call starts. Would a model improve the decision enough to justify its operation?

Use a decision brief to fix the prediction time, beneficiary, action and target window before data extraction.

<a id="lesson-4-5-1-step-2"></a>

## 2. What it is and why it matters

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

Would a model improve the decision enough to justify its operation? A warehouse must decide which submitted orders receive a manual delay review. Define the positive outcome as “delivered after the promised deadline.” Predict at order submission. The promised deadline is two days later and final outcome logging can take one more day. Review capacity is three orders per day. Labels for today’s orders mature after that delay, so today’s model check must wait.

Begin with the current process or a declared rule. Suppose a development-day fixture has four candidate alerts scored 0.9, 0.7, 0.7 and 0.2. The capacity is three. Sort descending by score and break ties by stable order ID, fixed before examining outcomes. Review A, B and C. If capacity were two, review A and B. Choosing this cap using final-test outcomes would spend that test in development.

A short decision brief records the action owner, unit, input cutoff, target definition and horizon, outcome delay, class mix, baseline, action costs, capacity, success metric, latency requirements and failure recovery. Record when data are too sparse, labels are selectively observed, or the simple rule already meets the goal. Deployment needs evidence of improvement on representative independent data plus an operational owner and recovery plan. Retirement may be justified when the decision is no longer needed, a simpler rule meets the agreed goal, or monitored harms/costs exceed benefits. Drift alone is a signal to investigate; confirmed performance or utility evidence guides the response.

**In the shared project.** A feature is information available when you make a prediction. A target is the later answer you want to predict. Training chooses a rule from examples; evaluation checks its predictions on other examples.

<a id="lesson-4-5-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use learned rules when past examples can inform future cases. Use a written rule directly for a fixed requirement such as rejecting negative counts.

Write a decision brief while the task is still negotiable, especially when collecting a label will take time or money.

<a id="lesson-4-5-1-part-2"></a>

<p class="lesson-band"><strong>Section 4.5.1 / Steps 4–5 · Work it out · Write a decision brief identifying who acts, when they act and what outcome matters</strong></p>

<a id="lesson-4-5-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

**Miniature example.**

![Predict at submission → outcome after deadline + delay. Daily review capacity — 3 orders. Review A, B, C; fixed ID rule resolves ties.](../../assets/figures/04-machine-learning-fundamentals/05-lifecycle/figures/4-5-1.png)

 Read the top box first, then follow the arrows. Predict at submission → outcome after deadline + delay. Daily review capacity — 3 orders. Review A, B, C; fixed ID rule resolves ties. The boxes summarize the declared example; their size has no numerical scale.

<a id="lesson-4-5-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A dispatcher must act before a call starts. Use this case to write a decision brief identifying who acts, when they act and what outcome matters.

**Worked reasoning.** Write that time first. The target can concern the following week, but input facts must be available before the decision.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 4.5.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>candidates</code> | <code>[[&#x27;A&#x27;, 0.9], [&#x27;B&#x27;, 0.7], [&#x27;C&#x27;, 0.7], [&#x27;D&#x27;, 0.2]]</code> |
| Line 2 · <code>capacity</code> | <code>3</code> |
| Line 3 · <code>ordered</code> | <code>[[&#x27;A&#x27;, 0.9], [&#x27;B&#x27;, 0.7], [&#x27;C&#x27;, 0.7], [&#x27;D&#x27;, 0.2]]</code> |
| Terminal · final line | <code>3</code> |

</details>

**Run the miniature calculation.**

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-5-1.py) contains

```python
candidates = [("A", .9), ("B", .7), ("C", .7), ("D", .2)]
capacity = 3
ordered = sorted(candidates, key=lambda row: (-row[1], row[0]))
print([row[0] for row in ordered[:capacity]])
print(len(ordered[:capacity]))
```

Run

```text
python 04-machine-learning-fundamentals/05-lifecycle/examples/4-5-1.py
```

Expected output

```text
['A', 'B', 'C']
3
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

<details markdown="1"><summary>Shared project comparison · timing</summary>

**Hand check on the call records.** Start at January 1. Its seven-day outcome is recorded on January 11. At prediction time pass only earlier contact count and planned channel, then join the eventual answer using the event ID.

From the course folder run `python projects/pre-call/course_cases.py timing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (timing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `outcome_available_after_days` = `10`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from datetime import datetime
    row = train[0]
    start = datetime.fromisoformat(row["prediction_time_utc"])
    available = datetime.fromisoformat(row["label_available_at_utc"])
    print((available - start).days)

</details>

<a id="lesson-4-5-1-part-3"></a>

<p class="lesson-band"><strong>Section 4.5.1 / Steps 6–7 · Model and app · What time window must the result label on the form mention?</strong></p>

<a id="lesson-4-5-1-step-6"></a>

## 6. Show how to apply the concept to a model

Seven days after the opportunity. The separate ten-day label delay determines when an evaluator can check the outcome.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-4-5-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Use a decision brief to fix the prediction time, beneficiary, action and target window before data extraction.

Submit the request before contact begins. The browser has no field for eventual duration or subscription, and the backend rejects extra fields.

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

<a id="quiz-4-5-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use review capacity two with candidates Z=.6, Y=.8, X=.6. Apply descending score then ascending ID. List selected IDs. Add a prediction horizon and label-delay sentence to the decision brief. Explain why selected outcomes alone may miss non-reviewed failures. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-5-1.md) · [Fresh retry](practice/4-5-1.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)

<a id="lesson-4-5-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Use a decision brief to fix the prediction time, beneficiary, action and target window before data extraction.

**Check your understanding.** What time window must the result label on the form mention?

**Try it.** Write the decision, decision time and target for one row of the shared project.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-4-5-1)

**You’re ready to continue when you can write a decision brief identifying who acts, when they act and what outcome matters** on the closing exercise and explain how you checked your answer.

**Next unit.** [5 · Problem Framing and Data Collection](../../05-problem-framing-and-data-collection/README.md#problem-framing-and-data-collection). There you will recognize fields that would give a pre-call prediction information from the future.

<!-- learning-navigation: start 4.5.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 12 of 12 in this chapter**
> 📍 Course step 76 of 579 · Current lesson 4.5.1
>
> **[Next → 5 Problem framing and data collection](../../05-problem-framing-and-data-collection/README.md#problem-framing-and-data-collection)**
>
> [← Previous · 4.5 Put the evaluation boundary into the workflow](README.md#put-the-evaluation-boundary-into-the-workflow)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-5-1)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/05-lifecycle/figures/4-5-1.png)

<!-- learning-navigation: end 4.5.1 bottom -->
