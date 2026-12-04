<!-- node-id: 15.8.1; role: section -->
# Check Which Outcomes You Can Observe
<!-- learning-navigation: start 15.8.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 22 of 22 in this chapter**
> 📍 Course step 297 of 579 · Current lesson 15.8.1
>
> **[Next → 16 Interpretability and explainable AI](../../16-interpretability-and-explainable-ai-xai/README.md#interpretability-and-explainable-ai)**
>
> [← Previous · 15.8 Offline vs. Online Evaluation](README.md#offline-vs-online-evaluation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-8-1)

<!-- learning-navigation: end 15.8.1 top -->

**Who can ever receive an observed outcome?** Twenty applications yield three known, two pending and fifteen unobserved decisions. Resolve pending labels only when mature. The unobserved population can have different risk from the labeled group. An independently randomized audit can estimate missing outcomes if sampling and measurement assumptions hold.

![known = 3 gives 3 2 15.](../../assets/figures/15-model-evaluation-selection-and-comparison/08-offline-vs-online-evaluation/figures/15-8-1.png)

Follow the input into the calculation. Even when all five selected cases mature, fifteen others lack outcomes. The overall miss rate is still unidentified from this log.

From the course folder run `python 15-model-evaluation-selection-and-comparison/08-offline-vs-online-evaluation/examples/15-8-1.py`. [Open the script](examples/15-8-1.py).

```python
known = 3
pending=5-known
print(known,pending,15)
```

Expected output

```text
3 2 15
```

<a id="quiz-15-8-1"></a>

## Practical quiz

> [!TIP]
> Change `known` to `4`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-8-1.md) · [Fresh retry](practice/15-8-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 15.8.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 22 of 22 in this chapter**
> 📍 Course step 297 of 579 · Current lesson 15.8.1
>
> **[Next → 16 Interpretability and explainable AI](../../16-interpretability-and-explainable-ai-xai/README.md#interpretability-and-explainable-ai)**
>
> [← Previous · 15.8 Offline vs. Online Evaluation](README.md#offline-vs-online-evaluation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-8-1)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/08-offline-vs-online-evaluation/figures/15-8-1.png)

<!-- learning-navigation: end 15.8.1 bottom -->
