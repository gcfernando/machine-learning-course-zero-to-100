<!-- node-id: 23.7; role: topic -->
# LLM Engineering and Operations (LLMOps)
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

**How much work can caching avoid?** A service handles four identical-length requests. Reusing an approved response saves one model call only when the model version, context, permissions and decoding settings match. For two valid hits, two model calls remain.

![hits = 2 gives 2.](../../assets/figures/23-generative-ai-and-foundation-models/07-llm-engineering-and-operations-llmops/figures/23-7.png)

Follow the input into the calculation. Measure time to first token, total latency, cost and quality together. Batching may improve throughput while increasing wait time.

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

<a id="quiz-23-7"></a>

## Practical quiz

> [!TIP]
> Change `hits` to `0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-7.md) · [Fresh retry](practice/23-7.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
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
