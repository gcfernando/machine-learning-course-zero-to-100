<!-- node-id: 39; role: chapter -->
# Mastery Assessments and Capstones

**By the end of this unit, you can provide evidence that another learner can use to check a claimed result.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 39.1 | Topic | [Readiness and Spaced Review](01-readiness-and-spaced-review/README.md#readiness-and-spaced-review) |
| 39.2 | Topic | [Reference Lessons](02-reference-lessons/README.md#reference-lessons) |
| 39.3 | Topic | [Required Capstones](03-required-capstones/README.md#required-capstones) |
| 39.4 | Topic | [Specialization Projects](04-specialization-projects/README.md#specialization-projects) |

[Companion files, figures and worked solutions](../docs/companion-files/39.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A capstone brings earlier skills together. A reviewer needs a record that links a claim to the exact input, procedure and observable result. [Revisit 31.5.1 · Document Portfolio Evidence](../31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/01-document-portfolio-evidence.md#document-portfolio-evidence).

<!-- unit-reading-map -->

**In this unit**

[1. Mastery Assessments and Capstones](#lesson-39-part-1) · [2. Work it out · Provide evidence that another learner can use to check a claimed result](#lesson-39-part-2) · [3. Model and app · What should a new reader be able to do with a completed capstone?](#lesson-39-part-3) · [Practice and answers](#lesson-39-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 39 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 39 · 1 of 10 in this chapter**
> 📍 Course step 558 of 579 · Current chapter overview 39
>
> **[Next → 39.1 Readiness and Spaced Review](01-readiness-and-spaced-review/README.md#readiness-and-spaced-review)**
>
> [← Previous · 38.3.3 Neuro-Symbolic ML](../38-research-and-experimental-practice/03-advanced-electives/03-neuro-symbolic-ml.md#neuro-symbolic-ml)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 39 top -->

</details>

<a id="lesson-39-part-1"></a>

<p class="lesson-band"><strong>Chapter 39 / Steps 1–3 · Mastery Assessments and Capstones</strong></p>

<a id="lesson-39-step-1"></a>

## 1. Introduction: build intuition

Imagine handing your finished work to another beginner. Can they reproduce the result, explain one mistake and know which claim the evidence supports?

A reviewer receives a screenshot showing 33.0%. What would let them check the underlying decision?

<a id="lesson-39-step-2"></a>

## 2. What it is and why it matters

A capstone combines previously learned skills in one project. Evidence of mastery includes a manual calculation, a working program, a check on new input and an account of the result's limits.

**Chapter guide and learning sequence**

> [!NOTE]
> Use a clean project directory, rerun a baseline, freeze your choices, and submit the artifacts another learner needs to review your claims.

- [39.1 Readiness and Spaced Review](01-readiness-and-spaced-review/README.md)
- [39.1.1 Show Progress at Each Stage](01-readiness-and-spaced-review/01-show-progress-at-each-stage.md)
- [39.2 Reference Lessons](02-reference-lessons/README.md)
- [39.2.1 Demonstrate Intuition, Manual Work, Code and Transfer](02-reference-lessons/01-demonstrate-intuition-manual-work-code-and-transfer.md)
- [39.3 Required Capstones](03-required-capstones/README.md)
- [39.3.1 Classical ML and Decision-Making](03-required-capstones/01-classical-ml-and-decision-making.md)
- [39.3.2 Local Production and Monitoring](03-required-capstones/02-local-production-and-monitoring.md)
- [39.4 Specialization Projects](04-specialization-projects/README.md)
- [39.4.1 Demonstrate Transfer in a Chosen Domain](04-specialization-projects/01-demonstrate-transfer-in-a-chosen-domain.md)

[Capstone submissions, commands and worked scoring example](scorecard.md).

## Sources and review

Original course projects and their versioned synthetic fixtures.

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)

<a id="lesson-39-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use the capstone to demonstrate transfer to a fresh case. If the check fails, revisit the specific skill it exposed before increasing the project scope.

Use a capstone to demonstrate independent reconstruction, explanation and transfer to an unfamiliar input.

A capstone reader should be able to recreate a result, explain it and challenge it with a fresh request.

The fitted artifact stores preprocessing, classifier parameters, calibration and cutoff. Its digest and replay checks test whether the approved calculation survived loading.

<a id="lesson-39-part-2"></a>

<p class="lesson-band"><strong>Chapter 39 / Steps 4–5 · Work it out · Provide evidence that another learner can use to check a claimed result</strong></p>

<a id="lesson-39-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

<a id="lesson-39-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A screenshot of 33% omits which request was scored. Use this case to provide evidence that another learner can use to check a claimed result.

**Worked reasoning.** Record the input fields, model version, command and returned value together.

**Work it through on paper.** Supply the original request, frozen artifact, validation rules and response. The reviewer can replay the request, compare the probability and explain where the rounded screen value came from.

**Manual calculation or check.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

<a id="lesson-39-part-3"></a>

<p class="lesson-band"><strong>Chapter 39 / Steps 6–7 · Model and app · What should a new reader be able to do with a completed capstone?</strong></p>

<a id="lesson-39-step-6"></a>

## 6. Show how to apply the concept to a model

The fitted artifact stores preprocessing, classifier parameters, calibration and cutoff. Its digest and replay checks test whether the approved calculation survived loading.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-39-step-7"></a>

## 7. Show the complete client-application-to-model flow

A capstone reader should be able to recreate a result, explain it and challenge it with a fresh request.

The service verifies the saved model at startup. The version in a successful response identifies the approved artifact used for this request.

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

<a id="lesson-39-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A capstone reader should be able to recreate a result, explain it and challenge it with a fresh request.

**Check your understanding.** What should a new reader be able to do with a completed capstone?

**Try it.** A learner submits a screenshot but no request or model version. What minimal evidence would let you check mastery of the application flow?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-39)

**You’re ready to continue when you can provide evidence that another learner can use to check a claimed result** on the closing exercise and explain how you checked your answer.

**Next unit.** [39.1 · Readiness and Spaced Review](01-readiness-and-spaced-review/README.md#readiness-and-spaced-review). There you will check whether you can apply a learned distinction after a delay.

<!-- learning-navigation: start 39 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 39 · 1 of 10 in this chapter**
> 📍 Course step 558 of 579 · Current chapter overview 39
>
> **[Next → 39.1 Readiness and Spaced Review](01-readiness-and-spaced-review/README.md#readiness-and-spaced-review)**
>
> [← Previous · 38.3.3 Neuro-Symbolic ML](../38-research-and-experimental-practice/03-advanced-electives/03-neuro-symbolic-ml.md#neuro-symbolic-ml)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 39 bottom -->
