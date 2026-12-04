<!-- node-id: 23.3.4; role: section -->
# Agents and Tool Use

**By the end of this unit, you can choose a narrowly scoped tool for explaining a prediction.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) → [23.3 Adapting Foundation Models](README.md#adapting-foundation-models) → 23.3.4 Agents and Tool Use

**Build on the parent lesson.** [23.3 · Adapting Foundation Models](README.md#adapting-foundation-models) introduces how to choose how to keep a generated explanation current when model facts change.

**Before you start.** A generator produces a possible output, such as a sentence. A verified response records the result actually returned for a call. [Revisit 20 · Natural Language Processing (NLP)](../../20-natural-language-processing-nlp/README.md#natural-language-processing).

<!-- unit-reading-map -->

**In this unit**

[1. Agents and Tool Use](#lesson-23-3-4-part-1) · [2. Work it out · Choose a narrowly scoped tool for explaining a prediction](#lesson-23-3-4-part-2) · [3. Model and app · Which checks should happen before a proposed tool call is executed?](#lesson-23-3-4-part-3) · [Practice and answers](#lesson-23-3-4-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 23.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 11 of 19 in this chapter**
> 📍 Course step 394 of 579 · Current lesson 23.3.4
>
> **[Next → 23.3.5 Verify Grounded Answers and Tool Trajectories](05-verify-grounded-answers-and-tool-trajectories.md#verify-grounded-answers-and-tool-trajectories)**
>
> [← Previous · 23.3.3 Retrieval-Augmented Generation (RAG)](03-retrieval-augmented-generation-rag.md#retrieval-augmented-generation-rag)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-3-4)

<!-- learning-navigation: end 23.3.4 top -->

</details>

<a id="lesson-23-3-4-part-1"></a>

<p class="lesson-band"><strong>Section 23.3.4 / Steps 1–3 · Agents and Tool Use</strong></p>

<a id="lesson-23-3-4-step-1"></a>

## 1. Introduction: build intuition

To describe an existing result, the assistant needs a way to read its verified fields. When should a proposed tool call run?

A tool should receive only the fields it accepts.

<a id="lesson-23-3-4-step-2"></a>

## 2. What it is and why it matters

A tutor offers two named operations. The current exercise grants permission for lookup only. Check both the requested name and the granted permission before dispatch. Record the decision even when it is denied; free-form model output cannot grant a new permission.

**In the shared project.** A generative model produces new outputs from patterns learned in data. Grounding means checking a statement against a source that supports it. A language model works on sequences of text pieces called tokens.

<a id="lesson-23-3-4-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use generation to express or explore information. For a live score, action or version, consult the specific verified record.

Grant a tool only the operation needed to complete the specific task and validate its inputs.

<a id="lesson-23-3-4-part-2"></a>

<p class="lesson-band"><strong>Section 23.3.4 / Steps 4–5 · Work it out · Choose a narrowly scoped tool for explaining a prediction</strong></p>

<a id="lesson-23-3-4-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| malformed-2 | -3 | phone | 1 |

A negative count in the file breaches a physical constraint. A valid row can still produce an invalid request if a required field is dropped.

**Miniature example.**

![tool = 'lookup' gives allow.](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-4.png)

Follow the input into the calculation. Structured arguments, an explicit allowlist and a finite step budget keep a deterministic mock workflow inspectable.

<a id="lesson-23-3-4-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** To describe an existing result, the assistant needs a way to read its verified fields. Use this case to choose a narrowly scoped tool for explaining a prediction.

**Worked reasoning.** It has no reason to change a model or edit the caller’s history.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 23.3.4.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>tool</code> | <code>&#x27;lookup&#x27;</code> |
| Terminal · final line | <code>allow</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 23-generative-ai-and-foundation-models/03-adapting-foundation-models/examples/23-3-4.py`. [Open the script](examples/23-3-4.py).

```python
tool = 'lookup'
approved={'lookup'}
print('allow' if tool in approved else 'deny')
```

Expected output

```text
allow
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

<a id="lesson-23-3-4-part-3"></a>

<p class="lesson-band"><strong>Section 23.3.4 / Steps 6–7 · Model and app · Which checks should happen before a proposed tool call is executed?</strong></p>

<a id="lesson-23-3-4-step-6"></a>

## 6. Show how to apply the concept to a model

A tool should receive only the fields it accepts. Validate a proposed argument object before allowing a request to reach the scorer.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-23-3-4-step-7"></a>

## 7. Show the complete client-application-to-model flow

Validate a proposed argument object before allowing a request to reach the scorer.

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

<a id="quiz-23-3-4"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `tool` to `'change-grade'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-3-4.md) · [Fresh retry](practice/23-3-4.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

<a id="lesson-23-3-4-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A tool should receive only the fields it accepts. Validate a proposed argument object before allowing a request to reach the scorer.

**Check your understanding.** Which checks should happen before a proposed tool call is executed?

**Try it.** A tool-using assistant must explain a prediction. What is the minimum useful operation for retrieving that prediction?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-23-3-4)

**You’re ready to continue when you can choose a narrowly scoped tool for explaining a prediction** on the closing exercise and explain how you checked your answer.

**Next unit.** [23.3.5 · Verify Grounded Answers and Tool Trajectories](05-verify-grounded-answers-and-tool-trajectories.md#verify-grounded-answers-and-tool-trajectories). There you will check that cited evidence actually supports the generated statement.

<!-- learning-navigation: start 23.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 11 of 19 in this chapter**
> 📍 Course step 394 of 579 · Current lesson 23.3.4
>
> **[Next → 23.3.5 Verify Grounded Answers and Tool Trajectories](05-verify-grounded-answers-and-tool-trajectories.md#verify-grounded-answers-and-tool-trajectories)**
>
> [← Previous · 23.3.3 Retrieval-Augmented Generation (RAG)](03-retrieval-augmented-generation-rag.md#retrieval-augmented-generation-rag)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-3-4)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/03-adapting-foundation-models/figures/23-3-4.png)

<!-- learning-navigation: end 23.3.4 bottom -->
