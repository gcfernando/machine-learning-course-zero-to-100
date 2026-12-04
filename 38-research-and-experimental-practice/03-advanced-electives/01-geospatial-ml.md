<!-- node-id: 38.3.1; role: section -->
# Geospatial ML
<!-- learning-navigation: start 38.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 38 · 7 of 9 in this chapter**
> 📍 Course step 555 of 579 · Current lesson 38.3.1
>
> **[Next → 38.3.2 Scientific ML](02-scientific-ml.md#scientific-ml)**
>
> [← Previous · 38.3 Advanced Electives](README.md#advanced-electives)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-38-3-1)

<!-- learning-navigation: end 38.3.1 top -->

**How far is an unobserved location from the training region?** Use metres in a local projected coordinate system. Training sensors lie on an east-west line at 0 and 1000 metres. Measure the nearest distance for a test site. A large gap warns that the prediction extrapolates across space. Latitude and longitude require an appropriate distance calculation.

![test_m = 200 gives 200 metres.](../../assets/figures/38-research-and-experimental-practice/03-advanced-electives/figures/38-3-1.png)

Follow the input into the calculation. Check coordinates and units before a nearest-neighbor spatial join. Use blocked validation to estimate error for a new region.

From the course folder run `python 38-research-and-experimental-practice/03-advanced-electives/examples/38-3-1.py`. [Open the script](examples/38-3-1.py).

```python
test_m = 200
print(min(abs(test_m-train) for train in [0,1000]),'metres')
```

Expected output

```text
200 metres
```

<a id="quiz-38-3-1"></a>

## Practical quiz

> [!TIP]
> Change `test_m` to `1000`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/38-3-1.md) · [Fresh retry](practice/38-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 38.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 38 · 7 of 9 in this chapter**
> 📍 Course step 555 of 579 · Current lesson 38.3.1
>
> **[Next → 38.3.2 Scientific ML](02-scientific-ml.md#scientific-ml)**
>
> [← Previous · 38.3 Advanced Electives](README.md#advanced-electives)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-38-3-1)
> 🔎 [Open full-size figure](../../assets/figures/38-research-and-experimental-practice/03-advanced-electives/figures/38-3-1.png)

<!-- learning-navigation: end 38.3.1 bottom -->
