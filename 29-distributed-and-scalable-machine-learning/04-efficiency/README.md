<!-- node-id: 29.4; role: topic -->
# Profile cost per useful result

**By the end of this unit, you can calculate compute cost per useful result.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [29 Distributed and Scalable Machine Learning](../README.md#distributed-and-scalable-machine-learning) → 29.4 Efficiency and Cost

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [29 · Distributed and Scalable Machine Learning](../README.md#distributed-and-scalable-machine-learning) introduces how to preserve event identity when recombining distributed predictions.

**Before you start.** A worker handles part of a computation. A batch groups several records. A mean is a total divided by a count. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Profile cost per useful result](#lesson-29-4-part-1) · [2. Work it out · Calculate compute cost per useful result](#lesson-29-4-part-2) · [3. Model and app · Why express cost per correctly reconciled result?](#lesson-29-4-part-3) · [Practice and answers](#lesson-29-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 29.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 29 · 9 of 9 in this chapter**
> 📍 Course step 464 of 579 · Current lesson 29.4
>
> **[Next → 30 Practice Datasets](../../30-practice-datasets/README.md#practice-datasets)**
>
> [← Previous · 29.3 Scale inference under a measured latency contract](../03-inference/README.md#scale-inference-under-a-measured-latency-contract)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-29-4)

<!-- learning-navigation: end 29.4 top -->

</details>

<a id="lesson-29-4-part-1"></a>

<p class="lesson-band"><strong>Topic 29.4 / Steps 1–3 · Profile cost per useful result</strong></p>

<a id="lesson-29-4-step-1"></a>

## 1. Introduction: build intuition

A run costs three units and returns 600 accepted results. Which bottleneck deserves a faster machine?

Four predictions are useful only if all four map back to their events.

<a id="lesson-29-4-step-2"></a>

## 2. What it is and why it matters

Measure loading,preprocessing,transfer,model computation and serialization separately. PyTorch Profiler and NVIDIA Nsight can expose different CPU/GPU timelines. A faster kernel may have little impact when data loading dominates. Compare wall time,memory,power and accuracy under the same workload.

Right-size hardware before buying capacity. Spot or preemptible workers can reduce price but need restartable checkpoints and a recovery budget. Energy per useful result depends on power,duration and completed requests. Carbon estimates need a stated emissions factor and scope. Report benchmark variance and warmup conditions. The tiny cost calculation includes a failed-work allowance rather than pretending every paid second produces a result.

**In the shared project.** Distributed processing divides work among workers. A batch groups several records into one unit of work. Correctness requires tracking which records each worker handled and which model it used.

<a id="lesson-29-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Distribute work when one process is insufficient. Verify against a small single-process calculation before interpreting speed or cost gains.

Calculate cost per accepted result when retries and failed attempts consume resources.

<a id="lesson-29-4-part-2"></a>

<p class="lesson-band"><strong>Topic 29.4 / Steps 4–5 · Work it out · Calculate compute cost per useful result</strong></p>

<a id="lesson-29-4-step-4"></a>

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

![Price2/hour. 1800paid seconds. 1000useful results. Total1;cost.001per result.](../../assets/figures/29-distributed-and-scalable-machine-learning/04-efficiency/figures/29.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-29-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A run costs three units and returns 600 accepted results. Use this case to calculate compute cost per useful result.

**Worked reasoning.** Divide by 600 to get 0.005 units per useful result. Failed attempts can consume cost without increasing that denominator.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 29.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>hourly_price</code> | <code>2</code> |
| Line 2 · <code>seconds</code> | <code>1800</code> |
| Line 6 · <code>failed_seconds</code> | <code>300</code> |
| Terminal · final line | <code>including retry 1.1666666666666667</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/29.4.py), or save the following complete code at that path. Run `python 29-distributed-and-scalable-machine-learning/04-efficiency/examples/29.4.py`.

```python
hourly_price = 2.
seconds = 1800.
completed = 1000
cost = hourly_price*seconds/3600
print(cost, cost/completed)
failed_seconds = 300.
print("including retry",hourly_price*(seconds+failed_seconds)/3600)
```

Expected output

```text
1.0 0.001
including retry 1.1666666666666667
```

**Read the result.** Half an hour at two cost units per hour costs one unit, or 0.001 per completed result. The extra 300 seconds of retry time raises total cost to about 1.167 for the same useful output.

**Performance benchmarking.** Compare end-to-end wall time at the same batch size, hardware and output tolerance. Include warm-up rules and repeated runs. Twice as many workers can leave throughput unchanged when serialization dominates.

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

<a id="lesson-29-4-part-3"></a>

<p class="lesson-band"><strong>Topic 29.4 / Steps 6–7 · Model and app · Why express cost per correctly reconciled result?</strong></p>

<a id="lesson-29-4-step-6"></a>

## 6. Show how to apply the concept to a model

Four predictions are useful only if all four map back to their events. Report cost per correctly reconciled result.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-29-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Report cost per correctly reconciled result.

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

<a id="quiz-29-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Use completed2000 with the same total duration. Compute cost per result. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/29.4.md) · [Fresh retry](practice/29.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

<a id="lesson-29-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Four predictions are useful only if all four map back to their events. Report cost per correctly reconciled result.

**Check your understanding.** Why express cost per correctly reconciled result?

**Try it.** A job costs two units and produces 800 accepted results plus 200 failed attempts. What is cost per useful result?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-29-4)

**You’re ready to continue when you can calculate compute cost per useful result** on the closing exercise and explain how you checked your answer.

**Next unit.** [30 · Practice Datasets](../../30-practice-datasets/README.md#practice-datasets). There you will check whether a second dataset supports the same prediction question.

<!-- learning-navigation: start 29.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 29 · 9 of 9 in this chapter**
> 📍 Course step 464 of 579 · Current lesson 29.4
>
> **[Next → 30 Practice Datasets](../../30-practice-datasets/README.md#practice-datasets)**
>
> [← Previous · 29.3 Scale inference under a measured latency contract](../03-inference/README.md#scale-inference-under-a-measured-latency-contract)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-29-4)
> 🔎 [Open full-size figure](../../assets/figures/29-distributed-and-scalable-machine-learning/04-efficiency/figures/29.4.png)

<!-- learning-navigation: end 29.4 bottom -->
