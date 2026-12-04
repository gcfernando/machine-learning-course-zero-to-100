<!-- node-id: 6; role: chapter -->
# Exploratory data analysis

**By the end of this unit, you can use a small exploratory summary to ask a specific question about the calls.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 6.1 | Topic | [Ask questions of the training records](01-goals-of-eda/README.md#ask-questions-of-the-training-records) |
| 6.2 | Topic | [Give each field a meaning before converting it](02-understanding-data-types/README.md#give-each-field-a-meaning-before-converting-it) |
| 6.3 | Topic | [Inspect one distribution at a time](03-univariate-analysis/README.md#inspect-one-distribution-at-a-time) |
| 6.4 | Topic | [Describe association without claiming its cause](04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause) |
| 6.5 | Topic | [Respect order, space and representation](05-specialized-eda/README.md#respect-order-space-and-representation) |
| 6.6 | Topic | [Turn a profile into a reproducible question log](06-eda-tooling/README.md#turn-a-profile-into-a-reproducible-question-log) |

[Companion files, figures and worked solutions](../docs/companion-files/06.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** Exploring a dataset means counting, comparing or drawing its observed values before choosing a model. Keep the identity of each original row. [Revisit 5.1.2 · Framing the ML Task](../05-problem-framing-and-data-collection/01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit).

<!-- unit-reading-map -->

**In this unit**

[1. Exploratory data analysis](#lesson-6-part-1) · [2. Work it out · Use a small exploratory summary to ask a specific question about the calls](#lesson-6-part-2) · [3. Model and app · Which count should accompany any description of training contact history?](#lesson-6-part-3) · [Practice and answers](#lesson-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 06 · 1 of 10 in this chapter**
> 📍 Course step 93 of 579 · Current chapter overview 6
>
> **[Next → 6.1 Ask questions of the training records](01-goals-of-eda/README.md#ask-questions-of-the-training-records)**
>
> [← Previous · 5.2.8 Join tables while keeping one row per order](../05-problem-framing-and-data-collection/02-data-collection/08-join-tables-while-keeping-one-row-per-order.md#join-tables-while-keeping-one-row-per-order)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 6 top -->

</details>

<a id="lesson-6-part-1"></a>

<p class="lesson-band"><strong>Chapter 6 / Steps 1–3 · Exploratory data analysis</strong></p>

<a id="lesson-6-step-1"></a>

## 1. Introduction: build intuition

A colleague hands you 388 records and asks whether they can be used as they stand. Start by looking at a few actual rows.

Of 96 training opportunities, eight lack an earlier-contact count. What denominator describes the observed counts?

<a id="lesson-6-step-2"></a>

## 2. What it is and why it matters

Exploring data means inspecting examples, counts, distributions and relationships before drawing conclusions. A distribution tells you which values occur and how often.

**Chapter guide and learning sequence**

> [!NOTE]
> Which facts about the training table should you check before fitting a rule? You will inspect distributions, missingness and associations, then record hypotheses without opening the held-out outcomes. Prerequisites are Python table operations, Chapter 5's prediction contract and Chapter 9's split concepts. Allow about four hours including exercises. The code finishes in seconds on the recorded CPU environment.

## Fix the prediction and split contract first

One row describes one submitted order. Predict whether delivery will be late using information available at submission: items, declared route distance and submission channel. late is learned after delivery. label_available states when that answer became observable. The training cohort contains twelve unique orders from twelve unique customers, submitted January 1–12, 2026. All its labels are available before the January 20 development boundary. Development has four different customers submitted January 20–23. Development labels are available before January 27. The final test has four further customers submitted January 25–28. Repeated customer identity must stay within its assigned cohort.

This deliberately simple synthetic fixture has independent identities and ordered cohorts. Every plot and decision here reads only data/train.csv. The held-out files support checks of ID overlap, count and chronology. Their feature distributions and labels remain outside this EDA. Split-construction checks implement declared constraints. Looking at outcomes to choose transformations or features changes the development process, so keep that choice in its permitted fitting partition.

The toy generator puts every late label in the phone group. It supplies a clear teaching association with no empirical claim about real customers. The blank route length has no declared replacement in this chapter. The twenty-parcel order remains in the raw table while its source is investigated.

## Lessons

1. [Ask questions of training records](01-goals-of-eda/README.md)
2. [Profile a permitted fitting cohort](01-goals-of-eda/01-profile-development-data.md)
3. [Give fields meanings](02-understanding-data-types/README.md)
4. [Statistical data types](02-understanding-data-types/01-statistical-data-types.md)
5. [Issues and preprocessing choices](02-understanding-data-types/02-issues-and-preprocessing.md)
6. [One distribution](03-univariate-analysis/README.md)
7. [Relationships](04-bivariate-and-multivariate-analysis/README.md)
8. [Specialized data](05-specialized-eda/README.md)
9. [Profiles and validation](06-eda-tooling/README.md)

## Repeat the notebook

Install this chapter's requirements into your Python environment. Open [training-profile.ipynb](training-profile.ipynb) from the course root, restart its kernel and run all cells. Each cell states the question it answers, prints its checks and saves its own figure. A final decision log lists hypotheses for development and preserves the final test. The [verification record](review.md) distinguishes executed code, visual inspection and pending independent review.

## Chapter checkpoint

Choose a fresh permitted training table. Record the row unit, prediction cutoff, available features, label timing and split before inspecting the outcomes. Create one labeled distribution plot, report its denominator and compare one group with its count and uncertainty assumption. Identify one quality question and one modeling hypothesis. Keep the final test sealed. Explain why the quality issue does or does not justify a correction. For a retry, use a different group or numerical feature and repeat the same process.

[Course home](../README.md) · [Sources](sources.md) · [Data contract](data-contract.json)

<a id="lesson-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use exploration to discover questions on development data. Use a fresh evaluation group to check claims chosen through exploration.

Explore only the permitted fitting data while choosing a modeling approach. Keep the final cohort sealed for evaluation.

Explore the fitting cohort first, report units, and keep missing values distinguishable from measured zeros.

Fit the replacement on known counts in the training cohort. Persist it alongside the classifier. A blank request then uses the same numeric input as a request with the saved median.

<a id="lesson-6-part-2"></a>

<p class="lesson-band"><strong>Chapter 6 / Steps 4–5 · Work it out · Use a small exploratory summary to ask a specific question about the calls</strong></p>

<a id="lesson-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |

The first two count cells are empty. A recorded count of one appears on the third row.

![A blank and the fitted replacement give the same phone estimate](../assets/figures/pre-call/phone-probes.png)

*A blank and the fitted replacement give the same phone estimate.*

<a id="lesson-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Group two email outcomes, 0 and 1. Use this case to use a small exploratory summary to ask a specific question about the calls.

**Worked reasoning.** Their inputs agree and their answers differ. That gives you a question about uncertainty before fitting any model.

**Work it through on paper.** There are 96 − 8 = 88 measured counts. A frequency among those 88 and a missing fraction of 8/96 answer different questions. Write the denominator beside each result.

**Manual calculation or check.** Count the known training inputs: 96 − 8 = 88. Sort those 88 and average the two middle entries, both 3. Replace an unknown count with that saved 3. Preserve a recorded zero as zero.

From the course folder run `python projects/pre-call/course_cases.py missing`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (missing)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `stored_replacement` = `3.0`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from statistics import median
    known = [r["prior_contacts"] for r in train if r["prior_contacts"] is not None]
    print(len(known), median(known))

<a id="lesson-6-part-3"></a>

<p class="lesson-band"><strong>Chapter 6 / Steps 6–7 · Model and app · Which count should accompany any description of training contact history?</strong></p>

<a id="lesson-6-step-6"></a>

## 6. Show how to apply the concept to a model

Fit the replacement on known counts in the training cohort. Persist it alongside the classifier. A blank request then uses the same numeric input as a request with the saved median.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Explore the fitting cohort first, report units, and keep missing values distinguishable from measured zeros.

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

The client displays **29.5%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Explore the fitting cohort first, report units, and keep missing values distinguishable from measured zeros.

**Check your understanding.** Which count should accompany any description of training contact history?

**Try it.** What are the measured and missing fractions among 96 training counts with eight blanks?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-6)

**You’re ready to continue when you can use a small exploratory summary to ask a specific question about the calls** on the closing exercise and explain how you checked your answer.

**Next unit.** [6.1 · Goals of EDA](01-goals-of-eda/README.md#ask-questions-of-the-training-records). There you will use an observation from a development table to plan a follow-up check.

<!-- learning-navigation: start 6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 06 · 1 of 10 in this chapter**
> 📍 Course step 93 of 579 · Current chapter overview 6
>
> **[Next → 6.1 Ask questions of the training records](01-goals-of-eda/README.md#ask-questions-of-the-training-records)**
>
> [← Previous · 5.2.8 Join tables while keeping one row per order](../05-problem-framing-and-data-collection/02-data-collection/08-join-tables-while-keeping-one-row-per-order.md#join-tables-while-keeping-one-row-per-order)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-06) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 6 bottom -->
