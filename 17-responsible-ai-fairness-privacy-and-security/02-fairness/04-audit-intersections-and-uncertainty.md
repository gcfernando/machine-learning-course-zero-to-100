<!-- node-id: 17.2.4; role: section -->
# Audit intersections and uncertainty

**By the end of this unit, you can report group support alongside an observed fairness rate.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [17 Responsible AI: Fairness, Privacy, and Security](../README.md#responsible-ai-fairness-privacy-and-security) → [17.2 Fairness and Bias](README.md#compare-harms-using-an-explicit-decision-policy) → 17.2.4 Fairness Auditing

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [17.2 · Fairness and Bias](README.md#compare-harms-using-an-explicit-decision-policy) introduces how to define the group, outcome and denominator before interpreting a fairness difference.

**Before you start.** A selection rate divides selected people or cases by the eligible people or cases in a group. A true-positive rate uses only actual positives. [Revisit 15.1 · Classification Metrics](../../15-model-evaluation-selection-and-comparison/01-classification-metrics/README.md#classification-metrics).

<!-- unit-reading-map -->

**In this unit**

[1. Audit intersections and uncertainty](#lesson-17-2-4-part-1) · [2. Work it out · Report group support alongside an observed fairness rate](#lesson-17-2-4-part-2) · [3. Model and app · Why do uncertainty and group counts matter in an intersectional audit?](#lesson-17-2-4-part-3) · [Practice and answers](#lesson-17-2-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 17.2.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 7 of 11 in this chapter**
> 📍 Course step 312 of 579 · Current lesson 17.2.4
>
> **[Next → 17.2.5 Combine fairness evidence with recourse](05-combine-fairness-evidence-with-recourse.md#combine-fairness-evidence-with-recourse)**
>
> [← Previous · 17.2.3 Mitigate a stated harm and verify side effects](03-mitigate-a-stated-harm-and-verify-side-effects.md#mitigate-a-stated-harm-and-verify-side-effects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-2-4)

<!-- learning-navigation: end 17.2.4 top -->

</details>

<a id="lesson-17-2-4-part-1"></a>

<p class="lesson-band"><strong>Section 17.2.4 / Steps 1–3 · Audit intersections and uncertainty</strong></p>

<a id="lesson-17-2-4-step-1"></a>

## 1. Introduction: build intuition

Could a group average hide an intersection?

Slicing 48 customers into several intersections can leave very few independent observations.

<a id="lesson-17-2-4-step-2"></a>

## 2. What it is and why it matters

Group A contains two region slices,each with different observation counts. Report the total and errors for each intersection before pooling. A zero error count in one observed case offers weak evidence about the population. Missing group values and missing outcomes need their own coverage report.

Choose slices relevant to a plausible harm before inspecting final results, and record exploratory analyses separately. Many slice comparisons can produce chance extremes. Quantify uncertainty using an approach respecting dependencies and sampling. The small arithmetic below exposes denominators without pretending four tiny counts establish fairness.

**In the shared project.** A policy maps a score to an action. A harm is an adverse consequence of an action or error. To evaluate harm across groups, specify whose decisions are counted and which outcomes are observable.

<a id="lesson-17-2-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Declare the group and the decision before comparing rates. Different denominators answer different fairness questions.

Inspect intersections when aggregate rates conceal differences, and flag estimates based on very few observations.

<a id="lesson-17-2-4-part-2"></a>

<p class="lesson-band"><strong>Section 17.2.4 / Steps 4–5 · Work it out · Report group support alongside an observed fairness rate</strong></p>

<a id="lesson-17-2-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Two calls by one person can be related. There are fewer independently sampled people than call records.

**Miniature example.**

![A/north errors0,total1. A/south errors3,total9. B/north errors1,total2. Show every slice denominator.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-17-2-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** One success in one call and ten successes in ten calls both give 100%. Use this case to report group support alongside an observed fairness rate.

**Worked reasoning.** Showing the denominators reveals how little evidence the first group supplies.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 17.2.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>slices</code> | <code>{&#x27;A/north&#x27;: [0, 1], &#x27;A/south&#x27;: [3, 9], &#x27;B/north&#x27;: [1, 2], &#x27;B/south&#x27;: [2, 8]}</code> |
| Terminal · final line | <code>B/south 2 8 0.25</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.2.4.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/02-fairness/examples/17.2.4.py`.

```python
slices = {"A/north":(0,1),"A/south":(3,9),"B/north":(1,2),"B/south":(2,8)}
for name,(errors,total) in slices.items():
    print(name, errors,total,round(errors/total,6))
```

Expected output

```text
A/north 0 1 0.0
A/south 3 9 0.333333
B/north 1 2 0.5
B/south 2 8 0.25
```

**Read the result.** A/north has zero selections in just one case. A/south has three in nine. Keep each denominator next to its rate so the least observed intersection is immediately visible.

<details markdown="1"><summary>Shared project comparison · uncertainty</summary>

**Hand check on the call records.** Draw 48 training customers with replacement, including both calls whenever a customer is picked. A draw still contains 96 events. Repeat 1,000 times with seed 42 and take the middle 95% of the resulting rates; the endpoints round to 0.2289 and 0.3646.

From the course folder run `python projects/pre-call/course_cases.py uncertainty`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (uncertainty)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    sample = run(["uncertainty"])["uncertainty"]
    print(sample["customers"], sample["resamples"], sample["percentile_interval"])

</details>

<a id="lesson-17-2-4-part-3"></a>

<p class="lesson-band"><strong>Section 17.2.4 / Steps 6–7 · Model and app · Why do uncertainty and group counts matter in an intersectional audit?</strong></p>

<a id="lesson-17-2-4-step-6"></a>

## 6. Show how to apply the concept to a model

Slicing 48 customers into several intersections can leave very few independent observations. Show counts and uncertainty alongside rates.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-17-2-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Show counts and uncertainty alongside rates.

The displayed number is a single calibrated estimate. The separate resampling interval measures uncertainty about a group rate and has no field in this response.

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

<a id="quiz-17-2-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Increase A/north to two errors in ten observations. Recompute that slice and explain the information change. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.2.4.md) · [Fresh retry](practice/17.2.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-17-2-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Slicing 48 customers into several intersections can leave very few independent observations. Show counts and uncertainty alongside rates.

**Check your understanding.** Why do uncertainty and group counts matter in an intersectional audit?

**Try it.** One subgroup shows one positive out of one call and another shows 50 out of 100. What should accompany a comparison of their rates?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-17-2-4)

**You’re ready to continue when you can report group support alongside an observed fairness rate** on the closing exercise and explain how you checked your answer.

**Next unit.** [17.2.5 · Audit Fairness and Document Recourse](05-combine-fairness-evidence-with-recourse.md#combine-fairness-evidence-with-recourse). There you will test whether a person can trace and challenge a specific decision.

<!-- learning-navigation: start 17.2.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 7 of 11 in this chapter**
> 📍 Course step 312 of 579 · Current lesson 17.2.4
>
> **[Next → 17.2.5 Combine fairness evidence with recourse](05-combine-fairness-evidence-with-recourse.md#combine-fairness-evidence-with-recourse)**
>
> [← Previous · 17.2.3 Mitigate a stated harm and verify side effects](03-mitigate-a-stated-harm-and-verify-side-effects.md#mitigate-a-stated-harm-and-verify-side-effects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-2-4)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.4.png)

<!-- learning-navigation: end 17.2.4 bottom -->
