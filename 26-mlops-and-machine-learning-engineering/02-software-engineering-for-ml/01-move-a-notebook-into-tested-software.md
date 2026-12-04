<!-- node-id: 26.2.1; role: section -->
# Move a Notebook Into Tested Software
<!-- learning-navigation: start 26.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 26 · 4 of 11 in this chapter**
> 📍 Course step 426 of 579 · Current lesson 26.2.1
>
> **[Next → 26.3 Versioning and Reproducibility](../03-versioning-and-reproducibility/README.md#versioning-and-reproducibility)**
>
> [← Previous · 26.2 Software Engineering for ML](README.md#software-engineering-for-ml)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-26-2-1)

<!-- learning-navigation: end 26.2.1 top -->

**Can you extract a notebook cell into a tested function?** Move the unit conversion into a function whose input unit is explicit. Write a direct test at zero and the conversion boundary. Keep file access and user-interface details outside the transformation. A clean process should be able to call it without notebook state.

![centimetres = 100 gives 1.0.](../../assets/figures/26-mlops-and-machine-learning-engineering/02-software-engineering-for-ml/figures/26-2-1.png)

Follow the input into the calculation. The actual operations module validates the value and version before using this conversion.

From the course folder run `python 26-mlops-and-machine-learning-engineering/02-software-engineering-for-ml/examples/26-2-1.py`. [Open the script](examples/26-2-1.py).

```python
centimetres = 100
def to_metres(value):
    return value/100
assert to_metres(0)==0
print(to_metres(centimetres))
```

Expected output

```text
1.0
```

<a id="quiz-26-2-1"></a>

## Practical quiz

> [!TIP]
> Change `centimetres` to `0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/26-2-1.md) · [Fresh retry](practice/26-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 26.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 26 · 4 of 11 in this chapter**
> 📍 Course step 426 of 579 · Current lesson 26.2.1
>
> **[Next → 26.3 Versioning and Reproducibility](../03-versioning-and-reproducibility/README.md#versioning-and-reproducibility)**
>
> [← Previous · 26.2 Software Engineering for ML](README.md#software-engineering-for-ml)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-26) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-26-2-1)
> 🔎 [Open full-size figure](../../assets/figures/26-mlops-and-machine-learning-engineering/02-software-engineering-for-ml/figures/26-2-1.png)

<!-- learning-navigation: end 26.2.1 bottom -->
