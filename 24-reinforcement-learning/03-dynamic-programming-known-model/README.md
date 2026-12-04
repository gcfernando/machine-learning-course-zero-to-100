<!-- node-id: 24.3; role: topic -->
# Dynamic Programming (Known Model)
<!-- learning-navigation: start 24.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 4 of 13 in this chapter**
> 📍 Course step 406 of 579 · Current lesson 24.3
>
> **[Next → 24.4 Model-Free Methods](../04-model-free-methods/README.md#model-free-methods)**
>
> [← Previous · 24.2 Mathematical Framework](../02-mathematical-framework/README.md#mathematical-framework)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-3)

<!-- learning-navigation: end 24.3 top -->

**How does value iteration update a state?** With known dynamics, compare actions using immediate reward plus discounted successor value. The short route ends for two points. The other route costs one now and leads to a state whose current value estimate you supply. Repeated backups propagate reward information backward.

![next_value = 5 gives 3.5.](../../assets/figures/24-reinforcement-learning/03-dynamic-programming-known-model/figures/24-3.png)

Follow the input into the calculation. Updating the value alone omits which action attained it. Store the maximizing action to recover the greedy policy.

From the course folder run `python 24-reinforcement-learning/03-dynamic-programming-known-model/examples/24-3.py`. [Open the script](examples/24-3.py).

```python
next_value = 5
print(max(2,-1+0.9*next_value))
```

Expected output

```text
3.5
```

<a id="quiz-24-3"></a>

## Practical quiz

> [!TIP]
> Change `next_value` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-3.md) · [Fresh retry](practice/24-3.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 24.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 4 of 13 in this chapter**
> 📍 Course step 406 of 579 · Current lesson 24.3
>
> **[Next → 24.4 Model-Free Methods](../04-model-free-methods/README.md#model-free-methods)**
>
> [← Previous · 24.2 Mathematical Framework](../02-mathematical-framework/README.md#mathematical-framework)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-3)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/03-dynamic-programming-known-model/figures/24-3.png)

<!-- learning-navigation: end 24.3 bottom -->
