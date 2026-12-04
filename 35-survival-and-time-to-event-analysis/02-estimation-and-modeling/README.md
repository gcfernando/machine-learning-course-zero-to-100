<!-- node-id: 35.2; role: topic -->
# Estimation and Modeling
<!-- learning-navigation: start 35.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 35 · 4 of 7 in this chapter**
> 📍 Course step 533 of 579 · Current lesson 35.2
>
> **[Next → 35.2.1 Estimate Survival and Fit a Cox Model](01-estimate-survival-and-fit-a-cox-model.md#estimate-survival-and-fit-a-cox-model)**
>
> [← Previous · 35.1.1 Define the Risk Set and Observation Window](../01-time-to-event-data-and-observation/01-define-the-risk-set-and-observation-window.md#define-the-risk-set-and-observation-window)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-35-2)

<!-- learning-navigation: end 35.2 top -->

**How do successive conditional chances combine?** Kaplan–Meier multiplies the fractions surviving each event time. Suppose five units enter, one fails, then one surviving unit is censored before the next failure. The first factor is 4/5. Three units remain at risk for the second event.

![next_risk = 3 gives 0.533.](../../assets/figures/35-survival-and-time-to-event-analysis/02-estimation-and-modeling/figures/35-2.png)

Follow the input into the calculation. Censoring reduces future risk sets. It causes no downward step at its own time.

From the course folder run `python 35-survival-and-time-to-event-analysis/02-estimation-and-modeling/examples/35-2.py`. [Open the script](examples/35-2.py).

```python
next_risk = 3
print(round((4/5)*(1-1/next_risk),3))
```

Expected output

```text
0.533
```

<a id="quiz-35-2"></a>

## Practical quiz

> [!TIP]
> Change `next_risk` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/35-2.md) · [Fresh retry](practice/35-2.md). Move on when you can justify your output on a new case.

- [35.2.1 Estimate Survival and Fit a Cox Model](01-estimate-survival-and-fit-a-cox-model.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 35.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 35 · 4 of 7 in this chapter**
> 📍 Course step 533 of 579 · Current lesson 35.2
>
> **[Next → 35.2.1 Estimate Survival and Fit a Cox Model](01-estimate-survival-and-fit-a-cox-model.md#estimate-survival-and-fit-a-cox-model)**
>
> [← Previous · 35.1.1 Define the Risk Set and Observation Window](../01-time-to-event-data-and-observation/01-define-the-risk-set-and-observation-window.md#define-the-risk-set-and-observation-window)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-35-2)
> 🔎 [Open full-size figure](../../assets/figures/35-survival-and-time-to-event-analysis/02-estimation-and-modeling/figures/35-2.png)

<!-- learning-navigation: end 35.2 bottom -->
