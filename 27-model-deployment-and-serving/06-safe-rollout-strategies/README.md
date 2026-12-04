<!-- node-id: 27.6; role: topic -->
# Safe Rollout Strategies

**By the end of this unit, you can explain which version controls the response during a shadow rollout.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [27 Model Deployment and Serving](../README.md#model-deployment-and-serving) → 27.6 Safe Rollout Strategies

**Build on the parent lesson.** [27 · Model Deployment and Serving](../README.md#model-deployment-and-serving) introduces how to show a useful result or error for the current browser request.

**Before you start.** A client sends a request to a service. The service validates it, prepares the inputs, scores a saved model and returns a response. [Revisit 25.1 · System Design Process](../../25-machine-learning-system-design/01-design-process/README.md#design-the-decision-and-its-interfaces).

<!-- unit-reading-map -->

**In this unit**

[1. Safe Rollout Strategies](#lesson-27-6-part-1) · [2. Work it out · Explain which version controls the response during a shadow rollout](#lesson-27-6-part-2) · [3. Model and app · Why run a candidate and the approved release on identical requests?](#lesson-27-6-part-3) · [Practice and answers](#lesson-27-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 27.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 8 of 10 in this chapter**
> 📍 Course step 441 of 579 · Current lesson 27.6
>
> **[Next → 27.7 Serving Concerns](../07-serving-concerns/README.md#serving-concerns)**
>
> [← Previous · 27.5 Model Optimization for Inference](../05-model-optimization-for-inference/README.md#model-optimization-for-inference)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-27-6)

<!-- learning-navigation: end 27.6 top -->

</details>

<a id="lesson-27-6-part-1"></a>

<p class="lesson-band"><strong>Topic 27.6 / Steps 1–3 · Safe Rollout Strategies</strong></p>

<a id="lesson-27-6-step-1"></a>

## 1. Introduction: build intuition

Send a copy of the input to the candidate and keep its output for comparison. When should a canary roll back?

Compare a candidate with the approved version on identical requests and outcomes before increasing live exposure.

<a id="lesson-27-6-step-2"></a>

## 2. What it is and why it matters

Before rollout, define an error-rate threshold of 5% on a 100-request synthetic canary. If errors exceed five, return traffic to the approved version, log the event and compare outcomes on a frozen sample. A shadow deployment instead observes predictions without controlling traffic.

**In the shared project.** Serving means applying an already fitted model to a new input. The client sends a request to a backend. Their application programming interface, or API, specifies the fields, response and error behavior.

<a id="lesson-27-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use request-time scoring when fresh input matters. Scheduled results may suffice when inputs are stable and the decision need not be immediate.

Use shadowing for observation and controlled traffic exposure when a candidate may affect user decisions.

<a id="lesson-27-6-part-2"></a>

<p class="lesson-band"><strong>Topic 27.6 / Steps 4–5 · Work it out · Explain which version controls the response during a shadow rollout</strong></p>

<a id="lesson-27-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |
| call-3-00-0 | blank | phone | 0 |

The outcome can vary at the same inputs. A simple benchmark makes measurable what a more elaborate rule contributes.

**Miniature example.**

![errors = 6 gives rollback.](../../assets/figures/27-model-deployment-and-serving/06-safe-rollout-strategies/figures/27-6.png)

Follow the input into the calculation. The boundary is strict in this fixture. In a real rollout predeclare statistical and operational evidence as well as a recovery path.

<a id="lesson-27-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Send a copy of the input to the candidate and keep its output for comparison. Use this case to explain which version controls the response during a shadow rollout.

**Worked reasoning.** The active version supplies the user’s displayed recommendation.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 27.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>errors</code> | <code>6</code> |
| Terminal · final line | <code>rollback</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 27-model-deployment-and-serving/06-safe-rollout-strategies/examples/27-6.py`. [Open the script](examples/27-6.py).

```python
errors = 6
print('rollback' if errors/100>.05 else 'continue monitoring')
```

Expected output

```text
rollback
```

**Champion–challenger approaches.** Keep the approved model serving while scoring the candidate on the same permitted requests. Compare paired outcomes under declared criteria and verify rollback before promoting the candidate.

<details markdown="1"><summary>Shared project comparison · compare</summary>

**Hand check on the call records.** Estimate the constant from training alone: 28/96 ≈ 0.291667. For each later call square the difference between the estimate and its zero-or-one outcome, then average the 96 errors. The model scores 0.215159 and the constant 0.210938.

From the course folder run `python projects/pre-call/course_cases.py compare`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (compare)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `model_brier` = `0.215159`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    scores = run(["compare"])["compare"]
    print(round(scores["model_brier"] - scores["baseline_brier"], 6))

</details>

<a id="lesson-27-6-part-3"></a>

<p class="lesson-band"><strong>Topic 27.6 / Steps 6–7 · Model and app · Why run a candidate and the approved release on identical requests?</strong></p>

<a id="lesson-27-6-step-6"></a>

## 6. Show how to apply the concept to a model

Compare a candidate with the approved version on identical requests and outcomes before increasing live exposure.

On the final 96 opportunities the fitted probabilities scored 0.215159 versus 0.210938 for the constant baseline. Both policies marked all 96 calls for contact. A measured difference in probability error can coexist with identical actions.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-27-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Compare a candidate with the approved version on identical requests and outcomes before increasing live exposure.

The published form always uses the approved artifact. The baseline is an offline comparison and is documented beside the evaluated model.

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

<a id="quiz-27-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `errors` to `5`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/27-6.md) · [Fresh retry](practice/27-6.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-27-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Compare a candidate with the approved version on identical requests and outcomes before increasing live exposure.

**Check your understanding.** Why run a candidate and the approved release on identical requests?

**Try it.** In a shadow rollout, should the candidate’s decision replace the active recommendation shown to the operator?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-27-6)

**You’re ready to continue when you can explain which version controls the response during a shadow rollout** on the closing exercise and explain how you checked your answer.

**Next unit.** [27.7 · Serving Concerns](../07-serving-concerns/README.md#serving-concerns). There you will reason about concurrent requests with frozen preprocessing.

<!-- learning-navigation: start 27.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 8 of 10 in this chapter**
> 📍 Course step 441 of 579 · Current lesson 27.6
>
> **[Next → 27.7 Serving Concerns](../07-serving-concerns/README.md#serving-concerns)**
>
> [← Previous · 27.5 Model Optimization for Inference](../05-model-optimization-for-inference/README.md#model-optimization-for-inference)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-27-6)
> 🔎 [Open full-size figure](../../assets/figures/27-model-deployment-and-serving/06-safe-rollout-strategies/figures/27-6.png)

<!-- learning-navigation: end 27.6 bottom -->
