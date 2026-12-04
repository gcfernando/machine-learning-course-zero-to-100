<!-- node-id: 27.5; role: topic -->
# Model Optimization for Inference

**By the end of this unit, you can evaluate the practical trade-offs of a compressed model.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [27 Model Deployment and Serving](../README.md#model-deployment-and-serving) → 27.5 Model Optimization for Inference

**Build on the parent lesson.** [27 · Model Deployment and Serving](../README.md#model-deployment-and-serving) introduces how to show a useful result or error for the current browser request.

**Before you start.** A client sends a request to a service. The service validates it, prepares the inputs, scores a saved model and returns a response. [Revisit 25.1 · System Design Process](../../25-machine-learning-system-design/01-design-process/README.md#design-the-decision-and-its-interfaces).

<!-- unit-reading-map -->

**In this unit**

[1. Model Optimization for Inference](#lesson-27-5-part-1) · [2. Work it out · Evaluate the practical trade-offs of a compressed model](#lesson-27-5-part-2) · [3. Model and app · How can you check that batching preserved inference behavior?](#lesson-27-5-part-3) · [Practice and answers](#lesson-27-5-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 27.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 7 of 10 in this chapter**
> 📍 Course step 440 of 579 · Current lesson 27.5
>
> **[Next → 27.6 Safe Rollout Strategies](../06-safe-rollout-strategies/README.md#safe-rollout-strategies)**
>
> [← Previous · 27.4 Deployment Platforms](../04-deployment-platforms/README.md#deployment-platforms)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-27-5)

<!-- learning-navigation: end 27.5 top -->

</details>

<a id="lesson-27-5-part-1"></a>

<p class="lesson-band"><strong>Topic 27.5 / Steps 1–3 · Model Optimization for Inference</strong></p>

<a id="lesson-27-5-step-1"></a>

## 1. Introduction: build intuition

A smaller file can still be slower or change predictions. How much parameter memory does quantization change?

Combine requests only if their scores and order survive the optimization.

<a id="lesson-27-5-step-2"></a>

## 2. What it is and why it matters

A model has eight scalar weights. Float32 uses four bytes per weight; int8 uses one, plus any scale and zero-point metadata. Compute the raw weight payload before comparing model accuracy and latency on representative inputs.

**In the shared project.** Serving means applying an already fitted model to a new input. The client sends a request to a backend. Their application programming interface, or API, specifies the fields, response and error behavior.

<a id="lesson-27-5-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use request-time scoring when fresh input matters. Scheduled results may suffice when inputs are stable and the decision need not be immediate.

Optimize a deployed representation only after measuring latency or resource constraints and checking prediction parity.

<a id="lesson-27-5-part-2"></a>

<p class="lesson-band"><strong>Topic 27.5 / Steps 4–5 · Work it out · Evaluate the practical trade-offs of a compressed model</strong></p>

<a id="lesson-27-5-step-4"></a>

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

![bytes_each = 4 gives 32 bytes.](../../assets/figures/27-model-deployment-and-serving/05-model-optimization-for-inference/figures/27-5.png)

Follow the input into the calculation. Raw weight size excludes activations, scales and runtime overhead. Compression alone cannot prove speedup.

<a id="lesson-27-5-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A smaller file can still be slower or change predictions. Use this case to evaluate the practical trade-offs of a compressed model.

**Worked reasoning.** Compare size, measured latency and outputs on the same inputs using the intended hardware.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 27.5.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>bytes_each</code> | <code>4</code> |
| Terminal · final line | <code>32 bytes</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 27-model-deployment-and-serving/05-model-optimization-for-inference/examples/27-5.py`. [Open the script](examples/27-5.py).

```python
bytes_each = 4
print(8*bytes_each,'bytes')
```

Expected output

```text
32 bytes
```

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

<a id="lesson-27-5-part-3"></a>

<p class="lesson-band"><strong>Topic 27.5 / Steps 6–7 · Model and app · How can you check that batching preserved inference behavior?</strong></p>

<a id="lesson-27-5-step-6"></a>

## 6. Show how to apply the concept to a model

Combine requests only if their scores and order survive the optimization. Time the actual implementation before claiming lower latency.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-27-5-step-7"></a>

## 7. Show the complete client-application-to-model flow

Time the actual implementation before claiming lower latency.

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

<a id="quiz-27-5"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `bytes_each` to `1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/27-5.md) · [Fresh retry](practice/27-5.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-27-5-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Combine requests only if their scores and order survive the optimization. Time the actual implementation before claiming lower latency.

**Check your understanding.** How can you check that batching preserved inference behavior?

**Try it.** After compressing a candidate, what would you compare besides its model-file size?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-27-5)

**You’re ready to continue when you can evaluate the practical trade-offs of a compressed model** on the closing exercise and explain how you checked your answer.

**Next unit.** [27.6 · Safe Rollout Strategies](../06-safe-rollout-strategies/README.md#safe-rollout-strategies). There you will explain which version controls the response during a shadow rollout.

<!-- learning-navigation: start 27.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 7 of 10 in this chapter**
> 📍 Course step 440 of 579 · Current lesson 27.5
>
> **[Next → 27.6 Safe Rollout Strategies](../06-safe-rollout-strategies/README.md#safe-rollout-strategies)**
>
> [← Previous · 27.4 Deployment Platforms](../04-deployment-platforms/README.md#deployment-platforms)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-27-5)
> 🔎 [Open full-size figure](../../assets/figures/27-model-deployment-and-serving/05-model-optimization-for-inference/figures/27-5.png)

<!-- learning-navigation: end 27.5 bottom -->
