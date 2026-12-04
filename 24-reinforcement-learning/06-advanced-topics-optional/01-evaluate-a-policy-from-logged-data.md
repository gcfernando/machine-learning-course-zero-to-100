<!-- node-id: 24.6.1; role: section -->
# Evaluate a Policy From Logged Data
<!-- learning-navigation: start 24.6.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 12 of 13 in this chapter**
> 📍 Course step 414 of 579 · Current lesson 24.6.1
>
> **[Next → 24.7 Applications and Tools](../07-applications-and-tools/README.md#applications-and-tools)**
>
> [← Previous · 24.6 Advanced Topics (Optional)](README.md#advanced-topics-optional)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-6-1)

<!-- learning-navigation: end 24.6.1 top -->

**Can a logged action support an alternative policy?** For a contextual bandit event, divide the target policy's probability of the logged action by its logging probability. A zero logging probability for a target-supported action violates overlap. Small denominators yield high variance. Sequential policies may require products of ratios across trajectories.

![logged_probability = 0.5 gives 1.0.](../../assets/figures/24-reinforcement-learning/06-advanced-topics-optional/figures/24-6-1.png)

Follow the input into the calculation. Estimate policy value by weighting observed rewards. Record action probabilities at decision time and inspect support and weight tails.

From the course folder run `python 24-reinforcement-learning/06-advanced-topics-optional/examples/24-6-1.py`. [Open the script](examples/24-6-1.py).

```python
logged_probability = 0.5
target_probability=0.5
print(target_probability/logged_probability if logged_probability else 'no support')
```

Expected output

```text
1.0
```

<a id="quiz-24-6-1"></a>

## Practical quiz

> [!TIP]
> Change `logged_probability` to `0.1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-6-1.md) · [Fresh retry](practice/24-6-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 24.6.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 12 of 13 in this chapter**
> 📍 Course step 414 of 579 · Current lesson 24.6.1
>
> **[Next → 24.7 Applications and Tools](../07-applications-and-tools/README.md#applications-and-tools)**
>
> [← Previous · 24.6 Advanced Topics (Optional)](README.md#advanced-topics-optional)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-6-1)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/06-advanced-topics-optional/figures/24-6-1.png)

<!-- learning-navigation: end 24.6.1 bottom -->
