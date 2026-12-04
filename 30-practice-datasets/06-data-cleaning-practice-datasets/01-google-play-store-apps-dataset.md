<!-- node-id: 30.6.1; role: section -->
# Google Play Store Apps Dataset
<!-- learning-navigation: start 30.6.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 21 of 22 in this chapter**
> 📍 Course step 485 of 579 · Current lesson 30.6.1
>
> **[Next → 30.7 Additional Datasets by Domain](../07-additional-datasets-by-domain/README.md#additional-datasets-by-domain)**
>
> [← Previous · 30.6 Data Cleaning Practice Datasets](README.md#data-cleaning-practice-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-6-1)

<!-- learning-navigation: end 30.6.1 top -->

**What does a store's install count actually denote?** A Play Store-style install string such as 1,000+ specifies a lower bound. Keep that qualifier as a flag when converting the numeric part. Parse price currencies, app versions, review dates and missing size fields with separate contracts.

![installs = '1,000+' gives 1000 True.](../../assets/figures/30-practice-datasets/06-data-cleaning-practice-datasets/figures/30-6-1.png)

Follow the input into the calculation. The plus flag distinguishes a bucketed lower bound from an exact observed count. The toy parser assumes valid forms.

From the course folder run `python 30-practice-datasets/06-data-cleaning-practice-datasets/examples/30-6-1.py`. [Open the script](examples/30-6-1.py).

```python
installs = '1,000+'
print(int(installs.rstrip('+').replace(',','')),installs.endswith('+'))
```

Expected output

```text
1000 True
```

<a id="quiz-30-6-1"></a>

## Practical quiz

> [!TIP]
> Change `installs` to `'50+'`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-6-1.md) · [Fresh retry](practice/30-6-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 30.6.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 21 of 22 in this chapter**
> 📍 Course step 485 of 579 · Current lesson 30.6.1
>
> **[Next → 30.7 Additional Datasets by Domain](../07-additional-datasets-by-domain/README.md#additional-datasets-by-domain)**
>
> [← Previous · 30.6 Data Cleaning Practice Datasets](README.md#data-cleaning-practice-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-6-1)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/06-data-cleaning-practice-datasets/figures/30-6-1.png)

<!-- learning-navigation: end 30.6.1 bottom -->
