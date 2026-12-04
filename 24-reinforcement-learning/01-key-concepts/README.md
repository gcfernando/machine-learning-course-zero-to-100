<!-- node-id: 24.1; role: topic -->
# Key Concepts
<!-- learning-navigation: start 24.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 2 of 13 in this chapter**
> 📍 Course step 404 of 579 · Current lesson 24.1
>
> **[Next → 24.2 Mathematical Framework](../02-mathematical-framework/README.md#mathematical-framework)**
>
> [← Previous · 24 Reinforcement Learning](../README.md#reinforcement-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-1)

<!-- learning-navigation: end 24.1 top -->

**Should a cart take an immediate reward or wait for a larger one?** The agent observes a state, chooses an action and receives a reward and next state. A policy maps states to actions. A short route gives two points now. A detour gives zero now and five at the next step. Discount future rewards by gamma.

![gamma = 0.9 gives 4.5 vs 2.](../../assets/figures/24-reinforcement-learning/01-key-concepts/figures/24-1.png)

Follow the input into the calculation. The preferred action depends on the objective. Equal discounted returns require a declared tie rule.

From the course folder run `python 24-reinforcement-learning/01-key-concepts/examples/24-1.py`. [Open the script](examples/24-1.py).

```python
gamma = 0.9
print(5*gamma,'vs',2)
```

Expected output

```text
4.5 vs 2
```

**Agents.** The agent chooses actions. The environment returns the next observation and reward. In the cart exercise, “move on” is a choice and the resulting new station is supplied by the simulator.

**Observations.** Two distinct hidden states may yield the same observation. If a cart senses only station number, it cannot distinguish a blocked track from a clear track until additional information arrives.

<a id="quiz-24-1"></a>

## Practical quiz

> [!TIP]
> Change `gamma` to `0.2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-1.md) · [Fresh retry](practice/24-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 24.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 2 of 13 in this chapter**
> 📍 Course step 404 of 579 · Current lesson 24.1
>
> **[Next → 24.2 Mathematical Framework](../02-mathematical-framework/README.md#mathematical-framework)**
>
> [← Previous · 24 Reinforcement Learning](../README.md#reinforcement-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-1)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/01-key-concepts/figures/24-1.png)

<!-- learning-navigation: end 24.1 bottom -->
