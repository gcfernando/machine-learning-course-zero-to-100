<!-- node-id: 35.1; role: topic -->
# Time-to-Event Data and Observation
<!-- learning-navigation: start 35.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 35 · 2 of 7 in this chapter**
> 📍 Course step 531 of 579 · Current lesson 35.1
>
> **[Next → 35.1.1 Define the Risk Set and Observation Window](01-define-the-risk-set-and-observation-window.md#define-the-risk-set-and-observation-window)**
>
> [← Previous · 35 Survival and Time-to-Event Analysis](../README.md#survival-and-time-to-event-analysis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-35-1)

<!-- learning-navigation: end 35.1 top -->

**What do we learn from a machine still running?** Five machines enter a maintenance study. Two are still operating when observation ends. Each of their records establishes a lower bound on lifetime. Treating its last day as a failure biases the estimate downward. Independent censoring conditional on the modeled variables is an assumption.

![observed = [1, 0, 1, 1, 0] gives 3 failures among 5.](../../assets/figures/35-survival-and-time-to-event-analysis/01-time-to-event-data-and-observation/figures/35-1.png)

Follow the input into the calculation. Keep both follow-up duration and the event indicator for each asset.

From the course folder run `python 35-survival-and-time-to-event-analysis/01-time-to-event-data-and-observation/examples/35-1.py`. [Open the script](examples/35-1.py).

```python
observed = [1, 0, 1, 1, 0]
print(sum(observed), 'failures among',len(observed))
```

Expected output

```text
3 failures among 5
```

<a id="quiz-35-1"></a>

## Practical quiz

> [!TIP]
> Change `observed` to `[0, 0]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/35-1.md) · [Fresh retry](practice/35-1.md). Move on when you can justify your output on a new case.

- [35.1.1 Define the Risk Set and Observation Window](01-define-the-risk-set-and-observation-window.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 35.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 35 · 2 of 7 in this chapter**
> 📍 Course step 531 of 579 · Current lesson 35.1
>
> **[Next → 35.1.1 Define the Risk Set and Observation Window](01-define-the-risk-set-and-observation-window.md#define-the-risk-set-and-observation-window)**
>
> [← Previous · 35 Survival and Time-to-Event Analysis](../README.md#survival-and-time-to-event-analysis)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-35-1)
> 🔎 [Open full-size figure](../../assets/figures/35-survival-and-time-to-event-analysis/01-time-to-event-data-and-observation/figures/35-1.png)

<!-- learning-navigation: end 35.1 bottom -->
