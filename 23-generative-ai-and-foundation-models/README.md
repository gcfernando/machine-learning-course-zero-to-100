<!-- node-id: 23; role: chapter -->
# Generative AI and Foundation Models

**By the end of this unit, you can verify a generated explanation against the actual prediction response.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 23.1 | Topic | [Generative Modeling Foundations](01-generative-modeling-foundations/README.md#generative-modeling-foundations) |
| 23.2 | Topic | [Large Language Models (LLMs)](02-large-language-models-llms/README.md#large-language-models-llms) |
| 23.3 | Topic | [Adapting Foundation Models](03-adapting-foundation-models/README.md#adapting-foundation-models) |
| 23.4 | Topic | [Multimodal Foundation Models](04-multimodal-foundation-models/README.md#multimodal-foundation-models) |
| 23.5 | Topic | [Evaluating Generative Models](05-evaluating-generative-models/README.md#evaluating-generative-models) |
| 23.6 | Topic | [Other Generative Model Families](06-other-generative-model-families/README.md#other-generative-model-families) |
| 23.7 | Topic | [LLM Engineering and Operations (LLMOps)](07-llm-engineering-and-operations-llmops/README.md#llm-engineering-and-operations-llmops) |
| 23.8 | Topic | [Risks and Responsible Use](08-risks-and-responsible-use/README.md#risks-and-responsible-use) |

[Companion files, figures and worked solutions](../docs/companion-files/23.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A generator produces a possible output, such as a sentence. A verified response records the result actually returned for a call. [Revisit 20 · Natural Language Processing (NLP)](../20-natural-language-processing-nlp/README.md#natural-language-processing).

<!-- unit-reading-map -->

**In this unit**

[1. Generative AI and Foundation Models](#lesson-23-part-1) · [2. Work it out · Verify a generated explanation against the actual prediction response](#lesson-23-part-2) · [3. Model and app · How could a fluent statement about a call be unsupported by its record?](#lesson-23-part-3) · [Practice and answers](#lesson-23-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 23 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 1 of 19 in this chapter**
> 📍 Course step 384 of 579 · Current chapter overview 23
>
> **[Next → 23.1 Generative Modeling Foundations](01-generative-modeling-foundations/README.md#generative-modeling-foundations)**
>
> [← Previous · 22.7 Declare an exploration probability](../22-recommender-systems/07-advanced-topics-optional/README.md#declare-an-exploration-probability)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 23 top -->

</details>

<a id="lesson-23-part-1"></a>

<p class="lesson-band"><strong>Chapter 23 / Steps 1–3 · Generative AI and Foundation Models</strong></p>

<a id="lesson-23-step-1"></a>

## 1. Introduction: build intuition

A caller asks for a sentence explaining an event. Returning a likely sentence and retrieving a recorded fact solve different problems.

A teammate asks a language model to describe a prediction. What must it read to quote an actual number?

<a id="lesson-23-step-2"></a>

## 2. What it is and why it matters

A generative model produces new outputs from patterns learned in data. Grounding means checking a statement against a source that supports it. A language model works on sequences of text pieces called tokens.

**Chapter guide and learning sequence**

> [!NOTE]
> Start after neural attention, text representation and retrieval. The examples expose numerical and system decisions behind generation using tiny local fixtures. They require no paid API, credentials, downloaded checkpoints or network access.

- [23.1 Generative Modeling Foundations](01-generative-modeling-foundations/README.md)
- [23.2 Large Language Models (LLMs)](02-large-language-models-llms/README.md)
- [23.2.1 Architecture and Pre-Training](02-large-language-models-llms/01-architecture-and-pre-training.md)
- [23.2.2 Post-Training and Alignment](02-large-language-models-llms/02-post-training-and-alignment.md)
- [23.2.3 Inference and Decoding](02-large-language-models-llms/03-inference-and-decoding.md)
- [23.3 Adapting Foundation Models](03-adapting-foundation-models/README.md)
- [23.3.1 Prompt Engineering](03-adapting-foundation-models/01-prompt-engineering.md)
- [23.3.2 Fine-Tuning](03-adapting-foundation-models/02-fine-tuning.md)
- [23.3.3 Retrieval-Augmented Generation (RAG)](03-adapting-foundation-models/03-retrieval-augmented-generation-rag.md)
- [23.3.4 Agents and Tool Use](03-adapting-foundation-models/04-agents-and-tool-use.md)
- [23.3.5 Verify Grounded Answers and Tool Trajectories](03-adapting-foundation-models/05-verify-grounded-answers-and-tool-trajectories.md)
- [23.3.6 Connect a Lesson Tool Through Model Context Protocol](03-adapting-foundation-models/06-connect-a-lesson-tool-through-model-context-protocol.md)
- [23.4 Multimodal Foundation Models](04-multimodal-foundation-models/README.md)
- [23.5 Evaluating Generative Models](05-evaluating-generative-models/README.md)
- [23.6 Other Generative Model Families](06-other-generative-model-families/README.md)
- [23.6.1 Introduce Energy-Based Models](06-other-generative-model-families/01-introduce-energy-based-models.md)
- [23.7 LLM Engineering and Operations (LLMOps)](07-llm-engineering-and-operations-llmops/README.md)
- [23.8 Risks and Responsible Use](08-risks-and-responsible-use/README.md)

[Run the local protocol exercise](lesson-tool.py). The core examples demonstrate selected mechanisms. Full pretraining, adaptation benchmarks, accelerated runtimes and external protocol interoperability remain extensions.

## Sources and review

Vaswani et al., 2017, [Transformer architecture](https://arxiv.org/abs/1706.03762); Lewis et al., 2020, [retrieval-augmented generation](https://arxiv.org/abs/2005.11401); [MCP tools specification, 2025-06-18](https://modelcontextprotocol.io/specification/2025-06-18/server/tools). Read 2026-12-03.

[Example, quiz and retry outputs](worked-runs.json) · [All chapters](../docs/chapters.md)

<a id="lesson-23-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use generation to express or explore information. For a live score, action or version, consult the specific verified record.

Use generation when the application needs text or other synthesized content. Retrieve verified facts for numerical claims.

A colleague asks a model to explain a call.

Use the worked miniature below when you need the technique's original input type. In the shared application, first check whether the required measurements exist.

<a id="lesson-23-part-2"></a>

<p class="lesson-band"><strong>Chapter 23 / Steps 4–5 · Work it out · Verify a generated explanation against the actual prediction response</strong></p>

<a id="lesson-23-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

<a id="lesson-23-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** The service returns 0.33 and the text says 70%. Use this case to verify a generated explanation against the actual prediction response.

**Worked reasoning.** Convert the returned number to 33% and correct the explanation. The scorer is the source for that particular prediction.

**Work it through on paper.** It needs the returned probability and model version for the specific request. Generated text is an explanation presented to the learner. The saved scorer supplies the numerical estimate.

**Manual calculation or check.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../projects/pre-call/course_cases.py)

**Executed on the synthetic records.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

To inspect the calculation in Python, run this snippet with `projects/pre-call` as the working directory. The first customer group is the training cohort. Selecting its rows before calculating anything keeps later evidence out of the result.

    from contract import clean
    from orientation import read_calls

    accepted, _, _ = clean(read_calls())
    train = [r for r in accepted if r["customer_id"].startswith("customer-0-")]

    from orientation import inputs
    row = train[2]
    print(sorted(row))
    print(inputs(row))

<a id="lesson-23-part-3"></a>

<p class="lesson-band"><strong>Chapter 23 / Steps 6–7 · Model and app · How could a fluent statement about a call be unsupported by its record?</strong></p>

<a id="lesson-23-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

A colleague asks a model to explain a call. Separate facts supplied by the record from sentences a generator could plausibly invent.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-23-step-7"></a>

## 7. Show the complete client-application-to-model flow

Separate facts supplied by the record from sentences a generator could plausibly invent.

The two form inputs cannot carry a document, recording, image or later outcome. A technique requiring additional observations needs its own data and contract before it could enter this flow.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../projects/pre-call/index.html) · [FastAPI handler](../projects/pre-call/browser_app.py) · [validator and frozen scorer](../projects/pre-call/service.py)

<a id="lesson-23-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A colleague asks a model to explain a call. Separate facts supplied by the record from sentences a generator could plausibly invent.

**Check your understanding.** How could a fluent statement about a call be unsupported by its record?

**Try it.** A generated explanation says the call has a 70% chance, but the verified response says 33%. Which figure should reach the user?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-23)

**You’re ready to continue when you can verify a generated explanation against the actual prediction response** on the closing exercise and explain how you checked your answer.

**Next unit.** [23.1 · Generative Modeling Foundations](01-generative-modeling-foundations/README.md#generative-modeling-foundations). There you will distinguish plausible generated examples from independent evidence of performance.

<!-- learning-navigation: start 23 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 1 of 19 in this chapter**
> 📍 Course step 384 of 579 · Current chapter overview 23
>
> **[Next → 23.1 Generative Modeling Foundations](01-generative-modeling-foundations/README.md#generative-modeling-foundations)**
>
> [← Previous · 22.7 Declare an exploration probability](../22-recommender-systems/07-advanced-topics-optional/README.md#declare-an-exploration-probability)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 23 bottom -->
