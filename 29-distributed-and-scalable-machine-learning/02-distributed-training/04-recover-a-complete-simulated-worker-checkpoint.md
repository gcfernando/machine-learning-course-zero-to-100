<!-- node-id: 29.2.4; role: section -->
# Recover a complete simulated worker checkpoint

**By the end of this unit, you can identify the state needed to resume distributed training consistently.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [29 Distributed and Scalable Machine Learning](../README.md#distributed-and-scalable-machine-learning) → [29.2 Distributed Training](README.md#synchronize-one-declared-training-objective) → 29.2.4 Measure Scaling and Recover a Checkpoint

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [29.2 · Distributed Training](README.md#synchronize-one-declared-training-objective) introduces how to calculate a global average update from unequal worker batches.

**Before you start.** A worker handles part of a computation. A batch groups several records. A mean is a total divided by a count. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Recover a complete simulated worker checkpoint](#lesson-29-2-4-part-1) · [2. Work it out · Identify the state needed to resume distributed training consistently](#lesson-29-2-4-part-2) · [3. Model and app · Why is an inference artifact insufficient for exact training recovery?](#lesson-29-2-4-part-3) · [Practice and answers](#lesson-29-2-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 29.2.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 29 · 7 of 9 in this chapter**
> 📍 Course step 462 of 579 · Current lesson 29.2.4
>
> **[Next → 29.3 Scale inference under a measured latency contract](../03-inference/README.md#scale-inference-under-a-measured-latency-contract)**
>
> [← Previous · 29.2.3 Distribute trials without touching final evidence](03-distribute-trials-without-touching-final-evidence.md#distribute-trials-without-touching-final-evidence)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-29-2-4)

<!-- learning-navigation: end 29.2.4 top -->

</details>

<a id="lesson-29-2-4-part-1"></a>

<p class="lesson-band"><strong>Section 29.2.4 / Steps 1–3 · Recover a complete simulated worker checkpoint</strong></p>

<a id="lesson-29-2-4-step-1"></a>

## 1. Introduction: build intuition

At an interruption record parameters, optimizer state, progress through the data and relevant random state. What state is needed to continue exactly?

Recover parameters together with progress and optimizer state when resuming training.

<a id="lesson-29-2-4-step-2"></a>

## 2. What it is and why it matters

A checkpoint contains parameters,optimizer state,completed step,sampling position,RNG state and worker/shard ownership as applicable. A manifest records which shards belong to the same committed step. A partial write must not become the active checkpoint.

The tiny local simulation uses two known gradients and a JSON-compatible complete step record,then resumes a second update. It verifies parity with uninterrupted execution. The associated benchmark measures serial and threaded chunk sums,Python-traced peak memory and a modeled communication payload. These are bounded CPU measurements;they do not establish multi-node scaling efficiency. Expert routing and true distributed restart require additional system tests.

**In the shared project.** Distributed processing divides work among workers. A batch groups several records into one unit of work. Correctness requires tracking which records each worker handled and which model it used.

<a id="lesson-29-2-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Distribute work when one process is insufficient. Verify against a small single-process calculation before interpreting speed or cost gains.

Save enough optimizer, worker and data-position state to reproduce the next update after a restart.

<a id="lesson-29-2-4-part-2"></a>

<p class="lesson-band"><strong>Section 29.2.4 / Steps 4–5 · Work it out · Identify the state needed to resume distributed training consistently</strong></p>

<a id="lesson-29-2-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![Start weight1. Step1 weight.75. Save complete step1. Resume step2 ->.5 matches uninterrupted.](../../assets/figures/29-distributed-and-scalable-machine-learning/02-distributed-training/figures/29.2.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-29-2-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** At an interruption record parameters, optimizer state, progress through the data and relevant random state. Use this case to identify the state needed to resume distributed training consistently.

**Worked reasoning.** Restoring only the weights can produce a different next update.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 29.2.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 4 · <code>weight</code> | <code>1</code> |
| Line 4 · <code>rate</code> | <code>0.1</code> |
| Line 12 · <code>continuous</code> | <code>0.5</code> |
| Terminal · final line | <code>0.5 0.5</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/29.2.4.py), or save the following complete code at that path. Run `python 29-distributed-and-scalable-machine-learning/02-distributed-training/examples/29.2.4.py`.

```python
import json
from tempfile import TemporaryDirectory
from pathlib import Path
weight,rate,gradient = 1.,.1,2.5
first = weight-rate*gradient
with TemporaryDirectory() as folder:
    path = Path(folder)/"checkpoint.json"
    path.write_text(json.dumps({"schema":"sim-v1","step":1,"weight":first,"ranks":[0,1]}))
    saved = json.loads(path.read_text())
    assert saved["schema"]=="sim-v1" and saved["ranks"]==[0,1]
    resumed = saved["weight"]-rate*gradient
continuous = weight-2*rate*gradient
print(resumed,continuous)
assert abs(resumed-continuous)<1e-12
```

Expected output

```text
0.5 0.5
```

**Read the result.** Both the resumed run and the uninterrupted run end at weight 0.5. Matching the two paths checks that the saved simulation retained enough information for this update.

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-29-2-4-part-3"></a>

<p class="lesson-band"><strong>Section 29.2.4 / Steps 6–7 · Model and app · Why is an inference artifact insufficient for exact training recovery?</strong></p>

<a id="lesson-29-2-4-step-6"></a>

## 6. Show how to apply the concept to a model

Recover parameters together with progress and optimizer state when resuming training. An inference-only artifact reproduces predictions, not training history.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-29-2-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

An inference-only artifact reproduces predictions, not training history.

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

<a id="quiz-29-2-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use gradient4 for both steps. Verify resumed and uninterrupted values. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/29.2.4.md) · [Fresh retry](practice/29.2.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

[Advanced practical application](../distributed-training-lab.md). Run the actual two-process training,worker-exit detection andcheckpoint restart lab.

<a id="lesson-29-2-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Recover parameters together with progress and optimizer state when resuming training. An inference-only artifact reproduces predictions, not training history.

**Check your understanding.** Why is an inference artifact insufficient for exact training recovery?

**Try it.** What state beyond a weight is needed to resume a realistic distributed optimizer consistently?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-29-2-4)

**You’re ready to continue when you can identify the state needed to resume distributed training consistently** on the closing exercise and explain how you checked your answer.

**Next unit.** [29.3 · Scaling Inference](../03-inference/README.md#scale-inference-under-a-measured-latency-contract). There you will distinguish batch throughput from a caller’s waiting time.

<!-- learning-navigation: start 29.2.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 29 · 7 of 9 in this chapter**
> 📍 Course step 462 of 579 · Current lesson 29.2.4
>
> **[Next → 29.3 Scale inference under a measured latency contract](../03-inference/README.md#scale-inference-under-a-measured-latency-contract)**
>
> [← Previous · 29.2.3 Distribute trials without touching final evidence](03-distribute-trials-without-touching-final-evidence.md#distribute-trials-without-touching-final-evidence)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-29-2-4)
> 🔎 [Open full-size figure](../../assets/figures/29-distributed-and-scalable-machine-learning/02-distributed-training/figures/29.2.4.png)

<!-- learning-navigation: end 29.2.4 bottom -->
