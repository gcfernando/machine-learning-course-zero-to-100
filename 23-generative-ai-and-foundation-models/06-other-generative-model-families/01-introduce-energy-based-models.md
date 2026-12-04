<!-- node-id: 23.6.1; role: section -->
# Introduce Energy-Based Models
<!-- learning-navigation: start 23.6.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 23 · 17 of 19 in this chapter**
> 📍 Course step 400 of 579 · Current lesson 23.6.1
>
> **[Next → 23.7 LLM Engineering and Operations (LLMOps)](../07-llm-engineering-and-operations-llmops/README.md#llm-engineering-and-operations-llmops)**
>
> [← Previous · 23.6 Other Generative Model Families](README.md#other-generative-model-families)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-23-6-1)

<!-- learning-navigation: end 23.6.1 top -->

**Which state does an energy model favor?** In a two-state energy model, probabilities are proportional to exp(−energy). State A has energy zero. A larger energy for B lowers its probability. Divide its weight by the sum of both weights to normalize.

![energy_b = 0 gives 0.5.](../../assets/figures/23-generative-ai-and-foundation-models/06-other-generative-model-families/figures/23-6-1.png)

Follow the input into the calculation. A relative energy difference matters; adding the same constant to both energies leaves probabilities unchanged.

From the course folder run `python 23-generative-ai-and-foundation-models/06-other-generative-model-families/examples/23-6-1.py`. [Open the script](examples/23-6-1.py).

```python
energy_b = 0
from math import exp
w=exp(-energy_b)
print(round(w/(1+w),3))
```

Expected output

```text
0.5
```

<a id="quiz-23-6-1"></a>

## Practical quiz

> [!TIP]
> Change `energy_b` to `1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/23-6-1.md) · [Fresh retry](practice/23-6-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 23.6.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 23 · 17 of 19 in this chapter**
> 📍 Course step 400 of 579 · Current lesson 23.6.1
>
> **[Next → 23.7 LLM Engineering and Operations (LLMOps)](../07-llm-engineering-and-operations-llmops/README.md#llm-engineering-and-operations-llmops)**
>
> [← Previous · 23.6 Other Generative Model Families](README.md#other-generative-model-families)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-23) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-23-6-1)
> 🔎 [Open full-size figure](../../assets/figures/23-generative-ai-and-foundation-models/06-other-generative-model-families/figures/23-6-1.png)

<!-- learning-navigation: end 23.6.1 bottom -->
