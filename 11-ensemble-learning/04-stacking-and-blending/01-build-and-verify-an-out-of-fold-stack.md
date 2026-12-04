<!-- node-id: 11.4.1; role: section -->
# Build and Verify an Out-of-Fold Stack
<!-- learning-navigation: start 11.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 11 · 11 of 12 in this chapter**
> 📍 Course step 217 of 579 · Current lesson 11.4.1
>
> **[Next → 11.5 Practical Considerations](../05-practical-considerations/README.md#practical-considerations)**
>
> [← Previous · 11.4 Stacking and Blending](README.md#stacking-and-blending)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-11-4-1)

<!-- learning-navigation: end 11.4.1 top -->

**Did a fold see the row it predicted?** Split four training targets into two folds of two. For this transparent baseline, the prediction on a fold equals the mean of the other fold's targets. Out-of-fold predictions preserve row order and can be joined to labels to train a stacker. A real meta-validation requires a separate outer split.

![targets = [2, 4, 6, 8] gives [7, 7, 3, 3].](../../assets/figures/11-ensemble-learning/04-stacking-and-blending/figures/11-4-1.png)

Follow the input into the calculation. Adding a final test row to either slice would break the contract. Refit base learners on the permitted full training set only after building the stacker.

From the course folder run `python 11-ensemble-learning/04-stacking-and-blending/examples/11-4-1.py`. [Open the script](examples/11-4-1.py).

```python
targets = [2, 4, 6, 8]
from statistics import mean
out = [mean(targets[2:])]*2 + [mean(targets[:2])]*2
print(out)
```

Expected output

```text
[7, 7, 3, 3]
```

<a id="quiz-11-4-1"></a>

## Practical quiz

> [!TIP]
> Change `targets` to `[0, 2, 8, 10]`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/11-4-1.md) · [Fresh retry](practice/11-4-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 11.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 11 · 11 of 12 in this chapter**
> 📍 Course step 217 of 579 · Current lesson 11.4.1
>
> **[Next → 11.5 Practical Considerations](../05-practical-considerations/README.md#practical-considerations)**
>
> [← Previous · 11.4 Stacking and Blending](README.md#stacking-and-blending)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-11) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-11-4-1)
> 🔎 [Open full-size figure](../../assets/figures/11-ensemble-learning/04-stacking-and-blending/figures/11-4-1.png)

<!-- learning-navigation: end 11.4.1 bottom -->
