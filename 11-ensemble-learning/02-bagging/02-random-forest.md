<!-- node-id: 11.2.2; role: section -->
# Random Forest
<!-- learning-navigation: start 11.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 5 of 12 in this chapter**
> 📍 Course step 211 of 579 · Current lesson 11.2.2
>
> **[Next → 11.3 Boosting](../03-boosting/README.md#boosting)**
>
> [← Previous · 11.2.1 Bootstrap Aggregating](01-bootstrap-aggregating.md#bootstrap-aggregating)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-11-2-2)

<!-- learning-navigation: end 11.2.2 top -->

**How do forest leaf probabilities combine?** Trees use bootstrap samples and randomly selected candidate features at splits. At a new shipment one tree's leaf has one late case out of four, another three out of four. Averaging the two leaf probabilities gives the forest prediction; correlated trees can remain overconfident.

![leaf_counts = [1, 3] gives 0.5.](../../assets/figures/11-ensemble-learning/02-bagging/figures/11-2-2.png)

Follow the input into the calculation. Each count has its own four-case denominator. Check calibration separately on held-out records.

From the course folder run `python 11-ensemble-learning/02-bagging/examples/11-2-2.py`. [Open the script](examples/11-2-2.py).

```python
leaf_counts = [1, 3]
from statistics import mean
print(mean(x/4 for x in leaf_counts))
```

Expected output

```text
0.5
```

<a id="quiz-11-2-2"></a>

## Practical quiz

> [!TIP]
> Change `leaf_counts` to `[0, 2]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/11-2-2.md) · [Fresh retry](practice/11-2-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 11.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 5 of 12 in this chapter**
> 📍 Course step 211 of 579 · Current lesson 11.2.2
>
> **[Next → 11.3 Boosting](../03-boosting/README.md#boosting)**
>
> [← Previous · 11.2.1 Bootstrap Aggregating](01-bootstrap-aggregating.md#bootstrap-aggregating)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-11-2-2)
> 🔎 [Open full-size figure](../../assets/figures/11-ensemble-learning/02-bagging/figures/11-2-2.png)

<!-- learning-navigation: end 11.2.2 bottom -->
