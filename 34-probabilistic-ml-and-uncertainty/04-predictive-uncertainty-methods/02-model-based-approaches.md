<!-- node-id: 34.4.2; role: section -->
# Model-Based Approaches
<!-- learning-navigation: start 34.4.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 12 of 13 in this chapter**
> 📍 Course step 528 of 579 · Current lesson 34.4.2
>
> **[Next → 34.4.3 Return a Set of Plausible Classes](03-return-a-set-of-plausible-classes.md#return-a-set-of-plausible-classes)**
>
> [← Previous · 34.4.1 Split Conformal Prediction](01-split-conformal-prediction.md#split-conformal-prediction)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-4-2)

<!-- learning-navigation: end 34.4.2 top -->

**What does model disagreement measure?** Three plausible fits predict a mean for the same case. Their spread measures disagreement in this ensemble. Outcome noise can remain even when every member gives the same answer. Dropout samples vary masks; a Bayesian model averages over a posterior and variational methods approximate that posterior.

![members = [1, 2, 3] gives 0.667.](../../assets/figures/34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/figures/34-4-2.png)

Follow the input into the calculation. Check calibration under shift. An ensemble sharing the same blind spot can agree confidently on a poor prediction.

From the course folder run `python 34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/examples/34-4-2.py`. [Open the script](examples/34-4-2.py).

```python
members = [1, 2, 3]
from statistics import pvariance
print(round(pvariance(members),3))
```

Expected output

```text
0.667
```

<a id="quiz-34-4-2"></a>

## Practical quiz

> [!TIP]
> Change `members` to `[2, 2, 2]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-4-2.md) · [Fresh retry](practice/34-4-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 34.4.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 12 of 13 in this chapter**
> 📍 Course step 528 of 579 · Current lesson 34.4.2
>
> **[Next → 34.4.3 Return a Set of Plausible Classes](03-return-a-set-of-plausible-classes.md#return-a-set-of-plausible-classes)**
>
> [← Previous · 34.4.1 Split Conformal Prediction](01-split-conformal-prediction.md#split-conformal-prediction)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-4-2)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/figures/34-4-2.png)

<!-- learning-navigation: end 34.4.2 bottom -->
