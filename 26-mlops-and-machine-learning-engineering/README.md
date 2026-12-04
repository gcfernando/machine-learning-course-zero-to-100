<!-- node-id: 26; role: chapter -->
# MLOps and Machine Learning Engineering

**By the end of this unit, you can identify the artifacts needed to reproduce or roll back a model release.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 26.1 | Topic | [MLOps Foundations](01-mlops-foundations/README.md#mlops-foundations) |
| 26.2 | Topic | [Software Engineering for ML](02-software-engineering-for-ml/README.md#software-engineering-for-ml) |
| 26.3 | Topic | [Versioning and Reproducibility](03-versioning-and-reproducibility/README.md#versioning-and-reproducibility) |
| 26.4 | Topic | [ML Pipelines and Orchestration](04-ml-pipelines-and-orchestration/README.md#ml-pipelines-and-orchestration) |
| 26.5 | Topic | [CI/CD for Machine Learning](05-ci-cd-for-machine-learning/README.md#cicd-for-machine-learning) |
| 26.6 | Topic | [Containers and Infrastructure](06-containers-and-infrastructure/README.md#containers-and-infrastructure) |
| 26.7 | Topic | [Governance and Documentation](07-governance-and-documentation/README.md#governance-and-documentation) |

[Companion files, figures and worked solutions](../docs/companion-files/26.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A release bundles or identifies the exact software, fitted model and configuration used for serving. A rollback restores a previously approved release. [Revisit 9.4.2 · Prevention](../09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/02-fit-every-learned-transformation-on-training-only.md#fit-every-learned-transformation-on-training-only).

<!-- unit-reading-map -->

**In this unit**

[1. MLOps and Machine Learning Engineering](#lesson-26-part-1) · [2. Work it out · Identify the artifacts needed to reproduce or roll back a model release](#lesson-26-part-2) · [3. Model and app · What needs to accompany the stored coefficients when another person reruns the demo?](#lesson-26-part-3) · [Practice and answers](#lesson-26-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 26 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 26 · 1 of 11 in this chapter**
> 📍 Course step 423 of 579 · Current chapter overview 26
>
> **[Next → 26.1 MLOps Foundations](01-mlops-foundations/README.md#mlops-foundations)**
>
> [← Previous · 25.5 Apply one design method to different use cases](../25-machine-learning-system-design/05-case-studies/README.md#apply-one-design-method-to-different-use-cases)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 26 top -->

</details>

<a id="lesson-26-part-1"></a>

<p class="lesson-band"><strong>Chapter 26 / Steps 1–3 · MLOps and Machine Learning Engineering</strong></p>

<a id="lesson-26-step-1"></a>

## 1. Introduction: build intuition

A teammate reruns the project a week later and wants exactly the same response for the same input. What needs to travel with the model?

The request text is identical after a model update. What else must a teammate check to reproduce yesterday’s answer?

<a id="lesson-26-step-2"></a>

## 2. What it is and why it matters

Machine-learning operations, often called MLOps, covers the repeatable work of training, checking, releasing and maintaining a model. An artifact is a saved output such as the approved parameters.

**Chapter guide and learning sequence**

> [!NOTE]
> Follow one numerical artifact from a reproducible fit through packaging, validation, deployment, rejection and recovery. Each stage has a local command that exposes its input and result.

- [26.1 MLOps Foundations](01-mlops-foundations/README.md)
- [26.2 Software Engineering for ML](02-software-engineering-for-ml/README.md)
- [26.2.1 Move a Notebook Into Tested Software](02-software-engineering-for-ml/01-move-a-notebook-into-tested-software.md)
- [26.3 Versioning and Reproducibility](03-versioning-and-reproducibility/README.md)
- [26.4 ML Pipelines and Orchestration](04-ml-pipelines-and-orchestration/README.md)
- [26.4.1 Evolve a Data Contract Safely](04-ml-pipelines-and-orchestration/01-evolve-a-data-contract-safely.md)
- [26.5 CI/CD for Machine Learning](05-ci-cd-for-machine-learning/README.md)
- [26.5.1 Promote, Recover and Reproduce a Model Release](05-ci-cd-for-machine-learning/01-promote-recover-and-reproduce-a-model-release.md)
- [26.6 Containers and Infrastructure](06-containers-and-infrastructure/README.md)
- [26.7 Governance and Documentation](07-governance-and-documentation/README.md)

[Fit, freeze and reload the production gate](../projects/production-gate/README.md) · [Run schema evolution and retry tests](../projects/operations/README.md) · [Verify CLI and HTTP parity and rollback](../projects/pre-call/serving.md).

## Sources and review

[scikit-learn model persistence](https://scikit-learn.org/stable/model_persistence.html) and the course's local project contracts.

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)

[Restore a dataset with DVC and reload a run with MLflow](local-tracking.md).

<a id="lesson-26-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use release controls when a change can affect what callers receive. A successful training run alone does not establish a safe changeover.

Use release engineering when training, approval, serving and rollback must reproduce one another’s assumptions.

Imagine opening yesterday's project on a new computer.

The fitted artifact stores preprocessing, classifier parameters, calibration and cutoff. Its digest and replay checks test whether the approved calculation survived loading.

<a id="lesson-26-part-2"></a>

<p class="lesson-band"><strong>Chapter 26 / Steps 4–5 · Work it out · Identify the artifacts needed to reproduce or roll back a model release</strong></p>

<a id="lesson-26-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

<a id="lesson-26-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A saved coefficient multiplies one particular prepared feature. Use this case to identify the artifacts needed to reproduce or roll back a model release.

**Worked reasoning.** Restoring it without its feature order, preprocessing and compatible service can change the result.

**Work it through on paper.** Use the matching saved preprocessing, coefficients, calibration and decision threshold. A recorded artifact fingerprint identifies the bytes that produced the earlier result.

**Manual calculation or check.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

<a id="lesson-26-part-3"></a>

<p class="lesson-band"><strong>Chapter 26 / Steps 6–7 · Model and app · What needs to accompany the stored coefficients when another person reruns the demo?</strong></p>

<a id="lesson-26-step-6"></a>

## 6. Show how to apply the concept to a model

The fitted artifact stores preprocessing, classifier parameters, calibration and cutoff. Its digest and replay checks test whether the approved calculation survived loading.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-26-step-7"></a>

## 7. Show the complete client-application-to-model flow

A saved model needs its preprocessing, data contract and checks to make the same prediction.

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

<a id="lesson-26-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Imagine opening yesterday's project on a new computer. A saved model needs its preprocessing, data contract and checks to make the same prediction.

**Check your understanding.** What needs to accompany the stored coefficients when another person reruns the demo?

**Try it.** An operator wants to roll back yesterday’s model. What besides the coefficients is needed for a reliable rollback?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-26)

**You’re ready to continue when you can identify the artifacts needed to reproduce or roll back a model release** on the closing exercise and explain how you checked your answer.

**Next unit.** [26.1 · MLOps Foundations](01-mlops-foundations/README.md#mlops-foundations). There you will link a served prediction to the exact release that produced it.

<!-- learning-navigation: start 26 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 26 · 1 of 11 in this chapter**
> 📍 Course step 423 of 579 · Current chapter overview 26
>
> **[Next → 26.1 MLOps Foundations](01-mlops-foundations/README.md#mlops-foundations)**
>
> [← Previous · 25.5 Apply one design method to different use cases](../25-machine-learning-system-design/05-case-studies/README.md#apply-one-design-method-to-different-use-cases)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 26 bottom -->
