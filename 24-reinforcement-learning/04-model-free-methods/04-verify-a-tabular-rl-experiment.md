<!-- node-id: 24.4.4; role: section -->
# Verify a Tabular RL Experiment
<!-- learning-navigation: start 24.4.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 9 of 13 in this chapter**
> 📍 Course step 411 of 579 · Current lesson 24.4.4
>
> **[Next → 24.5 Model-Based Methods](../05-model-based-methods/README.md#model-based-methods)**
>
> [← Previous · 24.4.3 Actor–Critic Methods](03-actor-critic-methods.md#actorcritic-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-4-4)

<!-- learning-navigation: end 24.4.4 top -->

**What belongs in a held-out policy evaluation?** Train a Q table with exploration. Freeze it before evaluation. Use separate episode seeds and compare the greedy policy against a fixed baseline on matched starts. Log successes, returns, termination and truncation counts. Updating the table on evaluation trajectories changes the experiment.

![updated = False gives frozen evaluation.](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4-4.png)

Follow the input into the calculation. The tabular lab records actual greedy outcomes on seeds excluded during fitting.

From the course folder run `python 24-reinforcement-learning/04-model-free-methods/examples/24-4-4.py`. [Open the script](examples/24-4-4.py).

```python
updated = False
print('discard evaluation' if updated else 'frozen evaluation')
```

Expected output

```text
frozen evaluation
```

**Reproducibility.** Record training and evaluation seeds, environment version and stopping conventions. Freeze the learned table before rerunning matched test episodes. Compare the table and return distribution across reruns.

<a id="quiz-24-4-4"></a>

## Practical quiz

> [!TIP]
> Change `updated` to `True`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-4-4.md) · [Fresh retry](practice/24-4-4.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 24.4.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 9 of 13 in this chapter**
> 📍 Course step 411 of 579 · Current lesson 24.4.4
>
> **[Next → 24.5 Model-Based Methods](../05-model-based-methods/README.md#model-based-methods)**
>
> [← Previous · 24.4.3 Actor–Critic Methods](03-actor-critic-methods.md#actorcritic-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-4-4)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4-4.png)

<!-- learning-navigation: end 24.4.4 bottom -->
