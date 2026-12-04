<!-- node-id: 7.4.1; role: section -->
# Detection methods

**By the end of this unit, you can distinguish a detection signal from evidence that a record is wrong.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.4 Handling Outliers](README.md#handling-outliers) → 7.4.1 Detection Methods

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 7.4.1.1 | Subsection | [Visual methods](01-detection-methods.md#visual-methods) |
| 7.4.1.2 | Subsection | [Statistical methods](01-detection-methods.md#statistical-methods) |
| 7.4.1.3 | Subsection | [Model-based methods](01-detection-methods.md#model-based-methods) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule)

**Build on the parent lesson.** [7.4 · Handling Outliers](README.md#handling-outliers) introduces how to investigate an extreme measurement before choosing a response.

**Before you start.** An unusual value is far from many others. An invalid value breaks a rule about what can happen. The two judgments use different evidence. [Revisit 6.3 · Univariate Analysis](../../06-exploratory-data-analysis-eda/03-univariate-analysis/README.md#inspect-one-distribution-at-a-time).

<!-- unit-reading-map -->

**In this unit**

[1. Detection methods](#lesson-7-4-1-part-1) · [2. Work it out · Distinguish a detection signal from evidence that a record is wrong](#lesson-7-4-1-part-2) · [3. Model and app · Why compare a count with training values before looking at final outcomes?](#lesson-7-4-1-part-3) · [Practice and answers](#lesson-7-4-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 19 of 33 in this chapter**
> 📍 Course step 121 of 579 · Current lesson 7.4.1
>
> **[Next → 7.4.1.1 Visual methods](#visual-methods)**
>
> [← Previous · 7.4 Handling outliers](README.md#handling-outliers)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7.4.1)

<!-- learning-navigation: end 7.4.1 top -->

</details>

<a id="lesson-7-4-1-part-1"></a>

<p class="lesson-band"><strong>Section 7.4.1 / Steps 1–3 · Detection methods</strong></p>

<a id="lesson-7-4-1-step-1"></a>

## 1. Introduction: build intuition

A single large value stands apart on a plot. How can a simple review policy point you toward an unusual value?

Choose a detection rule that identifies a reason for investigation.

<a id="lesson-7-4-1-step-2"></a>

## 2. What it is and why it matters

Freeze a practice review limit of 30 units before checking these observations. For 18, ask whether 18 is greater than 30. It is smaller, so it receives no flag. For 40 the answer is yes. This policy tells a person where to look first. Choosing a statistical or learned detector requires the later methods in the curriculum.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-4-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Flag an unusual value for source review. Change its stored measurement only when the evidence justifies the change.

Choose a detector that matches the suspected failure: an extreme count and an uncommon count-channel combination are different cases.

<a id="lesson-7-4-1-part-2"></a>

<p class="lesson-band"><strong>Section 7.4.1 / Steps 4–5 · Work it out · Distinguish a detection signal from evidence that a record is wrong</strong></p>

<a id="lesson-7-4-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-05-0 | 5 | email | 1 |

One earlier contact and five earlier contacts have the same unit. Their numerical distance depends on the scale chosen for analysis.

**Miniature example.**

![Meter readings at 10, 12, 14, 16, 18 and 40 units. The gap from 18 to 40 is 22 units.](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.1.png)

Look first at the marks from 10 to 18, then follow the empty gap to 40. Each dot represents one reading. The horizontal axis starts at zero units. The marks share one scale.

<a id="lesson-7-4-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A single large value stands apart on a plot. Use this case to distinguish a detection signal from evidence that a record is wrong.

**Worked reasoning.** Mark it for inspection and recover its source record. A detector supplies the flag, while the domain evidence determines what to do.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.4.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>readings</code> | <code>[10, 12, 14, 16, 18, 40]</code> |
| Terminal · final line | <code>40 True</code> |

</details>

**Run the miniature calculation.**

Work in the course folder. Run `python examples/cleaning/7.4.1.py` to execute these lines.

```python
readings = [10, 12, 14, 16, 18, 40]
for value in readings:
    print(value, value > 30)
```

Expected output

```text
10 False
12 False
14 False
16 False
18 False
40 True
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

<a id="lesson-7-4-1-part-3"></a>

<p class="lesson-band"><strong>Section 7.4.1 / Steps 6–7 · Model and app · Why compare a count with training values before looking at final outcomes?</strong></p>

<a id="lesson-7-4-1-step-6"></a>

## 6. Show how to apply the concept to a model

The detection reference should reflect information available during fitting. Future cases are evidence for evaluation.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-4-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

A flag alone cannot establish corruption.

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

<a id="quiz-7.4.1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use the same limit on 29, 30 and 31. Write the three flags and explain which value exactly at the boundary receives. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Greater than excludes equality.

</details>

[Worked answer](solutions/7.4.1.md) · [Fresh retry](practice/7.4.1.md)

**Ready?** Explain the result and the source check it supports. If you need help, revisit this worked example and try the linked fresh case. Change one value first, predict the output and run the code to check it.

[Research record](../../docs/cleaning-sources.md) · [Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

<a id="lesson-7-4-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Choose a detection rule that identifies a reason for investigation. A flag alone cannot establish corruption.

**Check your understanding.** Why compare a count with training values before looking at final outcomes?

**Try it.** Describe one univariate and one multivariate outlier check for a call.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-4-1)

**You’re ready to continue when you can distinguish a detection signal from evidence that a record is wrong** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.4.1.1 · Visual Methods](01-detection-methods.md#visual-methods). There you will locate the largest gap between plotted counts and propose a source check.

<!-- learning-navigation: start 7.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 19 of 33 in this chapter**
> 📍 Course step 121 of 579 · Current lesson 7.4.1
>
> **[Next → 7.4.1.1 Visual methods](#visual-methods)**
>
> [← Previous · 7.4 Handling outliers](README.md#handling-outliers)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7.4.1)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.1.png)

<!-- learning-navigation: end 7.4.1 bottom -->
<!-- node-id: 7.4.1.1; role: subsection -->
## Visual methods

**By the end of this unit, you can locate the largest gap between plotted counts and propose a source check.**

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.4 Handling Outliers](README.md#handling-outliers) → [7.4.1 Detection Methods](01-detection-methods.md#detection-methods) → 7.4.1.1 Visual Methods

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule)

**Build on the parent lesson.** [7.4.1 · Detection Methods](01-detection-methods.md#detection-methods) introduces how to distinguish a detection signal from evidence that a record is wrong.

**Before you start.** An unusual value is far from many others. An invalid value breaks a rule about what can happen. The two judgments use different evidence. [Revisit 6.3 · Univariate Analysis](../../06-exploratory-data-analysis-eda/03-univariate-analysis/README.md#inspect-one-distribution-at-a-time).

<!-- unit-reading-map -->

**In this unit**

[1. Visual methods](#lesson-7-4-1-1-part-1) · [2. Work it out · Locate the largest gap between plotted counts and propose a source check](#lesson-7-4-1-1-part-2) · [3. Model and app · Where would six sit on the contact-count axis?](#lesson-7-4-1-1-part-3) · [Practice and answers](#lesson-7-4-1-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.4.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 20 of 33 in this chapter**
> 📍 Course step 122 of 579 · Current lesson 7.4.1.1
>
> **[Next → 7.4.1.2 Statistical methods](#statistical-methods)**
>
> [← Previous · 7.4.1 Detection methods](#detection-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7.4.1.1)

<!-- learning-navigation: end 7.4.1.1 top -->

</details>

<a id="lesson-7-4-1-1-part-1"></a>

<p class="lesson-band"><strong>Subsection 7.4.1.1 / Steps 1–3 · Visual methods</strong></p>

<a id="lesson-7-4-1-1-step-1"></a>

### 1. Introduction: build intuition

Place 1, 2 and 9 on a number line. Where should you look first on the number line?

Plot the observed training distribution with units and an explicit mark for an outside-range probe.

<a id="lesson-7-4-1-1-step-2"></a>

### 2. What it is and why it matters

Start at zero, then follow the marks to 10 through 18. The mark at 40 is separated by a large empty gap. All marks measure the same kind of meter reading. A picture can suggest a question about the source or unit. It cannot prove the last reading is wrong.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-4-1-1-step-3"></a>

### 3. When and where to use it

**Choose the situation.** Flag an unusual value for source review. Change its stored measurement only when the evidence justifies the change.

Use a number line or distribution plot to see gaps, clusters and isolated values before setting a cutoff.

<a id="lesson-7-4-1-1-part-2"></a>

<p class="lesson-band"><strong>Subsection 7.4.1.1 / Steps 4–5 · Work it out · Locate the largest gap between plotted counts and propose a source check</strong></p>

<a id="lesson-7-4-1-1-step-4"></a>

### 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-05-0 | 5 | email | 1 |

One earlier contact and five earlier contacts have the same unit. Their numerical distance depends on the scale chosen for analysis.

**Miniature example.**

![Meter readings at 10, 12, 14, 16, 18 and 40 units. The gap from 18 to 40 is 22 units.](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.1.1.png)

Look first at the marks from 10 to 18, then follow the empty gap to 40. Each dot represents one reading. The horizontal axis starts at zero units. The marks share one scale.

<a id="lesson-7-4-1-1-step-5"></a>

### 5. Show how to fix or correctly handle the problem

**Try this before running code.** Place 1, 2 and 9 on a number line. Use this case to locate the largest gap between plotted counts and propose a source check.

**Worked reasoning.** The gaps are one and seven. The larger gap identifies a value to inspect before deciding whether it is an error.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.4.1.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>readings</code> | <code>[10, 12, 14, 16, 18, 40]</code> |
| Terminal · final line | <code>22</code> |

</details>

**Run the miniature calculation.**

Work in the course folder. Run `python examples/cleaning/7.4.1.1.py` to execute these lines.

```python
readings = [10, 12, 14, 16, 18, 40]
print(readings[-1] - readings[-2])
```

Expected output

```text
22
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

<a id="lesson-7-4-1-1-part-3"></a>

<p class="lesson-band"><strong>Subsection 7.4.1.1 / Steps 6–7 · Model and app · Where would six sit on the contact-count axis?</strong></p>

<a id="lesson-7-4-1-1-step-6"></a>

### 6. Show how to apply the concept to a model

One whole contact beyond the training maximum of five. Mark it as a constructed probe, not a collected observation.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-4-1-1-step-7"></a>

### 7. Show the complete client-application-to-model flow

Plot the observed training distribution with units and an explicit mark for an outside-range probe.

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

<a id="quiz-7.4.1.1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

### Practical quiz

> [!TIP]
> Draw marks at 11, 13, 15, 17 and 39 on a scale from zero to 45. Describe the largest adjacent gap with its unit. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Compare neighboring values in sorted order.

</details>

[Worked answer](solutions/7.4.1.1.md) · [Fresh retry](practice/7.4.1.1.md)

**Ready?** Explain the result and the source check it supports. If you need help, revisit this worked example and try the linked fresh case. Change one value first, predict the output and run the code to check it.

[Research record](../../docs/cleaning-sources.md) · [Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

<a id="lesson-7-4-1-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Plot the observed training distribution with units and an explicit mark for an outside-range probe.

**Check your understanding.** Where would six sit on the contact-count axis?

**Try it.** Plot illustrative counts 0, 1, 2 and 12 on a number line. Which gap merits inspection and what would you ask the source?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-4-1-1)

**You’re ready to continue when you can locate the largest gap between plotted counts and propose a source check** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.4.1.2 · Statistical Methods](01-detection-methods.md#statistical-methods). There you will calculate an outlier fence and test a new count against it.

<!-- learning-navigation: start 7.4.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 20 of 33 in this chapter**
> 📍 Course step 122 of 579 · Current lesson 7.4.1.1
>
> **[Next → 7.4.1.2 Statistical methods](#statistical-methods)**
>
> [← Previous · 7.4.1 Detection methods](#detection-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7.4.1.1)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.1.1.png)

<!-- learning-navigation: end 7.4.1.1 bottom -->
<!-- node-id: 7.4.1.2; role: subsection -->
## Statistical methods

**By the end of this unit, you can calculate an outlier fence and test a new count against it.**

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.4 Handling Outliers](README.md#handling-outliers) → [7.4.1 Detection Methods](01-detection-methods.md#detection-methods) → 7.4.1.2 Statistical Methods

**Before you begin.** [7.4.1.1 · Visual methods](01-detection-methods.md#visual-methods) · [7.4.3 · Choose a robust response to an extreme value](03-choose-a-response.md#choose-a-robust-response-to-an-extreme-value)

**Build on the parent lesson.** [7.4.1 · Detection Methods](01-detection-methods.md#detection-methods) introduces how to distinguish a detection signal from evidence that a record is wrong.

**Before you start.** Sort the observed counts. The lower and upper quartiles mark approximately one quarter and three quarters of the way through that ordered list. Their difference is the interquartile range. [Revisit 7.4.1.1 · Visual Methods](01-detection-methods.md#visual-methods).

<!-- unit-reading-map -->

**In this unit**

[1. Statistical methods](#lesson-7-4-1-2-part-1) · [2. Fit a review fence to the observed training counts](#lesson-7-4-1-2-part-2) · [3. Follow a flagged count through the unchanged scoring service](#lesson-7-4-1-2-part-3) · [Practice and answers](#lesson-7-4-1-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.4.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 21 of 33 in this chapter**
> 📍 Course step 123 of 579 · Current lesson 7.4.1.2
>
> **[Next → 7.4.1.3 Model-based methods](#model-based-methods)**
>
> [← Previous · 7.4.1.1 Visual methods](#visual-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7.4.1.2)

<!-- learning-navigation: end 7.4.1.2 top -->

</details>

<a id="lesson-7-4-1-2-part-1"></a>

<p class="lesson-band"><strong>Subsection 7.4.1.2 / Steps 1–3 · Statistical methods</strong></p>

<a id="lesson-7-4-1-2-step-1"></a>

### 1. Introduction: build intuition

With lower and upper quartiles 1 and 4, the middle spread is 3. Can the largest value hide inside the average used to detect it?

Statistical cutoffs depend on the reference distribution and its sample size.

<a id="lesson-7-4-1-2-step-2"></a>

### 2. What it is and why it matters

This extension needs the [mean and median bridge](../../33-math-bridge/01-arithmetic/01-compare-units.md) and [compare summaries](03-choose-a-response.md). A distance says how far apart numbers lie. The absolute value, written `abs` in Python, makes a distance nonnegative. Subtract the center from an observation, then divide by a measure of spread to express its distance in spread-sized steps.

For 10, 15, 20 and 1000 units, add to get 1045 and divide by four to get a mean of 261.25 units. The population standard deviation is the square root of the mean squared distances from this mean. Squaring means multiplying a number by itself. A square root reverses squaring. This summary of spread is about 426.53 units. The z-score for 1000 is `(1000 - 261.25) / 426.53`, about 1.732. A rule flagging absolute z-scores above three misses 1000. The extreme moved both the center and the spread used to judge it. This is masking. The familiar three-spread policy needs a suitable distributional context, such as a roughly bell-shaped stable population. Skew, small samples and multiple unusual points undermine a simple interpretation.

The median is halfway between 15 and 20, giving 17.5. Distances from it are 7.5, 2.5, 2.5 and 982.5. Their median is 5, called the median absolute deviation or MAD. A modified z-score multiplies the distance divided by MAD by 0.6745. For 1000 it is about 132.539. The conventional absolute cutoff 3.5 flags it. The constant aligns MAD with standard deviation in a normal distribution. This policy still needs context and a nonzero MAD.

Quartiles split a sorted distribution into four parts. For this demonstration, Python's inclusive interpolation places the first quartile one quarter through the gap from 10 to 15, at 13.75. Its third quartile is one quarter through the gap from 20 to 1000, at 265. The difference is 251.25, the interquartile range or IQR. Subtract 1.5 IQR from the first quartile and add 1.5 IQR to the third. The fences are -363.125 and 641.875 units. The value 1000 is beyond the upper fence. Quantile conventions differ, especially on four values. Record the convention before comparing results. This fixture uses population spread and inclusive quartiles. In a predictive workflow compute permitted statistical thresholds from fitting data only and save them.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-4-1-2-step-3"></a>

### 3. When and where to use it

**Choose the situation.** Use the statistical fence to screen measured counts. A negative count already breaks a domain rule before its statistical position matters.

Use a fitted statistical fence to flag observations for review. Validate impossible values separately with the input contract.

<a id="lesson-7-4-1-2-part-2"></a>

<p class="lesson-band"><strong>Subsection 7.4.1.2 / Steps 4–5 · Fit a review fence to the observed training counts</strong></p>

<a id="lesson-7-4-1-2-step-4"></a>

### 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-05-0 | 5 | email | 1 |

The two observed values are 1 and 5 contacts. Five is the largest count observed in this training cohort. Imagine two incoming probes, 6 and 9. Both exceed that maximum. The statistical rule below treats them differently because its fence depends on the middle half of the training observations.

![Training count frequencies from zero through five, with constructed counts six and nine on a separate row and an upper review fence at 8.5 contacts.](../../assets/figures/pre-call/count-fences.png)

The six bars count the 88 measured training inputs. The circle and triangle on the lower row are constructed probes. Only the triangle lies beyond the dashed review fence. [Reproduce the figure and the checks](../../projects/pre-call/count_fences.py)

**Miniature example.**

![For the sample 10, 15, 20, 1000, z-score has no flag, modified z-score and IQR each flag 1000.](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.1.2.png)

Read each rule and its result. The ordinary z-score flags no reading. The modified z-score and the IQR rule both flag 1000.

<a id="lesson-7-4-1-2-step-5"></a>

### 5. Show how to fix or correctly handle the problem

**Try this before running code.** With lower and upper quartiles 1 and 4, the middle spread is 3. Use this case to calculate an outlier fence and test a new count against it.

**Worked reasoning.** Add 1.5 times 3 to 4 to get 8.5. Six stays inside and nine crosses the fence.

**Manual calculation on the call data.** Use only the 88 measured counts in the first 96 accepted opportunities. Keep the eight blanks out of this distribution. With inclusive quartiles, the lower quartile is 1 contact and the upper quartile is 4. Their difference, the interquartile range (IQR), is 3 contacts. Multiply that difference by 1.5 to get 4.5. Subtract 4.5 from 1 and add 4.5 to 4 to get the review fences −3.5 and 8.5.

| Constructed probe | Beyond the observed maximum of 5? | Above the upper fence of 8.5? |
|---|---|---|
| 6 prior contacts | Yes | No |
| 9 prior contacts | Yes | Yes |

Run `python projects/pre-call/count_fences.py` from the course root. The program reads the rows, learns the fences from measured fitting-cohort counts, plots the probes separately and reproduces both decisions. The lower statistical fence is negative. The application still rejects a negative contact count according to the field contract.

**Compare detectors on the miniature.** The next program uses four separate illustrative readings to show why the choice of center and spread matters. Trace the ordinary z-score, then compare its conclusion with the median-based score and the IQR fence.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.4.1.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>readings</code> | <code>[10, 15, 20, 1000]</code> |
| Line 3 · <code>center</code> | <code>261.25</code> |
| Line 12 · <code>upper</code> | <code>641.875</code> |
| Terminal · final line | <code>IQR flag True</code> |

</details>

**Run the miniature calculation.**

Run `python examples/cleaning/7.4.1.2.py` from the course folder. The supplied [script](../../examples/cleaning/7.4.1.2.py) contains these lines.

```python
from statistics import mean, median, pstdev, quantiles
readings = [10, 15, 20, 1000]
center = mean(readings)
spread = pstdev(readings)
z = (1000 - center) / spread
middle = median(readings)
mad = median([abs(value - middle) for value in readings])
modified_z = 0.6745 * (1000 - middle) / mad
q1, _, q3 = quantiles(readings, method="inclusive")
iqr = q3 - q1
lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr
print("mean", center, "z", round(z, 3), "flag", abs(z) > 3)
print("median", middle, "MAD", mad, "modified", round(modified_z, 3))
print("quartiles", q1, q3, "fences", lower, upper)
print("IQR flag", 1000 < lower or 1000 > upper)
```

Expected output

```text
mean 261.25 z 1.732 flag False
median 17.5 MAD 5.0 modified 132.539
quartiles 13.75 265.0 fences -363.125 641.875
IQR flag True
```

Python evaluates the multiplication `*` and division `/` in the written expressions. `abs` makes a distance nonnegative. `round` controls printed decimal places. An underscore receives a result this calculation does not use. The double brackets in model inputs mean a table containing one row per observation and one column per feature. `.fit` learns from the supplied training table. `.predict` applies the stored model. If Python cannot import sklearn, install the pinned packages above into the interpreter used for this command.

<a id="lesson-7-4-1-2-part-3"></a>

<p class="lesson-band"><strong>Subsection 7.4.1.2 / Steps 6–7 · Follow a flagged count through the unchanged scoring service</strong></p>

<a id="lesson-7-4-1-2-step-6"></a>

### 6. Show how to apply the concept to a model

Use the fence as a training-fitted diagnostic alongside a model. In this example a flag sends a count for inspection. It does not cap, delete or alter the raw input. If you propose changing flagged values, fit the rule separately inside each development training fold and compare the resulting model on held-out customers. The existing scorer uses the saved standardization and does not apply the fence.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-4-1-2-step-7"></a>

### 7. Show the complete client-application-to-model flow

Try the constructed probe of nine earlier contacts and planned email. The diagnostic flags it, while the production-shaped demo contract accepts a valid whole count. The client sends nine in raw count units. The frozen backend validates and scales the value, calculates a probability and returns its ordinary response. Its unknown_channel field concerns the channel only. The statistical flag is displayed in the lesson figure, not returned by the scoring API.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 9,
      "channel": "email"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.20377844792340946,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **20.4%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-7.4.1.2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

### Practical quiz

> [!TIP]
> Use the same calculations on [2, 4, 6, 40]. Report the z flag, modified-z flag and IQR flag. Include the inclusive fences and explain why the flags may disagree. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

The z score uses the mean and spread of all four fitting readings. Sorting places the median between 4 and 6.

</details>

[Worked answer](solutions/7.4.1.2.md) · [Fresh retry](practice/7.4.1.2.md)

**Ready?** Continue when you can reproduce the result and explain what the rule can establish. Otherwise revisit the calculation, change one number, and use the fresh retry before opening its answer.

[Research record](../../docs/cleaning-sources.md) · [Compare responses](03-choose-a-response.md) · [Topic](README.md) · [Home](../../README.md)

<a id="lesson-7-4-1-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Statistical cutoffs depend on the reference distribution and its sample size.

**Check your understanding.** Can a z-score alone prove a large contact count is an error?

**Try it.** Suppose training counts are 1, 1, 2, 2, 3, 3 and 10. Using inclusive quartiles, would the upper 1.5-IQR fence flag 10?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-4-1-2)

**You’re ready to continue when you can calculate an outlier fence and test a new count against it** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.4.1.3 · Model-Based Methods](01-detection-methods.md#model-based-methods). There you will explain why an unusual pair of individually familiar values can trigger an anomaly detector.

<!-- learning-navigation: start 7.4.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 21 of 33 in this chapter**
> 📍 Course step 123 of 579 · Current lesson 7.4.1.2
>
> **[Next → 7.4.1.3 Model-based methods](#model-based-methods)**
>
> [← Previous · 7.4.1.1 Visual methods](#visual-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7.4.1.2)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.1.2.png)

<!-- learning-navigation: end 7.4.1.2 bottom -->
<!-- node-id: 7.4.1.3; role: subsection -->
## Model-based methods

**By the end of this unit, you can explain why an unusual pair of individually familiar values can trigger an anomaly detector.**

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.4 Handling Outliers](README.md#handling-outliers) → [7.4.1 Detection Methods](01-detection-methods.md#detection-methods) → 7.4.1.3 Model-Based Methods

**Before you begin.** [7.4.1.1 · Visual methods](01-detection-methods.md#visual-methods) · [7.4.3 · Choose a robust response to an extreme value](03-choose-a-response.md#choose-a-robust-response-to-an-extreme-value)

**Build on the parent lesson.** [7.4.1 · Detection Methods](01-detection-methods.md#detection-methods) introduces how to distinguish a detection signal from evidence that a record is wrong.

**Before you start.** An unusual value is far from many others. An invalid value breaks a rule about what can happen. The two judgments use different evidence. [Revisit 6.3 · Univariate Analysis](../../06-exploratory-data-analysis-eda/03-univariate-analysis/README.md#inspect-one-distribution-at-a-time).

<!-- unit-reading-map -->

**In this unit**

[1. Model-based methods](#lesson-7-4-1-3-part-1) · [2. Work it out · Explain why an unusual pair of individually familiar values can trigger an anomaly detector](#lesson-7-4-1-3-part-2) · [3. Model and app · Why might one prior contact and phone be unusual despite both values appearing individually?](#lesson-7-4-1-3-part-3) · [Practice and answers](#lesson-7-4-1-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.4.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 22 of 33 in this chapter**
> 📍 Course step 124 of 579 · Current lesson 7.4.1.3
>
> **[Next → 7.4.2 Handling strategies](02-handling-strategies.md#handling-strategies)**
>
> [← Previous · 7.4.1.2 Statistical methods](#statistical-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7.4.1.3)

<!-- learning-navigation: end 7.4.1.3 top -->

</details>

<a id="lesson-7-4-1-3-part-1"></a>

<p class="lesson-band"><strong>Subsection 7.4.1.3 / Steps 1–3 · Model-based methods</strong></p>

<a id="lesson-7-4-1-3-step-1"></a>

### 1. Introduction: build intuition

Suppose all observed phone records have small counts and all high counts are emails. Can a fitted detector help identify an unfamiliar reading?

An anomaly detector can also flag an unusual combination of individually familiar values.

<a id="lesson-7-4-1-3-step-2"></a>

### 2. What it is and why it matters

Begin with the training-only rule principle from [the saved cleaning contract](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md). This extension uses a small installed library and CPU. From the course folder run `python -m pip install scikit-learn==1.6.1 numpy==2.2.3 scipy==1.15.1 joblib==1.4.2 threadpoolctl==3.5.0` if the production environment is unavailable. These are the versions used for the checked example. Internet access is needed for installation. The installed demonstration runs offline.

Isolation Forest repeatedly splits training observations using randomly selected features and split values. An observation isolated in fewer splits tends to be more unusual. A feature is a value available when you make the decision. Here each observation has one feature, its meter reading. The seed 7 fixes the random choices for this example. The 100 estimators are 100 trees whose scores are combined. `contamination=0.1` sets the training-score cutoff using a stated expected unusual share of one tenth. It is an assumption used by this demonstration. It cannot certify that one tenth of a future batch is erroneous.

Fit using only readings 10 through 18. Freeze the detector before checking later readings 14 and 40. The returned code 1 means within the fitted boundary and -1 means flagged. A positive decision score is inside the boundary. A negative decision score is flagged. These scores are distances from this detector's decision boundary, with no physical unit and no direct probability interpretation. The later value 40 lies beyond the fitted training range. A trained tree detector can assign similar scores to different far-away values, so magnitude outside that range needs additional inspection.

Local Outlier Factor compares local density with neighboring observations. Use `novelty=True` when fitting a model intended to score new rows and apply its prediction interface to new rows. Its default training outlier interface serves a different job. One-Class SVM fits a boundary around a chosen training population and needs attention to feature scale, kernel and regularization. An autoencoder learns to reconstruct its inputs through a restricted internal representation. Large reconstruction errors may flag unusual patterns, while successful reconstruction can also occur on anomalies. It needs a separately checked error threshold. Each method depends on its data, assumptions and settings. Each output leads to a source check. Chapter 12 develops the methods and their model-selection choices.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-4-1-3-step-3"></a>

### 3. When and where to use it

**Choose the situation.** Flag an unusual value for source review. Change its stored measurement only when the evidence justifies the change.

Use a fitted anomaly model when combinations matter and representative reference observations exist.

<a id="lesson-7-4-1-3-part-2"></a>

<p class="lesson-band"><strong>Subsection 7.4.1.3 / Steps 4–5 · Work it out · Explain why an unusual pair of individually familiar values can trigger an anomaly detector</strong></p>

<a id="lesson-7-4-1-3-step-4"></a>

### 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |
| call-0-02-0 | 2 | phone | 0 |

The recorded channel describes what happened. It supplies no probability for how that contact choice was assigned.

![The zero cells identify input combinations absent from training](../../assets/figures/pre-call/observed-inputs.png)

*The zero cells identify input combinations absent from training.*

**Miniature example.**

![Later 14 has positive score 0.129. Later 40 has negative score -0.010 and receives the review flag.](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.1.3.png)

Find zero on the horizontal score axis. The later reading of 14 scores 0.129, to the right of zero. The reading of 40 scores −0.01, to the left. The plot displays the program’s decision scores rounded to three decimal places.

<a id="lesson-7-4-1-3-step-5"></a>

### 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose all observed phone records have small counts and all high counts are emails. Use this case to explain why an unusual pair of individually familiar values can trigger an anomaly detector.

**Worked reasoning.** A high count on a phone call can be unfamiliar as a pair even if each field alone is ordinary.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.4.1.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>training</code> | <code>[[10], [12], [14], [16], [18]]</code> |
| Line 5 · <code>later</code> | <code>[[14], [40]]</code> |
| Terminal · final line | <code>[np.float64(0.129), np.float64(-0.01)]</code> |

</details>

**Run the miniature calculation.**

Run `python examples/cleaning/7.4.1.3.py` from the course folder. The supplied [script](../../examples/cleaning/7.4.1.3.py) contains these lines.

```python
from sklearn.ensemble import IsolationForest
training = [[10], [12], [14], [16], [18]]
detector = IsolationForest(random_state=7, n_estimators=100, contamination=0.1)
detector.fit(training)
later = [[14], [40]]
print(detector.predict(later).tolist())
print([round(value, 3) for value in detector.decision_function(later)])
```

Expected output

```text
[1, -1]
[np.float64(0.129), np.float64(-0.01)]
```

Python evaluates the multiplication `*` and division `/` in the written expressions. `abs` makes a distance nonnegative. `round` controls printed decimal places. An underscore receives a result this calculation does not use. The double brackets in model inputs mean a table containing one row per observation and one column per feature. `.fit` learns from the supplied training table. `.predict` applies the stored model. If Python cannot import sklearn, install the pinned packages above into the interpreter used for this command.

<details markdown="1"><summary>Shared project comparison · support</summary>

**Hand check on the call records.** Count training calls with one prior contact and email: 14. With one prior contact and phone: zero. A comparison of outcomes between these two observed groups has an empty denominator on the phone side.

From the course folder run `python projects/pre-call/course_cases.py support`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (support)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `count1_phone` = `0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from collections import Counter
    pairs = Counter((r["prior_contacts"], r["channel"]) for r in train)
    print(pairs[1, "email"], pairs[1, "phone"])

</details>

<a id="lesson-7-4-1-3-part-3"></a>

<p class="lesson-band"><strong>Subsection 7.4.1.3 / Steps 6–7 · Model and app · Why might one prior contact and phone be unusual despite both values appearing individually?</strong></p>

<a id="lesson-7-4-1-3-step-6"></a>

### 6. Show how to apply the concept to a model

Their joint training count is zero. This invites review but cannot establish that the request is false.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-4-1-3-step-7"></a>

### 7. Show the complete client-application-to-model flow

An anomaly detector can also flag an unusual combination of individually familiar values.

A valid input can lie in an unobserved part of the training table. An unknown-channel warning checks the name only and cannot certify support for every count-channel combination.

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

<a id="quiz-7.4.1.3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

### Practical quiz

> [!TIP]
> Keep training and settings fixed. Replace later rows by [[12], [50]]. Predict the two returned codes, run the script, and explain which values were allowed to fit the detector. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

The new normal reading lies inside the training range. The large reading lies outside.

</details>

[Worked answer](solutions/7.4.1.3.md) · [Fresh retry](practice/7.4.1.3.md)

**Ready?** Continue when you can reproduce the result and explain what the rule can establish. Otherwise revisit the calculation, change one number, and use the fresh retry before opening its answer.

[Research record](../../docs/cleaning-sources.md) · [Compare responses](03-choose-a-response.md) · [Topic](README.md) · [Home](../../README.md)

<a id="lesson-7-4-1-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** An anomaly detector can also flag an unusual combination of individually familiar values.

**Check your understanding.** Why might one prior contact and phone be unusual despite both values appearing individually?

**Try it.** A detector flags an unusual combination of count and channel even though the count is between zero and five. How could that happen?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-4-1-3)

**You’re ready to continue when you can explain why an unusual pair of individually familiar values can trigger an anomaly detector** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.4.2 · Handling Strategies](02-handling-strategies.md#handling-strategies). There you will choose a documented response when an unusual value is verified as real.

<!-- learning-navigation: start 7.4.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 22 of 33 in this chapter**
> 📍 Course step 124 of 579 · Current lesson 7.4.1.3
>
> **[Next → 7.4.2 Handling strategies](02-handling-strategies.md#handling-strategies)**
>
> [← Previous · 7.4.1.2 Statistical methods](#statistical-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7.4.1.3)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.1.3.png)

<!-- learning-navigation: end 7.4.1.3 bottom -->
