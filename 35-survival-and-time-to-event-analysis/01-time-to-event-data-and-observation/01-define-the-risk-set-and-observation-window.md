<!-- node-id: 35.1.1; role: section -->
# Define the Risk Set and Observation Window
<!-- learning-navigation: start 35.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 35 · 3 of 7 in this chapter**
> 📍 Course step 532 of 579 · Current lesson 35.1.1
>
> **[Next → 35.2 Estimation and Modeling](../02-estimation-and-modeling/README.md#estimation-and-modeling)**
>
> [← Previous · 35.1 Time-to-Event Data and Observation](README.md#time-to-event-data-and-observation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-35-1-1)

<!-- learning-navigation: end 35.1.1 top -->

**Which machines can fail at day three?** Units enter at different times. With entry strictly before the instant and exit at or after it, a unit censored at the instant belongs in the risk set just before events are counted. Fix this convention when multiple timestamps coincide.

![day = 3 gives 2.](../../assets/figures/35-survival-and-time-to-event-analysis/01-time-to-event-data-and-observation/figures/35-1-1.png)

Follow the input into the calculation. Drawing the three intervals lets you see exactly where the study observes each machine.

From the course folder run `python 35-survival-and-time-to-event-analysis/01-time-to-event-data-and-observation/examples/35-1-1.py`. [Open the script](examples/35-1-1.py).

```python
day = 3
intervals=[(0,3),(2,5),(3,4)]
print(sum(entry<day<=exit for entry,exit in intervals))
```

Expected output

```text
2
```

<a id="quiz-35-1-1"></a>

## Practical quiz

> [!TIP]
> Change `day` to `2`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/35-1-1.md) · [Fresh retry](practice/35-1-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 35.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 35 · 3 of 7 in this chapter**
> 📍 Course step 532 of 579 · Current lesson 35.1.1
>
> **[Next → 35.2 Estimation and Modeling](../02-estimation-and-modeling/README.md#estimation-and-modeling)**
>
> [← Previous · 35.1 Time-to-Event Data and Observation](README.md#time-to-event-data-and-observation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-35-1-1)
> 🔎 [Open full-size figure](../../assets/figures/35-survival-and-time-to-event-analysis/01-time-to-event-data-and-observation/figures/35-1-1.png)

<!-- learning-navigation: end 35.1.1 bottom -->
