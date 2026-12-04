<!-- node-id: 31.5; role: topic -->
# Building a Portfolio and Professional Practice
<!-- learning-navigation: start 31.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 31 · 6 of 7 in this chapter**
> 📍 Course step 492 of 579 · Current lesson 31.5
>
> **[Next → 31.5.1 Document Portfolio Evidence](01-document-portfolio-evidence.md#document-portfolio-evidence)**
>
> [← Previous · 31.4 Real-World Application Areas](../04-real-world-application-areas/README.md#real-world-application-areas)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-31-5)

<!-- learning-navigation: end 31.5 top -->

**Can a reader reproduce your claim?** A portfolio entry should include the question, fixture version, evaluation boundary and run evidence. A screenshot cannot reveal which cases were used. Compare the entry's evidence fields with the selected reporting contract.

![fields = ['question', 'run'] gives ['split'].](../../assets/figures/31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/figures/31-5.png)

Follow the input into the calculation. This is a minimal contract. The reader also needs enough context to judge relevance, uncertainty and limitations.

From the course folder run `python 31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/examples/31-5.py`. [Open the script](examples/31-5.py).

```python
fields = ['question', 'run']
required={'question','split','run'}
print(sorted(required-set(fields)))
```

Expected output

```text
['split']
```

<a id="quiz-31-5"></a>

## Practical quiz

> [!TIP]
> Change `fields` to `['question', 'split', 'run']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/31-5.md) · [Fresh retry](practice/31-5.md). Move on when you can justify your output on a new case.

- [31.5.1 Document Portfolio Evidence](01-document-portfolio-evidence.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 31.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 31 · 6 of 7 in this chapter**
> 📍 Course step 492 of 579 · Current lesson 31.5
>
> **[Next → 31.5.1 Document Portfolio Evidence](01-document-portfolio-evidence.md#document-portfolio-evidence)**
>
> [← Previous · 31.4 Real-World Application Areas](../04-real-world-application-areas/README.md#real-world-application-areas)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-31) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-31-5)
> 🔎 [Open full-size figure](../../assets/figures/31-practical-projects-and-real-world-applications/05-building-a-portfolio-and-professional-practice/figures/31-5.png)

<!-- learning-navigation: end 31.5 bottom -->
