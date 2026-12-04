<!-- node-id: 23.2; role: topic -->
# Large Language Models (LLMs)

**By the end of this unit, you can identify when a generated answer requires current application data.**

<link rel="stylesheet" href="../../assets/lesson-pages.css">

**Learning map.** [23 Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) → 23.2 Large Language Models (LLMs)

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 23.2.1 | Section | [Architecture and Pre-Training](01-architecture-and-pre-training.md#architecture-and-pre-training) |
| 23.2.2 | Section | [Post-Training and Alignment](02-post-training-and-alignment.md#post-training-and-alignment) |
| 23.2.3 | Section | [Inference and Decoding](03-inference-and-decoding.md#inference-and-decoding) |

**Build on the parent lesson.** [23 · Generative AI and Foundation Models](../README.md#generative-ai-and-foundation-models) introduces how to verify a generated explanation against the actual prediction response.

**Before you start.** A generator produces a possible output, such as a sentence. A verified response records the result actually returned for a call. [Revisit 20 · Natural Language Processing (NLP)](../../20-natural-language-processing-nlp/README.md#natural-language-processing).

<!-- unit-reading-map -->

**In this unit**

[1. Large Language Models (LLMs)](#lesson-23-2-part-1) · [2. Work it out · Identify when a generated answer requires current application data](#lesson-23-2-part-2) · [3. Model and app · What input is missing for language-model pretraining on conversations?](#lesson-23-2-part-3) · [Practice and answers](#lesson-23-2-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 23.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 3 of 19 in this chapter**
> 📍 Course step 386 of 579 · Current lesson 23.2
>
> **[Next → 23.2.1 Architecture and Pre-Training](01-architecture-and-pre-training.md#architecture-and-pre-training)**
>
> [← Previous · 23.1 Generative Modeling Foundations](../01-generative-modeling-foundations/README.md#generative-modeling-foundations)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-2)

<!-- learning-navigation: end 23.2 top -->

</details>

<a id="lesson-23-2-part-1"></a>

<p class="lesson-band"><strong>Topic 23.2 / Steps 1–3 · Large Language Models (LLMs)</strong></p>

<a id="lesson-23-2-step-1"></a>

## 1. Introduction: build intuition

A word such as email does not encode which model version is loaded. Why count tokens instead of words?

A language model needs tokens and a vocabulary.

<a id="lesson-23-2-step-2"></a>

## 2. What it is and why it matters

A tiny vocabulary splits packing into pack and ing. The two pieces occupy separate positions. Real language models use a tokenizer with a fixed vocabulary and a mapping from token IDs to vectors. Character lengths and token lengths need not agree.

**In the shared project.** A generative model produces new outputs from patterns learned in data. Grounding means checking a statement against a source that supports it. A language model works on sequences of text pieces called tokens.

<a id="lesson-23-2-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use generation to express or explore information. For a live score, action or version, consult the specific verified record.

Use a language model to interpret or generate text and a trusted scorer for release-specific numeric outputs.

<a id="lesson-23-2-part-2"></a>

<p class="lesson-band"><strong>Topic 23.2 / Steps 4–5 · Work it out · Identify when a generated answer requires current application data</strong></p>

<a id="lesson-23-2-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

**Miniature example.**

![pieces = ['pack', 'ing'] gives 2.](../../assets/figures/23-generative-ai-and-foundation-models/02-large-language-models-llms/figures/23-2.png)

Follow the input into the calculation. The supplied pieces already represent tokenizer output. Do not infer the size of a real model's context from a word count.

<a id="lesson-23-2-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A word such as email does not encode which model version is loaded. Use this case to identify when a generated answer requires current application data.

**Worked reasoning.** Read the actual response or approved model record before naming that version.

<details markdown="1"><summary>Compare with the recorded program output</summary>

**Follow the worked program for 23.2.** Read each named value immediately after its assignment in the complete Python example. Line numbers start at the first line of that code block. Arrays and tuples appear as lists. Decimal measurements are rounded to six significant digits in the named rows.

| Place in the worked program | Value from the executed example |
|---|---|
| Line 1 · <code>pieces</code> | <code>[&#x27;pack&#x27;, &#x27;ing&#x27;]</code> |
| Terminal · final line | <code>2</code> |

</details>

**Run the miniature calculation.**

From the course folder run `python 23-generative-ai-and-foundation-models/02-large-language-models-llms/examples/23-2.py`. [Open the script](examples/23-2.py).

```python
pieces = ['pack', 'ing']
print(len(pieces))
```

Expected output

```text
2
```

**Tokenizers.** A tokenizer turns text into a sequence of IDs. A toy word tokenizer might map “red box” to [4,7]. A subword tokenizer may split an unfamiliar spelling into several IDs, changing the usable context length.

**Vocabularies.** A vocabulary assigns a stable ID to each allowed token. Reordering it after training makes the same integer refer to a different embedding. Store the tokenizer and weights as a compatible pair.

<details markdown="1"><summary>Shared project comparison · metadata</summary>

**Hand check on the call records.** Count the model inputs available before the call: one earlier-contact count and one channel name. The target, duration and IDs are excluded. Compare these observed types with those required by the worked technique.

From the course folder run `python projects/pre-call/course_cases.py metadata`. The command reads the shared CSV, prepares the accepted training rows and executes the calculation. [complete Python experiment (metadata)](../../projects/pre-call/course_cases.py)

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

</details>

<a id="lesson-23-2-part-3"></a>

<p class="lesson-band"><strong>Topic 23.2 / Steps 6–7 · Model and app · What input is missing for language-model pretraining on conversations?</strong></p>

<a id="lesson-23-2-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

A language model needs tokens and a vocabulary. The call file supplies typed fields and offers no corpus of customer speech.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../../projects/pre-call/evaluate.py) · [saved preprocessing and model](../../projects/pre-call/evidence/approved-model.json)

<a id="lesson-23-2-step-7"></a>

## 7. Show the complete client-application-to-model flow

The call file supplies typed fields and offers no corpus of customer speech.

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

The client displays **33.0%** and the contact decision. A negative count sent directly returns HTTP 400. If the service is unreachable, the form clears the old estimate. This is a local learning demo using fictional customers. [request/response diagram and complete HTTP example](../../projects/pre-call/lesson.md#one-request-from-start-to-finish) · [HTML and JavaScript form](../../projects/pre-call/index.html) · [FastAPI handler](../../projects/pre-call/browser_app.py) · [validator and frozen scorer](../../projects/pre-call/service.py)

<a id="quiz-23-2"></a>

**Further practice.** This separate assessed quiz extends the example. The closing “Try it” exercise checks this unit’s stated goal.

## Practical quiz

> [!TIP]
> Change `pieces` to `['box']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-2.md) · [Fresh retry](practice/23-2.md). Move on when you can justify your output on a new case.

- [23.2.1 Architecture and Pre-Training](01-architecture-and-pre-training.md)
- [23.2.2 Post-Training and Alignment](02-post-training-and-alignment.md)
- [23.2.3 Inference and Decoding](03-inference-and-decoding.md)

[Chapter](../README.md) · [Home](../../README.md)

<a id="lesson-23-2-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A language model needs tokens and a vocabulary. The call file supplies typed fields and offers no corpus of customer speech.

**Check your understanding.** What input is missing for language-model pretraining on conversations?

**Try it.** Can a language model answer the live model version reliably from the word “email” alone?

[Check the worked solutions after your attempt](../shared-project-answers.md#answer-23-2)

**You’re ready to continue when you can identify when a generated answer requires current application data** on the closing exercise and explain how you checked your answer.

**Next unit.** [23.2.1 · Architecture and Pre-Training](01-architecture-and-pre-training.md#architecture-and-pre-training). There you will construct the target for one next-token prediction.

<!-- learning-navigation: start 23.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 3 of 19 in this chapter**
> 📍 Course step 386 of 579 · Current lesson 23.2
>
> **[Next → 23.2.1 Architecture and Pre-Training](01-architecture-and-pre-training.md#architecture-and-pre-training)**
>
> [← Previous · 23.1 Generative Modeling Foundations](../01-generative-modeling-foundations/README.md#generative-modeling-foundations)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-2)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/02-large-language-models-llms/figures/23-2.png)

<!-- learning-navigation: end 23.2 bottom -->
