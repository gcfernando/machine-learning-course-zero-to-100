<!-- node-id: 15.4; role: topic -->
# Visualization for Model Evaluation

**By the end of this unit, you can read a reliability plot by checking its two axes and the number of cases behind each point.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [15 Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) → 15.4 Visualization for Model Evaluation

**Build on the parent lesson.** [15 · Model Evaluation, Selection, and Comparison](../README.md#model-evaluation-selection-and-comparison) introduces how to choose a measure that evaluates the part of a prediction system you care about.

**Before you start.** A score is a numerical prediction. A threshold turns it into an action. A metric summarizes a specified kind of success or error. [Revisit 10.1 · Baselines](../../10-supervised-learning/01-baselines/README.md#regression-baseline).

<!-- unit-reading-map -->

**In this unit**

[1. Visualization for Model Evaluation](#lesson-15-4-part-1) · [2. Work it out · Read a reliability plot by checking its two axes and the number of cases behind each point](#lesson-15-4-part-2) · [3. Model and app · What belongs beside two plotted channel rates?](#lesson-15-4-part-3) · [Practice and answers](#lesson-15-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 15.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 13 of 22 in this chapter**
> 📍 Course step 288 of 579 · Current lesson 15.4
>
> **[Next → 15.5 Error Analysis](../05-error-analysis/README.md#error-analysis)**
>
> [← Previous · 15.3.1 Measure Mistakes on Ordered Ratings](../03-metrics-for-other-tasks/01-measure-mistakes-on-ordered-ratings.md#measure-mistakes-on-ordered-ratings)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-4)

<!-- learning-navigation: end 15.4 top -->

</details>

<a id="lesson-15-4-part-1"></a>

<p class="lesson-band"><strong>Topic 15.4 / Steps 1–3 · Visualization for Model Evaluation</strong></p>

<a id="lesson-15-4-step-1"></a>

## 1. Introduction: build intuition

A point at predicted 0.3 and observed 0.2 describes a group. What belongs on a reliability diagram?

Put channel denominators beside rates on a plot.

<a id="lesson-15-4-step-2"></a>

## 2. What it is and why it matters

The horizontal axis shows a forecast probability. The vertical axis shows the observed event fraction among cases assigned to that bin. At forecast 0.7 with six late among ten, draw the point (0.7,0.6) below the diagonal. Include counts and uncertainty.

**In the shared project.** A metric is a numerical rule for judging a named outcome. A baseline is a simple reference rule. Choose both before inspecting the final group of calls so the comparison addresses the original question.

<a id="lesson-15-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a metric for the specific probability, decision or user outcome being assessed. A single number rarely measures all three.

Use a plot to expose a pattern hidden by an aggregate score, retaining units and denominators.

<a id="lesson-15-4-part-2"></a>

<p class="lesson-band"><strong>Topic 15.4 / Steps 4–5 · Work it out · Read a reliability plot by checking its two axes and the number of cases behind each point</strong></p>

<a id="lesson-15-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The channel groups each contain a subscription and a non-subscription in this slice. Group size matters when comparing fractions.

**Miniature example.**

![late = 6 gives (0.7, 0.6).](../../assets/figures/15-model-evaluation-selection-and-comparison/04-visualization-for-model-evaluation/figures/15-4.png)

Follow the input into the calculation. Mark placement above the diagonal indicates more events than forecast at that score.

<a id="lesson-15-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A point at predicted 0.3 and observed 0.2 describes a group. Use this case to read a reliability plot by checking its two axes and the number of cases behind each point.

**Worked reasoning.** Two such points with ten and a thousand cases have very different amounts of supporting evidence.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 15.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>late</code> | <code>6</code> |
| Terminal · final line | <code>(0.7, 0.6)</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 15-model-evaluation-selection-and-comparison/04-visualization-for-model-evaluation/examples/15-4.py`. [Open the script](examples/15-4.py).

```python
late = 6
print((0.7,late/10))
```

Expected output

```text
(0.7, 0.6)
```

<details markdown="1"><summary>Shared project comparison · groups</summary>

**Hand check on the call records.** On the full training cohort divide 15 subscriptions by 48 email calls and 13 by 48 phone calls. The rates are 31.25% and about 27.08%. The difference is about 4.17 percentage points.

From the course folder run `python projects/pre-call/course_cases.py groups`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (groups)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    for channel in ("email", "phone"):
        rows = [r for r in train if r["channel"] == channel]
        positives = sum(r["subscribed_within_7d"] for r in rows)
        print(channel, positives, len(rows), positives / len(rows))

</details>

<a id="lesson-15-4-part-3"></a>

<p class="lesson-band"><strong>Topic 15.4 / Steps 6–7 · Model and app · What belongs beside two plotted channel rates?</strong></p>

<a id="lesson-15-4-step-6"></a>

## 6. Show how to apply the concept to a model

Put channel denominators beside rates on a plot. A small visual gap between fractions does not establish a stable population difference.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-15-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

A small visual gap between fractions does not establish a stable population difference.

The backend predicts for one call. Group rates belong in an evaluation report with denominators; the client should not label the current customer's outcome as a group fact.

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

<a id="quiz-15-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `late` to `7`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-4.md) · [Fresh retry](practice/15-4.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-15-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Put channel denominators beside rates on a plot. A small visual gap between fractions does not establish a stable population difference.

**Check your understanding.** What belongs beside two plotted channel rates?

**Try it.** What should a reliability plot label on its two axes, and why show group sizes?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-15-4)

**You’re ready to continue when you can read a reliability plot by checking its two axes and the number of cases behind each point** on the closing exercise and explain how you checked your answer.

**Next unit.** [15.5 · Error Analysis](../05-error-analysis/README.md#error-analysis). There you will compare errors across a meaningful slice of evaluation calls.

<!-- learning-navigation: start 15.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 13 of 22 in this chapter**
> 📍 Course step 288 of 579 · Current lesson 15.4
>
> **[Next → 15.5 Error Analysis](../05-error-analysis/README.md#error-analysis)**
>
> [← Previous · 15.3.1 Measure Mistakes on Ordered Ratings](../03-metrics-for-other-tasks/01-measure-mistakes-on-ordered-ratings.md#measure-mistakes-on-ordered-ratings)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-4)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/04-visualization-for-model-evaluation/figures/15-4.png)

<!-- learning-navigation: end 15.4 bottom -->
