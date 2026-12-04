<!-- node-id: 7.1.3; role: section -->
# Choose a rule you can reuse tomorrow

**By the end of this unit, you can choose between retaining, removing and filling a missing observation.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.1 Handling Missing Values](README.md#was-the-shelf-empty-or-unmeasured) → 7.1.3 Handling Strategies

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 7.1.3.1 | Subsection | [Count what complete-case deletion removes](03-handling-strategies.md#count-what-complete-case-deletion-removes) |
| 7.1.3.2 | Subsection | [Fill a gap without looking into the future](03-handling-strategies.md#fill-a-gap-without-looking-into-the-future) |
| 7.1.3.3 | Subsection | [Borrow information from a similar observation](03-handling-strategies.md#borrow-information-from-a-similar-observation) |
| 7.1.3.4 | Subsection | [Distinguish observed and filled values](03-handling-strategies.md#distinguish-observed-and-filled-values) |

**Build on the parent lesson.** [7.1 · Handling Missing Values](README.md#was-the-shelf-empty-or-unmeasured) introduces how to preserve the distinction between an unknown count and a measured zero.

**Before you start.** A missing observation has no recorded value. Filling it supplies a substitute, and the original missing status can still matter. [Revisit 6.2.2 · Data Types, Common Issues, and Preprocessing Techniques](../../06-exploratory-data-analysis-eda/02-understanding-data-types/02-issues-and-preprocessing.md#match-a-data-issue-to-a-checked-action).

<!-- unit-reading-map -->

**In this unit**

[1. Choose a rule you can reuse tomorrow](#lesson-7-1-3-part-1) · [2. Work it out · Choose between retaining, removing and filling a missing observation](#lesson-7-1-3-part-2) · [3. Model and app · Which number should the backend substitute for a blank count?](#lesson-7-1-3-part-3) · [Practice and answers](#lesson-7-1-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 5 of 33 in this chapter**
> 📍 Course step 107 of 579 · Current lesson 7.1.3
>
> **[Next → 7.1.3.1 Count what complete-case deletion removes](#count-what-complete-case-deletion-removes)**
>
> [← Previous · 7.1.2 Why might values be absent?](02-understanding-missingness-mechanisms.md#why-might-values-be-absent)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-1-3)

<!-- learning-navigation: end 7.1.3 top -->

</details>

<a id="lesson-7-1-3-part-1"></a>

<p class="lesson-band"><strong>Section 7.1.3 / Steps 1–3 · Choose a rule you can reuse tomorrow</strong></p>

<a id="lesson-7-1-3-step-1"></a>

## 1. Introduction: build intuition

A row has a known channel and outcome but no count. Which number should the backend substitute for a blank count?

Fit one replacement on the training partition and reuse it during evaluation and serving.

<a id="lesson-7-1-3-step-2"></a>

## 2. What it is and why it matters

Freeze the partition before choosing replacements. Training counts 2, 4 and 9 have middle value 4. A later blank takes that saved value. A later observed count of 100 cannot retroactively change the median. Record the input scope and rule version in the artifact.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-1-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Choose a missing-value rule when information is absent. If the recorded value is impossible or the event is duplicated, investigate that different problem.

Choose a reusable missing-value policy while fitting. Test the same policy on an entirely missing later batch.

<a id="lesson-7-1-3-part-2"></a>

<p class="lesson-band"><strong>Section 7.1.3 / Steps 4–5 · Work it out · Choose between retaining, removing and filling a missing observation</strong></p>

<a id="lesson-7-1-3-step-4"></a>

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

<a id="lesson-7-1-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A row has a known channel and outcome but no count. Use this case to choose between retaining, removing and filling a missing observation.

**Worked reasoning.** Removing it also removes the known information. Compare that loss with a documented training-fitted replacement.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.1.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 2 · <code>replacement</code> | <code>4</code> |
| Line 3 · <code>later</code> | <code>[None, 100]</code> |
| Terminal · final line | <code>[4, 100]</code> |

</details>

**Run the miniature calculation.**

![Train: 2,4,9; Save: 4; Later: 4,100](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/01-handling-missing-values/examples/7-1-3.py`. [Open the script](examples/7-1-3.py).

```python
from statistics import median
replacement = median([2,4,9])
later = [None,100]
print([replacement if x is None else x for x in later])
```

Expected output

```text
[4, 100]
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

<a id="lesson-7-1-3-part-3"></a>

<p class="lesson-band"><strong>Section 7.1.3 / Steps 6–7 · Model and app · Which number should the backend substitute for a blank count?</strong></p>

<a id="lesson-7-1-3-step-6"></a>

## 6. Show how to apply the concept to a model

The approved training median of 3. Computing a median from incoming requests would change the feature definition over time.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-1-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Fit one replacement on the training partition and reuse it during evaluation and serving.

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

<a id="quiz-7-1-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Fit on 1, 5 and 7; apply to 90 and a blank. Which value may affect the saved number?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-1-3.md) · [Fresh retry](practice/7-1-3.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-7-1-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Fit one replacement on the training partition and reuse it during evaluation and serving.

**Check your understanding.** Which number should the backend substitute for a blank count?

**Try it.** Tomorrow’s request has a missing count. Which value should the service use, and where should it get that value?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-1-3)

**You’re ready to continue when you can choose between retaining, removing and filling a missing observation** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.1.3.1 · Removal](03-handling-strategies.md#count-what-complete-case-deletion-removes). There you will count who would be excluded by a complete-record rule.

<!-- learning-navigation: start 7.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 5 of 33 in this chapter**
> 📍 Course step 107 of 579 · Current lesson 7.1.3
>
> **[Next → 7.1.3.1 Count what complete-case deletion removes](#count-what-complete-case-deletion-removes)**
>
> [← Previous · 7.1.2 Why might values be absent?](02-understanding-missingness-mechanisms.md#why-might-values-be-absent)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-1-3)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3.png)

<!-- learning-navigation: end 7.1.3 bottom -->
<!-- node-id: 7.1.3.1; role: subsection -->
## Count what complete-case deletion removes

**By the end of this unit, you can count who would be excluded by a complete-record rule.**

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.1 Handling Missing Values](README.md#was-the-shelf-empty-or-unmeasured) → [7.1.3 Handling Strategies](03-handling-strategies.md#choose-a-rule-you-can-reuse-tomorrow) → 7.1.3.1 Removal

**Build on the parent lesson.** [7.1.3 · Handling Strategies](03-handling-strategies.md#choose-a-rule-you-can-reuse-tomorrow) introduces how to choose between retaining, removing and filling a missing observation.

**Before you start.** A missing observation has no recorded value. Filling it supplies a substitute, and the original missing status can still matter. [Revisit 6.2.2 · Data Types, Common Issues, and Preprocessing Techniques](../../06-exploratory-data-analysis-eda/02-understanding-data-types/02-issues-and-preprocessing.md#match-a-data-issue-to-a-checked-action).

<!-- unit-reading-map -->

**In this unit**

[1. Count what complete-case deletion removes](#lesson-7-1-3-1-part-1) · [2. Work it out · Count who would be excluded by a complete-record rule](#lesson-7-1-3-1-part-2) · [3. Model and app · How many training calls would a complete-count filter retain?](#lesson-7-1-3-1-part-3) · [Practice and answers](#lesson-7-1-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.1.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 6 of 33 in this chapter**
> 📍 Course step 108 of 579 · Current lesson 7.1.3.1
>
> **[Next → 7.1.3.2 Fill a gap without looking into the future](#fill-a-gap-without-looking-into-the-future)**
>
> [← Previous · 7.1.3 Choose a rule you can reuse tomorrow](#choose-a-rule-you-can-reuse-tomorrow)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-1-3-1)

<!-- learning-navigation: end 7.1.3.1 top -->

</details>

<a id="lesson-7-1-3-1-part-1"></a>

<p class="lesson-band"><strong>Subsection 7.1.3.1 / Steps 1–3 · Count what complete-case deletion removes</strong></p>

<a id="lesson-7-1-3-1-step-1"></a>

### 1. Introduction: build intuition

Suppose four calls contain one blank count. How many training calls would a complete-count filter retain?

Count complete and incomplete records and compare who would disappear under deletion.

<a id="lesson-7-1-3-1-step-2"></a>

### 2. What it is and why it matters

An order record has two fields, price and distance. Dropping every row with either field absent keeps only one of three observations. If remote areas often lack distances, deletion changes which customers your estimate represents. Report retained counts by subgroup; consider whether a field with poor coverage is necessary.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-1-3-1-step-3"></a>

### 3. When and where to use it

**Choose the situation.** Choose a missing-value rule when information is absent. If the recorded value is impossible or the event is duplicated, investigate that different problem.

Consider complete-case deletion only after measuring the number and kinds of observations it removes.

<a id="lesson-7-1-3-1-part-2"></a>

<p class="lesson-band"><strong>Subsection 7.1.3.1 / Steps 4–5 · Work it out · Count who would be excluded by a complete-record rule</strong></p>

<a id="lesson-7-1-3-1-step-4"></a>

### 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |

The first two count cells are empty. A recorded count of one appears on the third row.

![A blank and the fitted replacement give the same phone estimate](../../assets/figures/pre-call/phone-probes.png)

*A blank and the fitted replacement give the same phone estimate.*

<a id="lesson-7-1-3-1-step-5"></a>

### 5. Show how to fix or correctly handle the problem

**Try this before running code.** Suppose four calls contain one blank count. Use this case to count who would be excluded by a complete-record rule.

**Worked reasoning.** Crossing out that entire row leaves three calls. Check its channel and outcome before assuming the smaller sample represents the original group.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.1.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>pairs</code> | <code>[[4, 2], [5, None], [None, 3]]</code> |
| Line 2 · <code>complete</code> | <code>[[4, 2]]</code> |
| Terminal · final line | <code>[(4, 2)] 1</code> |

</details>

**Run the miniature calculation.**

![3 rows in; 1 complete; 2 removed](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3-1.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/01-handling-missing-values/examples/7-1-3-1.py`. [Open the script](examples/7-1-3-1.py).

```python
pairs = [(4,2),(5,None),(None,3)]
complete = [row for row in pairs if None not in row]
print(complete, len(complete))
```

Expected output

```text
[(4, 2)] 1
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

<a id="lesson-7-1-3-1-part-3"></a>

<p class="lesson-band"><strong>Subsection 7.1.3.1 / Steps 6–7 · Model and app · How many training calls would a complete-count filter retain?</strong></p>

<a id="lesson-7-1-3-1-step-6"></a>

### 6. Show how to apply the concept to a model

It retains 88 of 96. Check which customers the eight discarded calls represent before treating the remaining group as representative.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-1-3-1-step-7"></a>

### 7. Show the complete client-application-to-model flow

Count complete and incomplete records and compare who would disappear under deletion.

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

<a id="quiz-7-1-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

### Practical quiz

> [!TIP]
> Four rows have (2,1), (2,blank), (3,1), (blank,blank). How many remain?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-1-3-1.md) · [Fresh retry](practice/7-1-3-1.md)

Continue when you can give both the result and the reason for the action.

<a id="lesson-7-1-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Count complete and incomplete records and compare who would disappear under deletion.

**Check your understanding.** How many training calls would a complete-count filter retain?

**Try it.** If you dropped every blank training count, how many of the 96 opportunities would remain? What else should you check?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-1-3-1)

**You’re ready to continue when you can count who would be excluded by a complete-record rule** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.1.3.2 · Simple Imputation](03-handling-strategies.md#fill-a-gap-without-looking-into-the-future). There you will reuse a learned replacement when a later record has no observed count.

<!-- learning-navigation: start 7.1.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 6 of 33 in this chapter**
> 📍 Course step 108 of 579 · Current lesson 7.1.3.1
>
> **[Next → 7.1.3.2 Fill a gap without looking into the future](#fill-a-gap-without-looking-into-the-future)**
>
> [← Previous · 7.1.3 Choose a rule you can reuse tomorrow](#choose-a-rule-you-can-reuse-tomorrow)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-1-3-1)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3-1.png)

<!-- learning-navigation: end 7.1.3.1 bottom -->
<!-- node-id: 7.1.3.2; role: subsection -->
## Fill a gap without looking into the future

**By the end of this unit, you can reuse a learned replacement when a later record has no observed count.**

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.1 Handling Missing Values](README.md#was-the-shelf-empty-or-unmeasured) → [7.1.3 Handling Strategies](03-handling-strategies.md#choose-a-rule-you-can-reuse-tomorrow) → 7.1.3.2 Simple Imputation

**Build on the parent lesson.** [7.1.3 · Handling Strategies](03-handling-strategies.md#choose-a-rule-you-can-reuse-tomorrow) introduces how to choose between retaining, removing and filling a missing observation.

**Before you start.** A missing observation has no recorded value. Filling it supplies a substitute, and the original missing status can still matter. [Revisit 6.2.2 · Data Types, Common Issues, and Preprocessing Techniques](../../06-exploratory-data-analysis-eda/02-understanding-data-types/02-issues-and-preprocessing.md#match-a-data-issue-to-a-checked-action).

<!-- unit-reading-map -->

**In this unit**

[1. Fill a gap without looking into the future](#lesson-7-1-3-2-part-1) · [2. Work it out · Reuse a learned replacement when a later record has no observed count](#lesson-7-1-3-2-part-2) · [3. Model and app · May the first phone call borrow the second call’s history?](#lesson-7-1-3-2-part-3) · [Practice and answers](#lesson-7-1-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.1.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 7 of 33 in this chapter**
> 📍 Course step 109 of 579 · Current lesson 7.1.3.2
>
> **[Next → 7.1.3.3 Borrow information from a similar observation](#borrow-information-from-a-similar-observation)**
>
> [← Previous · 7.1.3.1 Count what complete-case deletion removes](#count-what-complete-case-deletion-removes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-1-3-2)

<!-- learning-navigation: end 7.1.3.2 top -->

</details>

<a id="lesson-7-1-3-2-part-1"></a>

<p class="lesson-band"><strong>Subsection 7.1.3.2 / Steps 1–3 · Fill a gap without looking into the future</strong></p>

<a id="lesson-7-1-3-2-step-1"></a>

### 1. Introduction: build intuition

For illustrative training counts 1, 2 and 6, the median is 2. May the first phone call borrow the second call’s history?

Forward filling needs an earlier, known value from the same entity and a justified persistence assumption.

<a id="lesson-7-1-3-2-step-2"></a>

### 2. What it is and why it matters

Minute zero has reading 10, minute one is blank, minute two has 16. At minute one only the earlier reading is known. Carrying 10 forward assumes persistence. Linear interpolation gives 13 and uses information available only after minute two. It can suit retrospective reconstruction. Set a maximum age for forward fills.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-1-3-2-step-3"></a>

### 3. When and where to use it

**Choose the situation.** Choose a missing-value rule when information is absent. If the recorded value is impossible or the event is duplicated, investigate that different problem.

Use a training-fitted replacement when future requests may be blank. A later batch must not choose its own replacement.

<a id="lesson-7-1-3-2-part-2"></a>

<p class="lesson-band"><strong>Subsection 7.1.3.2 / Steps 4–5 · Work it out · Reuse a learned replacement when a later record has no observed count</strong></p>

<a id="lesson-7-1-3-2-step-4"></a>

### 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |

The label is released ten days after each call. Duration is recorded after contact begins.

<a id="lesson-7-1-3-2-step-5"></a>

### 5. Show how to fix or correctly handle the problem

**Try this before running code.** For illustrative training counts 1, 2 and 6, the median is 2. Use this case to reuse a learned replacement when a later record has no observed count.

**Worked reasoning.** A later blank receives 2 even if every later value is blank. The real call model learned its replacement of 3 from its own training rows.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.1.3.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>earlier</code> | <code>10</code> |
| Line 1 · <code>later</code> | <code>16</code> |
| Terminal · final line | <code>retrospective 13.0</code> |

</details>

**Run the miniature calculation.**

![Minute 0: 10; Minute 1: blank; Minute 2: 16](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3-2.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/01-handling-missing-values/examples/7-1-3-2.py`. [Open the script](examples/7-1-3-2.py).

```python
earlier, later = 10, 16
print('online',earlier)
print('retrospective',(earlier+later)/2)
```

Expected output

```text
online 10
retrospective 13.0
```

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

<a id="lesson-7-1-3-2-part-3"></a>

<p class="lesson-band"><strong>Subsection 7.1.3.2 / Steps 6–7 · Model and app · May the first phone call borrow the second call’s history?</strong></p>

<a id="lesson-7-1-3-2-step-6"></a>

### 6. Show how to apply the concept to a model

No. A later opportunity was unavailable at the first one and its count is also missing. The served model uses the fitted median.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-1-3-2-step-7"></a>

### 7. Show the complete client-application-to-model flow

Forward filling needs an earlier, known value from the same entity and a justified persistence assumption.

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

<a id="quiz-7-1-3-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

### Practical quiz

> [!TIP]
> The endpoints are 8 and 20 at equal spacing. Which estimate can be made at the middle timestamp?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-1-3-2.md) · [Fresh retry](practice/7-1-3-2.md)

Continue when you can give both the result and the reason for the action.

<a id="lesson-7-1-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Forward filling needs an earlier, known value from the same entity and a justified persistence assumption.

**Check your understanding.** May the first phone call borrow the second call’s history?

**Try it.** The stored training median is 3. A later batch consists entirely of missing counts. What would each accepted count become?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-1-3-2)

**You’re ready to continue when you can reuse a learned replacement when a later record has no observed count** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.1.3.3 · Advanced Imputation](03-handling-strategies.md#borrow-information-from-a-similar-observation). There you will choose admissible information for filling a value from similar training examples.

<!-- learning-navigation: start 7.1.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 7 of 33 in this chapter**
> 📍 Course step 109 of 579 · Current lesson 7.1.3.2
>
> **[Next → 7.1.3.3 Borrow information from a similar observation](#borrow-information-from-a-similar-observation)**
>
> [← Previous · 7.1.3.1 Count what complete-case deletion removes](#count-what-complete-case-deletion-removes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-1-3-2)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3-2.png)

<!-- learning-navigation: end 7.1.3.2 bottom -->
<!-- node-id: 7.1.3.3; role: subsection -->
## Borrow information from a similar observation

**By the end of this unit, you can choose admissible information for filling a value from similar training examples.**

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.1 Handling Missing Values](README.md#was-the-shelf-empty-or-unmeasured) → [7.1.3 Handling Strategies](03-handling-strategies.md#choose-a-rule-you-can-reuse-tomorrow) → 7.1.3.3 Advanced Imputation

**Build on the parent lesson.** [7.1.3 · Handling Strategies](03-handling-strategies.md#choose-a-rule-you-can-reuse-tomorrow) introduces how to choose between retaining, removing and filling a missing observation.

**Before you start.** A missing observation has no recorded value. Filling it supplies a substitute, and the original missing status can still matter. [Revisit 6.2.2 · Data Types, Common Issues, and Preprocessing Techniques](../../06-exploratory-data-analysis-eda/02-understanding-data-types/02-issues-and-preprocessing.md#match-a-data-issue-to-a-checked-action).

<!-- unit-reading-map -->

**In this unit**

[1. Borrow information from a similar observation](#lesson-7-1-3-3-part-1) · [2. Work it out · Choose admissible information for filling a value from similar training examples](#lesson-7-1-3-3-part-2) · [3. Model and app · Would knowing only that both events used phone identify the correct missing count?](#lesson-7-1-3-3-part-3) · [Practice and answers](#lesson-7-1-3-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.1.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 8 of 33 in this chapter**
> 📍 Course step 110 of 579 · Current lesson 7.1.3.3
>
> **[Next → 7.1.3.4 Distinguish observed and filled values](#distinguish-observed-and-filled-values)**
>
> [← Previous · 7.1.3.2 Fill a gap without looking into the future](#fill-a-gap-without-looking-into-the-future)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-1-3-3)

<!-- learning-navigation: end 7.1.3.3 top -->

</details>

<a id="lesson-7-1-3-3-part-1"></a>

<p class="lesson-band"><strong>Subsection 7.1.3.3 / Steps 1–3 · Borrow information from a similar observation</strong></p>

<a id="lesson-7-1-3-3-step-1"></a>

### 1. Introduction: build intuition

A call is still in progress. Would knowing only that both events used phone identify the correct missing count?

A neighbor-based fill requires observable comparable features and a training-only reference set.

<a id="lesson-7-1-3-3-step-2"></a>

### 2. What it is and why it matters

Training parcels with weights 1 and 4 kg have known costs of 3 and 9 units. A parcel weighing 3.5 kg has missing cost. A one-neighbor imputer picks the 4 kg training parcel because 0.5 kg is the smaller difference. Fit distance scaling inside training folds. An iterative imputer models each incomplete field from other fields. Multiple imputation repeats plausible fills and accounts for between-fill uncertainty in inference.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-1-3-3-step-3"></a>

### 3. When and where to use it

**Choose the situation.** Choose a missing-value rule when information is absent. If the recorded value is impossible or the event is duplicated, investigate that different problem.

Borrow information from neighbors only when similarity uses available inputs and there are suitable observed training values.

<a id="lesson-7-1-3-3-part-2"></a>

<p class="lesson-band"><strong>Subsection 7.1.3.3 / Steps 4–5 · Work it out · Choose admissible information for filling a value from similar training examples</strong></p>

<a id="lesson-7-1-3-3-step-4"></a>

### 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |

The first two count cells are empty. A recorded count of one appears on the third row.

![A blank and the fitted replacement give the same phone estimate](../../assets/figures/pre-call/phone-probes.png)

*A blank and the fitted replacement give the same phone estimate.*

<a id="lesson-7-1-3-3-step-5"></a>

### 5. Show how to fix or correctly handle the problem

**Try this before running code.** A call is still in progress. Use this case to choose admissible information for filling a value from similar training examples.

**Worked reasoning.** Could its eventual subscription identify a similar call? That answer comes later. Choose neighbors using only permitted information available at the time.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.1.3.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>training</code> | <code>[[1, 3], [4, 9]]</code> |
| Line 2 · <code>weight</code> | <code>3.5</code> |
| Line 3 · <code>near</code> | <code>[4, 9]</code> |
| Terminal · final line | <code>(4, 9) 9</code> |

</details>

**Run the miniature calculation.**

![Weight 1 → cost 3; Weight 4 → cost 9; Query 3.5 kg](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3-3.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/01-handling-missing-values/examples/7-1-3-3.py`. [Open the script](examples/7-1-3-3.py).

```python
training = [(1,3),(4,9)]
weight = 3.5
near = min(training,key=lambda row: abs(row[0]-weight))
print(near, near[1])
```

Expected output

```text
(4, 9) 9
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

<a id="lesson-7-1-3-3-part-3"></a>

<p class="lesson-band"><strong>Subsection 7.1.3.3 / Steps 6–7 · Model and app · Would knowing only that both events used phone identify the correct missing count?</strong></p>

<a id="lesson-7-1-3-3-step-6"></a>

### 6. Show how to apply the concept to a model

No. Multiple histories can share a channel. Any learned neighbor fill needs evaluation and must be saved with the model.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-1-3-3-step-7"></a>

### 7. Show the complete client-application-to-model flow

A neighbor-based fill requires observable comparable features and a training-only reference set.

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

<a id="quiz-7-1-3-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

### Practical quiz

> [!TIP]
> Apply the frozen one-neighbor rule to weight 1.8 kg. Explain your choice.

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-1-3-3.md) · [Fresh retry](practice/7-1-3-3.md)

Continue when you can give both the result and the reason for the action.

<a id="lesson-7-1-3-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A neighbor-based fill requires observable comparable features and a training-only reference set.

**Check your understanding.** Would knowing only that both events used phone identify the correct missing count?

**Try it.** When imputing a missing count from similar calls, may you choose neighbors using their eventual subscription answers?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-1-3-3)

**You’re ready to continue when you can choose admissible information for filling a value from similar training examples** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.1.3.4 · Missing-Indicator Features](03-handling-strategies.md#distinguish-observed-and-filled-values). There you will show what a missing-value indicator preserves after filling a blank.

<!-- learning-navigation: start 7.1.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 8 of 33 in this chapter**
> 📍 Course step 110 of 579 · Current lesson 7.1.3.3
>
> **[Next → 7.1.3.4 Distinguish observed and filled values](#distinguish-observed-and-filled-values)**
>
> [← Previous · 7.1.3.2 Fill a gap without looking into the future](#fill-a-gap-without-looking-into-the-future)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-1-3-3)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3-3.png)

<!-- learning-navigation: end 7.1.3.3 bottom -->
<!-- node-id: 7.1.3.4; role: subsection -->
## Distinguish observed and filled values

**By the end of this unit, you can show what a missing-value indicator preserves after filling a blank.**

**Learning map.** [7 Data Cleaning and Preprocessing](../README.md#data-cleaning-and-preprocessing) → [7.1 Handling Missing Values](README.md#was-the-shelf-empty-or-unmeasured) → [7.1.3 Handling Strategies](03-handling-strategies.md#choose-a-rule-you-can-reuse-tomorrow) → 7.1.3.4 Missing-Indicator Features

**Build on the parent lesson.** [7.1.3 · Handling Strategies](03-handling-strategies.md#choose-a-rule-you-can-reuse-tomorrow) introduces how to choose between retaining, removing and filling a missing observation.

**Before you start.** A missing observation has no recorded value. Filling it supplies a substitute, and the original missing status can still matter. [Revisit 6.2.2 · Data Types, Common Issues, and Preprocessing Techniques](../../06-exploratory-data-analysis-eda/02-understanding-data-types/02-issues-and-preprocessing.md#match-a-data-issue-to-a-checked-action).

<!-- unit-reading-map -->

**In this unit**

[1. Distinguish observed and filled values](#lesson-7-1-3-4-part-1) · [2. Work it out · Show what a missing-value indicator preserves after filling a blank](#lesson-7-1-3-4-part-2) · [3. Model and app · Can the saved predictor distinguish blank/phone from three/phone?](#lesson-7-1-3-4-part-3) · [Practice and answers](#lesson-7-1-3-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 7.1.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 9 of 33 in this chapter**
> 📍 Course step 111 of 579 · Current lesson 7.1.3.4
>
> **[Next → 7.2 Define one observation before deduplicating](../02-removing-duplicates/README.md#define-one-observation-before-deduplicating)**
>
> [← Previous · 7.1.3.3 Borrow information from a similar observation](#borrow-information-from-a-similar-observation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-1-3-4)

<!-- learning-navigation: end 7.1.3.4 top -->

</details>

<a id="lesson-7-1-3-4-part-1"></a>

<p class="lesson-band"><strong>Subsection 7.1.3.4 / Steps 1–3 · Distinguish observed and filled values</strong></p>

<a id="lesson-7-1-3-4-step-1"></a>

### 1. Introduction: build intuition

Can the saved predictor distinguish blank/phone from three/phone?

A missingness flag can record the difference between observed and substituted counts if it is included during fitting.

<a id="lesson-7-1-3-4-step-2"></a>

### 2. What it is and why it matters

A trained replacement of four makes a blank count and a recorded four look identical. An extra field can tell a model which happened. The flag must be available at prediction. Validate it on later conditions: a change to the collection form can reverse the pattern.

**In the shared project.** Cleaning repairs or flags records according to explicit rules. Preprocessing converts accepted inputs into the representation a model learned. Some rules are fixed by meaning; others must be learned from earlier examples.

<a id="lesson-7-1-3-4-step-3"></a>

### 3. When and where to use it

**Choose the situation.** Choose a missing-value rule when information is absent. If the recorded value is impossible or the event is duplicated, investigate that different problem.

Keep a missingness indicator when knowing which values were filled matters for auditing or prediction.

<a id="lesson-7-1-3-4-part-2"></a>

<p class="lesson-band"><strong>Subsection 7.1.3.4 / Steps 4–5 · Work it out · Show what a missing-value indicator preserves after filling a blank</strong></p>

<a id="lesson-7-1-3-4-step-4"></a>

### 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |

The first two count cells are empty. A recorded count of one appears on the third row.

![A blank and the fitted replacement give the same phone estimate](../../assets/figures/pre-call/phone-probes.png)

*A blank and the fitted replacement give the same phone estimate.*

<a id="lesson-7-1-3-4-step-5"></a>

### 5. Show how to fix or correctly handle the problem

**Try this before running code.** A genuine 3 and a blank filled with 3 now have equal counts. Use this case to show what a missing-value indicator preserves after filling a blank.

**Worked reasoning.** Add a second field indicating whether the count was originally missing. The two rows become distinguishable.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 7.1.3.4.** Read the displayed result in the order the example prints it. Compare it with your own run before changing the input.

| Place in the worked program | Value from the executed example |
|---|---|
| Terminal · first line | <code>4 0</code> |
| Terminal · final line | <code>0 0</code> |

</details>

**Run the miniature calculation.**

![4 → (4,0); blank → (4,1); 0 → (0,0)](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3-4.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/01-handling-missing-values/examples/7-1-3-4.py`. [Open the script](examples/7-1-3-4.py).

```python
for value in [4,None,0]:
    missing = value is None
    print(4 if missing else value, int(missing))
```

Expected output

```text
4 0
4 1
0 0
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

<a id="lesson-7-1-3-4-part-3"></a>

<p class="lesson-band"><strong>Subsection 7.1.3.4 / Steps 6–7 · Model and app · Can the saved predictor distinguish blank/phone from three/phone?</strong></p>

<a id="lesson-7-1-3-4-step-6"></a>

### 6. Show how to apply the concept to a model

It gives the same response because it uses the replacement without an indicator. Adding one would change the fitted feature layout.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-7-1-3-4-step-7"></a>

### 7. Show the complete client-application-to-model flow

A missingness flag can record the difference between observed and substituted counts if it is included during fitting.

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

<a id="quiz-7-1-3-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

### Practical quiz

> [!TIP]
> Using replacement 7, encode 7, blank and 2.

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-1-3-4.md) · [Fresh retry](practice/7-1-3-4.md)

Continue when you can give both the result and the reason for the action.

<a id="lesson-7-1-3-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A missingness flag can record the difference between observed and substituted counts if it is included during fitting.

**Check your understanding.** Can the saved predictor distinguish blank/phone from three/phone?

**Try it.** A blank count and a recorded 3 both become 3 before scaling. What information would distinguish them afterward?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-7-1-3-4)

**You’re ready to continue when you can show what a missing-value indicator preserves after filling a blank** on the closing exercise and explain how you checked your answer.

**Next unit.** [7.2 · Removing Duplicates](../02-removing-duplicates/README.md#define-one-observation-before-deduplicating). There you will decide whether two similar records represent one event or two.

<!-- learning-navigation: start 7.1.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 9 of 33 in this chapter**
> 📍 Course step 111 of 579 · Current lesson 7.1.3.4
>
> **[Next → 7.2 Define one observation before deduplicating](../02-removing-duplicates/README.md#define-one-observation-before-deduplicating)**
>
> [← Previous · 7.1.3.3 Borrow information from a similar observation](#borrow-information-from-a-similar-observation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-1-3-4)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-3-4.png)

<!-- learning-navigation: end 7.1.3.4 bottom -->
