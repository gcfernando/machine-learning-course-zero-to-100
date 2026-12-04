<!-- node-id: 30.1.1; role: section -->
# Specify and Verify a Dataset Card
<!-- learning-navigation: start 30.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 30 · 3 of 22 in this chapter**
> 📍 Course step 467 of 579 · Current lesson 30.1.1
>
> **[Next → 30.2 Tabular Classification Datasets](../02-tabular-classification-datasets/README.md#tabular-classification-datasets)**
>
> [← Previous · 30.1 How to Use These Datasets](README.md#how-to-use-these-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-30-1-1)

<!-- learning-navigation: end 30.1.1 top -->

**Can someone identify the exact dataset you used?** A dataset card records provenance, version, rights, unit, target, schema, permitted use, missingness and split policy. A file digest detects byte changes within a version. Record the expected digest when acquiring a trusted snapshot.

![content = 'a,b' gives True.](../../assets/figures/30-practice-datasets/01-how-to-use-these-datasets/figures/30-1-1.png)

Follow the input into the calculation. The digest establishes byte identity. Verify licensing and source provenance separately.

From the course folder run `python 30-practice-datasets/01-how-to-use-these-datasets/examples/30-1-1.py`. [Open the script](examples/30-1-1.py).

```python
content = 'a,b'
from hashlib import sha256
print(sha256(content.encode()).digest()==sha256(b'a,b').digest())
```

Expected output

```text
True
```

<a id="quiz-30-1-1"></a>

## Practical quiz

> [!TIP]
> Change `content` to `'a,b '`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/30-1-1.md) · [Fresh retry](practice/30-1-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 30.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 30 · 3 of 22 in this chapter**
> 📍 Course step 467 of 579 · Current lesson 30.1.1
>
> **[Next → 30.2 Tabular Classification Datasets](../02-tabular-classification-datasets/README.md#tabular-classification-datasets)**
>
> [← Previous · 30.1 How to Use These Datasets](README.md#how-to-use-these-datasets)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-30) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-30-1-1)
> 🔎 [Open full-size figure](../../assets/figures/30-practice-datasets/01-how-to-use-these-datasets/figures/30-1-1.png)

<!-- learning-navigation: end 30.1.1 bottom -->
