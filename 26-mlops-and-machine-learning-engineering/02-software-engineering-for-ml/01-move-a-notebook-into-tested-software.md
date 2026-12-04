<!-- node-id: 26.2.1; role: section -->
# Move a Notebook Into Tested Software

**By the end of this unit, you can turn a notebook into a repeatable training procedure with a proper split.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [26 MLOps and Machine Learning Engineering](../README.md#mlops-and-machine-learning-engineering) → [26.2 Software Engineering for ML](README.md#software-engineering-for-ml) → 26.2.1 Move a Notebook Into Tested Software

**Build on the parent lesson.** [26.2 · Software Engineering for ML](README.md#software-engineering-for-ml) introduces how to write a regression check that detects request-time refitting.

**Before you start.** A release bundles or identifies the exact software, fitted model and configuration used for serving. A rollback restores a previously approved release. [Revisit 9.4.2 · Prevention](../../09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/02-fit-every-learned-transformation-on-training-only.md#fit-every-learned-transformation-on-training-only).

<!-- unit-reading-map -->

**In this unit**

[1. Move a Notebook Into Tested Software](#lesson-26-2-1-part-1) · [2. Work it out · Turn a notebook into a repeatable training procedure with a proper split](#lesson-26-2-1-part-2) · [3. Model and app · How can you show that moving a notebook calculation into software preserved it?](#lesson-26-2-1-part-3) · [Practice and answers](#lesson-26-2-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 26.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 26 · 4 of 11 in this chapter**
> 📍 Course step 426 of 579 · Current lesson 26.2.1
>
> **[Next → 26.3 Versioning and Reproducibility](../03-versioning-and-reproducibility/README.md#versioning-and-reproducibility)**
>
> [← Previous · 26.2 Software Engineering for ML](README.md#software-engineering-for-ml)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-26-2-1)

<!-- learning-navigation: end 26.2.1 top -->

</details>

<a id="lesson-26-2-1-part-1"></a>

<p class="lesson-band"><strong>Section 26.2.1 / Steps 1–3 · Move a Notebook Into Tested Software</strong></p>

<a id="lesson-26-2-1-step-1"></a>

## 1. Introduction: build intuition

Identify the first operation that learns a number from the data. Can you extract a notebook cell into a tested function?

Move the computation behind a callable function, retain a small input and compare its output with the original worked calculation.

<a id="lesson-26-2-1-step-2"></a>

## 2. What it is and why it matters

Move the unit conversion into a function whose input unit is explicit. Write a direct test at zero and the conversion boundary. Keep file access and user-interface details outside the transformation. A clean process should be able to call it without notebook state.

**In the shared project.** Machine-learning operations, often called MLOps, covers the repeatable work of training, checking, releasing and maintaining a model. An artifact is a saved output such as the approved parameters.

<a id="lesson-26-2-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use release controls when a change can affect what callers receive. A successful training run alone does not establish a safe changeover.

Extract notebook logic into explicit training and inference paths before scheduling or serving it.

<a id="lesson-26-2-1-part-2"></a>

<p class="lesson-band"><strong>Section 26.2.1 / Steps 4–5 · Work it out · Turn a notebook into a repeatable training procedure with a proper split</strong></p>

<a id="lesson-26-2-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![centimetres = 100 gives 1.0.](../../assets/figures/26-mlops-and-machine-learning-engineering/02-software-engineering-for-ml/figures/26-2-1.png)

Follow the input into the calculation. The actual operations module validates the value and version before using this conversion.

<a id="lesson-26-2-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Identify the first operation that learns a number from the data. Use this case to turn a notebook into a repeatable training procedure with a proper split.

**Worked reasoning.** Put the split before it and fit only within the training portion of each run.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 26.2.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>centimetres</code> | <code>100</code> |
| Terminal · final line | <code>1.0</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 26-mlops-and-machine-learning-engineering/02-software-engineering-for-ml/examples/26-2-1.py`. [Open the script](examples/26-2-1.py).

```python
centimetres = 100
def to_metres(value):
    return value/100
assert to_metres(0)==0
print(to_metres(centimetres))
```

Expected output

```text
1.0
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

<a id="lesson-26-2-1-part-3"></a>

<p class="lesson-band"><strong>Section 26.2.1 / Steps 6–7 · Model and app · How can you show that moving a notebook calculation into software preserved it?</strong></p>

<a id="lesson-26-2-1-step-6"></a>

## 6. Show how to apply the concept to a model

Move the computation behind a callable function, retain a small input and compare its output with the original worked calculation.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-26-2-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

Move the computation behind a callable function, retain a small input and compare its output with the original worked calculation.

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

<a id="quiz-26-2-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `centimetres` to `0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/26-2-1.md) · [Fresh retry](practice/26-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-26-2-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Move the computation behind a callable function, retain a small input and compare its output with the original worked calculation.

**Check your understanding.** How can you show that moving a notebook calculation into software preserved it?

**Try it.** A notebook scales the entire table before splitting. What must change when turning it into reusable training software?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-26-2-1)

**You’re ready to continue when you can turn a notebook into a repeatable training procedure with a proper split** on the closing exercise and explain how you checked your answer.

**Next unit.** [26.3 · Versioning and Reproducibility](../03-versioning-and-reproducibility/README.md#versioning-and-reproducibility). There you will identify the versions required to reproduce an experiment.

<!-- learning-navigation: start 26.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 26 · 4 of 11 in this chapter**
> 📍 Course step 426 of 579 · Current lesson 26.2.1
>
> **[Next → 26.3 Versioning and Reproducibility](../03-versioning-and-reproducibility/README.md#versioning-and-reproducibility)**
>
> [← Previous · 26.2 Software Engineering for ML](README.md#software-engineering-for-ml)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-26-2-1)
> 🔎 [Open full-size figure](../../assets/figures/26-mlops-and-machine-learning-engineering/02-software-engineering-for-ml/figures/26-2-1.png)

<!-- learning-navigation: end 26.2.1 bottom -->
