<!-- node-id: 27.2; role: topic -->
# Model Packaging and Serialization

**By the end of this unit, you can check that a saved model contains the information needed to prepare its input.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [27 Model Deployment and Serving](../README.md#model-deployment-and-serving) → 27.2 Model Packaging and Serialization

**Build on the parent lesson.** [27 · Model Deployment and Serving](../README.md#model-deployment-and-serving) introduces how to show a useful result or error for the current browser request.

**Before you start.** A client sends a request to a service. The service validates it, prepares the inputs, scores a saved model and returns a response. [Revisit 25.1 · System Design Process](../../25-machine-learning-system-design/01-design-process/README.md#design-the-decision-and-its-interfaces).

<!-- unit-reading-map -->

**In this unit**

[1. Model Packaging and Serialization](#lesson-27-2-part-1) · [2. Work it out · Check that a saved model contains the information needed to prepare its input](#lesson-27-2-part-2) · [3. Model and app · Why would exporting only coefficients break the blank-count example?](#lesson-27-2-part-3) · [Practice and answers](#lesson-27-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 27.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 27 · 4 of 10 in this chapter**
> 📍 Course step 437 of 579 · Current lesson 27.2
>
> **[Next → 27.3 Serving Models via APIs](../03-serving-models-via-apis/README.md#serving-models-via-apis)**
>
> [← Previous · 27.1.1 Reconcile a Batch Run and a Safe Retry](../01-deployment-patterns/01-reconcile-a-batch-run-and-a-safe-retry.md#reconcile-a-batch-run-and-a-safe-retry)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-27-2)

<!-- learning-navigation: end 27.2 top -->

</details>

<a id="lesson-27-2-part-1"></a>

<p class="lesson-band"><strong>Topic 27.2 / Steps 1–3 · Model Packaging and Serialization</strong></p>

<a id="lesson-27-2-step-1"></a>

## 1. Introduction: build intuition

The numbers [1, 0] mean email under one feature order and phone under another. Which bytes were approved?

Save the imputer, category order and score parameters together.

<a id="lesson-27-2-step-2"></a>

## 2. What it is and why it matters

Deployment stores a versioned numeric artifact and a digest obtained through a trusted channel. Recompute the digest before loading. A changed byte invalidates the approval. Python pickle formats can execute code when loaded, so source trust is essential.

**In the shared project.** Serving means applying an already fitted model to a new input. The client sends a request to a backend. Their application programming interface, or API, specifies the fields, response and error behavior.

<a id="lesson-27-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use request-time scoring when fresh input matters. Scheduled results may suffice when inputs are stable and the decision need not be immediate.

Persist preprocessing, coefficients and metadata together when reconstruction errors would change predictions.

<a id="lesson-27-2-part-2"></a>

<p class="lesson-band"><strong>Topic 27.2 / Steps 4–5 · Work it out · Check that a saved model contains the information needed to prepare its input</strong></p>

<a id="lesson-27-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![payload = 'weights-v1' gives True.](../../assets/figures/27-model-deployment-and-serving/02-model-packaging-and-serialization/figures/27-2.png)

Follow the input into the calculation. A digest does not authenticate itself if a replacement file can change its expected digest too.

<a id="lesson-27-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** The numbers [1, 0] mean email under one feature order and phone under another. Use this case to check that a saved model contains the information needed to prepare its input.

**Worked reasoning.** Restoring the coefficients alone cannot resolve the ambiguity.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 27.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>payload</code> | <code>&#x27;weights-v1&#x27;</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 27-model-deployment-and-serving/02-model-packaging-and-serialization/examples/27-2.py`. [Open the script](examples/27-2.py).

```python
payload = 'weights-v1'
import hashlib
def digest(s):
    return hashlib.sha256(s.encode()).digest()
print(digest(payload)==digest('weights-v1'))
```

Expected output

```text
True
```

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-27-2-part-3"></a>

<p class="lesson-band"><strong>Topic 27.2 / Steps 6–7 · Model and app · Why would exporting only coefficients break the blank-count example?</strong></p>

<a id="lesson-27-2-step-6"></a>

## 6. Show how to apply the concept to a model

Save the imputer, category order and score parameters together. A coefficient file by itself cannot correctly handle the blank phone request.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-27-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

A coefficient file by itself cannot correctly handle the blank phone request.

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

<a id="quiz-27-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `payload` to `'weights-v2'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/27-2.md) · [Fresh retry](practice/27-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-27-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Save the imputer, category order and score parameters together. A coefficient file by itself cannot correctly handle the blank phone request.

**Check your understanding.** Why would exporting only coefficients break the blank-count example?

**Try it.** A model artifact contains coefficients but omits feature order. Why could loading succeed yet predictions change?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-27-2)

**You’re ready to continue when you can check that a saved model contains the information needed to prepare its input** on the closing exercise and explain how you checked your answer.

**Next unit.** [27.3 · Serving Models via APIs](../03-serving-models-via-apis/README.md#serving-models-via-apis). There you will predict whether a request matches the pre-call API contract.

<!-- learning-navigation: start 27.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 27 · 4 of 10 in this chapter**
> 📍 Course step 437 of 579 · Current lesson 27.2
>
> **[Next → 27.3 Serving Models via APIs](../03-serving-models-via-apis/README.md#serving-models-via-apis)**
>
> [← Previous · 27.1.1 Reconcile a Batch Run and a Safe Retry](../01-deployment-patterns/01-reconcile-a-batch-run-and-a-safe-retry.md#reconcile-a-batch-run-and-a-safe-retry)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-27) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-27-2)
> 🔎 [Open full-size figure](../../assets/figures/27-model-deployment-and-serving/02-model-packaging-and-serialization/figures/27-2.png)

<!-- learning-navigation: end 27.2 bottom -->
