<!-- node-id: 7.1.2; role: section -->
# Why might values be absent?

**By the end of this unit, you can explain what observed data can and cannot reveal about why counts are missing.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.1 Handling Missing Values](README.md#was-the-shelf-empty-or-unmeasured) → 7.1.2 Understanding Missingness Mechanisms

**Build on the parent lesson.** [7.1 · Handling Missing Values](README.md#was-the-shelf-empty-or-unmeasured) introduces how to preserve the distinction between an unknown count and a measured zero.

**Before you start.** A missing observation has no recorded value. Filling it supplies a substitute, and the original missing status can still matter. [Revisit 6.2.2 · Data Types, Common Issues, and Preprocessing Techniques](../../06-exploratory-data-analysis-eda/02-understanding-data-types/02-issues-and-preprocessing.md#match-a-data-issue-to-a-checked-action).

<!-- unit-reading-map -->

**In this unit**

[1. Why might values be absent?](#lesson-7-1-2-part-1) · [2. Work it out · Explain what observed data can and cannot reveal about why counts are missing](#lesson-7-1-2-part-2) · [3. Model and app · Why are counts absent for some synthetic customers?](#lesson-7-1-2-part-3) · [Practice and answers](#lesson-7-1-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 4 of 33 in this chapter**
> 📍 Course step 106 of 579 · Current lesson 7.1.2
>
> **[Next → 7.1.3 Choose a rule you can reuse tomorrow](03-handling-strategies.md#choose-a-rule-you-can-reuse-tomorrow)**
>
> [← Previous · 7.1.1 Which tokens carry missing information?](01-identifying-missing-values.md#which-tokens-carry-missing-information)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-1-2)

<!-- learning-navigation: end 7.1.2 top -->

</details>

<a id="lesson-7-1-2-part-1"></a>

<p class="lesson-band"><strong>Section 7.1.2 / Steps 1–3 · Why might values be absent?</strong></p>

<a id="lesson-7-1-2-step-1"></a>

## 1. Introduction: build intuition

Why are counts absent for some synthetic customers?

Examine the generator or collection process before attributing missingness to chance.

<a id="lesson-7-1-2-step-2"></a>

## 2. What it is and why it matters

A sensor fails on one of two night shifts and none of two day shifts. A pattern by shift suggests examining power and staffing logs. MCAR assumes absence is unrelated to relevant values. Under MAR the probability of missingness may depend on recorded shift but no longer on the unrecorded count after conditioning. MNAR allows remaining dependence on that count. A field for a pool's water depth is structurally inapplicable at a site without a pool. Observed rates alone cannot identify the mechanism.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-1-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a missing-value rule when information is absent. If the recorded value is impossible or the event is duplicated, investigate that different problem.

Investigate how missingness arises before choosing a remedy. The observed blanks alone cannot distinguish every mechanism.

<a id="lesson-7-1-2-part-2"></a>

<p class="lesson-band"><strong>Section 7.1.2 / Steps 4–5 · Work it out · Explain what observed data can and cannot reveal about why counts are missing</strong></p>

<a id="lesson-7-1-2-step-4"></a>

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

<a id="lesson-7-1-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** If all visible blanks occur on phone calls, the pattern suggests checking collection by channel. Use this case to explain what observed data can and cannot reveal about why counts are missing.

**Worked reasoning.** It cannot tell you the unrecorded counts themselves.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.1.2.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>day 0.0</code> |
| Terminal · final line | <code>night 0.5</code> |

</details>

**Run the miniature calculation.**

![Day 0 of 2; Night 1 of 2](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-2.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/01-handling-missing-values/examples/7-1-2.py`. [Open the script](examples/7-1-2.py).

```python
for shift,values in [('day',[2,3]),('night',[None,5])]:
    print(shift, values.count(None)/len(values))
```

Expected output

```text
day 0.0
night 0.5
```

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

<a id="lesson-7-1-2-part-3"></a>

<p class="lesson-band"><strong>Section 7.1.2 / Steps 6–7 · Model and app · Why are counts absent for some synthetic customers?</strong></p>

<a id="lesson-7-1-2-step-6"></a>

## 6. Show how to apply the concept to a model

The generator leaves every thirteenth customer index blank. The pattern is systematic across that customer’s calls.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-1-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Examine the generator or collection process before attributing missingness to chance.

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

<a id="quiz-7-1-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> If all three blank night counts lie between 1 and 9 and the only observed night count is 5, bound the four-shift mean.

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-1-2.md) · [Fresh retry](practice/7-1-2.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-7-1-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Examine the generator or collection process before attributing missingness to chance.

**Check your understanding.** Why are counts absent for some synthetic customers?

**Try it.** All eight blank training counts were found after a change of logging system. Would that alone prove why each count was missing?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-1-2)

**You’re ready to continue when you can explain what observed data can and cannot reveal about why counts are missing** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.1.3 · Handling Strategies](03-handling-strategies.md#choose-a-rule-you-can-reuse-tomorrow). There you will choose between retaining, removing and filling a missing observation.

<!-- learning-navigation: start 7.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 4 of 33 in this chapter**
> 📍 Course step 106 of 579 · Current lesson 7.1.2
>
> **[Next → 7.1.3 Choose a rule you can reuse tomorrow](03-handling-strategies.md#choose-a-rule-you-can-reuse-tomorrow)**
>
> [← Previous · 7.1.1 Which tokens carry missing information?](01-identifying-missing-values.md#which-tokens-carry-missing-information)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-1-2)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-2.png)

<!-- learning-navigation: end 7.1.2 bottom -->
