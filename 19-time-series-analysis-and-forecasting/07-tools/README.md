<!-- node-id: 19.7; role: topic -->
# Tools
<!-- learning-navigation: start 19.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 19 · 10 of 10 in this chapter**
> 📍 Course step 350 of 579 · Current lesson 19.7
>
> **[Next → 20 Natural language processing](../../20-natural-language-processing-nlp/README.md#natural-language-processing)**
>
> [← Previous · 19.6 Time Series Anomaly Detection and Other Tasks](../06-time-series-anomaly-detection-and-other-tasks/README.md#time-series-anomaly-detection-and-other-tasks)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-19-7)

<!-- learning-navigation: end 19.7 top -->

**What must agree before two forecasting libraries can be compared?** Freeze frequency, cutoff and forecast horizon in a shared contract. One engine returning four days cannot be scored fairly against a two-day request by silently truncating. Check the returned timestamp keys before evaluating levels or intervals.

![days = [6, 7] gives True.](../../assets/figures/19-time-series-analysis-and-forecasting/07-tools/figures/19-7.png)

Follow the input into the calculation. An adapter can translate library-specific period conventions to exact target timestamps. Compare models on the same origin and outcomes.

From the course folder run `python 19-time-series-analysis-and-forecasting/07-tools/examples/19-7.py`. [Open the script](examples/19-7.py).

```python
days = [6, 7]
print(days==[6,7])
```

Expected output

```text
True
```

<a id="quiz-19-7"></a>

## Practical quiz

> [!TIP]
> Change `days` to `[6, 7, 8]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/19-7.md) · [Fresh retry](practice/19-7.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 19.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 19 · 10 of 10 in this chapter**
> 📍 Course step 350 of 579 · Current lesson 19.7
>
> **[Next → 20 Natural language processing](../../20-natural-language-processing-nlp/README.md#natural-language-processing)**
>
> [← Previous · 19.6 Time Series Anomaly Detection and Other Tasks](../06-time-series-anomaly-detection-and-other-tasks/README.md#time-series-anomaly-detection-and-other-tasks)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-19-7)
> 🔎 [Open full-size figure](../../assets/figures/19-time-series-analysis-and-forecasting/07-tools/figures/19-7.png)

<!-- learning-navigation: end 19.7 bottom -->
