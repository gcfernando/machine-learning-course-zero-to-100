<!-- node-id: 7.4.3; role: section -->
# Choose a robust response to an extreme value

**By the end of this unit, you can compare how a correction to one extreme value affects different centers.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.4 Handling Outliers](README.md#handling-outliers) → 7.4.3 Choose a Robust Response to an Extreme Value

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [32.3.1 · Predict with a threshold rule](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md#predict-with-a-threshold-rule)

**Build on the parent lesson.** [7.4 · Handling Outliers](README.md#handling-outliers) introduces how to investigate an extreme measurement before choosing a response.

**Before you start.** An unusual value is far from many others. An invalid value breaks a rule about what can happen. The two judgments use different evidence. [Revisit 6.3 · Univariate Analysis](../../06-exploratory-data-analysis-eda/03-univariate-analysis/README.md#inspect-one-distribution-at-a-time).

<!-- unit-reading-map -->

**In this unit**

[1. Choose a robust response to an extreme value](#lesson-7-4-3-part-1) · [2. Work it out · Compare how a correction to one extreme value affects different centers](#lesson-7-4-3-part-2) · [3. Model and app · Why can one very large observed count move a mean more than a median?](#lesson-7-4-3-part-3) · [Practice and answers](#lesson-7-4-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.4.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 24 of 33 in this chapter**
> 📍 Course step 126 of 579 · Current lesson 7.4.3
>
> **[Next → 7.5 Give each field a contract](../05-cleaning-specific-data-types/README.md#give-each-field-a-contract)**
>
> [← Previous · 7.4.2 Handling strategies](02-handling-strategies.md#handling-strategies)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7.4.3)

<!-- learning-navigation: end 7.4.3 top -->

</details>

<a id="lesson-7-4-3-part-1"></a>

<p class="lesson-band"><strong>Section 7.4.3 / Steps 1–3 · Choose a robust response to an extreme value</strong></p>

<a id="lesson-7-4-3-step-1"></a>

## 1. Introduction: build intuition

For 1, 2 and 12 the mean is 5 and the median is 2. How does 40 change a typical reading?

Compare a robust replacement with a mean on training data before changing the approved artifact.

<a id="lesson-7-4-3-step-2"></a>

## 2. What it is and why it matters

Add 10, 12, 14, 16, 18 and 40 to get 110. Share across six readings to get about 18.33 units. The two middle readings are 14 and 16. Their equal share is 15 units, the median. Compare the mean with the median before choosing a summary for your question. These numbers alone cannot decide how a future prediction model should handle extremes. Estimate any learned rule inside its permitted training partition.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-4-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Flag an unusual value for source review. Change its stored measurement only when the evidence justifies the change.

Prefer a robust summary when a few large valid values dominate the center or spread. Document changes to the meaning of the feature.

<a id="lesson-7-4-3-part-2"></a>

<p class="lesson-band"><strong>Section 7.4.3 / Steps 4–5 · Work it out · Compare how a correction to one extreme value affects different centers</strong></p>

<a id="lesson-7-4-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |

The first two count cells are empty. A recorded count of one appears on the third row.

![A blank and the fitted replacement give the same phone estimate](../../assets/figures/pre-call/phone-probes.png)

*A blank and the fitted replacement give the same phone estimate.*

**Miniature example.**

![Meter readings at 10, 12, 14, 16, 18 and 40 units. The gap from 18 to 40 is 22 units.](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.3.png)

Look first at the marks from 10 to 18, then follow the empty gap to 40. Each dot represents one reading. The horizontal axis starts at zero units. The marks share one scale.

<a id="lesson-7-4-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** For 1, 2 and 12 the mean is 5 and the median is 2. Use this case to compare how a correction to one extreme value affects different centers.

**Worked reasoning.** Replace 12 by 3. The mean becomes 2 while the median stays 2.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.4.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>readings</code> | <code>[10, 12, 14, 16, 18, 40]</code> |
| Terminal · final line | <code>15.0</code> |

</details>

**Run the miniature calculation.**

Work in the course folder. Run `python examples/cleaning/7.4.3.py` to execute these lines.

```python
from statistics import mean, median
readings = [10, 12, 14, 16, 18, 40]
print(sum(readings))
print(round(mean(readings), 2))
print(median(readings))
```

Expected output

```text
110
18.33
15.0
```

The square brackets hold readings in order. A comma separates them. `print` displays the result. The greater-than sign asks whether the left value is larger. `True` answers yes and `False` answers no. `for` repeats the indented action for each reading. In the gap calculation `-1` selects the last item and `-2` the one before it. The minus between them subtracts. Imported `mean` and `median` functions calculate the summaries described above. `round` displays two decimal places. If a name is unknown, check its spelling and run every line from the top.

## Check zero spread and compare decisions

Repeated values can make a scale equal zero. For 5, 5, 5 and 5, all distances from the median are zero. MAD and IQR are both zero. Dividing by either scale would be undefined. Preserve the raw data, report zero spread and use an approved domain rule or request more representative training data. Adding a tiny number to the denominator silently changes the policy. A later departure may deserve review, but it does not have a meaningful standardized score under this zero-spread fit.

Use the six training meter readings to fit three simple constant predictions. A constant prediction gives the same answer for each future reading. The retained-mean fit uses every verified observation. A cap of 30 is a declared practice policy fixed before this comparison. Its fit uses 30 in place of the training 40 while retaining raw 40 in the audit. The median fit gives 15 and is the constant that minimizes the sum of absolute training errors. An absolute error is the distance from a prediction to the actual answer, measured in units.

For separate development answers 14, 16 and 40, calculate the distance from each constant prediction to each answer. Add the three distances and divide by three. This mean absolute error lets us compare candidate summaries for this tiny development case. It does not assess a final untouched test. A verified rare 40 remains in the development answer file for all candidates. Removing it would change the target population.

![Retained mean gives 18.333 units with development mean absolute error 9.444. Capped mean gives 16.667 and error 8.889. Median gives 15 and error 9.0.](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.3-comparison.png)

Read the bar labels first. Lower values mean smaller average prediction distances for these three development answers. The three errors are close and use only three cases. This exercise cannot establish a dependable deployment advantage. A real decision needs a declared loss, representative fitting/development partitions, investigation of genuine rare cases, and uncertainty. Fit candidate thresholds and any scaling separately inside each permitted fold. Lock the chosen policy before final evaluation.

Run `python examples/cleaning/7.4.3-comparison.py` from the course folder.

```python
from statistics import mean, median, quantiles
training = [10, 12, 14, 16, 18, 40]
development = [14, 16, 40]
predictions = [mean(training), mean([min(x, 30) for x in training]), median(training)]
for name, prediction in zip(["retain mean", "cap mean", "median"], predictions):
    error = mean([abs(actual - prediction) for actual in development])
    print(name, round(prediction, 3), round(error, 3))
same = [5, 5, 5, 5]
mad = median([abs(x - median(same)) for x in same])
q1, _, q3 = quantiles(same, method="inclusive")
print("MAD", mad, "IQR", q3 - q1)
if mad == 0 or q3 == q1:
    print("Zero spread: source review; no division")
```

Expected output

```text
retain mean 18.333 9.444
cap mean 16.667 8.889
median 15.0 9.0
MAD 0.0 IQR 0.0
Zero spread: source review; no division
```

`min` returns the smaller of a reading and the cap. `zip` visits each label with its matching prediction. A list comprehension computes one distance per development answer. `or` requires the protective branch if either scale is zero. Keep the candidate comparison distinct from the question of whether an observation is valid.

<details markdown="1"><summary>Shared project comparison · missing</summary>

**Hand check on the call records.** Count the known training inputs: 96 − 8 = 88. Sort those 88 and average the two middle entries, both 3. Replace an unknown count with that saved 3. Preserve a recorded zero as zero.

From the course folder run `python projects/pre-call/course_cases.py missing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (missing)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `stored_replacement` = `3.0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from statistics import median
    known = [r["prior_contacts"] for r in train if r["prior_contacts"] is not None]
    print(len(known), median(known))

</details>

<a id="lesson-7-4-3-part-3"></a>

<p class="lesson-band"><strong>Section 7.4.3 / Steps 6–7 · Model and app · Why can one very large observed count move a mean more than a median?</strong></p>

<a id="lesson-7-4-3-step-6"></a>

## 6. Show how to apply the concept to a model

The mean includes its magnitude; the median depends on rank. Both still require valid data and a fixed training partition.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-4-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Compare a robust replacement with a mean on training data before changing the approved artifact.

Leave the count empty in the form. It becomes JSON null and the backend substitutes the frozen training median. Typing zero deliberately tests a different request.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": null,
      "channel": "phone"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.29489906679966865,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": false
    }

The client displays **29.5%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-7.4.3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> For readings 2, 4, 6, 8 and 40, calculate the total, mean and median. Explain which summary moves less when 40 becomes 400. Then fit retained mean, cap-20 mean and median constants on the original five values. Compare their mean absolute errors on separate development answers 4, 6 and 40. Explain what happens if a fitting sample is [7, 7, 7, 7]. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Sort first and locate the third reading.

</details>

[Worked answer](solutions/7.4.3.md) · [Fresh retry](practice/7.4.3.md)

**Ready?** Explain the result and the source check it supports. If you need help, revisit this worked example and try the linked fresh case. Change one value first, predict the output and run the code to check it.

[Research record](../../docs/cleaning-sources.md) · [Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

<a id="lesson-7-4-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Compare a robust replacement with a mean on training data before changing the approved artifact.

**Check your understanding.** Why can one very large observed count move a mean more than a median?

**Try it.** For illustrative counts 1, 2, 3 and 30, which center changes less if 30 is corrected to 4?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-4-3)

**You’re ready to continue when you can compare how a correction to one extreme value affects different centers** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.5 · Cleaning Specific Data Types](../05-cleaning-specific-data-types/README.md#give-each-field-a-contract). There you will write a validation rule appropriate to a field’s data type.

<!-- learning-navigation: start 7.4.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 24 of 33 in this chapter**
> 📍 Course step 126 of 579 · Current lesson 7.4.3
>
> **[Next → 7.5 Give each field a contract](../05-cleaning-specific-data-types/README.md#give-each-field-a-contract)**
>
> [← Previous · 7.4.2 Handling strategies](02-handling-strategies.md#handling-strategies)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7.4.3)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.3.png)

<!-- learning-navigation: end 7.4.3 bottom -->
