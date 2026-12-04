# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-29"></a>

## 29 · Distributed and scalable machine learning

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What result would establish that distributing inference preserved correctness? | Suppose four call records arrive at two workers. Success means each event receives the same result as it would in one serial run. |
| Practice | A distributed scorer returns the correct multiset of probabilities in the wrong order. What user-facing failure could that cause? | Customers can receive one another’s estimates. Verify pairs of event IDs and outputs, not only aggregate values. |

**Project check.** The output includes `same_ordered_outputs` = `true`.

[Return to the lesson](README.md#distributed-and-scalable-machine-learning)

<a id="answer-29-1"></a>

## 29.1 · Process data in bounded chunks

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can you verify that splitting four records into two chunks worked? | Partition four inputs into two chunks of two. Concatenate in event order and compare every returned probability with the serial result. |
| Practice | One chunk has a mean of 2 over two calls and another has a mean of 5 over four. What is the pooled mean? | (2 × 2 + 5 × 4)/6 = 4. An unweighted average of the two means would give 3.5. |

**Project check.** The output includes `same_ordered_outputs` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-data-processing/solutions/29.1.md).

[Return to the lesson](01-data-processing/README.md#process-data-in-bounded-chunks)

<a id="answer-29-2"></a>

## 29.2 · Synchronize one declared training objective

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why do worker example counts matter when averaging gradients? | Combine gradients using the number of examples each worker saw. Giving a partial final batch equal weight changes the global objective. |
| Practice | Worker A processes two calls with mean gradient 1 and B processes six with mean gradient 3. Compute the global mean gradient. | The per-call mean is (2 × 1 + 6 × 3)/8 = 2.5. Synchronize before applying the common update. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-distributed-training/solutions/29.2.md).

[Return to the lesson](02-distributed-training/README.md#synchronize-one-declared-training-objective)

<a id="answer-29-2-1"></a>

## 29.2.1 · Partition data,parameters or pipeline stages

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How does a row partition differ from partitioning model stages? | Splitting rows among workers preserves the feature contract. Splitting model layers instead creates dependencies between worker outputs. |
| Practice | Four equal parameter shards share 8,000 bytes. How many parameter bytes belong to each worker under ideal sharding? | 2,000 bytes each before optimizer state, activations, communication buffers and overhead. Replication would store all 8,000 bytes at each worker. |

**Project check.** The output includes `same_ordered_outputs` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-distributed-training/solutions/29.2.1.md).

[Return to the lesson](02-distributed-training/01-partition-data-parameters-or-pipeline-stages.md#partition-dataparameters-or-pipeline-stages)

<a id="answer-29-2-2"></a>

## 29.2.2 · Measure communication and plan failure recovery

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What costs should be measured in addition to local computation time? | A replacement worker needs the exact same model artifact. Account for communication and recovery as well as local computation time. |
| Practice | A worker disappears after contributing its gradient. What does the recovery protocol need to know before retrying? | Record the update step and contribution status. Avoid counting its gradient twice or updating with only part of the intended global batch. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-distributed-training/solutions/29.2.2.md).

[Return to the lesson](02-distributed-training/02-measure-communication-and-plan-failure-recovery.md#measure-communication-and-plan-failure-recovery)

<a id="answer-29-2-3"></a>

## 29.2.3 · Distribute trials without touching final evidence

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What information must parallel trial workers avoid reading during selection? | Parallel training trials may share fold definitions. None may read the final cohort to decide which settings to return. |
| Practice | May distributed hyperparameter trials inspect final outcomes to decide which remaining trials to cancel? | No. Scheduling and early termination are selection decisions. Use training and development evidence for them. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-distributed-training/solutions/29.2.3.md).

[Return to the lesson](02-distributed-training/03-distribute-trials-without-touching-final-evidence.md#distribute-trials-without-touching-final-evidence)

<a id="answer-29-2-4"></a>

## 29.2.4 · Recover a complete simulated worker checkpoint

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why is an inference artifact insufficient for exact training recovery? | Recover parameters together with progress and optimizer state when resuming training. An inference-only artifact reproduces predictions, not training history. |
| Practice | What state beyond a weight is needed to resume a realistic distributed optimizer consistently? | Include the step, optimizer and scheduler state, relevant random states, data position and worker coordination. Compare resumed and uninterrupted runs. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-distributed-training/solutions/29.2.4.md).

[Return to the lesson](02-distributed-training/04-recover-a-complete-simulated-worker-checkpoint.md#recover-a-complete-simulated-worker-checkpoint)

<a id="answer-29-3"></a>

## 29.3 · Scale inference under a measured latency contract

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which latency matters to a person submitting a single browser request? | Preserve event order under concurrent serving and measure latency for individual requests as well as total work. |
| Practice | A four-call batch completes in 0.02 second. What is ideal batch throughput, and why is it insufficient for an interactive service claim? | It is 4/0.02 = 200 calls per second. Individual callers also experience queueing and tail latency, which the batch rate does not measure. |

**Project check.** The output includes `same_ordered_outputs` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-inference/solutions/29.3.md).

[Return to the lesson](03-inference/README.md#scale-inference-under-a-measured-latency-contract)

<a id="answer-29-4"></a>

## 29.4 · Profile cost per useful result

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why express cost per correctly reconciled result? | Four predictions are useful only if all four map back to their events. Report cost per correctly reconciled result. |
| Practice | A job costs two units and produces 800 accepted results plus 200 failed attempts. What is cost per useful result? | Divide cost by accepted results: 2/800 = 0.0025 units. Dividing by all attempts would understate the cost of a usable output. |

**Project check.** The output includes `same_ordered_outputs` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-efficiency/solutions/29.4.md).

[Return to the lesson](04-efficiency/README.md#profile-cost-per-useful-result)
