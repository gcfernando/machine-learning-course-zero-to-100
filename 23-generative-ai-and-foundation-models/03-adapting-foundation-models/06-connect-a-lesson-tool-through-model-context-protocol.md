<!-- node-id: 23.3.6; role: section -->
# Connect a Lesson Tool Through Model Context Protocol

**By the end of this unit, you can verify a lesson tool’s inputs, authorization and result across an MCP interface.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) → [23.3 Adapting Foundation Models](README.md#adapting-foundation-models) → 23.3.6 Connect a Lesson Tool Through Model Context Protocol

**Build on the parent lesson.** [23.3 · Adapting Foundation Models](README.md#adapting-foundation-models) introduces how to choose how to keep a generated explanation current when model facts change.

**Before you start.** A generator produces a possible output, such as a sentence. A verified response records the result actually returned for a call. [Revisit 20 · Natural Language Processing (NLP)](../../20-natural-language-processing-nlp/README.md#natural-language-processing).

<!-- unit-reading-map -->

**In this unit**

[1. Connect a Lesson Tool Through Model Context Protocol](#lesson-23-3-6-part-1) · [2. Work it out · Verify a lesson tool’s inputs, authorization and result across an MCP interface](#lesson-23-3-6-part-2) · [3. Model and app · Does discovering a tool authorize its use?](#lesson-23-3-6-part-3) · [Practice and answers](#lesson-23-3-6-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 23.3.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 13 of 19 in this chapter**
> 📍 Course step 396 of 579 · Current lesson 23.3.6
>
> **[Next → 23.4 Multimodal Foundation Models](../04-multimodal-foundation-models/README.md#multimodal-foundation-models)**
>
> [← Previous · 23.3.5 Verify Grounded Answers and Tool Trajectories](05-verify-grounded-answers-and-tool-trajectories.md#verify-grounded-answers-and-tool-trajectories)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-3-6)

<!-- learning-navigation: end 23.3.6 top -->

</details>

<a id="lesson-23-3-6-part-1"></a>

<p class="lesson-band"><strong>Section 23.3.6 / Steps 1–3 · Connect a Lesson Tool Through Model Context Protocol</strong></p>

<a id="lesson-23-3-6-step-1"></a>

## 1. Introduction: build intuition

Finding a tool name tells the host which operation is available. How does a local protocol client decide what to call?

Advertised tool schemas help construct requests.

<a id="lesson-23-3-6-step-2"></a>

## 2. What it is and why it matters

An MCP host connects a client to a server that advertises tools and their input schemas. Discovery does not grant authorization. For this read-only teaching mock, allow one known name and require an integer lesson ID between zero and forty. The network-free companion demonstrates listing, argument validation and structured results.

**In the shared project.** A generative model produces new outputs from patterns learned in data. Grounding means checking a statement against a source that supports it. A language model works on sequences of text pieces called tokens.

<a id="lesson-23-3-6-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use generation to express or explore information. For a live score, action or version, consult the specific verified record.

Use a protocol adapter when a client needs a declared tool schema and predictable responses or errors.

<a id="lesson-23-3-6-part-2"></a>

<p class="lesson-band"><strong>Section 23.3.6 / Steps 4–5 · Work it out · Verify a lesson tool’s inputs, authorization and result across an MCP interface</strong></p>

<a id="lesson-23-3-6-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![lesson_id = 7 gives True.](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-6.png)

Follow the input into the calculation. Check the declared type before the range. Access approval is a separate host decision.

<a id="lesson-23-3-6-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Finding a tool name tells the host which operation is available. Use this case to verify a lesson tool’s inputs, authorization and result across an MCP interface.

**Worked reasoning.** Check permission and argument shape before calling it, then compare the returned fields with the documented result.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 23.3.6.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>lesson_id</code> | <code>7</code> |
| Terminal · final line | <code>True</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 23-generative-ai-and-foundation-models/03-adapting-foundation-models/examples/23-3-6.py`. [Open the script](examples/23-3-6.py).

```python
lesson_id = 7
print(type(lesson_id) is int and 0<=lesson_id<=40)
```

Expected output

```text
True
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

<a id="lesson-23-3-6-part-3"></a>

<p class="lesson-band"><strong>Section 23.3.6 / Steps 6–7 · Model and app · Does discovering a tool authorize its use?</strong></p>

<a id="lesson-23-3-6-step-6"></a>

## 6. Show how to apply the concept to a model

No. Discovery tells the host which names and argument shapes the server advertises. The host must authorize the action, and the receiving service must still validate its arguments.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-23-3-6-step-7"></a>

## 7. Show the complete client-application-to-model flow

Authorization and server-side validation are separate from discovery.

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

<a id="quiz-23-3-6"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `lesson_id` to `41`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-3-6.md) · [Fresh retry](practice/23-3-6.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-23-3-6-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Advertised tool schemas help construct requests. Authorization and server-side validation are separate from discovery.

**Check your understanding.** Does discovering a tool authorize its use?

**Try it.** What should a learner check when a lesson tool is called through an MCP interface instead of directly?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-23-3-6)

**You’re ready to continue when you can verify a lesson tool’s inputs, authorization and result across an MCP interface** on the closing exercise and explain how you checked your answer.

**Next unit.** [23.4 · Multimodal Foundation Models](../04-multimodal-foundation-models/README.md#multimodal-foundation-models). There you will identify the evidence needed before asking a multimodal model about a call.

<!-- learning-navigation: start 23.3.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 13 of 19 in this chapter**
> 📍 Course step 396 of 579 · Current lesson 23.3.6
>
> **[Next → 23.4 Multimodal Foundation Models](../04-multimodal-foundation-models/README.md#multimodal-foundation-models)**
>
> [← Previous · 23.3.5 Verify Grounded Answers and Tool Trajectories](05-verify-grounded-answers-and-tool-trajectories.md#verify-grounded-answers-and-tool-trajectories)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-3-6)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-6.png)

<!-- learning-navigation: end 23.3.6 bottom -->
