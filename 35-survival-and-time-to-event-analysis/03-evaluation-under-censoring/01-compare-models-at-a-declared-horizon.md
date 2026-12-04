<!-- node-id: 35.3.1; role: section -->
# Compare Models at a Declared Horizon
<!-- learning-navigation: start 35.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 35 · 7 of 7 in this chapter**
> 📍 Course step 536 of 579 · Current lesson 35.3.1
>
> **[Next → 36 Search and Information Retrieval](../../36-search-and-information-retrieval/README.md#search-and-information-retrieval)**
>
> [← Previous · 35.3 Evaluation Under Censoring](README.md#evaluation-under-censoring)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-35-3-1)

<!-- learning-navigation: end 35.3.1 top -->

**What is a known survivor's contribution at day four?** The Brier score compares predicted survival with observed survival status at the declared horizon. A machine followed beyond day four contributes (1-S)^2 weighted by inverse censoring survival at four. Early failures use the censoring survival just before their failure. Censoring before the horizon leaves that status unknown.

![survival = 0.8 gives 0.05.](../../assets/figures/35-survival-and-time-to-event-analysis/03-evaluation-under-censoring/figures/35-3-1.png)

Follow the input into the calculation. Sum weighted contributions and divide by the original evaluation cohort size. Evaluation requires support from the training censoring distribution.

From the course folder run `python 35-survival-and-time-to-event-analysis/03-evaluation-under-censoring/examples/35-3-1.py`. [Open the script](examples/35-3-1.py).

```python
survival = 0.8
g=0.8
print(round((1-survival)**2/g,3))
```

Expected output

```text
0.05
```

<a id="quiz-35-3-1"></a>

## Practical quiz

> [!TIP]
> Change `survival` to `0.4`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/35-3-1.md) · [Fresh retry](practice/35-3-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)

## Compare fitted predictors on held-out machines

[Run the complete held-out horizon comparison](../heldout-comparison.md). It fits a training Kaplan-Meier baseline andCox model on120machines,evaluates80different machines atdays4and8,andreports IPCW Brier,concordance,dynamic AUC,group calibration andpaired uncertainty. A hand fixture checks the weighting andoriginal-cohort denominator.
<!-- learning-navigation: start 35.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 35 · 7 of 7 in this chapter**
> 📍 Course step 536 of 579 · Current lesson 35.3.1
>
> **[Next → 36 Search and Information Retrieval](../../36-search-and-information-retrieval/README.md#search-and-information-retrieval)**
>
> [← Previous · 35.3 Evaluation Under Censoring](README.md#evaluation-under-censoring)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-35) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-35-3-1)
> 🔎 [Open full-size figure](../../assets/figures/35-survival-and-time-to-event-analysis/03-evaluation-under-censoring/figures/35-3-1.png)

<!-- learning-navigation: end 35.3.1 bottom -->
