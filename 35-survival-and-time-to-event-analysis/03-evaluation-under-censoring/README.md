<!-- node-id: 35.3; role: topic -->
# Evaluation Under Censoring
<!-- learning-navigation: start 35.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 35 · 6 of 7 in this chapter**
> 📍 Course step 535 of 579 · Current lesson 35.3
>
> **[Next → 35.3.1 Compare Models at a Declared Horizon](01-compare-models-at-a-declared-horizon.md#compare-models-at-a-declared-horizon)**
>
> [← Previous · 35.2.1 Estimate Survival and Fit a Cox Model](../02-estimation-and-modeling/01-estimate-survival-and-fit-a-cox-model.md#estimate-survival-and-fit-a-cox-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-35-3)

<!-- learning-navigation: end 35.3 top -->

**Which pairs can rank a time-to-event prediction?** If the earlier observed time is a failure, we know that asset failed before the later observation. When the earlier observation is censored, their failure order is unknown. Use distinct observed times for this exercise.

![early_event = 1 gives concordant.](../../assets/figures/35-survival-and-time-to-event-analysis/03-evaluation-under-censoring/figures/35-3.png)

Follow the input into the calculation. Higher score means greater risk in this exercise. A known earlier failure with lower predicted risk is discordant. Equal risk scores are tied predictions and receive half credit when computing a concordance index.

From the course folder run `python 35-survival-and-time-to-event-analysis/03-evaluation-under-censoring/examples/35-3.py`. [Open the script](examples/35-3.py).

```python
early_event = 1
earlier_score,later_score=0.8,0.2
if not early_event:
    result = 'unknown'
elif earlier_score > later_score:
    result = 'concordant'
elif earlier_score < later_score:
    result = 'discordant'
else:
    result = 'tied prediction'
print(result)
```

Expected output

```text
concordant
```

<a id="quiz-35-3"></a>

## Practical quiz

> [!TIP]
> Change `early_event` to `0`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/35-3.md) · [Fresh retry](practice/35-3.md). Move on when you can justify your output on a new case.

- [35.3.1 Compare Models at a Declared Horizon](01-compare-models-at-a-declared-horizon.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 35.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 35 · 6 of 7 in this chapter**
> 📍 Course step 535 of 579 · Current lesson 35.3
>
> **[Next → 35.3.1 Compare Models at a Declared Horizon](01-compare-models-at-a-declared-horizon.md#compare-models-at-a-declared-horizon)**
>
> [← Previous · 35.2.1 Estimate Survival and Fit a Cox Model](../02-estimation-and-modeling/01-estimate-survival-and-fit-a-cox-model.md#estimate-survival-and-fit-a-cox-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-35-3)
> 🔎 [Open full-size figure](../../assets/figures/35-survival-and-time-to-event-analysis/03-evaluation-under-censoring/figures/35-3.png)

<!-- learning-navigation: end 35.3 bottom -->
