<!-- node-id: 23.3; role: topic -->
# Adapting Foundation Models

**By the end of this unit, you can choose how to keep a generated explanation current when model facts change.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) → 23.3 Adapting Foundation Models

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 23.3.1 | Section | [Prompt Engineering](01-prompt-engineering.md#prompt-engineering) |
| 23.3.2 | Section | [Fine-Tuning](02-fine-tuning.md#fine-tuning) |
| 23.3.3 | Section | [Retrieval-Augmented Generation (RAG)](03-retrieval-augmented-generation-rag.md#retrieval-augmented-generation-rag) |
| 23.3.4 | Section | [Agents and Tool Use](04-agents-and-tool-use.md#agents-and-tool-use) |
| 23.3.5 | Section | [Verify Grounded Answers and Tool Trajectories](05-verify-grounded-answers-and-tool-trajectories.md#verify-grounded-answers-and-tool-trajectories) |
| 23.3.6 | Section | [Connect a Lesson Tool Through Model Context Protocol](06-connect-a-lesson-tool-through-model-context-protocol.md#connect-a-lesson-tool-through-model-context-protocol) |

**Build on the parent lesson.** [23 · Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) introduces how to verify a generated explanation against the actual prediction response.

**Before you start.** A generator produces a possible output, such as a sentence. A verified response records the result actually returned for a call. [Revisit 20 · Natural Language Processing (NLP)](../../20-natural-language-processing-nlp/README.md#natural-language-processing).

<!-- unit-reading-map -->

**In this unit**

[1. Adapting Foundation Models](#lesson-23-3-part-1) · [2. Work it out · Choose how to keep a generated explanation current when model facts change](#lesson-23-3-part-2) · [3. Model and app · Why version an adapted model separately?](#lesson-23-3-part-3) · [Practice and answers](#lesson-23-3-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 23.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 7 of 19 in this chapter**
> 📍 Course step 390 of 579 · Current lesson 23.3
>
> **[Next → 23.3.1 Prompt Engineering](01-prompt-engineering.md#prompt-engineering)**
>
> [← Previous · 23.2.3 Inference and Decoding](../02-large-language-models-llms/03-inference-and-decoding.md#inference-and-decoding)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-3)

<!-- learning-navigation: end 23.3 top -->

</details>

<a id="lesson-23-3-part-1"></a>

<p class="lesson-band"><strong>Topic 23.3 / Steps 1–3 · Adapting Foundation Models</strong></p>

<a id="lesson-23-3-step-1"></a>

## 1. Introduction: build intuition

A newly deployed version can be looked up at request time. Which weights must a small adapter learn?

Adapting a model creates a new version whose capabilities need evaluation.

<a id="lesson-23-3-step-2"></a>

## 2. What it is and why it matters

A square layer has width four and sixteen base parameters. A rank-r low-rank update uses two learned factors of shapes four by r and r by four. Freeze the base and count the trainable numbers. Prompting changes inputs instead; full fine-tuning updates the base.

**In the shared project.** A generative model produces new outputs from patterns learned in data. Grounding means checking a statement against a source that supports it. A language model works on sequences of text pieces called tokens.

<a id="lesson-23-3-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use generation to express or explore information. For a live score, action or version, consult the specific verified record.

Choose prompting, retrieval or training according to whether the need is instructions, current evidence or learned behavior.

<a id="lesson-23-3-part-2"></a>

<p class="lesson-band"><strong>Topic 23.3 / Steps 4–5 · Work it out · Choose how to keep a generated explanation current when model facts change</strong></p>

<a id="lesson-23-3-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![rank = 1 gives 8.](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3.png)

Follow the input into the calculation. A larger rank increases capacity but can remove the parameter advantage for tiny layers.

<a id="lesson-23-3-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A newly deployed version can be looked up at request time. Use this case to choose how to keep a generated explanation current when model facts change.

**Worked reasoning.** Keeping the current version in a retrieved record avoids teaching a language model a new version string each time.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 23.3.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>rank</code> | <code>1</code> |
| Terminal · final line | <code>8</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 23-generative-ai-and-foundation-models/03-adapting-foundation-models/examples/23-3.py`. [Open the script](examples/23-3.py).

```python
rank = 1
print(4*rank+rank*4)
```

Expected output

```text
8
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

<a id="lesson-23-3-part-3"></a>

<p class="lesson-band"><strong>Topic 23.3 / Steps 6–7 · Model and app · Why version an adapted model separately?</strong></p>

<a id="lesson-23-3-step-6"></a>

## 6. Show how to apply the concept to a model

Adapting a model creates a new version whose capabilities need evaluation. Keep the approved call artifact available for a matched comparison.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-23-3-step-7"></a>

## 7. Show the complete client-application-to-model flow

Keep the approved call artifact available for a matched comparison.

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

<a id="quiz-23-3"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `rank` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-3.md) · [Fresh retry](practice/23-3.md). Move on when you can justify your output on a new case.

- [23.3.1 Prompt Engineering](01-prompt-engineering.md)
- [23.3.2 Fine-Tuning](02-fine-tuning.md)
- [23.3.3 Retrieval-Augmented Generation (RAG)](03-retrieval-augmented-generation-rag.md)
- [23.3.4 Agents and Tool Use](04-agents-and-tool-use.md)
- [23.3.5 Verify Grounded Answers and Tool Trajectories](05-verify-grounded-answers-and-tool-trajectories.md)
- [23.3.6 Connect a Lesson Tool Through Model Context Protocol](06-connect-a-lesson-tool-through-model-context-protocol.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-23-3-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Adapting a model creates a new version whose capabilities need evaluation. Keep the approved call artifact available for a matched comparison.

**Check your understanding.** Why version an adapted model separately?

**Try it.** You need a model to describe today’s saved artifact accurately. What would change sooner: retrieving its version or updating language-model weights?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-23-3)

**You’re ready to continue when you can choose how to keep a generated explanation current when model facts change** on the closing exercise and explain how you checked your answer.

**Next unit.** [23.3.1 · Prompt Engineering](01-prompt-engineering.md#prompt-engineering). There you will write an instruction that preserves a verified probability and decision.

<!-- learning-navigation: start 23.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 7 of 19 in this chapter**
> 📍 Course step 390 of 579 · Current lesson 23.3
>
> **[Next → 23.3.1 Prompt Engineering](01-prompt-engineering.md#prompt-engineering)**
>
> [← Previous · 23.2.3 Inference and Decoding](../02-large-language-models-llms/03-inference-and-decoding.md#inference-and-decoding)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-3)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3.png)

<!-- learning-navigation: end 23.3 bottom -->
