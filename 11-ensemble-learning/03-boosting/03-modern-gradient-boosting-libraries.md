<!-- node-id: 11.3.3; role: section -->
# Modern Gradient Boosting Libraries
<!-- learning-navigation: start 11.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 9 of 12 in this chapter**
> 📍 Course step 215 of 579 · Current lesson 11.3.3
>
> **[Next → 11.4 Stacking and Blending](../04-stacking-and-blending/README.md#stacking-and-blending)**
>
> [← Previous · 11.3.2 Gradient Boosting Machines (GBM)](02-gradient-boosting-machines-gbm.md#gradient-boosting-machines-gbm)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-11-3-3)

<!-- learning-navigation: end 11.3.3 top -->

**How does binning change split candidates?** Histogram gradient boosting first maps feature values to bins. In this example cut points 10 and 20 were frozen from training. A held-out value of 15 enters bin one, between the two edges. Fitting XGBoost, LightGBM, CatBoost or sklearn histogram trees still requires independent validation of early stopping and settings.

![weight = 15 gives 1.](../../assets/figures/11-ensemble-learning/03-boosting/figures/11-3-3.png)

Follow the input into the calculation. Binning replaces many potential split locations with a finite set and trades resolution for speed.

From the course folder run `python 11-ensemble-learning/03-boosting/examples/11-3-3.py`. [Open the script](examples/11-3-3.py).

```python
weight = 15
from bisect import bisect_right
print(bisect_right([10,20],weight))
```

Expected output

```text
1
```

<a id="quiz-11-3-3"></a>

## Practical quiz

> [!TIP]
> Change `weight` to `8`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/11-3-3.md) · [Fresh retry](practice/11-3-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 11.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 9 of 12 in this chapter**
> 📍 Course step 215 of 579 · Current lesson 11.3.3
>
> **[Next → 11.4 Stacking and Blending](../04-stacking-and-blending/README.md#stacking-and-blending)**
>
> [← Previous · 11.3.2 Gradient Boosting Machines (GBM)](02-gradient-boosting-machines-gbm.md#gradient-boosting-machines-gbm)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-11-3-3)
> 🔎 [Open full-size figure](../../assets/figures/11-ensemble-learning/03-boosting/figures/11-3-3.png)

<!-- learning-navigation: end 11.3.3 bottom -->
