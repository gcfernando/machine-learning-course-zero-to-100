<!-- node-id: 27.7; role: topic -->
# Serving Concerns

**By the end of this unit, you can reason about concurrent requests with frozen preprocessing.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [27 Model Deployment and Serving](../README.md#model-deployment-and-serving) → 27.7 Serving Concerns

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 27.7.1 | Section | [Test Serving Failure Modes and Edge Deployment](01-test-serving-failure-modes-and-edge-deployment.md#test-serving-failure-modes-and-edge-deployment) |

**Build on the parent lesson.** [27 · Model Deployment and Serving](../README.md#model-deployment-and-serving) introduces how to show a useful result or error for the current browser request.

**Before you start.** A client sends a request to a service. The service validates it, prepares the inputs, scores a saved model and returns a response. [Revisit 25.1 · System Design Process](../../25-machine-learning-system-design/01-design-process/README.md#design-the-decision-and-its-interfaces).

<!-- unit-reading-map -->

**In this unit**

[1. Serving Concerns](#lesson-27-7-part-1) · [2. Work it out · Reason about concurrent requests with frozen preprocessing](#lesson-27-7-part-2) · [3. Model and app · Which error signal can arrive before outcomes for a new channel are available?](#lesson-27-7-part-3) · [Practice and answers](#lesson-27-7-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 27.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 9 of 10 in this chapter**
> 📍 Course step 442 of 579 · Current lesson 27.7
>
> **[Next → 27.7.1 Test Serving Failure Modes and Edge Deployment](01-test-serving-failure-modes-and-edge-deployment.md#test-serving-failure-modes-and-edge-deployment)**
>
> [← Previous · 27.6 Safe Rollout Strategies](../06-safe-rollout-strategies/README.md#safe-rollout-strategies)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-27-7)

<!-- learning-navigation: end 27.7 top -->

</details>

<a id="lesson-27-7-part-1"></a>

<p class="lesson-band"><strong>Topic 27.7 / Steps 1–3 · Serving Concerns</strong></p>

<a id="lesson-27-7-step-1"></a>

## 1. Introduction: build intuition

A request with nine contacts should not change how another person’s blank count is filled. How much deadline remains for inference?

A new channel can arrive before labels do.

<a id="lesson-27-7-step-2"></a>

## 2. What it is and why it matters

A 100 ms request budget includes parsing, network time and scoring. When 60 ms have already elapsed, scoring has at most 40 ms remaining. Retry only when the operation is safe to repeat and the residual deadline can accommodate it.

**In the shared project.** Serving means applying an already fitted model to a new input. The client sends a request to a backend. Their application programming interface, or API, specifies the fields, response and error behavior.

<a id="lesson-27-7-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use request-time scoring when fresh input matters. Scheduled results may suffice when inputs are stable and the decision need not be immediate.

Treat shared parameters as read-only across concurrent prediction requests.

<a id="lesson-27-7-part-2"></a>

<p class="lesson-band"><strong>Topic 27.7 / Steps 4–5 · Work it out · Reason about concurrent requests with frozen preprocessing</strong></p>

<a id="lesson-27-7-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The two recorded names identify categories. The letters in their names imply neither distance nor rank.

**Miniature example.**

![elapsed = 60 gives 40.](../../assets/figures/27-model-deployment-and-serving/07-serving-concerns/figures/27-7.png)

Follow the input into the calculation. When the budget reaches zero, use the declared timeout or fallback and record the reason.

<a id="lesson-27-7-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A request with nine contacts should not change how another person’s blank count is filled. Use this case to reason about concurrent requests with frozen preprocessing.

**Worked reasoning.** Treat fitted state as read-only throughout both predictions.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 27.7.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>elapsed</code> | <code>60</code> |
| Terminal · final line | <code>40</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 27-model-deployment-and-serving/07-serving-concerns/examples/27-7.py`. [Open the script](examples/27-7.py).

```python
elapsed = 60
print(max(0,100-elapsed))
```

Expected output

```text
40
```

**Timeouts.** A 100 ms request budget with 85 ms already spent leaves 15 ms. A retry estimated to take 30 ms cannot fit. Record the deadline failure and use the declared fallback where appropriate.

<details markdown="1"><summary>Shared project comparison · category</summary>

**Hand check on the call records.** Make two columns in the saved order email, phone. Encode email as (1,0) and phone as (0,1). The deliberately unseen probe post receives (0,0) and raises the unknown-channel flag.

From the course folder run `python projects/pre-call/course_cases.py category`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (category)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `vectors` = `{"email": [1, 0], "phone": [0, 1], "post": [0, 0]}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    order = run(["category"])["category"]["fitted_order"]
    for channel in ("email", "phone", "post"):
        print(channel, [int(channel == category) for category in order])

</details>

<a id="lesson-27-7-part-3"></a>

<p class="lesson-band"><strong>Topic 27.7 / Steps 6–7 · Model and app · Which error signal can arrive before outcomes for a new channel are available?</strong></p>

<a id="lesson-27-7-step-6"></a>

## 6. Show how to apply the concept to a model

A new channel can arrive before labels do. Return its warning flag and continue to validate the input's basic type and length.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-27-7-step-7"></a>

## 7. Show the complete client-application-to-model flow

Return its warning flag and continue to validate the input's basic type and length.

Try the constructed channel post. The server keeps both fitted indicator positions at zero and the browser presents an unfamiliar-channel warning.

**Request · POST /predict**

    {
      "schema": "pre-call-v1",
      "prior_contacts": 3,
      "channel": "post"
    }

The backend validates field names, types and units, fills and scales the count, encodes the channel in saved order and scores the request without refitting.

**Response · successful prediction**

    {
      "probability_subscribed": 0.2948506288508253,
      "contact": true,
      "version": "pre-call-model-1",
      "unknown_channel": true
    }

The client displays **29.5%** and the contact decision. It also displays a warning about the unseen channel. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-27-7"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `elapsed` to `100`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/27-7.md) · [Fresh retry](practice/27-7.md). Move on when you can justify your output on a new case.

- [27.7.1 Test Serving Failure Modes and Edge Deployment](01-test-serving-failure-modes-and-edge-deployment.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-27-7-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A new channel can arrive before labels do. Return its warning flag and continue to validate the input's basic type and length.

**Check your understanding.** Which error signal can arrive before outcomes for a new channel are available?

**Try it.** If two requests arrive concurrently, may one request modify preprocessing that the other will use?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-27-7)

**You’re ready to continue when you can reason about concurrent requests with frozen preprocessing** on the closing exercise and explain how you checked your answer.

**Next unit.** [27.7.1 · Test Serving Failure Modes and Edge Deployment](01-test-serving-failure-modes-and-edge-deployment.md#test-serving-failure-modes-and-edge-deployment). There you will choose an explicit failure response when no trusted scorer is available.

<!-- learning-navigation: start 27.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 9 of 10 in this chapter**
> 📍 Course step 442 of 579 · Current lesson 27.7
>
> **[Next → 27.7.1 Test Serving Failure Modes and Edge Deployment](01-test-serving-failure-modes-and-edge-deployment.md#test-serving-failure-modes-and-edge-deployment)**
>
> [← Previous · 27.6 Safe Rollout Strategies](../06-safe-rollout-strategies/README.md#safe-rollout-strategies)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-27-7)
> 🔎 [Open full-size figure](../../assets/figures/27-model-deployment-and-serving/07-serving-concerns/figures/27-7.png)

<!-- learning-navigation: end 27.7 bottom -->
