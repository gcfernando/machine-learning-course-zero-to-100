<!-- node-id: 29.3; role: topic -->
# Scale inference under a measured latency contract

**By the end of this unit, you can distinguish batch throughput from a caller’s waiting time.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [29 Distributed and Scalable Machine Learning](../README.md#distributed-and-scalable-machine-learning) → 29.3 Scaling Inference

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [29 · Distributed and Scalable Machine Learning](../README.md#distributed-and-scalable-machine-learning) introduces how to preserve event identity when recombining distributed predictions.

**Before you start.** A worker handles part of a computation. A batch groups several records. A mean is a total divided by a count. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Scale inference under a measured latency contract](#lesson-29-3-part-1) · [2. Work it out · Distinguish batch throughput from a caller’s waiting time](#lesson-29-3-part-2) · [3. Model and app · Which latency matters to a person submitting a single browser request?](#lesson-29-3-part-3) · [Practice and answers](#lesson-29-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 29.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 29 · 8 of 9 in this chapter**
> 📍 Course step 463 of 579 · Current lesson 29.3
>
> **[Next → 29.4 Profile cost per useful result](../04-efficiency/README.md#profile-cost-per-useful-result)**
>
> [← Previous · 29.2.4 Recover a complete simulated worker checkpoint](../02-distributed-training/04-recover-a-complete-simulated-worker-checkpoint.md#recover-a-complete-simulated-worker-checkpoint)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-29-3)

<!-- learning-navigation: end 29.3 top -->

</details>

<a id="lesson-29-3-part-1"></a>

<p class="lesson-band"><strong>Topic 29.3 / Steps 1–3 · Scale inference under a measured latency contract</strong></p>

<a id="lesson-29-3-step-1"></a>

## 1. Introduction: build intuition

A batch of eight completing in 0.04 second gives ideal throughput of 200 calls per second. Should extra requests use more replicas or a larger batch?

Preserve event order under concurrent serving and measure latency for individual requests as well as total work.

<a id="lesson-29-3-step-2"></a>

## 2. What it is and why it matters

Horizontal scaling adds service replicas behind a load balancer. Batching can improve throughput while adding waiting time. Caching needs feature/model versions and freshness. A model too large for one device may need sharding,which adds communication.

Autoscaling responds to measured demand with delay and a finite resource budget. GPUs,TPUs and specialized chips differ in supported operations,memory and deployment tooling. Compare latency quantiles,throughput,load,errors and cost on the intended hardware. The arithmetic below estimates ideal throughput only;it assumes each batch costs a fixed time and ignores preprocessing,queuing and transfer.

**In the shared project.** Distributed processing divides work among workers. A batch groups several records into one unit of work. Correctness requires tracking which records each worker handled and which model it used.

<a id="lesson-29-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Distribute work when one process is insufficient. Verify against a small single-process calculation before interpreting speed or cost gains.

Scale inference only after measuring the end-to-end delay for individual requests as well as batch throughput.

<a id="lesson-29-3-part-2"></a>

<p class="lesson-band"><strong>Topic 29.3 / Steps 4–5 · Work it out · Distinguish batch throughput from a caller’s waiting time</strong></p>

<a id="lesson-29-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Customer ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|---|
| call-0-00-0 | customer-0-00 | blank | phone | 1 |
| call-0-00-1 | customer-0-00 | blank | phone | 0 |
| call-0-01-0 | customer-0-01 | 1 | email | 0 |
| call-0-01-1 | customer-0-01 | 1 | email | 1 |

Repeated inputs make an easy ordering check. The first two calls are phone, the next two email.

**Miniature example.**

![Batch8requests. Time.04seconds. Ideal200requests/sec. Two replicas ideal400requests/sec.](../../assets/figures/29-distributed-and-scalable-machine-learning/03-inference/figures/29.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-29-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A batch of eight completing in 0.04 second gives ideal throughput of 200 calls per second. Use this case to distinguish batch throughput from a caller’s waiting time.

**Worked reasoning.** Individual callers may also wait for the batch to fill.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 29.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>batch_size</code> | <code>8</code> |
| Line 2 · <code>batch_seconds</code> | <code>0.04</code> |
| Line 4 · <code>replicas</code> | <code>2</code> |
| Terminal · final line | <code>ideal replicas 400.0</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/29.3.py), or save the following complete code at that path. Run `python 29-distributed-and-scalable-machine-learning/03-inference/examples/29.3.py`.

```python
batch_size = 8
batch_seconds = .04
print("ideal batch throughput",batch_size/batch_seconds)
replicas = 2
print("ideal replicas",replicas*batch_size/batch_seconds)
```

Expected output

```text
ideal batch throughput 200.0
ideal replicas 400.0
```

**Read the result.** The ideal batch rate is 200 requests per second. Two identical replicas reach 400 only under the ideal timing assumptions. A real queue and shared resources can lower that rate.

<details markdown="1"><summary>Shared project comparison · batch</summary>

**Hand check on the call records.** Score the four inputs in order. Then form two chunks of two, score each and concatenate their results in the original order. Both runs yield approximately 0.294899, 0.294899, 0.330067 and 0.330067.

From the course folder run `python projects/pre-call/course_cases.py batch`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (batch)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_ordered_outputs` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    batch = run(["batch"])["batch"]
    print(batch["records"], batch["batches"], batch["same_ordered_outputs"])
    print(batch["probabilities"])

</details>

<a id="lesson-29-3-part-3"></a>

<p class="lesson-band"><strong>Topic 29.3 / Steps 6–7 · Model and app · Which latency matters to a person submitting a single browser request?</strong></p>

<a id="lesson-29-3-step-6"></a>

## 6. Show how to apply the concept to a model

Preserve event order under concurrent serving and measure latency for individual requests as well as total work.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-29-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Preserve event order under concurrent serving and measure latency for individual requests as well as total work.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-29-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use batch sizefour with unchanged measured duration. Compute ideal single/two-replica throughput. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/29.3.md) · [Fresh retry](practice/29.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

<a id="lesson-29-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Preserve event order under concurrent serving and measure latency for individual requests as well as total work.

**Check your understanding.** Which latency matters to a person submitting a single browser request?

**Try it.** A four-call batch completes in 0.02 second. What is ideal batch throughput, and why is it insufficient for an interactive service claim?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-29-3)

**You’re ready to continue when you can distinguish batch throughput from a caller’s waiting time** on the closing exercise and explain how you checked your answer.

**Next unit.** [29.4 · Efficiency and Cost](../04-efficiency/README.md#profile-cost-per-useful-result). There you will calculate compute cost per useful result.

<!-- learning-navigation: start 29.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 29 · 8 of 9 in this chapter**
> 📍 Course step 463 of 579 · Current lesson 29.3
>
> **[Next → 29.4 Profile cost per useful result](../04-efficiency/README.md#profile-cost-per-useful-result)**
>
> [← Previous · 29.2.4 Recover a complete simulated worker checkpoint](../02-distributed-training/04-recover-a-complete-simulated-worker-checkpoint.md#recover-a-complete-simulated-worker-checkpoint)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-29-3)
> 🔎 [Open full-size figure](../../assets/figures/29-distributed-and-scalable-machine-learning/03-inference/figures/29.3.png)

<!-- learning-navigation: end 29.3 bottom -->
