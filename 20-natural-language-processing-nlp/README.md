<!-- node-id: 20; role: chapter -->
# Natural language processing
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
