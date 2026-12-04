<!-- node-id: 19.3.1; role: section -->
# Backtest With a Fixed Forecast Origin
<!-- learning-navigation: start 19.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 19 · 6 of 10 in this chapter**
> 📍 Course step 346 of 579 · Current lesson 19.3.1
>
> **[Next → 19.4 Deep Learning for Time Series](../04-deep-learning-for-time-series/README.md#deep-learning-for-time-series)**
>
> [← Previous · 19.3 Machine Learning for Forecasting](README.md#machine-learning-for-forecasting)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-19-3-1)

<!-- learning-navigation: end 19.3.1 top -->

**Where does the forecast stop seeing observations?** Freeze the origin after a known level of ten. A recursive rule adds two each step and feeds its own predictions back in. Three steps out gives sixteen without opening later sales. Direct models fit separate horizons, while multi-output models return a vector at once. A late covariate cannot enter any horizon unless it was known at this origin.

![horizon = 3 gives 16.](../../assets/figures/19-time-series-analysis-and-forecasting/03-machine-learning-for-forecasting/figures/19-3-1.png)

Follow the input into the calculation. Recursive forecast errors can propagate. Check every horizon separately against an origin-matched baseline.

From the course folder run `python 19-time-series-analysis-and-forecasting/03-machine-learning-for-forecasting/examples/19-3-1.py`. [Open the script](examples/19-3-1.py).

```python
horizon = 3
level=10
for _ in range(horizon):
    level+=2
print(level)
```

Expected output

```text
16
```

<a id="quiz-19-3-1"></a>

## Practical quiz

> [!TIP]
> Change `horizon` to `1`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/19-3-1.md) · [Fresh retry](practice/19-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 19.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 19 · 6 of 10 in this chapter**
> 📍 Course step 346 of 579 · Current lesson 19.3.1
>
> **[Next → 19.4 Deep Learning for Time Series](../04-deep-learning-for-time-series/README.md#deep-learning-for-time-series)**
>
> [← Previous · 19.3 Machine Learning for Forecasting](README.md#machine-learning-for-forecasting)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-19-3-1)
> 🔎 [Open full-size figure](../../assets/figures/19-time-series-analysis-and-forecasting/03-machine-learning-for-forecasting/figures/19-3-1.png)

<!-- learning-navigation: end 19.3.1 bottom -->
