<!-- node-id: 31.4; role: topic -->
# Real-World Application Areas
<!-- learning-navigation: start 31.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 31 · 5 of 7 in this chapter**
> 📍 Course step 491 of 579 · Current lesson 31.4
>
> **[Next → 31.5 Building a Portfolio and Professional Practice](../05-building-a-portfolio-and-professional-practice/README.md#building-a-portfolio-and-professional-practice)**
>
> [← Previous · 31.3 Advanced / Production Projects](../03-advanced-production-projects/README.md#advanced-production-projects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-31-4)

<!-- learning-navigation: end 31.4 top -->

**Which operational constraint rules out a model?** Two projects share the same average error but have different deadlines. A 40 ms request path is feasible only where the declared latency budget is at least 40 ms. Choose the decision, user and system constraints before comparing algorithms.

![budget_ms = 30 gives False.](../../assets/figures/31-practical-projects-and-real-world-applications/04-real-world-application-areas/figures/31-4.png)

Follow the input into the calculation. A real system should compare the relevant latency percentile and its workload conditions.

From the course folder run `python 31-practical-projects-and-real-world-applications/04-real-world-application-areas/examples/31-4.py`. [Open the script](examples/31-4.py).

```python
budget_ms = 30
print(40<=budget_ms)
```

Expected output

```text
False
```

<a id="quiz-31-4"></a>

## Practical quiz

> [!TIP]
> Change `budget_ms` to `40`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/31-4.md) · [Fresh retry](practice/31-4.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 31.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 31 · 5 of 7 in this chapter**
> 📍 Course step 491 of 579 · Current lesson 31.4
>
> **[Next → 31.5 Building a Portfolio and Professional Practice](../05-building-a-portfolio-and-professional-practice/README.md#building-a-portfolio-and-professional-practice)**
>
> [← Previous · 31.3 Advanced / Production Projects](../03-advanced-production-projects/README.md#advanced-production-projects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-31-4)
> 🔎 [Open full-size figure](../../assets/figures/31-practical-projects-and-real-world-applications/04-real-world-application-areas/figures/31-4.png)

<!-- learning-navigation: end 31.4 bottom -->
