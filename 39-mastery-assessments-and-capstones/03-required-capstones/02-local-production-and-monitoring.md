<!-- node-id: 39.3.2; role: section -->
# Local Production and Monitoring
<!-- learning-navigation: start 39.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 39 · 8 of 10 in this chapter**
> 📍 Course step 565 of 579 · Current lesson 39.3.2
>
> **[Next → 39.4 Specialization Projects](../04-specialization-projects/README.md#specialization-projects)**
>
> [← Previous · 39.3.1 Classical ML and Decision-Making](01-classical-ml-and-decision-making.md#classical-ml-and-decision-making)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-39-3-2)

<!-- learning-navigation: end 39.3.2 top -->

**How many predictions have observable outcomes yet?** Delayed labels must be joined by stable prediction ID with an as-of cutoff. Counting unmatched rows as incorrect confounds lag with model quality. Report both outcome coverage and performance on eligible rows.

![cutoff = 4 gives 2 of 4.](../../assets/figures/39-mastery-assessments-and-capstones/03-required-capstones/figures/39-3-2.png)

Follow the input into the calculation. In the operational project rerun the batch and show why duplicate predictions do not inflate coverage.

From the course folder run `python 39-mastery-assessments-and-capstones/03-required-capstones/examples/39-3-2.py`. [Open the script](examples/39-3-2.py).

```python
cutoff = 4
label_day=[2,4,7,None]
print(sum(d is not None and d<=cutoff for d in label_day),'of',len(label_day))
```

Expected output

```text
2 of 4
```

<a id="quiz-39-3-2"></a>

## Practical quiz

> [!TIP]
> Change `cutoff` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/39-3-2.md) · [Fresh retry](practice/39-3-2.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 39.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 39 · 8 of 10 in this chapter**
> 📍 Course step 565 of 579 · Current lesson 39.3.2
>
> **[Next → 39.4 Specialization Projects](../04-specialization-projects/README.md#specialization-projects)**
>
> [← Previous · 39.3.1 Classical ML and Decision-Making](01-classical-ml-and-decision-making.md#classical-ml-and-decision-making)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-39-3-2)
> 🔎 [Open full-size figure](../../assets/figures/39-mastery-assessments-and-capstones/03-required-capstones/figures/39-3-2.png)

<!-- learning-navigation: end 39.3.2 bottom -->
