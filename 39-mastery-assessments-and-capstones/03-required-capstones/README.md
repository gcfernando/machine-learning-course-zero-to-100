<!-- node-id: 39.3; role: topic -->
# Required Capstones
<!-- learning-navigation: start 39.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 39 · 6 of 10 in this chapter**
> 📍 Course step 563 of 579 · Current lesson 39.3
>
> **[Next → 39.3.1 Classical ML and Decision-Making](01-classical-ml-and-decision-making.md#classical-ml-and-decision-making)**
>
> [← Previous · 39.2.1 Demonstrate Intuition, Manual Work, Code and Transfer](../02-reference-lessons/01-demonstrate-intuition-manual-work-code-and-transfer.md#demonstrate-intuition-manual-work-code-and-transfer)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-39-3)

<!-- learning-navigation: end 39.3 top -->

**What evidence would stop a capstone release?** A capstone must survive independent replay. Missing frozen evaluation or recovery evidence holds this teaching gate even when an average model score looks good. Use the linked scorecard to inspect artifacts and rerun checks.

![gates = [1, 0] gives hold.](../../assets/figures/39-mastery-assessments-and-capstones/03-required-capstones/figures/39-3.png)

Follow the input into the calculation. A gate passing makes a candidate eligible for review. It does not measure future operational performance.

From the course folder run `python 39-mastery-assessments-and-capstones/03-required-capstones/examples/39-3.py`. [Open the script](examples/39-3.py).

```python
gates = [1, 0]
print('ready for review' if all(gates) else 'hold')
```

Expected output

```text
hold
```

<a id="quiz-39-3"></a>

## Practical quiz

> [!TIP]
> Change `gates` to `[1, 1]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/39-3.md) · [Fresh retry](practice/39-3.md). Move on when you can justify your output on a new case.

- [39.3.1 Classical ML and Decision-Making](01-classical-ml-and-decision-making.md)
- [39.3.2 Local Production and Monitoring](02-local-production-and-monitoring.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 39.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 39 · 6 of 10 in this chapter**
> 📍 Course step 563 of 579 · Current lesson 39.3
>
> **[Next → 39.3.1 Classical ML and Decision-Making](01-classical-ml-and-decision-making.md#classical-ml-and-decision-making)**
>
> [← Previous · 39.2.1 Demonstrate Intuition, Manual Work, Code and Transfer](../02-reference-lessons/01-demonstrate-intuition-manual-work-code-and-transfer.md#demonstrate-intuition-manual-work-code-and-transfer)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-39-3)
> 🔎 [Open full-size figure](../../assets/figures/39-mastery-assessments-and-capstones/03-required-capstones/figures/39-3.png)

<!-- learning-navigation: end 39.3 bottom -->
