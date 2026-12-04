<!-- node-id: 39.4; role: topic -->
# Specialization Projects
<!-- learning-navigation: start 39.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 39 · 9 of 10 in this chapter**
> 📍 Course step 566 of 579 · Current lesson 39.4
>
> **[Next → 39.4.1 Demonstrate Transfer in a Chosen Domain](01-demonstrate-transfer-in-a-chosen-domain.md#demonstrate-transfer-in-a-chosen-domain)**
>
> [← Previous · 39.3.2 Local Production and Monitoring](../03-required-capstones/02-local-production-and-monitoring.md#local-production-and-monitoring)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-39-4)

<!-- learning-navigation: end 39.4 top -->

**What changes when transferring a forecasting project?** A specialization project should identify an assumption that fails in a new setting. A one-day forecast is useless if a site needs a three-day replenishment lead. Compare forecast horizon with the decision lead before tuning.

![horizon = 1 gives 2 uncovered days.](../../assets/figures/39-mastery-assessments-and-capstones/04-specialization-projects/figures/39-4.png)

Follow the input into the calculation. Coverage is a feasibility criterion. Measure accuracy at the required lead on successive forecast origins.

From the course folder run `python 39-mastery-assessments-and-capstones/04-specialization-projects/examples/39-4.py`. [Open the script](examples/39-4.py).

```python
horizon = 1
lead=3
print(max(0,lead-horizon),'uncovered days')
```

Expected output

```text
2 uncovered days
```

<a id="quiz-39-4"></a>

## Practical quiz

> [!TIP]
> Change `horizon` to `3`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/39-4.md) · [Fresh retry](practice/39-4.md). Move on when you can justify your output on a new case.

- [39.4.1 Demonstrate Transfer in a Chosen Domain](01-demonstrate-transfer-in-a-chosen-domain.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 39.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 39 · 9 of 10 in this chapter**
> 📍 Course step 566 of 579 · Current lesson 39.4
>
> **[Next → 39.4.1 Demonstrate Transfer in a Chosen Domain](01-demonstrate-transfer-in-a-chosen-domain.md#demonstrate-transfer-in-a-chosen-domain)**
>
> [← Previous · 39.3.2 Local Production and Monitoring](../03-required-capstones/02-local-production-and-monitoring.md#local-production-and-monitoring)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-39) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-39-4)
> 🔎 [Open full-size figure](../../assets/figures/39-mastery-assessments-and-capstones/04-specialization-projects/figures/39-4.png)

<!-- learning-navigation: end 39.4 bottom -->
