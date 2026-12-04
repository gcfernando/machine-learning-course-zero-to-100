<!-- node-id: 38.3.2; role: section -->
# Scientific ML

**By the end of this unit, you can express a scientific prediction with units and a physical reference check.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [38 Research and Experimental Practice](../README.md#research-and-experimental-practice) → [38.3 Advanced Electives](README.md#advanced-electives) → 38.3.2 Scientific ML

**Build on the parent lesson.** [38.3 · Advanced Electives](README.md#advanced-electives) introduces how to decide whether a specialization has an appropriate observation and a testable objective.

**Before you start.** A protocol states in advance what you will compare and how. An independent result comes from evidence that did not select the original finding. [Revisit 15.6.1 · Selection Principles](../../15-model-evaluation-selection-and-comparison/06-model-selection-and-comparison/01-selection-principles.md#selection-principles).

<!-- unit-reading-map -->

**In this unit**

[1. Scientific ML](#lesson-38-3-2-part-1) · [2. Work it out · Express a scientific prediction with units and a physical reference check](#lesson-38-3-2-part-2) · [3. Model and app · Why does subscription probability loss fail as a test of a physical conservation law?](#lesson-38-3-2-part-3) · [Practice and answers](#lesson-38-3-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 38.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 38 · 8 of 9 in this chapter**
> 📍 Course step 556 of 579 · Current lesson 38.3.2
>
> **[Next → 38.3.3 Neuro-Symbolic ML](03-neuro-symbolic-ml.md#neuro-symbolic-ml)**
>
> [← Previous · 38.3.1 Geospatial ML](01-geospatial-ml.md#geospatial-ml)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-38-3-2)

<!-- learning-navigation: end 38.3.2 top -->

</details>

<a id="lesson-38-3-2-part-1"></a>

<p class="lesson-band"><strong>Section 38.3.2 / Steps 1–3 · Scientific ML</strong></p>

<a id="lesson-38-3-2-step-1"></a>

## 1. Introduction: build intuition

Before comparing two temperatures, check whether both are in the same unit and refer to the same conditions. Does a low equation residual certify accurate boundaries?

A scientific constraint needs measured units and an explicit residual.

<a id="lesson-38-3-2-step-2"></a>

## 2. What it is and why it matters

A steady one-dimensional conductor with constant conductivity and zero source satisfies a zero second difference on a uniform grid. A constant prediction has zero residual everywhere inside but can still violate both endpoint temperatures. Check the boundary error independently.

**In the shared project.** An experiment fixes a question, comparison, measurement and evaluation procedure. A replication repeats a declared procedure. An ablation examines what changes when one component is removed under controlled conditions.

<a id="lesson-38-3-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use controlled comparisons for a research claim. When multiple things change, describe the result as a combined change until you can isolate its cause.

Check units, constraints and the intended physical regime in a scientific prediction problem.

<a id="lesson-38-3-2-part-2"></a>

<p class="lesson-band"><strong>Section 38.3.2 / Steps 4–5 · Work it out · Express a scientific prediction with units and a physical reference check</strong></p>

<a id="lesson-38-3-2-step-4"></a>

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

![temperatures = [5, 5, 5] gives residual 0 boundary error 10.](../../assets/figures/38-research-and-experimental-practice/03-advanced-electives/figures/38-3-2.png)

Follow the input into the calculation. A physics-informed loss weights data error, equation residuals and boundary conditions. Inspect the components individually.

<a id="lesson-38-3-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Before comparing two temperatures, check whether both are in the same unit and refer to the same conditions. Use this case to express a scientific prediction with units and a physical reference check.

**Worked reasoning.** A bare numerical difference cannot resolve incompatible measurements.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 38.3.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>temperatures</code> | <code>[5, 5, 5]</code> |
| Line 2 · <code>a</code> | <code>5</code> |
| Line 2 · <code>c</code> | <code>5</code> |
| Terminal · final line | <code>residual 0 boundary error 10</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 38-research-and-experimental-practice/03-advanced-electives/examples/38-3-2.py`. [Open the script](examples/38-3-2.py).

```python
temperatures = [5, 5, 5]
a,b,c=temperatures
print('residual',a-2*b+c,'boundary error',abs(a)+abs(c-10))
```

Expected output

```text
residual 0 boundary error 10
```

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

<a id="lesson-38-3-2-part-3"></a>

<p class="lesson-band"><strong>Section 38.3.2 / Steps 6–7 · Model and app · Why does subscription probability loss fail as a test of a physical conservation law?</strong></p>

<a id="lesson-38-3-2-step-6"></a>

## 6. Show how to apply the concept to a model

A scientific constraint needs measured units and an explicit residual. The probability loss on calls measures prediction error, not a physical law.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-38-3-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

The probability loss on calls measures prediction error, not a physical law.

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

<a id="quiz-38-3-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `temperatures` to `[0, 5, 10]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/38-3-2.md) · [Fresh retry](practice/38-3-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-38-3-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A scientific constraint needs measured units and an explicit residual. The probability loss on calls measures prediction error, not a physical law.

**Check your understanding.** Why does subscription probability loss fail as a test of a physical conservation law?

**Try it.** A scientific model predicts a physical quantity. What should accompany its numerical output before comparing it with measurements?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-38-3-2)

**You’re ready to continue when you can express a scientific prediction with units and a physical reference check** on the closing exercise and explain how you checked your answer.

**Next unit.** [38.3.3 · Neuro-Symbolic ML](03-neuro-symbolic-ml.md#neuro-symbolic-ml). There you will separate a fixed domain rule from a learned recommendation.

<!-- learning-navigation: start 38.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 38 · 8 of 9 in this chapter**
> 📍 Course step 556 of 579 · Current lesson 38.3.2
>
> **[Next → 38.3.3 Neuro-Symbolic ML](03-neuro-symbolic-ml.md#neuro-symbolic-ml)**
>
> [← Previous · 38.3.1 Geospatial ML](01-geospatial-ml.md#geospatial-ml)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-38-3-2)
> 🔎 [Open full-size figure](../../assets/figures/38-research-and-experimental-practice/03-advanced-electives/figures/38-3-2.png)

<!-- learning-navigation: end 38.3.2 bottom -->
