<!-- node-id: 7.4; role: topic -->
# Handling outliers

**By the end of this unit, you can investigate an extreme measurement before choosing a response.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → 7.4 Handling Outliers

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 7.4.1 | Section | [Detection methods](01-detection-methods.md#detection-methods) |
| 7.4.2 | Section | [Handling strategies](02-handling-strategies.md#handling-strategies) |
| 7.4.3 | Section | [Choose a robust response to an extreme value](03-choose-a-response.md#choose-a-robust-response-to-an-extreme-value) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule)

**Build on the parent lesson.** [7 · Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) introduces how to choose how to handle a replay, a missing count and an invalid count.

**Before you start.** An unusual value is far from many others. An invalid value breaks a rule about what can happen. The two judgments use different evidence. [Revisit 6.3 · Univariate Analysis](../../06-exploratory-data-analysis-eda/03-univariate-analysis/README.md#inspect-one-distribution-at-a-time).

<!-- unit-reading-map -->

**In this unit**

[1. Handling outliers](#lesson-7-4-part-1) · [2. Work it out · Investigate an extreme measurement before choosing a response](#lesson-7-4-part-2) · [3. Model and app · What separates a count of six from a count of minus three?](#lesson-7-4-part-3) · [Practice and answers](#lesson-7-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 18 of 33 in this chapter**
> 📍 Course step 120 of 579 · Current lesson 7.4
>
> **[Next → 7.4.1 Detection methods](01-detection-methods.md#detection-methods)**
>
> [← Previous · 7.3.3 Check values together](../03-fixing-inconsistent-data/03-validating-data.md#check-values-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7.4)

<!-- learning-navigation: end 7.4 top -->

</details>

<a id="lesson-7-4-part-1"></a>

<p class="lesson-band"><strong>Topic 7.4 / Steps 1–3 · Handling outliers</strong></p>

<a id="lesson-7-4-step-1"></a>

## 1. Introduction: build intuition

A value of nine exceeds every observed training count. What should you do when a meter reports 40 beside readings of 10, 12, 14, 16 and 18?

Investigate extremes using units, input rules and the training distribution before applying a cap.

<a id="lesson-7-4-step-2"></a>

## 2. What it is and why it matters

A reading is one observation from the meter, measured in units. Compare the numbers before deciding whether to change anything. The ordinary group rises by two units each time. From 18 to 40 is a jump of 22 units. An outlier is unusual relative to a stated group. It asks for investigation. A change in the source process can produce a real extreme.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Flag an unusual value for source review. Change its stored measurement only when the evidence justifies the change.

Investigate an extreme measurement before choosing a treatment. A valid unusual caller may particularly need a reliable prediction.

<a id="lesson-7-4-part-2"></a>

<p class="lesson-band"><strong>Topic 7.4 / Steps 4–5 · Work it out · Investigate an extreme measurement before choosing a response</strong></p>

<a id="lesson-7-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-05-0 | 5 | email | 1 |

One earlier contact and five earlier contacts have the same unit. Their numerical distance depends on the scale chosen for analysis.

**Miniature example.**

![Meter readings at 10, 12, 14, 16, 18 and 40 units. The gap from 18 to 40 is 22 units.](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.png)

Look first at the marks from 10 to 18, then follow the empty gap to 40. Each dot represents one reading. The horizontal axis starts at zero units. The marks share one scale.

<a id="lesson-7-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A value of nine exceeds every observed training count. Use this case to investigate an extreme measurement before choosing a response.

**Worked reasoning.** It could still describe a real caller. Check its meaning and source before editing it.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>readings</code> | <code>[10, 12, 14, 16, 18, 40]</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

Work in the course folder. Run `python examples/cleaning/7.4.py` to execute these lines.

```python
readings = [10, 12, 14, 16, 18, 40]
print(40 - 18)
print(40 > 30)
```

Expected output

```text
22
True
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

<a id="lesson-7-4-part-3"></a>

<p class="lesson-band"><strong>Topic 7.4 / Steps 6–7 · Model and app · What separates a count of six from a count of minus three?</strong></p>

<a id="lesson-7-4-step-6"></a>

## 6. Show how to apply the concept to a model

Six is plausible but outside the observed training range. A negative count is invalid.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Investigate extremes using units, input rules and the training distribution before applying a cap.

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

<a id="quiz-7.4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> With a declared practice review limit of 30 units, classify new readings 14 and 42. A source log confirms 42 during a pressure test. Explain your next action. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Compare each value with 30, then use the source evidence.

</details>

[Worked answer](solutions/7.4.md) · [Fresh retry](practice/7.4.md)

**Ready?** Explain the result and the source check it supports. If you need help, revisit this worked example and try the linked fresh case. Change one value first, predict the output and run the code to check it.

[Research record](../../docs/cleaning-sources.md) · [Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

## Continue

[Detection and visual methods](01-detection-methods.md) · [Handling strategies](02-handling-strategies.md) · [Compare summaries](03-choose-a-response.md) · [Clean the order files](../../40-clean-your-first-dataset/README.md)

Statistical and model-based detection extensions follow the visual methods on the detection page. Read the worked prerequisite bridges before using them.

<a id="lesson-7-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Investigate extremes using units, input rules and the training distribution before applying a cap.

**Check your understanding.** What separates a count of six from a count of minus three?

**Try it.** A new customer has six prior contacts although fitting counts ended at five. Is that enough reason to reject the request?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-4)

**You’re ready to continue when you can investigate an extreme measurement before choosing a response** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.4.1 · Detection Methods](01-detection-methods.md#detection-methods). There you will distinguish a detection signal from evidence that a record is wrong.

<!-- learning-navigation: start 7.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 18 of 33 in this chapter**
> 📍 Course step 120 of 579 · Current lesson 7.4
>
> **[Next → 7.4.1 Detection methods](01-detection-methods.md#detection-methods)**
>
> [← Previous · 7.3.3 Check values together](../03-fixing-inconsistent-data/03-validating-data.md#check-values-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7.4)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.png)

<!-- learning-navigation: end 7.4 bottom -->
