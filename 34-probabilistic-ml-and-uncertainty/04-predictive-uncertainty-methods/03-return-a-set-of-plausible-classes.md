<!-- node-id: 34.4.3; role: section -->
# Return a Set of Plausible Classes
<!-- learning-navigation: start 34.4.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 13 of 13 in this chapter**
> 📍 Course step 529 of 579 · Current lesson 34.4.3
>
> **[Next → 35 Survival and Time-to-Event Analysis](../../35-survival-and-time-to-event-analysis/README.md#survival-and-time-to-event-analysis)**
>
> [← Previous · 34.4.2 Model-Based Approaches](02-model-based-approaches.md#model-based-approaches)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-4-3)

<!-- learning-navigation: end 34.4.3 top -->

**Which plausible labels survive the conformal cutoff?** Use scores 1-p for each proposed label with a cutoff of 0.7 obtained on separate calibration rows. A label with probability at least 0.3 is retained, subject to floating-point tolerance at the boundary. Prediction sets may contain zero, one or several classes.

![probabilities = [0.55, 0.35, 0.1] gives [0, 1].](../../assets/figures/34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/figures/34-4-3.png)

Follow the input into the calculation. Report membership of the true label and the full distribution of set sizes on an untouched evaluation cohort.

From the course folder run `python 34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/examples/34-4-3.py`. [Open the script](examples/34-4-3.py).

```python
probabilities = [0.55, 0.35, 0.1]
print([i for i,p in enumerate(probabilities) if 1-p<=0.7+1e-12])
```

Expected output

```text
[0, 1]
```

<a id="quiz-34-4-3"></a>

## Practical quiz

> [!TIP]
> Change `probabilities` to `[0.8, 0.15, 0.05]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-4-3.md) · [Fresh retry](practice/34-4-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 34.4.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 13 of 13 in this chapter**
> 📍 Course step 529 of 579 · Current lesson 34.4.3
>
> **[Next → 35 Survival and Time-to-Event Analysis](../../35-survival-and-time-to-event-analysis/README.md#survival-and-time-to-event-analysis)**
>
> [← Previous · 34.4.2 Model-Based Approaches](02-model-based-approaches.md#model-based-approaches)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-4-3)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/04-predictive-uncertainty-methods/figures/34-4-3.png)

<!-- learning-navigation: end 34.4.3 bottom -->
