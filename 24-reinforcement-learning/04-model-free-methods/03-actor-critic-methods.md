<!-- node-id: 24.4.3; role: section -->
# Actor–Critic Methods
<!-- learning-navigation: start 24.4.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 8 of 13 in this chapter**
> 📍 Course step 410 of 579 · Current lesson 24.4.3
>
> **[Next → 24.4.4 Verify a Tabular RL Experiment](04-verify-a-tabular-rl-experiment.md#verify-a-tabular-rl-experiment)**
>
> [← Previous · 24.4.2 Policy-Based Methods (Policy Optimization)](02-policy-based-methods-policy-optimization.md#policy-based-methods-policy-optimization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-4-3)

<!-- learning-navigation: end 24.4.3 top -->

**What does the critic tell the actor?** A critic estimates state value. A one-step temporal-difference residual compares observed reward plus discounted successor value with the current prediction. An actor can use this as a noisy advantage estimate. Both function estimates change during learning.

![reward = 2 gives 1.0.](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4-3.png)

Follow the input into the calculation. A zero residual on this transition says the current prediction matched its one-step target. It does not certify optimality.

From the course folder run `python 24-reinforcement-learning/04-model-free-methods/examples/24-4-3.py`. [Open the script](examples/24-4-3.py).

```python
reward = 2
current=2
next_value=2
print(reward+0.5*next_value-current)
```

Expected output

```text
1.0
```

<a id="quiz-24-4-3"></a>

## Practical quiz

> [!TIP]
> Change `reward` to `-1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-4-3.md) · [Fresh retry](practice/24-4-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 24.4.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 8 of 13 in this chapter**
> 📍 Course step 410 of 579 · Current lesson 24.4.3
>
> **[Next → 24.4.4 Verify a Tabular RL Experiment](04-verify-a-tabular-rl-experiment.md#verify-a-tabular-rl-experiment)**
>
> [← Previous · 24.4.2 Policy-Based Methods (Policy Optimization)](02-policy-based-methods-policy-optimization.md#policy-based-methods-policy-optimization)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-4-3)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4-3.png)

<!-- learning-navigation: end 24.4.3 bottom -->
