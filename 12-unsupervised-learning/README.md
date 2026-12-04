<!-- node-id: 12; role: chapter -->
# Unsupervised learning

**By the end of this unit, you can select a useful question that can be studied without subscription labels.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 12.1 | Topic | [Look for groups without outcome labels](01-clustering/README.md#look-for-groups-without-outcome-labels) |
| 12.2 | Topic | [Separate compression from grouping](02-dimensionality-reduction/README.md#separate-compression-from-grouping) |
| 12.3 | Topic | [Investigate an unusual observation before acting](03-anomaly-detection/README.md#investigate-an-unusual-observation-before-acting) |
| 12.4 | Topic | [Compute support, confidence and lift from baskets](04-association-rules/README.md#compute-support-confidence-and-lift-from-baskets) |
| 12.5 | Topic | [Fit a density and keep its units](05-density-estimation/README.md#fit-a-density-and-keep-its-units) |
| 12.6 | Topic | [Select the unsupervised task before the algorithm](06-algorithm-summary/README.md#select-the-unsupervised-task-before-the-algorithm) |

[Companion files, figures and worked solutions](../docs/companion-files/12.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** Unsupervised methods use patterns in input fields without a reference answer for every row. Distance depends on how those fields are represented. [Revisit 6.4 · Bivariate and Multivariate Analysis](../06-exploratory-data-analysis-eda/04-bivariate-and-multivariate-analysis/README.md#describe-association-without-claiming-its-cause).

<!-- unit-reading-map -->

**In this unit**

[1. Unsupervised learning](#lesson-12-part-1) · [2. Work it out · Select a useful question that can be studied without subscription labels](#lesson-12-part-2) · [3. Model and app · Which questions remain answerable if you cover the subscription column?](#lesson-12-part-3) · [Practice and answers](#lesson-12-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 12 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 1 of 23 in this chapter**
> 📍 Course step 219 of 579 · Current chapter overview 12
>
> **[Next → 12.1 Look for groups without outcome labels](01-clustering/README.md#look-for-groups-without-outcome-labels)**
>
> [← Previous · 11.5 Practical Considerations](../11-ensemble-learning/05-practical-considerations/README.md#practical-considerations)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 12 top -->

</details>

<a id="lesson-12-part-1"></a>

<p class="lesson-band"><strong>Chapter 12 / Steps 1–3 · Unsupervised learning</strong></p>

<a id="lesson-12-step-1"></a>

## 1. Introduction: build intuition

Cover the subscription column. You can still ask which opportunities look alike, which are unusual and what gets lost when you simplify them.

Cover the subscription column. Can the two opportunities with one earlier contact and email still be grouped?

<a id="lesson-12-step-2"></a>

## 2. What it is and why it matters

Unsupervised learning looks for patterns in inputs without using the target. An assignment to a group says something about the representation and distance rule chosen for the analysis.

**Chapter guide and learning sequence**

> [!NOTE]
> What structure is present when no outcome labels guide fitting? This chapter groups observations, compresses measurements, scores unusual cases, counts basket associations and estimates densities. Each output has a different interpretation and needs its own evaluation plan.

Complete Chapter 8's scaling/pipeline contract and the earlier training/evaluation principles first. The examples use small synthetic CPU fixtures with declared seeds, fitting rows and fresh queries or model settings. Labels appear only in explicit evaluation examples. Keep evaluation outcomes outside model and budget choice. Allow several study sessions, taking one topic and its retries at a time.

- [12.1 ? Look for groups without outcome labels](01-clustering/README.md)
- [12.2 ? Separate compression from grouping](02-dimensionality-reduction/README.md)
- [12.3 ? Investigate an unusual observation before acting](03-anomaly-detection/README.md)
- [12.4 ? Compute support, confidence and lift from baskets](04-association-rules/README.md)
- [12.5 ? Fit a density and keep its units](05-density-estimation/README.md)
- [12.6 ? Select the unsupervised task before the algorithm](06-algorithm-summary/README.md)

## Chapter checkpoint

Given a sample of new equipment readings, say whether you need groups, a lower-dimensional view, a novelty queue or density estimates. State the observation unit, normal/reference assumptions and allowed fitting cohort. Compare two development settings with a relevant score and inspect stability. If cases are sent to review, report queue volume, known outcomes and pending/unobserved outcomes separately. Retain the raw record when a detector flags it.

An acceptable report connects the representation and metric with the engineering question, avoids treating cluster IDs as real-world labels, and records the final policy before opening final outcomes. Use the fresh retries in 12.1.6 and 12.3.4 if the score or queue denominator is difficult to explain. For an embedding, show the original-space caveat and whether future transform exists. For a basket rule, give support/confidence/lift denominators.

[Continue to semi-supervised learning](../13-semi-supervised-and-self-supervised-learning/README.md) · [Home](../README.md) · [All chapters](../docs/chapters.md) · [Sources](sources.md) · [Review evidence](evidence/review.md)

[Compare seven clustering and seven decomposition methods](../docs/classical-method-depth-workshop.md)

<a id="lesson-12-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use such methods to describe or flag patterns. If your claim is about subscribers, evaluate it separately against recorded subscription outcomes.

Use unsupervised methods for input structure when outcome labels are unavailable or outside the analysis question.

Ask what patterns remain when the subscription column is hidden.

The classifier concatenates the standardized count and ordered indicators. A different representation changes what a given coefficient multiplies and would need its own fitted artifact.

<a id="lesson-12-part-2"></a>

<p class="lesson-band"><strong>Chapter 12 / Steps 4–5 · Work it out · Select a useful question that can be studied without subscription labels</strong></p>

<a id="lesson-12-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

Four channel names occupy just two distinct positions when written as indicators. Equal positions do not imply equal outcomes.

![Two distinct events coincide in feature space](../assets/figures/pre-call/two-calls.png)

*Two distinct events coincide in feature space.*

<a id="lesson-12-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Cover the outcomes. Use this case to select a useful question that can be studied without subscription labels.

**Worked reasoning.** You can still compare input patterns and group similar calls. To measure subscription prediction accuracy you would need the answers again.

**Work it through on paper.** Yes. Their input coordinates agree, so a distance based only on those coordinates is zero. Such a grouping describes similarity in the inputs and supplies no missing subscription answer.

**Manual calculation or check.** Write a row per call in email, phone order: (0,1), (0,1), (1,0), (1,0). Count four rows, two columns and two distinct row values. Each column has squared length two.

From the course folder run `python projects/pre-call/course_cases.py representation`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (representation)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `shape` = `[4, 2]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    channels = ("email", "phone")
    encoded = [tuple(int(r["channel"] == c) for c in channels) for r in train[:4]]
    print(encoded, len(set(encoded)))

<a id="lesson-12-part-3"></a>

<p class="lesson-band"><strong>Chapter 12 / Steps 6–7 · Model and app · Which questions remain answerable if you cover the subscription column?</strong></p>

<a id="lesson-12-step-6"></a>

## 6. Show how to apply the concept to a model

The classifier concatenates the standardized count and ordered indicators. A different representation changes what a given coefficient multiplies and would need its own fitted artifact.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-12-step-7"></a>

## 7. Show the complete client-application-to-model flow

Explore those patterns before interpreting any group as a customer segment.

The browser submits a raw count and a name. The model's numeric array is constructed on the server in saved order, so the user need not know which position denotes email.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-12-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Ask what patterns remain when the subscription column is hidden. Explore those patterns before interpreting any group as a customer segment.

**Check your understanding.** Which questions remain answerable if you cover the subscription column?

**Try it.** Hide all subscription outcomes. Which question can the remaining counts and channels answer: who will subscribe, or which observed inputs resemble one another?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-12)

**You’re ready to continue when you can select a useful question that can be studied without subscription labels** on the closing exercise and explain how you checked your answer.

**Next unit.** [12.1 · Clustering](01-clustering/README.md#look-for-groups-without-outcome-labels). There you will group observations using chosen inputs and explain what the grouping means.

<!-- learning-navigation: start 12 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 1 of 23 in this chapter**
> 📍 Course step 219 of 579 · Current chapter overview 12
>
> **[Next → 12.1 Look for groups without outcome labels](01-clustering/README.md#look-for-groups-without-outcome-labels)**
>
> [← Previous · 11.5 Practical Considerations](../11-ensemble-learning/05-practical-considerations/README.md#practical-considerations)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 12 bottom -->
