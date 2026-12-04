<!-- node-id: 34.4.1; role: section -->
# Split Conformal Prediction
<!-- learning-navigation: start 34.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 11 of 13 in this chapter**
> 📍 Course step 527 of 579 · Current lesson 34.4.1
>
> **[Next → 34.4.2 Model-Based Approaches](02-model-based-approaches.md#model-based-approaches)**
>
> [← Previous · 34.4 Predictive Uncertainty Methods](README.md#predictive-uncertainty-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-4-1)

<!-- learning-navigation: end 34.4.1 top -->

**Which calibration residual supplies the finite-sample cutoff?** Four held-out absolute residuals are 1,2,2,4. Sort them and use the one-based rank ceil((n+1)(1-alpha)). When the rank exceeds n, a finite cutoff cannot provide the requested split-conformal construction. Keep the unbounded value in this case.

![alpha = 0.4 gives 2.](../../assets/figures/34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/figures/34-4-1.png)

Follow the input into the calculation. Under exchangeability the guarantee is marginal across the population, with no automatic guarantee for a particular input or subgroup.

From the course folder run `python 34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/examples/34-4-1.py`. [Open the script](examples/34-4-1.py).

```python
alpha = 0.4
import math
scores=[1,2,2,4]
rank=math.ceil((len(scores)+1)*(1-alpha))
print(scores[rank-1] if rank<=len(scores) else float('inf'))
```

Expected output

```text
2
```

<a id="quiz-34-4-1"></a>

## Practical quiz

> [!TIP]
> Change `alpha` to `0.2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-4-1.md) · [Fresh retry](practice/34-4-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 34.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 11 of 13 in this chapter**
> 📍 Course step 527 of 579 · Current lesson 34.4.1
>
> **[Next → 34.4.2 Model-Based Approaches](02-model-based-approaches.md#model-based-approaches)**
>
> [← Previous · 34.4 Predictive Uncertainty Methods](README.md#predictive-uncertainty-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-4-1)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/figures/34-4-1.png)

<!-- learning-navigation: end 34.4.1 bottom -->
