<!-- node-id: 29.2.3; role: section -->
# Distribute trials without touching final evidence

**By the end of this unit, you can run parallel model searches without selecting candidates on final outcomes.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [29 Distributed and Scalable Machine Learning](../README.md#distributed-and-scalable-machine-learning) → [29.2 Distributed Training](README.md#synchronize-one-declared-training-objective) → 29.2.3 Distributed Classical ML

**Before you begin.** [33.1.1 · Compare numbers with meaningful units](../../33-math-bridge/01-arithmetic/01-compare-units.md#compare-numbers-with-meaningful-units) · [33.2.1 · Read a graph and evaluate a function](../../33-math-bridge/02-algebra-functions-and-graphs/01-read-a-graph.md#read-a-graph-and-evaluate-a-function) · [33.3.1 · Read symbols and expand compact expressions](../../33-math-bridge/03-notation-and-language/01-expand-symbols.md#read-symbols-and-expand-compact-expressions) · [1.2.1 · Index a numerical array and interpret its shape](../../01-prerequisites-programming-and-tooling/02-core-scientific-libraries/01-numpy.md#read-an-array-by-row-and-column)

**Build on the parent lesson.** [29.2 · Distributed Training](README.md#synchronize-one-declared-training-objective) introduces how to calculate a global average update from unequal worker batches.

**Before you start.** A worker handles part of a computation. A batch groups several records. A mean is a total divided by a count. [Revisit 14.2 · Optimization Algorithms](../../14-model-training-and-optimization/02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope).

<!-- unit-reading-map -->

**In this unit**

[1. Distribute trials without touching final evidence](#lesson-29-2-3-part-1) · [2. Work it out · Run parallel model searches without selecting candidates on final outcomes](#lesson-29-2-3-part-2) · [3. Model and app · What information must parallel trial workers avoid reading during selection?](#lesson-29-2-3-part-3) · [Practice and answers](#lesson-29-2-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 29.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 29 · 6 of 9 in this chapter**
> 📍 Course step 461 of 579 · Current lesson 29.2.3
>
> **[Next → 29.2.4 Recover a complete simulated worker checkpoint](04-recover-a-complete-simulated-worker-checkpoint.md#recover-a-complete-simulated-worker-checkpoint)**
>
> [← Previous · 29.2.2 Measure communication and plan failure recovery](02-measure-communication-and-plan-failure-recovery.md#measure-communication-and-plan-failure-recovery)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-29-2-3)

<!-- learning-navigation: end 29.2.3 top -->

</details>

<a id="lesson-29-2-3-part-1"></a>

<p class="lesson-band"><strong>Section 29.2.3 / Steps 1–3 · Distribute trials without touching final evidence</strong></p>

<a id="lesson-29-2-3-step-1"></a>

## 1. Introduction: build intuition

Can independent candidates run on separate workers?

Parallel training trials may share fold definitions.

<a id="lesson-29-2-3-step-2"></a>

## 2. What it is and why it matters

A hyperparameter trial needs its own fitting data,seed,configuration and artifact path. Shared storage records status and avoids overwriting concurrent results. Selection reads development scores only. The final test must remain outside the scheduler's search loop.

Distributed boosting coordinates tree statistics and partitions,while Ray Tune and Optuna can schedule trials or use distributed study storage. Libraries differ in retry semantics and data ownership. A crashed trial should be retried with a stable identity and either resume an approved checkpoint or start a clean attempt. The toy scheduler chooses a declared maximum-development-score candidate with a deterministic tie rule.

**In the shared project.** Distributed processing divides work among workers. A batch groups several records into one unit of work. Correctness requires tracking which records each worker handled and which model it used.

<a id="lesson-29-2-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Distribute work when one process is insufficient. Verify against a small single-process calculation before interpreting speed or cost gains.

Parallelize trials on development evidence while reserving the final cohort for a frozen candidate.

<a id="lesson-29-2-3-part-2"></a>

<p class="lesson-band"><strong>Section 29.2.3 / Steps 4–5 · Work it out · Run parallel model searches without selecting candidates on final outcomes</strong></p>

<a id="lesson-29-2-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Opportunity date (UTC) | Earlier contacts (count) | Planned channel | Outcome released (UTC) |
|---|---|---|---|---|
| call-0-00-0 | 2025-01-01 | blank | phone | 2025-01-11 |
| call-0-00-1 | 2025-01-08 | blank | phone | 2025-01-18 |
| call-1-00-0 | 2025-02-05 | blank | phone | 2025-02-15 |

Two events share one customer. The first call from the next cohort comes later and belongs to a different customer.

**Miniature example.**

![Trial development scoresA.7,B.8,C.8. Rank score descending. Tie resolved by ID. ChooseB before opening final.](../../assets/figures/29-distributed-and-scalable-machine-learning/02-distributed-training/figures/29.2.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

<a id="lesson-29-2-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Give each trial the declared development objective. Use this case to run parallel model searches without selecting candidates on final outcomes.

**Worked reasoning.** Canceling trials based on final labels would still leak evaluation information even though the trials run on different machines.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 29.2.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>trials</code> | <code>[{&#x27;id&#x27;: &#x27;A&#x27;, &#x27;development&#x27;: 0.7}, {&#x27;id&#x27;: &#x27;B&#x27;, &#x27;development&#x27;: 0.8}, {&#x27;id&#x27;: &#x27;C&#x27;, &#x27;development&#x27;: 0.8}]</code> |
| Line 2 · <code>chosen</code> | <code>{&#x27;id&#x27;: &#x27;B&#x27;, &#x27;development&#x27;: 0.8}</code> |
| Terminal · final line | <code>B 0.8</code> |

</details>

**Run the miniature calculation.**

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/29.2.3.py), or save the following complete code at that path. Run `python 29-distributed-and-scalable-machine-learning/02-distributed-training/examples/29.2.3.py`.

```python
trials = [{"id":"A","development":.7},{"id":"B","development":.8},{"id":"C","development":.8}]
chosen = sorted(trials,key=lambda row:(-row["development"],row["id"]))[0]
print(chosen["id"],chosen["development"])
assert "final_test" not in chosen
```

Expected output

```text
B 0.8
```

**Read the result.** The development comparison selects B with score 0.8. Keep that selection fixed before accessing the held-out evidence.

<details markdown="1"><summary>Shared project comparison · split</summary>

**Hand check on the call records.** Keep each customer's events together. Compare the latest training label, January 27, with the first calibration call, February 5. All 96 training answers are available before calibration begins.

From the course folder run `python projects/pre-call/course_cases.py split`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (split)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `sizes` = `[96, 96, 96, 96]`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    split = run(["split"])["split"]
    print(list(zip(split["roles"], split["sizes"])))
    print(split["last_earliest_cohort_label"] < split["first_calibration_prediction"])

</details>

<a id="lesson-29-2-3-part-3"></a>

<p class="lesson-band"><strong>Section 29.2.3 / Steps 6–7 · Model and app · What information must parallel trial workers avoid reading during selection?</strong></p>

<a id="lesson-29-2-3-step-6"></a>

## 6. Show how to apply the concept to a model

Parallel training trials may share fold definitions. None may read the final cohort to decide which settings to return.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-29-2-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

None may read the final cohort to decide which settings to return.

The server loads parameters learned earlier. A new prediction request belongs to none of the fitting or calibration jobs and cannot update their constants.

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

<a id="quiz-29-2-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change A development score to.9. Which candidate wins? Explain why adding final_test score to sorting would contaminate selection. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/29.2.3.md) · [Fresh retry](practice/29.2.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

<a id="lesson-29-2-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Parallel training trials may share fold definitions. None may read the final cohort to decide which settings to return.

**Check your understanding.** What information must parallel trial workers avoid reading during selection?

**Try it.** May distributed hyperparameter trials inspect final outcomes to decide which remaining trials to cancel?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-29-2-3)

**You’re ready to continue when you can run parallel model searches without selecting candidates on final outcomes** on the closing exercise and explain how you checked your answer.

**Next unit.** [29.2.4 · Measure Scaling and Recover a Checkpoint](04-recover-a-complete-simulated-worker-checkpoint.md#recover-a-complete-simulated-worker-checkpoint). There you will identify the state needed to resume distributed training consistently.

<!-- learning-navigation: start 29.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 29 · 6 of 9 in this chapter**
> 📍 Course step 461 of 579 · Current lesson 29.2.3
>
> **[Next → 29.2.4 Recover a complete simulated worker checkpoint](04-recover-a-complete-simulated-worker-checkpoint.md#recover-a-complete-simulated-worker-checkpoint)**
>
> [← Previous · 29.2.2 Measure communication and plan failure recovery](02-measure-communication-and-plan-failure-recovery.md#measure-communication-and-plan-failure-recovery)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-29-2-3)
> 🔎 [Open full-size figure](../../assets/figures/29-distributed-and-scalable-machine-learning/02-distributed-training/figures/29.2.3.png)

<!-- learning-navigation: end 29.2.3 bottom -->
