<!-- node-id: 30.7; role: topic -->
# Additional Datasets by Domain
<!-- learning-navigation: start 30.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 22 of 22 in this chapter**
> 📍 Course step 486 of 579 · Current lesson 30.7
>
> **[Next → 31 Practical Projects and Real-World Applications](../../31-practical-projects-and-real-world-applications/README.md#practical-projects-and-real-world-applications)**
>
> [← Previous · 30.6.1 Google Play Store Apps Dataset](../06-data-cleaning-practice-datasets/01-google-play-store-apps-dataset.md#google-play-store-apps-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-7)

<!-- learning-navigation: end 30.7 top -->

**Which grouping unit matters in a new domain?** For speech keep speakers disjoint when evaluating on new speakers. For forecasting order events by time. For retrieval, group repeated versions of a query if deployment requires unseen intents. Select the split that represents the intended prediction unit.

![domain = 'speech' gives speaker.](../../assets/figures/30-practice-datasets/07-additional-datasets-by-domain/figures/30-7.png)

Follow the input into the calculation. Explain what information can recur across partitions in the real application and design the evaluation around that boundary.

From the course folder run `python 30-practice-datasets/07-additional-datasets-by-domain/examples/30-7.py`. [Open the script](examples/30-7.py).

```python
domain = 'speech'
print({'speech':'speaker','forecast':'time','retrieval':'query family'}[domain])
```

Expected output

```text
speaker
```

<a id="quiz-30-7"></a>

## Practical quiz

> [!TIP]
> Change `domain` to `'forecast'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-7.md) · [Fresh retry](practice/30-7.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 30.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 22 of 22 in this chapter**
> 📍 Course step 486 of 579 · Current lesson 30.7
>
> **[Next → 31 Practical Projects and Real-World Applications](../../31-practical-projects-and-real-world-applications/README.md#practical-projects-and-real-world-applications)**
>
> [← Previous · 30.6.1 Google Play Store Apps Dataset](../06-data-cleaning-practice-datasets/01-google-play-store-apps-dataset.md#google-play-store-apps-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-7)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/07-additional-datasets-by-domain/figures/30-7.png)

<!-- learning-navigation: end 30.7 bottom -->
