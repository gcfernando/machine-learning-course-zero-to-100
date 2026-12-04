<!-- node-id: 32.3.2; role: section -->
# Learn a rule from examples
<!-- learning-navigation: start 32.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 32 · 8 of 10 in this chapter**
> 📍 Course step 501 of 579 · Current lesson 32.3.2
>
> **[Next → 32.4 Plan a useful second attempt](../04-entry-diagnostic/README.md#plan-a-useful-second-attempt)**
>
> [← Previous · 32.3.1 Predict with a threshold rule](01-threshold-rule.md#predict-with-a-threshold-rule)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-32-3-2)

<!-- learning-navigation: end 32.3.2 top -->

[Course home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

Can known examples help us choose a rule? You will compare three thresholds. A threshold is the smallest count that produces Yes. Begin after the five-order exercise. Choosing a threshold from known examples is a tiny form of fitting.

The training rows are `(2, No), (3, No), (4, Yes), (5, No)`. Use these rows to choose a rule. Declare the candidates 3, 4 and 5 before counting. If candidates tie, choose the smaller threshold.

For threshold 4 the predictions are No, No, Yes, Yes. The first three agree with the labels. Start at zero, add one for the first row, one for the second and one for the third. The fourth adds zero. The result is three correct out of four.

| Threshold | Correct training guesses |
|---:|---:|
| 3 | 2 out of 4 |
| 4 | 3 out of 4 |
| 5 | 2 out of 4 |

![Thresholds 3, 4 and 5 give 2, 3 and 2 correct training guesses out of 4.](../../assets/figures/32-getting-started-from-zero/figures/training.png)

Read the three threshold labels from top to bottom. The middle bar, threshold 4, shows three correct predictions out of four. Each other threshold gives two correct predictions.

```python
training_rows = [(2, False), (3, False), (4, True), (5, False)]
correct = 0
for items, was_late in training_rows:
    prediction = items >= 4
    if prediction == was_late:
        correct = correct + 1
print(correct)
```

Expected output

```text
3
```

Save as `examples/count_training.py` and run `python examples/count_training.py`. Expected output is `3`. `True` represents Yes and `False` represents No. Each pair groups a count and a known outcome. `for` takes pairs one at a time. Two names receive those two values. The `if` line is inside the loop and the count update is inside the decision, shown by eight spaces. The final print starts at the left edge, so it runs after the loop. Add `print(items, prediction, correct)` inside the loop after the decision to inspect the running count.

Run the [full candidate search](../../examples/first_fitted_rule.py) using `python examples/first_fitted_rule.py`. The outer loop tries thresholds in ascending order. `best_correct` starts at -1, a number below zero, so any real count can replace it. The comparison `>` means strictly larger. It preserves the earlier, smaller threshold when counts tie. The output is as follows.

```text
3 2
4 3
5 2
Chosen threshold: 4
Evaluation correct: 2 of 3
```

Freeze threshold 4 before opening the separate evaluation rows `(2, No), (5, No), (6, Yes)`. The predictions are No, Yes, Yes. Two agree. Five items produces a false alarm. Choosing with the training rows and checking with evaluation rows are two distinct actions. Three evaluation rows provide weak evidence about real deliveries. Changing the rule after this check would require fresh evaluation rows to assess the changed rule.

If all training counts print zero, check that `correct` is reset once per candidate in the full program. If Python reports an unknown name, check its spelling. Use only inputs available before the prediction. Keep later outcomes for checking the guesses.

## Practical quiz 32.3.2

<a id="quiz-32-3-2"></a>
For training rows (1, No), (2, No), (3, Yes), (4, Yes), compare thresholds 2, 3 and 4. Freeze the best threshold, then predict the new row with 5 items and observed No. Explain why this row cannot choose the threshold. Attempt this before opening the answer. Produce the requested result and explain how you got it.

<details><summary><strong>Optional hint</strong></summary>

Count correct predictions separately for each candidate.
</details>

[Worked answer](solutions/32-3-2.md) · [Fresh retry](practice/32-3-2.md)

If your result agrees with the answer and you can explain it, continue using the next link. Otherwise reread the example and attempt the fresh retry before opening its answer.

<!-- learning-navigation: start 32.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 32 · 8 of 10 in this chapter**
> 📍 Course step 501 of 579 · Current lesson 32.3.2
>
> **[Next → 32.4 Plan a useful second attempt](../04-entry-diagnostic/README.md#plan-a-useful-second-attempt)**
>
> [← Previous · 32.3.1 Predict with a threshold rule](01-threshold-rule.md#predict-with-a-threshold-rule)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-32) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-32-3-2)
> 🔎 [Open full-size figure](../../assets/figures/32-getting-started-from-zero/figures/training.png)

<!-- learning-navigation: end 32.3.2 bottom -->
