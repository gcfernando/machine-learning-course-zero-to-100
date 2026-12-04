<!-- node-id: 24.4; role: topic -->
# Model-Free Methods
<!-- learning-navigation: start 24.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 5 of 13 in this chapter**
> 📍 Course step 407 of 579 · Current lesson 24.4
>
> **[Next → 24.4.1 Value-Based Methods](01-value-based-methods.md#value-based-methods)**
>
> [← Previous · 24.3 Dynamic Programming (Known Model)](../03-dynamic-programming-known-model/README.md#dynamic-programming-known-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-4)

<!-- learning-navigation: end 24.4 top -->

**What can we estimate from complete episodes?** Monte Carlo evaluation averages sampled returns from episodes that visited the state under the policy of interest. Temporal-difference learning can update earlier by using a value estimate at the next step. A policy change can alter the return distribution.

![returns = [2, 4, 0] gives 2.0.](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4.png)

Follow the input into the calculation. Track the number of episodes along with the mean. One lucky trajectory can otherwise give a misleading impression.

From the course folder run `python 24-reinforcement-learning/04-model-free-methods/examples/24-4.py`. [Open the script](examples/24-4.py).

```python
returns = [2, 4, 0]
print(sum(returns)/len(returns))
```

Expected output

```text
2.0
```

<a id="quiz-24-4"></a>

## Practical quiz

> [!TIP]
> Change `returns` to `[1, 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-4.md) · [Fresh retry](practice/24-4.md). Move on when you can justify your output on a new case.

- [24.4.1 Value-Based Methods](01-value-based-methods.md)
- [24.4.2 Policy-Based Methods (Policy Optimization)](02-policy-based-methods-policy-optimization.md)
- [24.4.3 Actor–Critic Methods](03-actor-critic-methods.md)
- [24.4.4 Verify a Tabular RL Experiment](04-verify-a-tabular-rl-experiment.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 24.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 5 of 13 in this chapter**
> 📍 Course step 407 of 579 · Current lesson 24.4
>
> **[Next → 24.4.1 Value-Based Methods](01-value-based-methods.md#value-based-methods)**
>
> [← Previous · 24.3 Dynamic Programming (Known Model)](../03-dynamic-programming-known-model/README.md#dynamic-programming-known-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-4)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4.png)

<!-- learning-navigation: end 24.4 bottom -->
