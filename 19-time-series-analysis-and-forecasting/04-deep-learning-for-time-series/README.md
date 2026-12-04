<!-- node-id: 19.4; role: topic -->
# Deep Learning for Time Series
<!-- learning-navigation: start 19.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 19 · 7 of 10 in this chapter**
> 📍 Course step 347 of 579 · Current lesson 19.4
>
> **[Next → 19.5 Evaluation for Time Series](../05-evaluation-for-time-series/README.md#evaluation-for-time-series)**
>
> [← Previous · 19.3.1 Backtest With a Fixed Forecast Origin](../03-machine-learning-for-forecasting/01-backtest-with-a-fixed-forecast-origin.md#backtest-with-a-fixed-forecast-origin)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-19-4)

<!-- learning-navigation: end 19.4 top -->

**What history can a causal convolution read?** One causal filter gives the current reading weight one half, the previous reading one quarter and the reading before that one quarter. These declared weights illustrate one neural operation. A temporal convolutional network learns filter weights across examples; it must still mask the future. Probabilistic recurrent models predict distributions instead of only a mean.

![last_three = [2, 4, 8] gives 5.5.](../../assets/figures/19-time-series-analysis-and-forecasting/04-deep-learning-for-time-series/figures/19-4.png)

Follow the input into the calculation. The latest time gets the largest weight in this filter. Reversing the sequence can change its output.

From the course folder run `python 19-time-series-analysis-and-forecasting/04-deep-learning-for-time-series/examples/19-4.py`. [Open the script](examples/19-4.py).

```python
last_three = [2, 4, 8]
a,b,c=last_three
print(.25*a+.25*b+.5*c)
```

Expected output

```text
5.5
```

<a id="quiz-19-4"></a>

## Practical quiz

> [!TIP]
> Change `last_three` to `[4, 4, 4]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/19-4.md) · [Fresh retry](practice/19-4.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 19.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 19 · 7 of 10 in this chapter**
> 📍 Course step 347 of 579 · Current lesson 19.4
>
> **[Next → 19.5 Evaluation for Time Series](../05-evaluation-for-time-series/README.md#evaluation-for-time-series)**
>
> [← Previous · 19.3.1 Backtest With a Fixed Forecast Origin](../03-machine-learning-for-forecasting/01-backtest-with-a-fixed-forecast-origin.md#backtest-with-a-fixed-forecast-origin)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-19) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-19-4)
> 🔎 [Open full-size figure](../../assets/figures/19-time-series-analysis-and-forecasting/04-deep-learning-for-time-series/figures/19-4.png)

<!-- learning-navigation: end 19.4 bottom -->
