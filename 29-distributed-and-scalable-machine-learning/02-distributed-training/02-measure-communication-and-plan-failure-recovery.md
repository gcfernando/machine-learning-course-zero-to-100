<!-- node-id: 29.2.2; role: section -->
# Measure communication and plan failure recovery

**By the end of this unit, you can prevent a retried worker contribution from being applied twice.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [29 Distributed and Scalable Machine Learning](../README.md#distributed-and-scalable-machine-learning) → [29.2 Distributed Training](README.md#synchronize-one-declared-training-objective) → 29.2.2 Infrastructure and Communication

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [29.2 · Distributed Training](README.md#synchronize-one-declared-training-objective) introduces how to calculate a global average update from unequal worker batches.

**Before you start.** A worker handles part of a computation. A batch groups several records. A mean is a total divided by a count. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Measure communication and plan failure recovery](#lesson-29-2-2-part-1) · [2. Work it out · Prevent a retried worker contribution from being applied twice](#lesson-29-2-2-part-2) · [3. Model and app · What costs should be measured in addition to local computation time?](#lesson-29-2-2-part-3) · [Practice and answers](#lesson-29-2-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 29.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 29 · 5 of 9 in this chapter**
> 📍 Course step 460 of 579 · Current lesson 29.2.2
>
> **[Next → 29.2.3 Distribute trials without touching final evidence](03-distribute-trials-without-touching-final-evidence.md#distribute-trials-without-touching-final-evidence)**
>
> [← Previous · 29.2.1 Partition data,parameters or pipeline stages](01-partition-data-parameters-or-pipeline-stages.md#partition-dataparameters-or-pipeline-stages)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-29-2-2)

<!-- learning-navigation: end 29.2.2 top -->

</details>

<a id="lesson-29-2-2-part-1"></a>

<p class="lesson-band"><strong>Section 29.2.2 / Steps 1–3 · Measure communication and plan failure recovery</strong></p>

<a id="lesson-29-2-2-step-1"></a>

## 1. Introduction: build intuition

Record the update step and worker contribution that was committed. What must every worker receive?

A replacement worker needs the exact same model artifact.

<a id="lesson-29-2-2-step-2"></a>

## 2. What it is and why it matters

All-reduce combines arrays and returns the aggregate to participants. NCCL optimizes collectives for supported accelerators and links such as NVLink or InfiniBand affect practical communication. Parameter servers centralize or shard parameter ownership. Synchronous training waits for the required participants;asynchronous training can apply stale gradients.

All workers must agree on collective order,shapes and membership. A stalled worker can block progress. Record rank ownership and checkpoint completeness before restarting. PyTorch Distributed,DeepSpeed,Megatron,Ray Train and JAX sharding offer different execution layers. The CPU simulation validates equal vector widths and a summed reduction before averaging.

**In the shared project.** Distributed processing divides work among workers. A batch groups several records into one unit of work. Correctness requires tracking which records each worker handled and which model it used.

<a id="lesson-29-2-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Distribute work when one process is insufficient. Verify against a small single-process calculation before interpreting speed or cost gains.

Measure communication overhead and prevent duplicate updates when recovering from a worker failure.

<a id="lesson-29-2-2-part-2"></a>

<p class="lesson-band"><strong>Section 29.2.2 / Steps 4–5 · Work it out · Prevent a retried worker contribution from being applied twice</strong></p>

<a id="lesson-29-2-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![Worker vectors[1,2],[3,4]. Equal width2 required. All-reduce sum[4,6]. Mean gradient[2,3].](../../assets/figures/29-distributed-and-scalable-machine-learning/02-distributed-training/figures/29.2.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-29-2-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Record the update step and worker contribution that was committed. Use this case to prevent a retried worker contribution from being applied twice.

**Worked reasoning.** After an interruption check that record before accepting the same update again.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 29.2.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>gradients</code> | <code>[[1, 2], [3, 4]]</code> |
| Line 4 · <code>summed</code> | <code>[4, 6]</code> |
| Line 5 · <code>mean</code> | <code>[2, 3]</code> |
| Terminal · final line | <code>[4.0, 6.0] [2.0, 3.0]</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/29.2.2.py), or save the following complete code at that path. Run `python 29-distributed-and-scalable-machine-learning/02-distributed-training/examples/29.2.2.py`.

```python
gradients = [[1.,2.],[3.,4.]]
widths = {len(row) for row in gradients}
assert len(widths)==1
summed = [sum(parts) for parts in zip(*gradients)]
mean = [value/len(gradients) for value in summed]
print(summed,mean)
```

Expected output

```text
[4.0, 6.0] [2.0, 3.0]
```

**Read the result.** The summed vector is [4, 6]. Dividing each coordinate by two workers gives [2, 3]. Check whether the next operation expects the sum or the mean.

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-29-2-2-part-3"></a>

<p class="lesson-band"><strong>Section 29.2.2 / Steps 6–7 · Model and app · What costs should be measured in addition to local computation time?</strong></p>

<a id="lesson-29-2-2-step-6"></a>

## 6. Show how to apply the concept to a model

A replacement worker needs the exact same model artifact. Account for communication and recovery as well as local computation time.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-29-2-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Account for communication and recovery as well as local computation time.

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

The client displays **29.5%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-29-2-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use gradients[1,2] and[5,6]. Compute sum and mean. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/29.2.2.md) · [Fresh retry](practice/29.2.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-29-2-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A replacement worker needs the exact same model artifact. Account for communication and recovery as well as local computation time.

**Check your understanding.** What costs should be measured in addition to local computation time?

**Try it.** A worker disappears after contributing its gradient. What does the recovery protocol need to know before retrying?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-29-2-2)

**You’re ready to continue when you can prevent a retried worker contribution from being applied twice** on the closing exercise and explain how you checked your answer.

**Next unit.** [29.2.3 · Distributed Classical ML](03-distribute-trials-without-touching-final-evidence.md#distribute-trials-without-touching-final-evidence). There you will run parallel model searches without selecting candidates on final outcomes.

<!-- learning-navigation: start 29.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 29 · 5 of 9 in this chapter**
> 📍 Course step 460 of 579 · Current lesson 29.2.2
>
> **[Next → 29.2.3 Distribute trials without touching final evidence](03-distribute-trials-without-touching-final-evidence.md#distribute-trials-without-touching-final-evidence)**
>
> [← Previous · 29.2.1 Partition data,parameters or pipeline stages](01-partition-data-parameters-or-pipeline-stages.md#partition-dataparameters-or-pipeline-stages)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-29-2-2)
> 🔎 [Open full-size figure](../../assets/figures/29-distributed-and-scalable-machine-learning/02-distributed-training/figures/29.2.2.png)

<!-- learning-navigation: end 29.2.2 bottom -->
