<!-- node-id: 15.8; role: topic -->
# Offline vs. Online Evaluation
<!-- learning-navigation: start 15.8 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 21 of 22 in this chapter**
> 📍 Course step 296 of 579 · Current lesson 15.8
>
> **[Next → 15.8.1 Check Which Outcomes You Can Observe](01-check-which-outcomes-you-can-observe.md#check-which-outcomes-you-can-observe)**
>
> [← Previous · 15.7 Robustness and Reliability Testing](../07-robustness-and-reliability-testing/README.md#robustness-and-reliability-testing)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-8)

<!-- learning-navigation: end 15.8 top -->

**Why can an offline result disagree with a live result?** A shadow model writes predictions without affecting dispatch. An online trial assigns actions that can change observed outcomes. First verify exposure: among 100 assignments, how many actually received the intended experience?

![exposed = 98 gives 2.](../../assets/figures/15-model-evaluation-selection-and-comparison/08-offline-vs-online-evaluation/figures/15-8.png)

Follow the input into the calculation. A missing exposure is neither a failed prediction nor proof the treatment worked.

From the course folder run `python 15-model-evaluation-selection-and-comparison/08-offline-vs-online-evaluation/examples/15-8.py`. [Open the script](examples/15-8.py).

```python
exposed = 98
print(100-exposed)
```

Expected output

```text
2
```

<a id="quiz-15-8"></a>

## Practical quiz

> [!TIP]
> Change `exposed` to `75`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-8.md) · [Fresh retry](practice/15-8.md). Move on when you can justify your output on a new case.

- [15.8.1 Check Which Outcomes You Can Observe](01-check-which-outcomes-you-can-observe.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 15.8 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 21 of 22 in this chapter**
> 📍 Course step 296 of 579 · Current lesson 15.8
>
> **[Next → 15.8.1 Check Which Outcomes You Can Observe](01-check-which-outcomes-you-can-observe.md#check-which-outcomes-you-can-observe)**
>
> [← Previous · 15.7 Robustness and Reliability Testing](../07-robustness-and-reliability-testing/README.md#robustness-and-reliability-testing)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-8)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/08-offline-vs-online-evaluation/figures/15-8.png)

<!-- learning-navigation: end 15.8 bottom -->
