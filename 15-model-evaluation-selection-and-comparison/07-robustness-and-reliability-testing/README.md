<!-- node-id: 15.7; role: topic -->
# Robustness and Reliability Testing
<!-- learning-navigation: start 15.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 15 · 20 of 22 in this chapter**
> 📍 Course step 295 of 579 · Current lesson 15.7
>
> **[Next → 15.8 Offline vs. Online Evaluation](../08-offline-vs-online-evaluation/README.md#offline-vs-online-evaluation)**
>
> [← Previous · 15.6.4 Compare Paired Results and Practical Effects](../06-model-selection-and-comparison/04-compare-paired-results-and-practical-effects.md#compare-paired-results-and-practical-effects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-15-7)

<!-- learning-navigation: end 15.7 top -->

**What changes when the target mix shifts?** Two stable subgroup error rates of 10% and 40% can yield different overall error when the high-risk subgroup grows. Weight each error rate by its population share. An observed mix change is reason to investigate; future accuracy still depends on outcomes.

![risk_share = 0.2 gives 0.16.](../../assets/figures/15-model-evaluation-selection-and-comparison/07-robustness-and-reliability-testing/figures/15-7.png)

Follow the input into the calculation. This scenario holds conditional error fixed. Stress results depend on that assumption.

From the course folder run `python 15-model-evaluation-selection-and-comparison/07-robustness-and-reliability-testing/examples/15-7.py`. [Open the script](examples/15-7.py).

```python
risk_share = 0.2
print(round((1-risk_share)*.1+risk_share*.4,2))
```

Expected output

```text
0.16
```

<a id="quiz-15-7"></a>

## Practical quiz

> [!TIP]
> Change `risk_share` to `0.5`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/15-7.md) · [Fresh retry](practice/15-7.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 15.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 15 · 20 of 22 in this chapter**
> 📍 Course step 295 of 579 · Current lesson 15.7
>
> **[Next → 15.8 Offline vs. Online Evaluation](../08-offline-vs-online-evaluation/README.md#offline-vs-online-evaluation)**
>
> [← Previous · 15.6.4 Compare Paired Results and Practical Effects](../06-model-selection-and-comparison/04-compare-paired-results-and-practical-effects.md#compare-paired-results-and-practical-effects)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-15) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-15-7)
> 🔎 [Open full-size figure](../../assets/figures/15-model-evaluation-selection-and-comparison/07-robustness-and-reliability-testing/figures/15-7.png)

<!-- learning-navigation: end 15.7 bottom -->
