<!-- node-id: 38.3.2; role: section -->
# Scientific ML
<!-- learning-navigation: start 38.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 38 · 8 of 9 in this chapter**
> 📍 Course step 556 of 579 · Current lesson 38.3.2
>
> **[Next → 38.3.3 Neuro-Symbolic ML](03-neuro-symbolic-ml.md#neuro-symbolic-ml)**
>
> [← Previous · 38.3.1 Geospatial ML](01-geospatial-ml.md#geospatial-ml)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-38-3-2)

<!-- learning-navigation: end 38.3.2 top -->

**Does a low equation residual certify accurate boundaries?** A steady one-dimensional conductor with constant conductivity and zero source satisfies a zero second difference on a uniform grid. A constant prediction has zero residual everywhere inside but can still violate both endpoint temperatures. Check the boundary error independently.

![temperatures = [5, 5, 5] gives residual 0 boundary error 10.](../../assets/figures/38-research-and-experimental-practice/03-advanced-electives/figures/38-3-2.png)

Follow the input into the calculation. A physics-informed loss weights data error, equation residuals and boundary conditions. Inspect the components individually.

From the course folder run `python 38-research-and-experimental-practice/03-advanced-electives/examples/38-3-2.py`. [Open the script](examples/38-3-2.py).

```python
temperatures = [5, 5, 5]
a,b,c=temperatures
print('residual',a-2*b+c,'boundary error',abs(a)+abs(c-10))
```

Expected output

```text
residual 0 boundary error 10
```

<a id="quiz-38-3-2"></a>

## Practical quiz

> [!TIP]
> Change `temperatures` to `[0, 5, 10]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/38-3-2.md) · [Fresh retry](practice/38-3-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 38.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 38 · 8 of 9 in this chapter**
> 📍 Course step 556 of 579 · Current lesson 38.3.2
>
> **[Next → 38.3.3 Neuro-Symbolic ML](03-neuro-symbolic-ml.md#neuro-symbolic-ml)**
>
> [← Previous · 38.3.1 Geospatial ML](01-geospatial-ml.md#geospatial-ml)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-38-3-2)
> 🔎 [Open full-size figure](../../assets/figures/38-research-and-experimental-practice/03-advanced-electives/figures/38-3-2.png)

<!-- learning-navigation: end 38.3.2 bottom -->
