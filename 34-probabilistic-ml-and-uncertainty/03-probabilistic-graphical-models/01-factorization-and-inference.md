<!-- node-id: 34.3.1; role: section -->
# Factorization and Inference
<!-- learning-navigation: start 34.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 34 · 9 of 13 in this chapter**
> 📍 Course step 525 of 579 · Current lesson 34.3.1
>
> **[Next → 34.4 Predictive Uncertainty Methods](../04-predictive-uncertainty-methods/README.md#predictive-uncertainty-methods)**
>
> [← Previous · 34.3 Probabilistic Graphical Models](README.md#probabilistic-graphical-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-34-3-1)

<!-- learning-navigation: end 34.3.1 top -->

**Given an alert, what is the probability of heat?** An alert has probability 0.9 when hot and 0.1 when cool. Sum the hot-alert and cool-alert terms to eliminate the unobserved state from the evidence probability. Divide the hot-alert contribution by their sum. The two terms are also what direct enumeration produces.

![prior = 0.2 gives 0.692.](../../assets/figures/34-probabilistic-ml-and-uncertainty/03-probabilistic-graphical-models/figures/34-3-1.png)

Follow the input into the calculation. Eliminating variables early saves repeated work. Message passing on a tree reuses these partial sums exactly.

From the course folder run `python 34-probabilistic-ml-and-uncertainty/03-probabilistic-graphical-models/examples/34-3-1.py`. [Open the script](examples/34-3-1.py).

```python
prior = 0.2
joint_hot=prior*0.9
joint_cool=(1-prior)*0.1
print(round(joint_hot/(joint_hot+joint_cool),3))
```

Expected output

```text
0.692
```

<a id="quiz-34-3-1"></a>

## Practical quiz

> [!TIP]
> Change `prior` to `0.5`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/34-3-1.md) · [Fresh retry](practice/34-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 34.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 34 · 9 of 13 in this chapter**
> 📍 Course step 525 of 579 · Current lesson 34.3.1
>
> **[Next → 34.4 Predictive Uncertainty Methods](../04-predictive-uncertainty-methods/README.md#predictive-uncertainty-methods)**
>
> [← Previous · 34.3 Probabilistic Graphical Models](README.md#probabilistic-graphical-models)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-34) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-34-3-1)
> 🔎 [Open full-size figure](../../assets/figures/34-probabilistic-ml-and-uncertainty/03-probabilistic-graphical-models/figures/34-3-1.png)

<!-- learning-navigation: end 34.3.1 bottom -->
