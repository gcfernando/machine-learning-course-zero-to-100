<!-- node-id: 11.3.1; role: section -->
# AdaBoost
<!-- learning-navigation: start 11.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 7 of 12 in this chapter**
> 📍 Course step 213 of 579 · Current lesson 11.3.1
>
> **[Next → 11.3.2 Gradient Boosting Machines (GBM)](02-gradient-boosting-machines-gbm.md#gradient-boosting-machines-gbm)**
>
> [← Previous · 11.3 Boosting](README.md#boosting)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-11-3-1)

<!-- learning-navigation: end 11.3.1 top -->

**Why does AdaBoost revisit a miss?** Four equally weighted records total weight one. A weak classifier gets three correct. For binary AdaBoost its vote has weight half the log of the ratio of correct to incorrect weight. Increasing the fraction missed reduces its vote; at one half the vote becomes zero.

![miss_rate = 0.25 gives 0.549.](../../assets/figures/11-ensemble-learning/03-boosting/figures/11-3-1.png)

Follow the input into the calculation. The next fit gives relatively more influence to misclassified examples. A persistently mislabeled example can attract too much weight.

From the course folder run `python 11-ensemble-learning/03-boosting/examples/11-3-1.py`. [Open the script](examples/11-3-1.py).

```python
miss_rate = 0.25
from math import log
print(round(0.5*log((1-miss_rate)/miss_rate),3))
```

Expected output

```text
0.549
```

<a id="quiz-11-3-1"></a>

## Practical quiz

> [!TIP]
> Change `miss_rate` to `0.1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/11-3-1.md) · [Fresh retry](practice/11-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 11.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 7 of 12 in this chapter**
> 📍 Course step 213 of 579 · Current lesson 11.3.1
>
> **[Next → 11.3.2 Gradient Boosting Machines (GBM)](02-gradient-boosting-machines-gbm.md#gradient-boosting-machines-gbm)**
>
> [← Previous · 11.3 Boosting](README.md#boosting)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-11-3-1)
> 🔎 [Open full-size figure](../../assets/figures/11-ensemble-learning/03-boosting/figures/11-3-1.png)

<!-- learning-navigation: end 11.3.1 bottom -->
