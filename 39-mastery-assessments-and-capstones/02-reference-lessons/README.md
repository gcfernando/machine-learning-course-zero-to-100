<!-- node-id: 39.2; role: topic -->
# Reference Lessons
<!-- learning-navigation: start 39.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 39 · 4 of 10 in this chapter**
> 📍 Course step 561 of 579 · Current lesson 39.2
>
> **[Next → 39.2.1 Demonstrate Intuition, Manual Work, Code and Transfer](01-demonstrate-intuition-manual-work-code-and-transfer.md#demonstrate-intuition-manual-work-code-and-transfer)**
>
> [← Previous · 39.1.1 Show Progress at Each Stage](../01-readiness-and-spaced-review/01-show-progress-at-each-stage.md#show-progress-at-each-stage)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-39-2)

<!-- learning-navigation: end 39.2 top -->

**How do you diagnose an incorrect reference answer?** A learner predicts that a threshold will accept two of three rows. Trace individual scores against an inclusive threshold. A score exactly on the threshold is a useful diagnostic case.

![cutoff = 0.5 gives [0, 1, 1].](../../assets/figures/39-mastery-assessments-and-capstones/02-reference-lessons/figures/39-2.png)

Follow the input into the calculation. Explain how the chosen comparison handles equality before reading the output.

From the course folder run `python 39-mastery-assessments-and-capstones/02-reference-lessons/examples/39-2.py`. [Open the script](examples/39-2.py).

```python
cutoff = 0.5
scores=[0.2,0.5,0.8]
print([int(s>=cutoff) for s in scores])
```

Expected output

```text
[0, 1, 1]
```

<a id="quiz-39-2"></a>

## Practical quiz

> [!TIP]
> Change `cutoff` to `0.6`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/39-2.md) · [Fresh retry](practice/39-2.md). Move on when you can justify your output on a new case.

- [39.2.1 Demonstrate Intuition, Manual Work, Code and Transfer](01-demonstrate-intuition-manual-work-code-and-transfer.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 39.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 39 · 4 of 10 in this chapter**
> 📍 Course step 561 of 579 · Current lesson 39.2
>
> **[Next → 39.2.1 Demonstrate Intuition, Manual Work, Code and Transfer](01-demonstrate-intuition-manual-work-code-and-transfer.md#demonstrate-intuition-manual-work-code-and-transfer)**
>
> [← Previous · 39.1.1 Show Progress at Each Stage](../01-readiness-and-spaced-review/01-show-progress-at-each-stage.md#show-progress-at-each-stage)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-39-2)
> 🔎 [Open full-size figure](../../assets/figures/39-mastery-assessments-and-capstones/02-reference-lessons/figures/39-2.png)

<!-- learning-navigation: end 39.2 bottom -->
