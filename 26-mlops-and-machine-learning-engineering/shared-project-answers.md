# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-26"></a>

## 26 · MLOps and Machine Learning Engineering

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What needs to accompany the stored coefficients when another person reruns the demo? | Imagine opening yesterday's project on a new computer. A saved model needs its preprocessing, data contract and checks to make the same prediction. |
| Practice | An operator wants to roll back yesterday’s model. What besides the coefficients is needed for a reliable rollback? | Recover the compatible preprocessing, category order, calibration, threshold, schema and serving code, then replay a known raw request. |

**Project check.** The output includes `same_result` = `true`.

[Return to the lesson](README.md#mlops-and-machine-learning-engineering)

<a id="answer-26-1"></a>

## 26.1 · MLOps Foundations

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What constitutes the deployable artifact here? | Record the approved artifact digest and verify the full response after reloading. The tested artifact is the deployable unit. |
| Practice | Which artifact links a live prediction to the exact release used by the demo? | The returned model version identifies the release. A verified artifact fingerprint and release record identify the corresponding saved bytes. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-mlops-foundations/solutions/26-1.md).

[Return to the lesson](01-mlops-foundations/README.md#mlops-foundations)

<a id="answer-26-2"></a>

## 26.2 · Software Engineering for ML

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why share a single validator between serving programs? | Keep input validation in one scorer used by both backends. Duplicated validation logic can drift between the notebook and application. |
| Practice | What small regression test would catch the service learning a new median from incoming requests? | Send a missing-count request, process other requests, then repeat the original request and compare the saved parameters and response. |

**Project check.** The output includes `rejected` = `2`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-software-engineering-for-ml/solutions/26-2.md).

[Return to the lesson](02-software-engineering-for-ml/README.md#software-engineering-for-ml)

<a id="answer-26-2-1"></a>

## 26.2.1 · Move a Notebook Into Tested Software

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can you show that moving a notebook calculation into software preserved it? | Move the computation behind a callable function, retain a small input and compare its output with the original worked calculation. |
| Practice | A notebook scales the entire table before splitting. What must change when turning it into reusable training software? | Split first and fit preprocessing inside the training pipeline or training fold. Test the same preprocessing through both training and serving entry points. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-software-engineering-for-ml/solutions/26-2-1.md).

[Return to the lesson](02-software-engineering-for-ml/01-move-a-notebook-into-tested-software.md#move-a-notebook-into-tested-software)

<a id="answer-26-3"></a>

## 26.3 · Versioning and Reproducibility

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How do the schema version and artifact digest serve different purposes? | Track the schema and artifact versions separately. A byte-integrity check identifies the saved artifact used for a particular result. |
| Practice | A run uses identical code and seed but a revised CSV. Can you establish reproducibility from the seed alone? | No. Record data and artifact fingerprints, code version, environment, split identities and relevant randomness. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-versioning-and-reproducibility/solutions/26-3.md).

[Return to the lesson](03-versioning-and-reproducibility/README.md#versioning-and-reproducibility)

<a id="answer-26-4"></a>

## 26.4 · ML Pipelines and Orchestration

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why put preprocessing, fitting, calibration and policy selection in a fixed order? | Put cleaning, fitting, calibration and policy selection in their declared order. Each stage has a distinct permitted set of customers. |
| Practice | If model approval fails, should the pipeline still promote a newly written artifact? | Leave the previously approved release active and surface the failed stage. Promotion should reference only a fully validated artifact. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-ml-pipelines-and-orchestration/solutions/26-4.md).

[Return to the lesson](04-ml-pipelines-and-orchestration/README.md#ml-pipelines-and-orchestration)

<a id="answer-26-4-1"></a>

## 26.4.1 · Evolve a Data Contract Safely

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Would adding a fourth feature be a transparent API change? | A fourth request field currently fails validation. Introducing it as a new feature would require an explicit contract and model version. |
| Practice | A future schema renames prior_contacts. What prevents an older client’s valid request from silently changing meaning? | Version the schema, document a compatible transition or explicit rejection, and test both old and new requests through the appropriate contract. |

**Project check.** The output includes `rejected` = `2`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-ml-pipelines-and-orchestration/solutions/26-4-1.md).

[Return to the lesson](04-ml-pipelines-and-orchestration/01-evolve-a-data-contract-safely.md#evolve-a-data-contract-safely)

<a id="answer-26-5"></a>

## 26.5 · CI/CD for Machine Learning

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why are successful API tests insufficient evidence for promotion? | A release gate can check whether a candidate improves a declared metric. Passing API tests alone cannot establish predictive benefit. |
| Practice | Which checks belong between training a candidate and making it the browser’s default? | Check data and model identity, held-out performance, input compatibility, raw-request parity and recoverability. Promote only after the declared checks pass. |

**Project check.** The output includes `model_brier` = `0.215159`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-ci-cd-for-machine-learning/solutions/26-5.md).

[Return to the lesson](05-ci-cd-for-machine-learning/README.md#cicd-for-machine-learning)

<a id="answer-26-5-1"></a>

## 26.5.1 · Promote, Recover and Reproduce a Model Release

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What evidence allows a previous serving version to be recovered and checked? | Keep the previous approved artifact and a fixed replay request for recovery checks. Reproducibility includes matching calibration and action. |
| Practice | A newly promoted service fails a known valid request. How would you verify recovery after rollback? | Restore the previous complete release, rerun the known raw input, and verify response fields, probability and model version against the recorded reference. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-ci-cd-for-machine-learning/solutions/26-5-1.md).

[Return to the lesson](05-ci-cd-for-machine-learning/01-promote-recover-and-reproduce-a-model-release.md#promote-recover-and-reproduce-a-model-release)

<a id="answer-26-6"></a>

## 26.6 · Containers and Infrastructure

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does packaging the app in a container measure throughput? | Packaging a service in a container does not establish its throughput. Measure ordering and latency under the actual runner. |
| Practice | If a container has the right application code but omits the model artifact, what should its startup report? | Readiness should fail with a visible loading error. The service cannot promise valid predictions before the approved artifact is available. |

**Project check.** The output includes `same_ordered_outputs` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-containers-and-infrastructure/solutions/26-6.md).

[Return to the lesson](06-containers-and-infrastructure/README.md#containers-and-infrastructure)

<a id="answer-26-7"></a>

## 26.7 · Governance and Documentation

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which dataset facts should a reviewer see alongside the model version? | Document the synthetic origin, allowed uses and excluded fields. That record helps a reviewer trace a surprising prediction to its assumptions. |
| Practice | Write a short release record for a model whose input schema stays the same but whose contact threshold changes. | Record old and new versions and thresholds, evidence for the policy change, approval, activation time and rollback reference. Recheck actions on fixed probabilities. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](07-governance-and-documentation/solutions/26-7.md).

[Return to the lesson](07-governance-and-documentation/README.md#governance-and-documentation)
