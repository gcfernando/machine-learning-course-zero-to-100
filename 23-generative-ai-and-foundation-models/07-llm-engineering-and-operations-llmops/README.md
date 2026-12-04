<!-- node-id: 23.7; role: topic -->
# LLM Engineering and Operations (LLMOps)

**By the end of this unit, you can record the versions needed to reproduce a generated explanation.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) → 23.7 LLM Engineering and Operations (LLMOps)

**Build on the parent lesson.** [23 · Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) introduces how to verify a generated explanation against the actual prediction response.

**Before you start.** A generator produces a possible output, such as a sentence. A verified response records the result actually returned for a call. [Revisit 20 · Natural Language Processing (NLP)](../../20-natural-language-processing-nlp/README.md#natural-language-processing).

<!-- unit-reading-map -->

**In this unit**

[1. LLM Engineering and Operations (LLMOps)](#lesson-23-7-part-1) · [2. Work it out · Record the versions needed to reproduce a generated explanation](#lesson-23-7-part-2) · [3. Model and app · Which saved items let an engineer reproduce a generated-system check?](#lesson-23-7-part-3) · [Practice and answers](#lesson-23-7-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 23.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 18 of 19 in this chapter**
> 📍 Course step 401 of 579 · Current lesson 23.7
>
> **[Next → 23.8 Risks and Responsible Use](../08-risks-and-responsible-use/README.md#risks-and-responsible-use)**
>
> [← Previous · 23.6.1 Introduce Energy-Based Models](../06-other-generative-model-families/01-introduce-energy-based-models.md#introduce-energy-based-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-7)

<!-- learning-navigation: end 23.7 top -->

</details>

<a id="lesson-23-7-part-1"></a>

<p class="lesson-band"><strong>Topic 23.7 / Steps 1–3 · LLM Engineering and Operations (LLMOps)</strong></p>

<a id="lesson-23-7-step-1"></a>

## 1. Introduction: build intuition

Save the prediction response, text model, prompt, retrieval snapshot and decoding settings. How much work can caching avoid?

Keep model versions, request contracts and evaluation fixtures together.

<a id="lesson-23-7-step-2"></a>

## 2. What it is and why it matters

A service handles four identical-length requests. Reusing an approved response saves one model call only when the model version, context, permissions and decoding settings match. For two valid hits, two model calls remain.

**In the shared project.** A generative model produces new outputs from patterns learned in data. Grounding means checking a statement against a source that supports it. A language model works on sequences of text pieces called tokens.

<a id="lesson-23-7-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use generation to express or explore information. For a live score, action or version, consult the specific verified record.

Version prompts, retrieval and tools alongside models when explanation behavior must be reproduced.

<a id="lesson-23-7-part-2"></a>

<p class="lesson-band"><strong>Topic 23.7 / Steps 4–5 · Work it out · Record the versions needed to reproduce a generated explanation</strong></p>

<a id="lesson-23-7-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-00-0 | blank | phone | 1 |
| call-0-01-0 | 1 | email | 0 |

The raw file names its features. A stored numeric array instead relies on position, so swapping two columns can silently change a result.

**Miniature example.**

![hits = 2 gives 2.](../../assets/figures/23-generative-ai-and-foundation-models/07-llm-engineering-and-operations-llmops/figures/23-7.png)

Follow the input into the calculation. Measure time to first token, total latency, cost and quality together. Batching may improve throughput while increasing wait time.

<a id="lesson-23-7-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** Save the prediction response, text model, prompt, retrieval snapshot and decoding settings. Use this case to record the versions needed to reproduce a generated explanation.

**Worked reasoning.** A change in the wording can originate in any of these components.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 23.7.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>hits</code> | <code>2</code> |
| Terminal · final line | <code>2</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 23-generative-ai-and-foundation-models/07-llm-engineering-and-operations-llmops/examples/23-7.py`. [Open the script](examples/23-7.py).

```python
hits = 2
print(4-hits)
```

Expected output

```text
2
```

**Metadata.** Attach a document ID, version and access scope to every chunk in a retrieval index. When a document changes, the version identifies which chunks need rebuilding. Apply access filters before exposing retrieved content.

**Agentic architectures.** An assistant may request a read-only lookup, inspect the result and decide whether it has enough evidence to answer. Bound the number of calls, validate arguments and stop on a budget or permission failure.

**Sandboxing.** Run a teaching tool with only the inputs and permissions it needs. A local lesson lookup can use an in-memory table without filesystem or network access. Verify that an unknown operation yields a controlled error.

**Monitoring.** Count successful calls, deadline failures and unsupported requests separately. Ten failures in 100 attempted calls give a 10% failure rate; dropping failed calls from the denominator would hide the issue.

<details markdown="1"><summary>Shared project comparison · reload</summary>

**Hand check on the call records.** Verify the artifact digest, then load the median, scale, coefficients, calibration, cutoff and category order together. Score 1/email before and after reload. The experiment checks equality of the complete result.

From the course folder run `python projects/pre-call/course_cases.py reload`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (reload)](../../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `same_result` = `true`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. Follow the printed values back to the hand calculation above.

    from course_cases import run
    replay = run(["reload"])["reload"]
    print(replay["digest_matches"], replay["numeric_input_order"], replay["same_result"])

</details>

<a id="lesson-23-7-part-3"></a>

<p class="lesson-band"><strong>Topic 23.7 / Steps 6–7 · Model and app · Which saved items let an engineer reproduce a generated-system check?</strong></p>

<a id="lesson-23-7-step-6"></a>

## 6. Show how to apply the concept to a model

Keep model versions, request contracts and evaluation fixtures together. A local deterministic response makes a reproducible operations check.

On reload the artifact must reproduce the score for one earlier contact and email, about 0.330067. This parity check tests the saved feature order and transformations. It does not measure generalization; the later test cohort serves that purpose.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-23-7-step-7"></a>

## 7. Show the complete client-application-to-model flow

A local deterministic response makes a reproducible operations check.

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

<a id="quiz-23-7"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `hits` to `0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-7.md) · [Fresh retry](practice/23-7.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-23-7-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** Keep model versions, request contracts and evaluation fixtures together. A local deterministic response makes a reproducible operations check.

**Check your understanding.** Which saved items let an engineer reproduce a generated-system check?

**Try it.** Generated explanations change after a deployment. Which versions belong in a reproducibility record?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-23-7)

**You’re ready to continue when you can record the versions needed to reproduce a generated explanation** on the closing exercise and explain how you checked your answer.

**Next unit.** [23.8 · Risks and Responsible Use](../08-risks-and-responsible-use/README.md#risks-and-responsible-use). There you will describe a probability without turning it into a guarantee.

<!-- learning-navigation: start 23.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 18 of 19 in this chapter**
> 📍 Course step 401 of 579 · Current lesson 23.7
>
> **[Next → 23.8 Risks and Responsible Use](../08-risks-and-responsible-use/README.md#risks-and-responsible-use)**
>
> [← Previous · 23.6.1 Introduce Energy-Based Models](../06-other-generative-model-families/01-introduce-energy-based-models.md#introduce-energy-based-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-7)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/07-llm-engineering-and-operations-llmops/figures/23-7.png)

<!-- learning-navigation: end 23.7 bottom -->
