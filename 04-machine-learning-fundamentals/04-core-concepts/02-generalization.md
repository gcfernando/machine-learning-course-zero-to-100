<!-- node-id: 4.4.2; role: section -->
# Compare training success with new cases
<!-- learning-navigation: start 4.4.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 7 of 12 in this chapter**
> 📍 Course step 71 of 579 · Current lesson 4.4.2
>
> **[Next → 4.4.3 State the assumptions behind a successful learner](03-limits-and-principles.md#state-the-assumptions-behind-a-successful-learner)**
>
> [← Previous · 4.4.1 Name inputs, labels and the candidate family](01-formal-setup.md#name-inputs-labels-and-the-candidate-family)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-4-2)

<!-- learning-navigation: end 4.4.2 top -->

[Home](../../README.md) · [Chapter](../README.md)

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

Can a model remember examples perfectly and still fail on a new one? In this synthetic task, one, two and three items take two, four and six minutes. A memorizer stores those three exact pairs and guesses zero for any unfamiliar count. A fixed trend doubles the count. Both have zero error on the three recorded rows. On a previously hidden count of four, the known synthetic outcome is eight. The memorizer misses by eight and the trend matches it. The data generator defines this outcome; we declare the trend candidate before opening the new example.

**Generalization** is performance on new examples from the target setting. Training error measures the fitting sample. Test error estimates generalization for the test’s sampling conditions. A memorizer can **overfit**, following peculiarities in the fitting sample. A rigid rule can **underfit**, missing a meaningful relationship in both fitting and new data. **Capacity** describes how rich a model’s possible behaviors are. More capacity can help fit structure and can increase sensitivity to the fitting sample.

To understand the bias–variance picture, imagine repeating the entire collection and fitting procedure. For squared error at a fixed input, expected error decomposes into squared bias, variance of fitted predictions and noise variance, under the usual zero-mean noise setup. Bias compares the average fitted prediction with the true conditional mean. Variance measures how predictions change across fitting samples. Irreducible noise is variation in the outcome remaining after the available inputs are known. A single observed training/test gap cannot identify all three terms. The formula is specific to squared loss.

Modern over-parameterized models can exhibit **double descent** as capacity grows, with error rising near interpolation and falling again beyond it under some conditions. This behavior depends on data, optimization and model choice. It does not remove the need for a representative untouched test. Later model-training chapters revisit learning curves with repeated controlled runs.

![Training errors — both zero. New count 4 → true duration 8. Memory fallback 0 misses by 8; trend matches.](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-2.png)

 Read the top box first, then follow the arrows. Training errors — both zero. New count 4 → true duration 8. Memory fallback 0 misses by 8; trend matches. The boxes summarize the declared example; their size has no numerical scale.

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-4-2.py) contains

```python
training = {1: 2, 2: 4, 3: 6}
print(sum(abs(y - training[x]) for x, y in training.items()))
print(sum(abs(y - 2*x) for x, y in training.items()))
new_x, new_y = 4, 8
print(abs(new_y - training.get(new_x, 0)))
print(abs(new_y - 2*new_x))
```

Run

```text
python 04-machine-learning-fundamentals/04-core-concepts/examples/4-4-2.py
```

Expected output

```text
0
0
8
0
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

<a id="quiz-4-4-2"></a>

## Practical quiz

> [!TIP]
> Keep the same training pairs and fixed candidate rules. Predict for a new count of five before opening its synthetic outcome of ten. Compare absolute errors and explain why zero training error did not decide between candidates. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-4-2.md) · [Fresh retry](practice/4-4-2.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)
<!-- learning-navigation: start 4.4.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 7 of 12 in this chapter**
> 📍 Course step 71 of 579 · Current lesson 4.4.2
>
> **[Next → 4.4.3 State the assumptions behind a successful learner](03-limits-and-principles.md#state-the-assumptions-behind-a-successful-learner)**
>
> [← Previous · 4.4.1 Name inputs, labels and the candidate family](01-formal-setup.md#name-inputs-labels-and-the-candidate-family)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-4-2)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-2.png)

<!-- learning-navigation: end 4.4.2 bottom -->
