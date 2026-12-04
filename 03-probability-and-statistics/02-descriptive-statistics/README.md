<!-- node-id: 3.2; role: topic -->
# Choose a summary that fits the question
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [3 Probability and Statistics](../README.md#probability-and-statistics) → 3.2 Descriptive Statistics

<!-- unit-reading-map -->

**In this unit**

[1. Choose a summary that fits the question](#lesson-3-2-part-1) · [2. Choose a summary that fits the question](#lesson-3-2-part-2) · [3. Would making all eight blanks zero leave the meaning of the median intact?](#lesson-3-2-part-3) · [Practice and answers](#lesson-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 03 · 8 of 18 in this chapter**
> 📍 Course step 54 of 579 · Current lesson 3.2
>
> **[Next → 3.3 Infer from a sample](../03-inferential-statistics/README.md#infer-from-a-sample)**
>
> [← Previous · 3.1.5 Average within and across routes](../01-probability-theory/05-conditional-expectation-and-transformed-variables.md#average-within-and-across-routes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-3-2)

<!-- learning-navigation: end 3.2 top -->

</details>

<a id="lesson-3-2-part-1"></a>

<p class="lesson-band"><strong>Topic 3.2 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-3-2-step-1"></a>

## 1. Introduction: build intuition

Would making all eight blanks zero leave the meaning of the median intact?

Choose a summary only after deciding how to represent an unrecorded count. In the worked program, start with <code>times</code> at <code>[2, 2, 3, 4, 19]</code>. Follow that value to the result in step 5.

<a id="lesson-3-2-step-2"></a>

## 2. What it is and why it matters

A bowl of five delivery times contains 2, 2, 3, 4 and 19 minutes. Most customers waited under five minutes. Sorting puts 3 in the middle; 2 occurs most often. Summing to 30 and dividing by five gives a mean of 6 minutes. The largest value stretches the right tail. The median of absolute distances from 3 measures typical spread and stays small. Use mean time when estimating total staffing minutes, and report a percentile as well when long waits matter.

**In the shared project.** Probability is a number from zero to one describing how likely an event is under stated conditions. Statistics uses observations to estimate unknown quantities and describe how uncertain those estimates are.

<a id="lesson-3-2-step-3"></a>

## 3. When and where to use it

Use the median for a typical skewed count. Use a mean when the total expected workload across comparable calls matters.

<a id="lesson-3-2-part-2"></a>

<p class="lesson-band"><strong>Topic 3.2 / Steps 4–5 · Choose a summary that fits the question</strong></p>

<a id="lesson-3-2-step-4"></a>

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

<a id="lesson-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 3.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>times</code> | <code>[2, 2, 3, 4, 19]</code> |
| Line 3 · <code>center</code> | <code>3</code> |
| Terminal · final line | <code>17 1</code> |

**Run the miniature calculation.**

![Sorted times in minutes. 2; 2; 3; 4; 19. The third observation is the median; the last lengthens the right tail.](../../assets/figures/03-probability-and-statistics/02-descriptive-statistics/figures/3-2.png)

From the course folder, run `python 03-probability-and-statistics/02-descriptive-statistics/examples/3-2.py`. [Open the script](examples/3-2.py).

```python
from statistics import mean, median, mode
times = [2, 2, 3, 4, 19]
center = median(times)
print(mean(times), center, mode(times))
print(max(times)-min(times), median(abs(x-center) for x in times))
```

Expected output

```text
6 3 2
17 1
```

Skewness measures asymmetry. Heavy tails affect kurtosis, whose usual and excess conventions differ by three. [NIST discussion](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35b.htm)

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

<a id="lesson-3-2-part-3"></a>

<p class="lesson-band"><strong>Topic 3.2 / Steps 6–7 · Would making all eight blanks zero leave the meaning of the median intact?</strong></p>

<a id="lesson-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

It would assert eight known zero counts. Compute the median on the 88 recorded counts and keep the number missing alongside it.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

The median requires ordered observed values.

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

<a id="quiz-3-2"></a>

## Practical quiz

> [!TIP]
> Change 19 to 29. Which summaries change and by how much? Try the change on paper before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

The third observation is the median; the last lengthens the right tail. Recompute the same step using the new case.

</details>

[Worked answer](solutions/3-2.md) · [Fresh retry](practice/3-2.md)

Continue when you can identify the population or comparison and explain the result on a fresh case.

[Chapter](../README.md) · [Home](../../README.md)

[Advanced worked lab and additional exercises](../labs/README.md)

<a id="lesson-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Choose a summary only after deciding how to represent an unrecorded count. The median requires ordered observed values.

**Check your understanding.** Would making all eight blanks zero leave the meaning of the median intact?

**Try it.** For illustrative contact counts 0, 1, 2 and 17, compare the mean and median. Which better describes a typical count here?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-3-2)

**Continue.** [3.3 · Infer from a sample](../03-inferential-statistics/README.md#infer-from-a-sample). Use interval estimates when the uncertainty of a group rate matters. Four hand-picked rows are useful for arithmetic but too small for a performance claim.

<!-- learning-navigation: start 3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 03 · 8 of 18 in this chapter**
> 📍 Course step 54 of 579 · Current lesson 3.2
>
> **[Next → 3.3 Infer from a sample](../03-inferential-statistics/README.md#infer-from-a-sample)**
>
> [← Previous · 3.1.5 Average within and across routes](../01-probability-theory/05-conditional-expectation-and-transformed-variables.md#average-within-and-across-routes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-03) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-3-2)
> 🔎 [Open full-size figure](../../assets/figures/03-probability-and-statistics/02-descriptive-statistics/figures/3-2.png)

<!-- learning-navigation: end 3.2 bottom -->
