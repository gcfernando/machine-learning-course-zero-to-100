<!-- node-id: 29; role: chapter -->
# Distributed and scalable machine learning

**By the end of this unit, you can preserve event identity when recombining distributed predictions.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 29.1 | Topic | [Process data in bounded chunks](01-data-processing/README.md#process-data-in-bounded-chunks) |
| 29.2 | Topic | [Synchronize one declared training objective](02-distributed-training/README.md#synchronize-one-declared-training-objective) |
| 29.3 | Topic | [Scale inference under a measured latency contract](03-inference/README.md#scale-inference-under-a-measured-latency-contract) |
| 29.4 | Topic | [Profile cost per useful result](04-efficiency/README.md#profile-cost-per-useful-result) |

[Companion files, figures and worked solutions](../docs/companion-files/29.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A worker handles part of a computation. A batch groups several records. A mean is a total divided by a count. [Revisit 14.2 · Optimization Algorithms](../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Distributed and scalable machine learning](#lesson-29-part-1) · [2. Work it out · Preserve event identity when recombining distributed predictions](#lesson-29-part-2) · [3. Model and app · What result would establish that distributing inference preserved correctness?](#lesson-29-part-3) · [Practice and answers](#lesson-29-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 29 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 29 · 1 of 9 in this chapter**
> 📍 Course step 456 of 579 · Current chapter overview 29
>
> **[Next → 29.1 Process data in bounded chunks](01-data-processing/README.md#process-data-in-bounded-chunks)**
>
> [← Previous · 28.6 Choose tools around evidence and ownership](../28-monitoring-and-maintenance/06-tools/README.md#choose-tools-around-evidence-and-ownership)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 29 top -->

</details>

<a id="lesson-29-part-1"></a>

<p class="lesson-band"><strong>Chapter 29 / Steps 1–3 · Distributed and scalable machine learning</strong></p>

<a id="lesson-29-step-1"></a>

## 1. Introduction: build intuition

A teammate offers to score half the calls on another worker. How will you know the final table still matches each customer to the correct result?

Two workers each score two records. How can you check that parallel processing preserved the answer for every caller?

<a id="lesson-29-step-2"></a>

## 2. What it is and why it matters

Distributed processing divides work among workers. A batch groups several records into one unit of work. Correctness requires tracking which records each worker handled and which model it used.

**Chapter guide and learning sequence**

> [!NOTE]
> Can measurement justify additional workers? Begin after [system design and capacity](../25-machine-learning-system-design/README.md),[split contracts](../09-data-splitting-validation-strategy-and-data-leakage/README.md) and [optimization](../02-mathematical-foundations/03-optimization/README.md). The introduction runs entirely on a local CPU using standard Python.

1. [Chunk data processing](01-data-processing/README.md)
2. [Distributed training contracts and checkpoint recovery](02-distributed-training/README.md)
3. [Inference throughput](03-inference/README.md)
4. [Efficiency and cost](04-efficiency/README.md)

Eight instructional units include explanations,diagrams,code,practical tasks,keys and retries. Study estimate is three to five hours. Run `python 29-distributed-and-scalable-machine-learning/evidence/benchmark.py` for measured chunk timing,memory and simulated communication/restart evidence. At the checkpoint,explain weighted gradient aggregation,detect a mismatched shard,restore a complete checkpoint and compare cost per useful result. Reattempt with the fresh cases tomorrow.

[Sources](sources.md) · [Review](review.md) · [Home](../README.md)

## Advanced application evidence

[Two real local CPU worker processes train synchronously,detect an abrupt worker exit,andresume a committed checkpoint withserial parity.](distributed-training-lab.md) The companion records exact dependencies,commands,outputs,practical tasks andremaining limits.

<a id="lesson-29-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Distribute work when one process is insufficient. Verify against a small single-process calculation before interpreting speed or cost gains.

Use distributed processing when resource or deadline limits justify it and outputs can be reconciled by identity.

Suppose four call records arrive at two workers.

Apply the same saved transformations independently to each input. Compare ordered responses from chunks with responses from single calls before considering a speed comparison.

<a id="lesson-29-part-2"></a>

<p class="lesson-band"><strong>Chapter 29 / Steps 4–5 · Work it out · Preserve event identity when recombining distributed predictions</strong></p>

<a id="lesson-29-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Repeated inputs make an easy ordering check. The first two calls are phone, the next two email.

<a id="lesson-29-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Two workers return results in reverse order. Use this case to preserve event identity when recombining distributed predictions.

**Worked reasoning.** Joining by the original event ID recovers the right caller. Attaching scores by arrival order can swap their actions.

**Work it through on paper.** Keep the event IDs and return each probability to its original position. Compare all four ID–probability pairs with a serial run. The same average can hide two answers exchanged between users.

**Manual calculation or check.** Score the four inputs in order. Then form two chunks of two, score each and concatenate their results in the original order. Both runs yield approximately 0.294899, 0.294899, 0.330067 and 0.330067.

From the course folder run `python projects/pre-call/course_cases.py batch`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (batch)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_ordered_outputs` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    batch = run(["batch"])["batch"]
    print(batch["records"], batch["batches"], batch["same_ordered_outputs"])
    print(batch["probabilities"])

<a id="lesson-29-part-3"></a>

<p class="lesson-band"><strong>Chapter 29 / Steps 6–7 · Model and app · What result would establish that distributing inference preserved correctness?</strong></p>

<a id="lesson-29-step-6"></a>

## 6. Show how to apply the concept to a model

Apply the same saved transformations independently to each input. Compare ordered responses from chunks with responses from single calls before considering a speed comparison.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-29-step-7"></a>

## 7. Show the complete client-application-to-model flow

Success means each event receives the same result as it would in one serial run.

The form exposes a single-request endpoint. The offline chunk experiment passes each request through the same scorer and keeps its result in event order.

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

<a id="lesson-29-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Suppose four call records arrive at two workers. Success means each event receives the same result as it would in one serial run.

**Check your understanding.** What result would establish that distributing inference preserved correctness?

**Try it.** A distributed scorer returns the correct multiset of probabilities in the wrong order. What user-facing failure could that cause?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-29)

**You’re ready to continue when you can preserve event identity when recombining distributed predictions** on the closing exercise and explain how you checked your answer.

**Next unit.** [29.1 · Scaling Data Processing](01-data-processing/README.md#process-data-in-bounded-chunks). There you will combine partition statistics using their record counts.

<!-- learning-navigation: start 29 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 29 · 1 of 9 in this chapter**
> 📍 Course step 456 of 579 · Current chapter overview 29
>
> **[Next → 29.1 Process data in bounded chunks](01-data-processing/README.md#process-data-in-bounded-chunks)**
>
> [← Previous · 28.6 Choose tools around evidence and ownership](../28-monitoring-and-maintenance/06-tools/README.md#choose-tools-around-evidence-and-ownership)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 29 bottom -->
