<!-- node-id: 24.4.1; role: section -->
# Value-Based Methods
<!-- learning-navigation: start 24.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 6 of 13 in this chapter**
> 📍 Course step 408 of 579 · Current lesson 24.4.1
>
> **[Next → 24.4.2 Policy-Based Methods (Policy Optimization)](02-policy-based-methods-policy-optimization.md#policy-based-methods-policy-optimization)**
>
> [← Previous · 24.4 Model-Free Methods](README.md#model-free-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-4-1)

<!-- learning-navigation: end 24.4.1 top -->

**How far does a Q value move on one transition?** Q-learning updates the chosen state-action value toward reward plus the best estimated discounted next value. Here the old estimate is two, learning rate one half, immediate reward one and discount one half. SARSA instead uses the next action actually selected by its policy.

![best_next = 6 gives 3.0.](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4-1.png)

Follow the input into the calculation. At an actual terminal transition, omit the next value. A time-limit truncation can require bootstrapping from the final observation.

From the course folder run `python 24-reinforcement-learning/04-model-free-methods/examples/24-4-1.py`. [Open the script](examples/24-4-1.py).

```python
best_next = 6
old=2
target=1+0.5*best_next
print(old+0.5*(target-old))
```

Expected output

```text
3.0
```

**Q-functions.** Q(s,a) measures expected discounted return from an action in a state under a specified continuation policy. If Q(s,left)=2 and Q(s,right)=5, greedy action selection chooses right. Exploration can still choose left during training.

<a id="quiz-24-4-1"></a>

## Practical quiz

> [!TIP]
> Change `best_next` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-4-1.md) · [Fresh retry](practice/24-4-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 24.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 6 of 13 in this chapter**
> 📍 Course step 408 of 579 · Current lesson 24.4.1
>
> **[Next → 24.4.2 Policy-Based Methods (Policy Optimization)](02-policy-based-methods-policy-optimization.md#policy-based-methods-policy-optimization)**
>
> [← Previous · 24.4 Model-Free Methods](README.md#model-free-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-4-1)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/04-model-free-methods/figures/24-4-1.png)

<!-- learning-navigation: end 24.4.1 bottom -->
