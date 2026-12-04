# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-27"></a>

## 27 · Model Deployment and Serving

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What makes a fitted model usable by the browser? | A fitted rule becomes usable when another program can send a valid request and understand the result or error. |
| Practice | Which failure should the pre-call client show if the server is unreachable immediately after a successful prediction? | Clear the stale estimate and display an unavailable/error state. A previous customer’s probability must not appear as the answer to the new request. |

**Project check.** The output includes `rejected` = `2`.

[Return to the lesson](README.md#model-deployment-and-serving)

<a id="answer-27-1"></a>

## 27.1 · Deployment Patterns

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How does the deadline determine whether to score a single request or a batch? | Choose a batch for a scheduled report and an individual request for the interactive form. Preserve event identity in both. |
| Practice | When would a nightly file of scores be insufficient even if it uses the correct saved model? | When the needed inputs or model version change after the batch cutoff, or the decision requires fresh on-demand scoring. |

**Project check.** The output includes `same_ordered_outputs` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-deployment-patterns/solutions/27-1.md).

[Return to the lesson](01-deployment-patterns/README.md#deployment-patterns)

<a id="answer-27-1-1"></a>

## 27.1.1 · Reconcile a Batch Run and a Safe Retry

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How could a retry accidentally add a second copy of an existing event? | Repeated delivery of a call must not create another observed opportunity. Reconcile source IDs after a retry. |
| Practice | A batch retry processes an already scored event. What should you reconcile at the end? | Match one intended result per event and model version, count retries separately, and check that no event was duplicated or lost. |

**Project check.** The output includes `observed_outcomes` = `[0, 1]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-deployment-patterns/solutions/27-1-1.md).

[Return to the lesson](01-deployment-patterns/01-reconcile-a-batch-run-and-a-safe-retry.md#reconcile-a-batch-run-and-a-safe-retry)

<a id="answer-27-2"></a>

## 27.2 · Model Packaging and Serialization

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why would exporting only coefficients break the blank-count example? | Save the imputer, category order and score parameters together. A coefficient file by itself cannot correctly handle the blank phone request. |
| Practice | A model artifact contains coefficients but omits feature order. Why could loading succeed yet predictions change? | The same numbers can be multiplied by the wrong coefficients. Package the ordered representation and verify a raw-input replay. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-model-packaging-and-serialization/solutions/27-2.md).

[Return to the lesson](02-model-packaging-and-serialization/README.md#model-packaging-and-serialization)

<a id="answer-27-3"></a>

## 27.3 · Serving Models via APIs

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which API behavior should you test after the successful request? | Use a valid JSON message first, then test a malformed value. Follow the returned status before reading a prediction. |
| Practice | A client sends the target subscribed_within_7d as an extra field. What should the demo API return? | The exact-field validator rejects the request with HTTP 400. The normal scoring request carries the two inputs and schema identifier. |

**Project check.** The output includes `rejected` = `2`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-serving-models-via-apis/solutions/27-3.md).

[Return to the lesson](03-serving-models-via-apis/README.md#serving-models-via-apis)

<a id="answer-27-4"></a>

## 27.4 · Deployment Platforms

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What needs checking beyond local success before hosting the service for others? | Selecting a hosting platform also sets requirements for startup failure, authentication and service availability. Local success verifies only the demo. |
| Practice | What capabilities would a serving platform need to reproduce the learning demo’s model startup checks? | It must make the approved artifact available, verify its integrity, expose readiness and preserve the runtime needed to score valid requests. |

**Project check.** The output includes `rejected` = `2`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-deployment-platforms/solutions/27-4.md).

[Return to the lesson](04-deployment-platforms/README.md#deployment-platforms)

<a id="answer-27-5"></a>

## 27.5 · Model Optimization for Inference

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can you check that batching preserved inference behavior? | Combine requests only if their scores and order survive the optimization. Time the actual implementation before claiming lower latency. |
| Practice | After compressing a candidate, what would you compare besides its model-file size? | Measure latency and memory under representative load, compare predictions and calibration on the same calls, and check whether any actions cross the cutoff. |

**Project check.** The output includes `same_ordered_outputs` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-model-optimization-for-inference/solutions/27-5.md).

[Return to the lesson](05-model-optimization-for-inference/README.md#model-optimization-for-inference)

<a id="answer-27-6"></a>

## 27.6 · Safe Rollout Strategies

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why run a candidate and the approved release on identical requests? | Compare a candidate with the approved version on identical requests and outcomes before increasing live exposure. |
| Practice | In a shadow rollout, should the candidate’s decision replace the active recommendation shown to the operator? | Keep the established model in control. Record candidate results for matched requests and compare them before promotion. |

**Project check.** The output includes `model_brier` = `0.215159`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-safe-rollout-strategies/solutions/27-6.md).

[Return to the lesson](06-safe-rollout-strategies/README.md#safe-rollout-strategies)

<a id="answer-27-7"></a>

## 27.7 · Serving Concerns

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which error signal can arrive before outcomes for a new channel are available? | A new channel can arrive before labels do. Return its warning flag and continue to validate the input's basic type and length. |
| Practice | If two requests arrive concurrently, may one request modify preprocessing that the other will use? | No. Both should score against immutable release parameters. Shared mutable fitting state could make results depend on arrival order. |

**Project check.** The output includes `vectors` = `{"email": [1, 0], "phone": [0, 1], "post": [0, 0]}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](07-serving-concerns/solutions/27-7.md).

[Return to the lesson](07-serving-concerns/README.md#serving-concerns)

<a id="answer-27-7-1"></a>

## 27.7.1 · Test Serving Failure Modes and Edge Deployment

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What should the interface display after a server or artifact failure? | Simulate an invalid artifact or missing backend and check the client's error state. A stale percentage must not look like a new estimate. |
| Practice | A device loses connectivity and has a cached model with the wrong fingerprint. Is returning a local score an acceptable fallback? | Fail the integrity check and show an explicit unavailable state unless a verified compatible fallback release is already available. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](07-serving-concerns/solutions/27-7-1.md).

[Return to the lesson](07-serving-concerns/01-test-serving-failure-modes-and-edge-deployment.md#test-serving-failure-modes-and-edge-deployment)
