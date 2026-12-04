<!-- node-id: 7.4.2; role: section -->
# Handling strategies

**By the end of this unit, you can choose a documented response when an unusual value is verified as real.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.4 Handling Outliers](README.md#handling-outliers) → 7.4.2 Handling Strategies

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule)

**Build on the parent lesson.** [7.4 · Handling Outliers](README.md#handling-outliers) introduces how to investigate an extreme measurement before choosing a response.

**Before you start.** An unusual value is far from many others. An invalid value breaks a rule about what can happen. The two judgments use different evidence. [Revisit 6.3 · Univariate Analysis](../../06-exploratory-data-analysis-eda/03-univariate-analysis/README.md#inspect-one-distribution-at-a-time).

<!-- unit-reading-map -->

**In this unit**

[1. Handling strategies](#lesson-7-4-2-part-1) · [2. Work it out · Choose a documented response when an unusual value is verified as real](#lesson-7-4-2-part-2) · [3. Model and app · What would clipping a valid six to five change?](#lesson-7-4-2-part-3) · [Practice and answers](#lesson-7-4-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.4.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 23 of 33 in this chapter**
> 📍 Course step 125 of 579 · Current lesson 7.4.2
>
> **[Next → 7.4.3 Choose a robust response to an extreme value](03-choose-a-response.md#choose-a-robust-response-to-an-extreme-value)**
>
> [← Previous · 7.4.1.3 Model-based methods](01-detection-methods.md#model-based-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7.4.2)

<!-- learning-navigation: end 7.4.2 top -->

</details>

<a id="lesson-7-4-2-part-1"></a>

<p class="lesson-band"><strong>Section 7.4.2 / Steps 1–3 · Handling strategies</strong></p>

<a id="lesson-7-4-2-step-1"></a>

## 1. Introduction: build intuition

If nine contacts is confirmed, keeping nine retains the observation. Should a large value stay?

Distinguish retaining, flagging, clipping and quarantining.

<a id="lesson-7-4-2-step-2"></a>

## 2. What it is and why it matters

Use the same meter readings. A technician confirms 40 during a pressure test. Keep it with the test context. In a separate record a reported negative count of items is impossible under the counting contract. Put that row aside for investigation. Capping replaces large values with a boundary and loses their original magnitude, so approve it for a stated task and retain raw data. Here clipping 40 to 30 changes ten units.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-4-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Flag an unusual value for source review. Change its stored measurement only when the evidence justifies the change.

Choose between retaining, flagging, transforming and excluding based on the source evidence and the cost of each action.

<a id="lesson-7-4-2-part-2"></a>

<p class="lesson-band"><strong>Section 7.4.2 / Steps 4–5 · Work it out · Choose a documented response when an unusual value is verified as real</strong></p>

<a id="lesson-7-4-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-05-0 | 5 | email | 1 |

One earlier contact and five earlier contacts have the same unit. Their numerical distance depends on the scale chosen for analysis.

**Miniature example.**

![Meter readings at 10, 12, 14, 16, 18 and 40 units. The gap from 18 to 40 is 22 units.](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.2.png)

Look first at the marks from 10 to 18, then follow the empty gap to 40. Each dot represents one reading. The horizontal axis starts at zero units. The marks share one scale.

<a id="lesson-7-4-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If nine contacts is confirmed, keeping nine retains the observation. Use this case to choose a documented response when an unusual value is verified as real.

**Worked reasoning.** Capping it at five changes the input. Preserve the raw count when comparing these choices.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.4.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>original</code> | <code>40</code> |
| Line 2 · <code>capped</code> | <code>30</code> |
| Terminal · final line | <code>10</code> |

</details>

**Run the miniature calculation.**

Work in the course folder. Run `python examples/cleaning/7.4.2.py` to execute these lines.

```python
original = 40
capped = min(original, 30)
print(original, capped)
print(original - capped)
```

Expected output

```text
40 30
10
```

The square brackets hold readings in order. A comma separates them. `print` displays the result. The greater-than sign asks whether the left value is larger. `True` answers yes and `False` answers no. `for` repeats the indented action for each reading. In the gap calculation `-1` selects the last item and `-2` the one before it. The minus between them subtracts. Imported `mean` and `median` functions calculate the summaries described above. `round` displays two decimal places. If a name is unknown, check its spelling and run every line from the top.

<details markdown="1"><summary>Shared project comparison · scale</summary>

**Hand check on the call records.** For count 1 subtract the saved mean 2.625, then divide by the saved scale 1.653595: about −0.982708. Separately, a min–max transformation fitted on 0 to 5 would turn the constructed probe 6 into 6/5 = 1.2.

From the course folder run `python projects/pre-call/course_cases.py scale`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (scale)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `standardized_one` = `-0.982708`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scale = run(["scale"])["scale"]
    print(round((1 - scale["saved_mean"]) / scale["saved_scale"], 6))

</details>

<a id="lesson-7-4-2-part-3"></a>

<p class="lesson-band"><strong>Section 7.4.2 / Steps 6–7 · Model and app · What would clipping a valid six to five change?</strong></p>

<a id="lesson-7-4-2-step-6"></a>

## 6. Show how to apply the concept to a model

It would force two distinct counts to share a representation. Any such policy needs to be fitted or declared and evaluated consistently.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-4-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Each implies a different treatment of an incoming value.

The user enters a whole contact count. The backend performs the saved subtraction and division once. Sending a pre-scaled decimal breaches the raw-input contract.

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

<a id="quiz-7.4.2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> A meter reading of 45 is confirmed by its source. A count field contains the text many. Decide how each is handled and preserve the original values. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Check validity and unusualness separately.

</details>

[Worked answer](solutions/7.4.2.md) · [Fresh retry](practice/7.4.2.md)

**Ready?** Explain the result and the source check it supports. If you need help, revisit this worked example and try the linked fresh case. Change one value first, predict the output and run the code to check it.

[Research record](../../docs/cleaning-sources.md) · [Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

<a id="lesson-7-4-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Distinguish retaining, flagging, clipping and quarantining. Each implies a different treatment of an incoming value.

**Check your understanding.** What would clipping a valid six to five change?

**Try it.** A high contact count is verified as real. Compare flagging it with capping it at the training maximum.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-4-2)

**You’re ready to continue when you can choose a documented response when an unusual value is verified as real** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.4.3 · Choose a Robust Response to an Extreme Value](03-choose-a-response.md#choose-a-robust-response-to-an-extreme-value). There you will compare how a correction to one extreme value affects different centers.

<!-- learning-navigation: start 7.4.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 23 of 33 in this chapter**
> 📍 Course step 125 of 579 · Current lesson 7.4.2
>
> **[Next → 7.4.3 Choose a robust response to an extreme value](03-choose-a-response.md#choose-a-robust-response-to-an-extreme-value)**
>
> [← Previous · 7.4.1.3 Model-based methods](01-detection-methods.md#model-based-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7.4.2)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.2.png)

<!-- learning-navigation: end 7.4.2 bottom -->
