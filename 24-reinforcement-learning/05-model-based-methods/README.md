<!-- node-id: 24.5; role: topic -->
# Model-Based Methods
<!-- learning-navigation: start 24.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 10 of 13 in this chapter**
> 📍 Course step 412 of 579 · Current lesson 24.5
>
> **[Next → 24.6 Advanced Topics (Optional)](../06-advanced-topics-optional/README.md#advanced-topics-optional)**
>
> [← Previous · 24.4.4 Verify a Tabular RL Experiment](../04-model-free-methods/04-verify-a-tabular-rl-experiment.md#verify-a-tabular-rl-experiment)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-5)

<!-- learning-navigation: end 24.5 top -->

**What does an empirical transition model estimate?** A planning system learns how the environment changes. At one state-action pair, count successor states from logged experience and normalize by visits. Rollouts then use this estimated distribution. Repeatedly querying a flawed learned model can compound its errors.

![next_states = ['left', 'right', 'right'] gives 0.667.](../../assets/figures/24-reinforcement-learning/05-model-based-methods/figures/24-5.png)

Follow the input into the calculation. State-action pairs absent from the log have no empirical transition estimate without an extra modeling assumption.

From the course folder run `python 24-reinforcement-learning/05-model-based-methods/examples/24-5.py`. [Open the script](examples/24-5.py).

```python
next_states = ['left', 'right', 'right']
print(round(next_states.count('right')/len(next_states),3))
```

Expected output

```text
0.667
```

<a id="quiz-24-5"></a>

## Practical quiz

> [!TIP]
> Change `next_states` to `['right', 'right']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-5.md) · [Fresh retry](practice/24-5.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 24.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 10 of 13 in this chapter**
> 📍 Course step 412 of 579 · Current lesson 24.5
>
> **[Next → 24.6 Advanced Topics (Optional)](../06-advanced-topics-optional/README.md#advanced-topics-optional)**
>
> [← Previous · 24.4.4 Verify a Tabular RL Experiment](../04-model-free-methods/04-verify-a-tabular-rl-experiment.md#verify-a-tabular-rl-experiment)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-5)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/05-model-based-methods/figures/24-5.png)

<!-- learning-navigation: end 24.5 bottom -->
