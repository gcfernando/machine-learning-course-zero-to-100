<!-- node-id: 15.1.5; role: section -->
# Measure Calibration and Choose a Decision
<!-- learning-navigation: start 15.1.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 7 of 22 in this chapter**
> 📍 Course step 282 of 579 · Current lesson 15.1.5
>
> **[Next → 15.1.6 Evaluate a Policy That Sends Some Cases to People](06-evaluate-a-policy-that-sends-some-cases-to-people.md#evaluate-a-policy-that-sends-some-cases-to-people)**
>
> [← Previous · 15.1.4 Decision Thresholds](04-decision-thresholds.md#decision-thresholds)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-1-5)

<!-- learning-navigation: end 15.1.5 top -->

**Can a calibrated score still be expensive?** With an event probability p, an unnecessary alert costs two points and a missed event costs eight. Expected alert cost is twice the non-event probability. Expected silence cost is eight times p. In the worked case p=0.25, 1.5 points for an alert beats 2 for silence. These costs assume the declared action/outcome table.

![p = 0.25 gives alert.](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-5.png)

Follow the input into the calculation. A probability model and its chosen action have different jobs. Calibrate on one cohort, select policy on another and evaluate once.

From the course folder run `python 15-model-evaluation-selection-and-comparison/01-classification-metrics/examples/15-1-5.py`. [Open the script](examples/15-1-5.py).

```python
p = 0.25
alert=2*(1-p)
silent=8*p
print('alert' if alert<silent else 'silent')
```

Expected output

```text
alert
```

<a id="quiz-15-1-5"></a>

## Practical quiz

> [!TIP]
> Change `p` to `0.1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-1-5.md) · [Fresh retry](practice/15-1-5.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 15.1.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 7 of 22 in this chapter**
> 📍 Course step 282 of 579 · Current lesson 15.1.5
>
> **[Next → 15.1.6 Evaluate a Policy That Sends Some Cases to People](06-evaluate-a-policy-that-sends-some-cases-to-people.md#evaluate-a-policy-that-sends-some-cases-to-people)**
>
> [← Previous · 15.1.4 Decision Thresholds](04-decision-thresholds.md#decision-thresholds)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-1-5)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/01-classification-metrics/figures/15-1-5.png)

<!-- learning-navigation: end 15.1.5 bottom -->
