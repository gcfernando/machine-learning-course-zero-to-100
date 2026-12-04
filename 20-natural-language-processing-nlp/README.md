<!-- node-id: 20; role: chapter -->
# Natural language processing

**By the end of this unit, you can identify the text and target needed for a genuine language task.**

<link rel="stylesheet" href="../assets/lesson-pages.css">

**Numbered learning map**

| Unit | Level | What you will learn |
|---|---|---|
| 20.1 | Topic | [Preserve text meaning before normalizing it](01-text-preprocessing/README.md#preserve-text-meaning-before-normalizing-it) |
| 20.2 | Topic | [Fit a vocabulary on training documents](02-text-representation/README.md#fit-a-vocabulary-on-training-documents) |
| 20.3 | Topic | [Build a classical text baseline before adding scale](03-classical-methods/README.md#build-a-classical-text-baseline-before-adding-scale) |
| 20.4 | Topic | [Trace attention with and without a future mask](04-neural-and-transformer-nlp/README.md#trace-attention-with-and-without-a-future-mask) |
| 20.5 | Topic | [Specify the output contract of a language task](05-core-tasks/README.md#specify-the-output-contract-of-a-language-task) |
| 20.6 | Topic | [Score complete entity spans separately from tokens](06-evaluation/README.md#score-complete-entity-spans-separately-from-tokens) |
| 20.7 | Topic | [Inspect the sampling contract before a speech model](07-speech-and-audio/README.md#inspect-the-sampling-contract-before-a-speech-model) |
| 20.8 | Topic | [Choose a library by its task and artifact contract](08-libraries/README.md#choose-a-library-by-its-task-and-artifact-contract) |

[Companion files, figures and worked solutions](../docs/companion-files/20.md)

**Reading the evidence.** Observed rows come from the shared synthetic dataset. Manual examples show the arithmetic. Executed results come from running the program. Probes are constructed inputs for testing a boundary.

**Before you start.** A document is one text example. A token is one piece a language program reads. In the shared call table, email is a category name rather than a message. [Revisit 6.2.1 · Statistical Data Types](../06-exploratory-data-analysis-eda/02-understanding-data-types/01-statistical-data-types.md#choose-a-plot-that-matches-the-kind-of-value).

<!-- unit-reading-map -->

**In this unit**

[1. Natural language processing](#lesson-20-part-1) · [2. Work it out · Identify the text and target needed for a genuine language task](#lesson-20-part-2) · [3. Model and app · Why does the phone label fail as an input for speech transcription?](#lesson-20-part-3) · [Practice and answers](#lesson-20-practice)

<!-- end-unit-reading-map -->

<details markdown="1" class="course-navigation"><summary>Previous lesson, next lesson and course index</summary>

<!-- learning-navigation: start 20 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 20 · 1 of 10 in this chapter**
> 📍 Course step 351 of 579 · Current chapter overview 20
>
> **[Next → 20.1 Preserve text meaning before normalizing it](01-text-preprocessing/README.md#preserve-text-meaning-before-normalizing-it)**
>
> [← Previous · 19.7 Tools](../19-time-series-analysis-and-forecasting/07-tools/README.md#tools)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 20 top -->

</details>

<a id="lesson-20-part-1"></a>

<p class="lesson-band"><strong>Chapter 20 / Steps 1–3 · Natural language processing</strong></p>

<a id="lesson-20-step-1"></a>

## 1. Introduction: build intuition

The call table says phone. A reader asks what the customer said. The difference between a category and a transcript matters immediately.

Does a channel value of email give a language model an email message to read?

<a id="lesson-20-step-2"></a>

## 2. What it is and why it matters

Natural language processing works with human language. A document is one text example; a token is a piece of it used by a program. Token identity, order and the original text may all matter.

**Chapter guide and learning sequence**

> [!NOTE]
> How does text become an input, a prediction and a defensible evaluation? This specialization covers normalization/tokenization, fitted representations, classical baselines, attention contracts, language-task outputs, exact span evaluation, document/language slices and an audio bridge. Examples are small CPU programs with local synthetic text and no mandatory pretrained-model download.

Complete Chapter 8 pipelines and the relevant supervised learning/evaluation lessons first. Use Chapter 18.5 attention before advanced Transformer applications. Keep source documents/groups disjoint, preserve raw text for character offsets, fit vocabulary/IDF on training documents and match tokenizer/checkpoint conventions when moving to a pretrained model. Read the source record for bounded methods and deeper model applications.

- [20.1 ? Preserve text meaning before normalizing it](01-text-preprocessing/README.md)
- [20.2 ? Fit a vocabulary on training documents](02-text-representation/README.md)
- [20.3 ? Build a classical text baseline before adding scale](03-classical-methods/README.md)
- [20.4 ? Trace attention with and without a future mask](04-neural-and-transformer-nlp/README.md)
- [20.5 ? Specify the output contract of a language task](05-core-tasks/README.md)
- [20.6 ? Score complete entity spans separately from tokens](06-evaluation/README.md)
- [20.7 ? Inspect the sampling contract before a speech model](07-speech-and-audio/README.md)
- [20.8 ? Choose a library by its task and artifact contract](08-libraries/README.md)

## Chapter checkpoint

Take a tiny text task and state its output contract. Preserve original text and split source documents before fitting a vocabulary. Train the classical baseline, inspect a negation and an unseen token, and explain what the results do not establish. For NER, report exact span/type scores and a token diagnostic separately. Record per-language and length denominators. For a Transformer, show its future mask and tokenizer/label alignment requirements before downloading or training a larger model.

Use the fresh retries in 20.1, 20.2 and 20.6 if character representation, unseen words or metric denominators are difficult. A complete report identifies the source/checkpoint versions, permitted data, observed output and task limits. Continue when you can reproduce and interpret a fresh case independently.

[Continue to computer vision](../21-computer-vision-cv/README.md) · [Home](../README.md) · [All chapters](../docs/chapters.md) · [Sources](sources.md) · [Review evidence](evidence/review.md)

<a id="lesson-20-step-3"></a>

## 3. When and where to use it

**Choose the situation.** Use a text method on actual language observations. When only channel and count are available, the tabular model is the appropriate comparison.

Use language methods when the observation includes permitted text and the target depends on its meaning.

A phone channel is a short category name.

Use the worked miniature below when you need the technique's original input type. In the shared application, first check whether the required measurements exist.

<a id="lesson-20-part-2"></a>

<p class="lesson-band"><strong>Chapter 20 / Steps 4–5 · Work it out · Identify the text and target needed for a genuine language task</strong></p>

<a id="lesson-20-step-4"></a>

## 4. Show the problem using the messy dataset

**Observed rows.** Each row records a synthetic contact opportunity. A blank count means that the earlier contact history was unrecorded. [data dictionary and generation rule](../projects/pre-call/lesson.md#where-the-records-came-from)

| Call ID | Earlier contacts (count) | Planned channel | Subscribed in 7 days (1 = yes) |
|---|---|---|---|
| call-0-01-0 | 1 | email | 0 |
| call-0-01-1 | 1 | email | 1 |

The CSV stores identifiers, timestamps, two input features and eventual outcomes. A channel named phone supplies no audio recording.

<a id="lesson-20-step-5"></a>

## 5. Show how to fix or correctly handle the problem

**Try this before running code.** A field reading email names a channel. Use this case to identify the text and target needed for a genuine language task.

**Worked reasoning.** It contains no subject or message body. To classify a message, obtain the text and a reference label for that message.

**Work it through on paper.** It supplies one category name. There is no message body in that field. Use the chapter’s labeled text miniature for token counts and keep raw text out of the subscription request.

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

<a id="lesson-20-part-3"></a>

<p class="lesson-band"><strong>Chapter 20 / Steps 6–7 · Model and app · Why does the phone label fail as an input for speech transcription?</strong></p>

<a id="lesson-20-step-6"></a>

## 6. Show how to apply the concept to a model

A model can use only measurements available under its prediction contract. Compare proposed inputs with the actual fields before attempting a new fit. Keep missing modalities out of the service.

A phone channel is a short category name. Check whether any actual message text exists before proposing language analysis.

Check the boundary by comparing the last training label (January 27) with the first calibration opportunity (February 5). Only the earlier cohort selects the base coefficients. No later event supplies a replacement value or an additional input column.

The saved classifier estimates subscription within seven days. The four successive customer groups supply fitting, calibration, cutoff selection and final evaluation. See the shared procedure for the worked probability-error calculation. [training and final evaluation](../projects/pre-call/evaluate.py) · [saved preprocessing and model](../projects/pre-call/evidence/approved-model.json)

<a id="lesson-20-step-7"></a>

## 7. Show the complete client-application-to-model flow

Check whether any actual message text exists before proposing language analysis.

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

<a id="lesson-20-practice"></a>

<p class="pause-heading"><strong>Pause and try</strong></p>

**Recap.** A phone channel is a short category name. Check whether any actual message text exists before proposing language analysis.

**Check your understanding.** Why does the phone label fail as an input for speech transcription?

**Try it.** The CSV stores email as a channel. What extra observation would make classification of email text possible?

[Check the worked solutions after your attempt](shared-project-answers.md#answer-20)

**You’re ready to continue when you can identify the text and target needed for a genuine language task** on the closing exercise and explain how you checked your answer.

**Next unit.** [20.1 · Text Preprocessing](01-text-preprocessing/README.md#preserve-text-meaning-before-normalizing-it). There you will check whether a text-cleaning choice preserves meaning.

<!-- learning-navigation: start 20 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 20 · 1 of 10 in this chapter**
> 📍 Course step 351 of 579 · Current chapter overview 20
>
> **[Next → 20.1 Preserve text meaning before normalizing it](01-text-preprocessing/README.md#preserve-text-meaning-before-normalizing-it)**
>
> [← Previous · 19.7 Tools](../19-time-series-analysis-and-forecasting/07-tools/README.md#tools)
>
> 📚 [Course index · 00–40](../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../docs/beginner-route.md)

<!-- learning-navigation: end 20 bottom -->
