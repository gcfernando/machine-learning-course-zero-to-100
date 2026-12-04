<!-- node-id: 24.4.2; role: section -->
# Policy-Based Methods (Policy Optimization)
<!-- learning-navigation: start 24.4.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 7 of 13 in this chapter**
> 📍 Course step 409 of 579 · Current lesson 24.4.2
>
> **[Next → 24.4.3 Actor–Critic Methods](03-actor-critic-methods.md#actorcritic-methods)**
>
> [← Previous · 24.4.1 Value-Based Methods](01-value-based-methods.md#value-based-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-4-2)

<!-- learning-navigation: end 24.4.2 top -->

**How does a positive advantage affect a sampled action?** A binary policy selects action one with probability p. For its logit parameter the derivative of log p for the selected action one equals 1-p. Multiplying by the advantage estimates a policy-gradient ascent direction. Here p is one half.

![advantage = 2 gives 1.0.](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4-2.png)

Follow the input into the calculation. The update changes a parameter, not the action probability directly. A negative advantage reduces the selected action's logit.

From the course folder run `python 24-reinforcement-learning/04-model-free-methods/examples/24-4-2.py`. [Open the script](examples/24-4-2.py).

```python
advantage = 2
print((1-0.5)*advantage)
```

Expected output

```text
1.0
```

<a id="quiz-24-4-2"></a>

## Practical quiz

> [!TIP]
> Change `advantage` to `-1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-4-2.md) · [Fresh retry](practice/24-4-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 24.4.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 7 of 13 in this chapter**
> 📍 Course step 409 of 579 · Current lesson 24.4.2
>
> **[Next → 24.4.3 Actor–Critic Methods](03-actor-critic-methods.md#actorcritic-methods)**
>
> [← Previous · 24.4.1 Value-Based Methods](01-value-based-methods.md#value-based-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-4-2)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4-2.png)

<!-- learning-navigation: end 24.4.2 bottom -->
