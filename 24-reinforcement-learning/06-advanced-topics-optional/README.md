<!-- node-id: 24.6; role: topic -->
# Advanced Topics (Optional)
<!-- learning-navigation: start 24.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 24 · 11 of 13 in this chapter**
> 📍 Course step 413 of 579 · Current lesson 24.6
>
> **[Next → 24.6.1 Evaluate a Policy From Logged Data](01-evaluate-a-policy-from-logged-data.md#evaluate-a-policy-from-logged-data)**
>
> [← Previous · 24.5 Model-Based Methods](../05-model-based-methods/README.md#model-based-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-24-6)

<!-- learning-navigation: end 24.6 top -->

**How much uncertainty remains about a rarely tried action?** A bandit tracks the estimated value of each action. An exploration bonus can favor poorly measured actions. With fixed total trials t=20, the illustrative bonus sqrt(2 log(t)/n) falls as that action accumulates visits. Give unseen actions an explicit initialization rule.

![visits = 2 gives 1.731.](../../assets/figures/24-reinforcement-learning/06-advanced-topics-optional/figures/24-6.png)

Follow the input into the calculation. A bonus encourages exploration in the model. In an application evaluate whether exploratory actions are acceptable before experimenting.

From the course folder run `python 24-reinforcement-learning/06-advanced-topics-optional/examples/24-6.py`. [Open the script](examples/24-6.py).

```python
visits = 2
import math
print(round(math.sqrt(2*math.log(20)/visits),3))
```

Expected output

```text
1.731
```

<a id="quiz-24-6"></a>

## Practical quiz

> [!TIP]
> Change `visits` to `8`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/24-6.md) · [Fresh retry](practice/24-6.md). Move on when you can justify your output on a new case.

- [24.6.1 Evaluate a Policy From Logged Data](01-evaluate-a-policy-from-logged-data.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 24.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 24 · 11 of 13 in this chapter**
> 📍 Course step 413 of 579 · Current lesson 24.6
>
> **[Next → 24.6.1 Evaluate a Policy From Logged Data](01-evaluate-a-policy-from-logged-data.md#evaluate-a-policy-from-logged-data)**
>
> [← Previous · 24.5 Model-Based Methods](../05-model-based-methods/README.md#model-based-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-24) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-24-6)
> 🔎 [Open full-size figure](../../assets/figures/24-reinforcement-learning/06-advanced-topics-optional/figures/24-6.png)

<!-- learning-navigation: end 24.6 bottom -->
