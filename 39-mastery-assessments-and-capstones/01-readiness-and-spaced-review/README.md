<!-- node-id: 39.1; role: topic -->
# Readiness and Spaced Review
<!-- learning-navigation: start 39.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 39 · 2 of 10 in this chapter**
> 📍 Course step 559 of 579 · Current lesson 39.1
>
> **[Next → 39.1.1 Show Progress at Each Stage](01-show-progress-at-each-stage.md#show-progress-at-each-stage)**
>
> [← Previous · 39 Mastery Assessments and Capstones](../README.md#mastery-assessments-and-capstones)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-39-1)

<!-- learning-navigation: end 39.1 top -->

**Which skills are due for a fresh attempt?** Set a review date after an unaided exercise. Move from recognition to explanation and then to a new case. A learner who needs the hint records that fact and retries with a changed fixture.

![today = 5 gives ['metrics', 'split'].](../../assets/figures/39-mastery-assessments-and-capstones/01-readiness-and-spaced-review/figures/39-1.png)

Follow the input into the calculation. After attempting the exercise, record what you predicted, the observed result and your corrected explanation.

From the course folder run `python 39-mastery-assessments-and-capstones/01-readiness-and-spaced-review/examples/39-1.py`. [Open the script](examples/39-1.py).

```python
today = 5
due={'split':3,'metrics':5,'serving':8}
print(sorted(k for k,v in due.items() if v<=today))
```

Expected output

```text
['metrics', 'split']
```

<a id="quiz-39-1"></a>

## Practical quiz

> [!TIP]
> Change `today` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/39-1.md) · [Fresh retry](practice/39-1.md). Move on when you can justify your output on a new case.

- [39.1.1 Show Progress at Each Stage](01-show-progress-at-each-stage.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 39.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 39 · 2 of 10 in this chapter**
> 📍 Course step 559 of 579 · Current lesson 39.1
>
> **[Next → 39.1.1 Show Progress at Each Stage](01-show-progress-at-each-stage.md#show-progress-at-each-stage)**
>
> [← Previous · 39 Mastery Assessments and Capstones](../README.md#mastery-assessments-and-capstones)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-39-1)
> 🔎 [Open full-size figure](../../assets/figures/39-mastery-assessments-and-capstones/01-readiness-and-spaced-review/figures/39-1.png)

<!-- learning-navigation: end 39.1 bottom -->
