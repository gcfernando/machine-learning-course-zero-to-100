<!-- node-id: 11.1; role: topic -->
# Ensemble Principles
<!-- learning-navigation: start 11.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 2 of 12 in this chapter**
> 📍 Course step 208 of 579 · Current lesson 11.1
>
> **[Next → 11.2 Bagging](../02-bagging/README.md#bagging)**
>
> [← Previous · 11 Ensemble Learning](../README.md#ensemble-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-11-1)

<!-- learning-navigation: end 11.1 top -->

**When do three votes help?** Three classifiers cast binary votes. With two yes votes, majority rule predicts yes. Diversity matters: copying one defective classifier three times preserves its mistakes.

![votes = [1, 0, 1] gives 1.](../../assets/figures/11-ensemble-learning/01-ensemble-principles/figures/11-1.png)

Follow the input into the calculation. Count one vote per classifier. An odd panel avoids a voting tie.

From the course folder run `python 11-ensemble-learning/01-ensemble-principles/examples/11-1.py`. [Open the script](examples/11-1.py).

```python
votes = [1, 0, 1]
print(int(sum(votes)>len(votes)/2))
```

Expected output

```text
1
```

<a id="quiz-11-1"></a>

## Practical quiz

> [!TIP]
> Change `votes` to `[0, 0, 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/11-1.md) · [Fresh retry](practice/11-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 11.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 2 of 12 in this chapter**
> 📍 Course step 208 of 579 · Current lesson 11.1
>
> **[Next → 11.2 Bagging](../02-bagging/README.md#bagging)**
>
> [← Previous · 11 Ensemble Learning](../README.md#ensemble-learning)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-11-1)
> 🔎 [Open full-size figure](../../assets/figures/11-ensemble-learning/01-ensemble-principles/figures/11-1.png)

<!-- learning-navigation: end 11.1 bottom -->
