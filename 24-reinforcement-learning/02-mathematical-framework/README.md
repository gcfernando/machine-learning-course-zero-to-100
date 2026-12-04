<!-- node-id: 24.2; role: topic -->
# Mathematical Framework
<!-- learning-navigation: start 24.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 3 of 13 in this chapter**
> 📍 Course step 405 of 579 · Current lesson 24.2
>
> **[Next → 24.3 Dynamic Programming (Known Model)](../03-dynamic-programming-known-model/README.md#dynamic-programming-known-model)**
>
> [← Previous · 24.1 Key Concepts](../01-key-concepts/README.md#key-concepts)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-2)

<!-- learning-navigation: end 24.2 top -->

**What is the expected return of a risky move?** A Markov decision process specifies states, actions, rewards and next-state probabilities. Suppose a one-step move gives five points with probability p and loses one otherwise. Multiply each outcome by its probability, then sum.

![p = 0.5 gives 2.0.](../../assets/figures/24-reinforcement-learning/02-mathematical-framework/figures/24-2.png)

Follow the input into the calculation. This averages across possible transitions. One observed outcome need not equal its expected value.

From the course folder run `python 24-reinforcement-learning/02-mathematical-framework/examples/24-2.py`. [Open the script](examples/24-2.py).

```python
p = 0.5
print(5*p-(1-p))
```

Expected output

```text
2.0
```

<a id="quiz-24-2"></a>

## Practical quiz

> [!TIP]
> Change `p` to `0.25`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-2.md) · [Fresh retry](practice/24-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 24.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 3 of 13 in this chapter**
> 📍 Course step 405 of 579 · Current lesson 24.2
>
> **[Next → 24.3 Dynamic Programming (Known Model)](../03-dynamic-programming-known-model/README.md#dynamic-programming-known-model)**
>
> [← Previous · 24.1 Key Concepts](../01-key-concepts/README.md#key-concepts)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-2)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/02-mathematical-framework/figures/24-2.png)

<!-- learning-navigation: end 24.2 bottom -->
