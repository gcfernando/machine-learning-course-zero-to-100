<!-- node-id: 23.3.1; role: section -->
# Prompt Engineering

**By the end of this unit, you can write an instruction that preserves a verified probability and decision.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) → [23.3 Adapting Foundation Models](README.md#adapting-foundation-models) → 23.3.1 Prompt Engineering

**Build on the parent lesson.** [23.3 · Adapting Foundation Models](README.md#adapting-foundation-models) introduces how to choose how to keep a generated explanation current when model facts change.

**Before you start.** A generator produces a possible output, such as a sentence. A verified response records the result actually returned for a call. [Revisit 20 · Natural Language Processing (NLP)](../../20-natural-language-processing-nlp/README.md#natural-language-processing).

<!-- unit-reading-map -->

**In this unit**

[1. Prompt Engineering](#lesson-23-3-1-part-1) · [2. Work it out · Write an instruction that preserves a verified probability and decision](#lesson-23-3-1-part-2) · [3. Model and app · Why validate a request even when its prompt quoted the correct field names?](#lesson-23-3-1-part-3) · [Practice and answers](#lesson-23-3-1-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 23.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 8 of 19 in this chapter**
> 📍 Course step 391 of 579 · Current lesson 23.3.1
>
> **[Next → 23.3.2 Fine-Tuning](02-fine-tuning.md#fine-tuning)**
>
> [← Previous · 23.3 Adapting Foundation Models](README.md#adapting-foundation-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-3-1)

<!-- learning-navigation: end 23.3.1 top -->

</details>

<a id="lesson-23-3-1-part-1"></a>

<p class="lesson-band"><strong>Section 23.3.1 / Steps 1–3 · Prompt Engineering</strong></p>

<a id="lesson-23-3-1-step-1"></a>

## 1. Introduction: build intuition

Ask for one plain sentence using the probability and action exactly as supplied. Will the examples fit in the prompt?

Use the exact field names and units in a request template.

<a id="lesson-23-3-1-step-2"></a>

## 2. What it is and why it matters

The task instructions occupy eight tokens in a deliberately tiny 32-token input limit. Each in-context example needs six more. Count the remaining input positions before adding a question; in a shared input/output budget also reserve room for generation.

**In the shared project.** A generative model produces new outputs from patterns learned in data. Grounding means checking a statement against a source that supports it. A language model works on sequences of text pieces called tokens.

<a id="lesson-23-3-1-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use generation to express or explore information. For a live score, action or version, consult the specific verified record.

Make prompt success testable against a specified response format and verified source facts.

<a id="lesson-23-3-1-part-2"></a>

<p class="lesson-band"><strong>Section 23.3.1 / Steps 4–5 · Work it out · Write an instruction that preserves a verified probability and decision</strong></p>

<a id="lesson-23-3-1-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![examples = 3 gives 6.](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-1.png)

Follow the input into the calculation. Test prompts on withheld tasks. A longer prompt does not establish a more reliable answer.

<a id="lesson-23-3-1-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Ask for one plain sentence using the probability and action exactly as supplied. Use this case to write an instruction that preserves a verified probability and decision.

**Worked reasoning.** Then compare the generated numbers and action with the original fields.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 23.3.1.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>examples</code> | <code>3</code> |
| Terminal · final line | <code>6</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 23-generative-ai-and-foundation-models/03-adapting-foundation-models/examples/23-3-1.py`. [Open the script](examples/23-3-1.py).

```python
examples = 3
print(32-8-examples*6)
```

Expected output

```text
6
```

<details markdown="1"><summary>Shared project comparison · schema</summary>

**Hand check on the call records.** Use the integer 1 and the string email with schema pre-call-v1. As constructed probes, replace 1 with −3 or add a fourth field. Both are rejected before scoring.

From the course folder run `python projects/pre-call/course_cases.py schema`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (schema)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `rejected` = `2`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    checks = run(["schema"])["schema"]
    print(checks["valid"])
    print(checks["rejected"], checks["reasons"])

</details>

<a id="lesson-23-3-1-part-3"></a>

<p class="lesson-band"><strong>Section 23.3.1 / Steps 6–7 · Model and app · Why validate a request even when its prompt quoted the correct field names?</strong></p>

<a id="lesson-23-3-1-step-6"></a>

## 6. Show how to apply the concept to a model

Use the exact field names and units in a request template. A clear prompt alone cannot enforce the server's input contract.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-23-3-1-step-7"></a>

## 7. Show the complete client-application-to-model flow

A clear prompt alone cannot enforce the server's input contract.

First submit the valid request. A negative count is stopped by the form; sending it directly to the API produces a validation error before scoring.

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

<a id="quiz-23-3-1"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `examples` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-3-1.md) · [Fresh retry](practice/23-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-23-3-1-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Use the exact field names and units in a request template. A clear prompt alone cannot enforce the server's input contract.

**Check your understanding.** Why validate a request even when its prompt quoted the correct field names?

**Try it.** Write the essential instruction for generating a sentence from a verified probability and decision.

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-23-3-1)

**You’re ready to continue when you can write an instruction that preserves a verified probability and decision** on the closing exercise and explain how you checked your answer.

**Next unit.** [23.3.2 · Fine-Tuning](02-fine-tuning.md#fine-tuning). There you will decide when fine-tuning is worthwhile and when to look up a changing fact.

<!-- learning-navigation: start 23.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 8 of 19 in this chapter**
> 📍 Course step 391 of 579 · Current lesson 23.3.1
>
> **[Next → 23.3.2 Fine-Tuning](02-fine-tuning.md#fine-tuning)**
>
> [← Previous · 23.3 Adapting Foundation Models](README.md#adapting-foundation-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-3-1)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-1.png)

<!-- learning-navigation: end 23.3.1 bottom -->
