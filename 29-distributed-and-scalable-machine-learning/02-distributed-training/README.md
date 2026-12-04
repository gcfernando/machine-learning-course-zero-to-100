<!-- node-id: 29.2; role: topic -->
# Synchronize one declared training objective
<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [29 Distributed and Scalable Machine Learning](../README.md#distributed-and-scalable-machine-learning) → 29.2 Distributed Training

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 29.2.1 | Section | [Partition data,parameters or pipeline stages](01-partition-data-parameters-or-pipeline-stages.md#partition-dataparameters-or-pipeline-stages) |
| 29.2.2 | Section | [Measure communication and plan failure recovery](02-measure-communication-and-plan-failure-recovery.md#measure-communication-and-plan-failure-recovery) |
| 29.2.3 | Section | [Distribute trials without touching final evidence](03-distribute-trials-without-touching-final-evidence.md#distribute-trials-without-touching-final-evidence) |
| 29.2.4 | Section | [Recover a complete simulated worker checkpoint](04-recover-a-complete-simulated-worker-checkpoint.md#recover-a-complete-simulated-worker-checkpoint) |

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

<!-- unit-reading-map -->

**In this unit**

[1. Synchronize one declared training objective](#lesson-29-2-part-1) · [2. Synchronize one declared training objective](#lesson-29-2-part-2) · [3. Why do worker example counts matter when averaging gradients?](#lesson-29-2-part-3) · [Practice and answers](#lesson-29-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 29.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 29 · 3 of 9 in this chapter**
> 📍 Course step 458 of 579 · Current lesson 29.2
>
> **[Next → 29.2.1 Partition data,parameters or pipeline stages](01-partition-data-parameters-or-pipeline-stages.md#partition-dataparameters-or-pipeline-stages)**
>
> [← Previous · 29.1 Process data in bounded chunks](../01-data-processing/README.md#process-data-in-bounded-chunks)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-29-2)

<!-- learning-navigation: end 29.2 top -->

</details>

<a id="lesson-29-2-part-1"></a>

<p class="lesson-band"><strong>Topic 29.2 / Steps 1–3 · Understand the idea</strong></p>

<a id="lesson-29-2-step-1"></a>

## 1. Introduction: build intuition

Do separate workers optimize the same model?

Combine gradients using the number of examples each worker saw. In the worked program, start with <code>workers</code> at <code>[[2, 1], [6, 3]]</code>. Follow that value to the result in step 5.

<a id="lesson-29-2-step-2"></a>

## 2. What it is and why it matters

In synchronous data parallelism,replicas process disjoint batch pieces,aggregate gradients and apply the same update. If each worker reports its local mean gradient,uneven batch sizes require sample weighting. Unsynchronized updates can diverge from the declared global-batch algorithm.

A simulated two-worker example makes aggregation explicit without requiring a cluster. It illustrates the mathematical update contract;communication failures and true concurrent execution are later infrastructure concerns. Keep worker data partitions,seed,sampling,optimizer state and checkpoint ownership in the run record.

**In the shared project.** Distributed processing divides work among workers. A batch groups several records into one unit of work. Correctness requires tracking which records each worker handled and which model it used.

<a id="lesson-29-2-step-3"></a>

## 3. When and where to use it

Synchronize worker contributions to represent the declared per-example or per-group objective.

<a id="lesson-29-2-part-2"></a>

<p class="lesson-band"><strong>Topic 29.2 / Steps 4–5 · Synchronize one declared training objective</strong></p>

<a id="lesson-29-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-00-1 | blank | phone | 0 |
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The four labels include two zeros and two ones. A shared probability guess incurs different errors on those outcomes.

![Four outcomes trace the error as the constant probability changes](../../assets/figures/pre-call/four-call-loss.png)

*Four outcomes trace the error as the constant probability changes.*

**Miniature example.**

![Worker1 count2,mean gradient1. Worker2 count6,mean gradient3. Weighted gradient2.5. Weight1 ->.75 at rate.1.](../../assets/figures/29-distributed-and-scalable-machine-learning/02-distributed-training/figures/29.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-29-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Follow the worked program for 29.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>workers</code> | <code>[[2, 1], [6, 3]]</code> |
| Line 2 · <code>gradient</code> | <code>2.5</code> |
| Line 3 · <code>rate</code> | <code>0.1</code> |
| Terminal · final line | <code>2.5 0.75</code> |

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/29.2.py), or save the following complete code at that path. Run `python 29-distributed-and-scalable-machine-learning/02-distributed-training/examples/29.2.py`.

```python
workers = [(2,1.),(6,3.)]
gradient = sum(n*g for n,g in workers)/sum(n for n,g in workers)
weight,rate = 1.,.1
print(gradient,weight-rate*gradient)
```

Expected output

```text
2.5 0.75
```

**Read the result.** Two examples contribute a gradient of 1 and six contribute 3. Their weighted gradient is 2.5. At learning rate 0.1, the weight moves from 1 to 0.75.

<details markdown="1"><summary>Shared project comparison · loss</summary>

**Hand check on the call records.** Start at 0.25. For the two ones the squared error is 0.5625 each; for the zeros it is 0.0625 each. The mean is 0.3125. A step of 0.25 against slope −0.5 raises the guess to 0.375 and lowers the mean to 0.265625.

From the course folder run `python projects/pre-call/course_cases.py loss`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (loss)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `after` = `0.265625`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    flags = [r["subscribed_within_7d"] for r in train[:4]]
    for guess in (0.25, 0.375, 0.5):
        error = sum((guess - flag) ** 2 for flag in flags) / len(flags)
        print(guess, error)

</details>

<a id="lesson-29-2-part-3"></a>

<p class="lesson-band"><strong>Topic 29.2 / Steps 6–7 · Why do worker example counts matter when averaging gradients?</strong></p>

<a id="lesson-29-2-step-6"></a>

## 6. Show how to apply the concept to a model

Combine gradients using the number of examples each worker saw. Giving a partial final batch equal weight changes the global objective.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-29-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

Giving a partial final batch equal weight changes the global objective.

Training updates happen offline. Pressing the prediction button computes a forward score with fixed parameters and does not compute a new gradient.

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

<a id="quiz-29-2"></a>

## Practical quiz

> [!TIP]
> Change second gradient to five. Compute global gradient and next weight. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/29.2.md) · [Fresh retry](practice/29.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [29.2.1 Partition data,parameters or pipeline stages](01-partition-data-parameters-or-pipeline-stages.md)
- [29.2.2 Measure communication and plan failure recovery](02-measure-communication-and-plan-failure-recovery.md)
- [29.2.3 Distribute trials without touching final evidence](03-distribute-trials-without-touching-final-evidence.md)
- [29.2.4 Recover a complete simulated worker checkpoint](04-recover-a-complete-simulated-worker-checkpoint.md)

<a id="lesson-29-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Combine gradients using the number of examples each worker saw. Giving a partial final batch equal weight changes the global objective.

**Check your understanding.** Why do worker example counts matter when averaging gradients?

**Try it.** Worker A processes two calls with mean gradient 1 and B processes six with mean gradient 3. Compute the global mean gradient.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-29-2)

**Continue.** [29.2.1 · Partition data,parameters or pipeline stages](01-partition-data-parameters-or-pipeline-stages.md#partition-dataparameters-or-pipeline-stages). Splitting rows among workers preserves the feature contract. Splitting model layers instead creates dependencies between worker outputs.

<!-- learning-navigation: start 29.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 29 · 3 of 9 in this chapter**
> 📍 Course step 458 of 579 · Current lesson 29.2
>
> **[Next → 29.2.1 Partition data,parameters or pipeline stages](01-partition-data-parameters-or-pipeline-stages.md#partition-dataparameters-or-pipeline-stages)**
>
> [← Previous · 29.1 Process data in bounded chunks](../01-data-processing/README.md#process-data-in-bounded-chunks)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-29-2)
> 🔎 [Open full-size figure](../../assets/figures/29-distributed-and-scalable-machine-learning/02-distributed-training/figures/29.2.png)

<!-- learning-navigation: end 29.2 bottom -->
