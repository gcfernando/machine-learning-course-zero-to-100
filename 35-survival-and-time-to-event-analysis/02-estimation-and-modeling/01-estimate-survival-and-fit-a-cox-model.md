<!-- node-id: 35.2.1; role: section -->
# Estimate Survival and Fit a Cox Model
<!-- learning-navigation: start 35.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 35 · 5 of 7 in this chapter**
> 📍 Course step 534 of 579 · Current lesson 35.2.1
>
> **[Next → 35.3 Evaluation Under Censoring](../03-evaluation-under-censoring/README.md#evaluation-under-censoring)**
>
> [← Previous · 35.2 Estimation and Modeling](README.md#estimation-and-modeling)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-35-2-1)

<!-- learning-navigation: end 35.2.1 top -->

**How does a Cox coefficient change relative hazard?** For a binary maintenance indicator x, a Cox model uses h(t|x)=h0(t) exp(beta*x). The partial likelihood compares each failing unit with the contemporaneous risk set, allowing estimation without a specified baseline hazard. A coefficient can describe an association without establishing a treatment effect.

![beta = 0.693147 gives 2.0.](../../assets/figures/35-survival-and-time-to-event-analysis/02-estimation-and-modeling/figures/35-2-1.png)

Follow the input into the calculation. A twofold hazard is an instantaneous rate ratio. It does not imply twice the probability of failure by day five. Fit a coefficient in the chapter lab.

From the course folder run `python 35-survival-and-time-to-event-analysis/02-estimation-and-modeling/examples/35-2-1.py`. [Open the script](examples/35-2-1.py).

```python
beta = 0.693147
import math
print(round(math.exp(beta),2))
```

Expected output

```text
2.0
```

<a id="quiz-35-2-1"></a>

## Practical quiz

> [!TIP]
> Change `beta` to `-0.693147`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/35-2-1.md) · [Fresh retry](practice/35-2-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 35.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 35 · 5 of 7 in this chapter**
> 📍 Course step 534 of 579 · Current lesson 35.2.1
>
> **[Next → 35.3 Evaluation Under Censoring](../03-evaluation-under-censoring/README.md#evaluation-under-censoring)**
>
> [← Previous · 35.2 Estimation and Modeling](README.md#estimation-and-modeling)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-35-2-1)
> 🔎 [Open full-size figure](../../assets/figures/35-survival-and-time-to-event-analysis/02-estimation-and-modeling/figures/35-2-1.png)

<!-- learning-navigation: end 35.2.1 bottom -->
