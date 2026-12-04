<!-- node-id: 31.2; role: topic -->
# Intermediate Projects
<!-- learning-navigation: start 31.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 31 · 3 of 7 in this chapter**
> 📍 Course step 489 of 579 · Current lesson 31.2
>
> **[Next → 31.3 Advanced / Production Projects](../03-advanced-production-projects/README.md#advanced-production-projects)**
>
> [← Previous · 31.1 Beginner Projects](../01-beginner-projects/README.md#beginner-projects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-31-2)

<!-- learning-navigation: end 31.2 top -->

**Is the intermediate project using future information?** A demand project knows yesterday's sales and today's planned promotion at the forecast origin. Later returns are not yet available. Accept a proposed input only if its availability timestamp is at or before the frozen cutoff.

![arrival = 9 gives True.](../../assets/figures/31-practical-projects-and-real-world-applications/02-intermediate-projects/figures/31-2.png)

Follow the input into the calculation. Event time alone is insufficient if records arrive late. Validate the feature timestamp in the dataset constructor.

From the course folder run `python 31-practical-projects-and-real-world-applications/02-intermediate-projects/examples/31-2.py`. [Open the script](examples/31-2.py).

```python
arrival = 9
cutoff=10
print(arrival<=cutoff)
```

Expected output

```text
True
```

<a id="quiz-31-2"></a>

## Practical quiz

> [!TIP]
> Change `arrival` to `10`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/31-2.md) · [Fresh retry](practice/31-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 31.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 31 · 3 of 7 in this chapter**
> 📍 Course step 489 of 579 · Current lesson 31.2
>
> **[Next → 31.3 Advanced / Production Projects](../03-advanced-production-projects/README.md#advanced-production-projects)**
>
> [← Previous · 31.1 Beginner Projects](../01-beginner-projects/README.md#beginner-projects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-31-2)
> 🔎 [Open full-size figure](../../assets/figures/31-practical-projects-and-real-world-applications/02-intermediate-projects/figures/31-2.png)

<!-- learning-navigation: end 31.2 bottom -->
