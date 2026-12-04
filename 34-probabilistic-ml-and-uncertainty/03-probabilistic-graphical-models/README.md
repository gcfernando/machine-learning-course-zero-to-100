<!-- node-id: 34.3; role: topic -->
# Probabilistic Graphical Models
<!-- learning-navigation: start 34.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 8 of 13 in this chapter**
> 📍 Course step 524 of 579 · Current lesson 34.3
>
> **[Next → 34.3.1 Factorization and Inference](01-factorization-and-inference.md#factorization-and-inference)**
>
> [← Previous · 34.2.3 Share Information Across Groups With Partial Pooling](../02-probabilistic-regression/03-share-information-across-groups-with-partial-pooling.md#share-information-across-groups-with-partial-pooling)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-3)

<!-- learning-navigation: end 34.3 top -->

**What does a probability graph let us reuse?** A directed graph factors a joint distribution into a probability for each variable conditional on its parents. Here a machine is hot with probability 0.2 and emits an alert with probability 0.9 when hot. Multiply to get the joint probability. An undirected model instead normalizes a product of compatibility factors.

![hot = 0.2 gives 0.18.](../../assets/figures/34-probabilistic-ml-and-uncertainty/03-probabilistic-graphical-models/figures/34-3.png)

Follow the input into the calculation. This joint event requires both heat and an alert. A predictive graph needs extra assumptions to support an intervention.

From the course folder run `python 34-probabilistic-ml-and-uncertainty/03-probabilistic-graphical-models/examples/34-3.py`. [Open the script](examples/34-3.py).

```python
hot = 0.2
print(round(hot*0.9,3))
```

Expected output

```text
0.18
```

<a id="quiz-34-3"></a>

## Practical quiz

> [!TIP]
> Change `hot` to `0.5`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-3.md) · [Fresh retry](practice/34-3.md). Move on when you can justify your output on a new case.

- [34.3.1 Factorization and Inference](01-factorization-and-inference.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 34.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 8 of 13 in this chapter**
> 📍 Course step 524 of 579 · Current lesson 34.3
>
> **[Next → 34.3.1 Factorization and Inference](01-factorization-and-inference.md#factorization-and-inference)**
>
> [← Previous · 34.2.3 Share Information Across Groups With Partial Pooling](../02-probabilistic-regression/03-share-information-across-groups-with-partial-pooling.md#share-information-across-groups-with-partial-pooling)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-3)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/03-probabilistic-graphical-models/figures/34-3.png)

<!-- learning-navigation: end 34.3 bottom -->
