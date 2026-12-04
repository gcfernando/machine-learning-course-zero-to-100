<!-- node-id: 30.2.3; role: section -->
# Bank Marketing Dataset
<!-- learning-navigation: start 30.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 7 of 22 in this chapter**
> 📍 Course step 471 of 579 · Current lesson 30.2.3
>
> **[Next → 30.2.4 Heart Disease Dataset](04-heart-disease-dataset.md#heart-disease-dataset)**
>
> [← Previous · 30.2.2 UCI Adult Income Dataset](02-uci-adult-income-dataset.md#uci-adult-income-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-2-3)

<!-- learning-navigation: end 30.2.3 top -->

**Which field leaks the outcome of a call?** The UCI Bank Marketing duration field describes the call that has already occurred. A pre-call decision cannot use it. Identify the prediction cutoff and retain only features known by then. Use the linked local capstone for a full synthetic analogue with delayed labels.

![fields = ['prior_contacts', 'duration'] gives ['prior_contacts'].](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2-3.png)

Follow the input into the calculation. Column names in the synthetic teaching contract differ from UCI. Compare definitions and availability before transferring preprocessing.

From the course folder run `python 30-practice-datasets/02-tabular-classification-datasets/examples/30-2-3.py`. [Open the script](examples/30-2-3.py).

```python
fields = ['prior_contacts', 'duration']
print([f for f in fields if f in {'prior_contacts','channel'}])
```

Expected output

```text
['prior_contacts']
```

<a id="quiz-30-2-3"></a>

## Practical quiz

> [!TIP]
> Change `fields` to `['channel']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-2-3.md) · [Fresh retry](practice/30-2-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 30.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 7 of 22 in this chapter**
> 📍 Course step 471 of 579 · Current lesson 30.2.3
>
> **[Next → 30.2.4 Heart Disease Dataset](04-heart-disease-dataset.md#heart-disease-dataset)**
>
> [← Previous · 30.2.2 UCI Adult Income Dataset](02-uci-adult-income-dataset.md#uci-adult-income-dataset)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-2-3)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/02-tabular-classification-datasets/figures/30-2-3.png)

<!-- learning-navigation: end 30.2.3 bottom -->
