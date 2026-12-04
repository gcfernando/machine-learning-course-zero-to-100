<!-- node-id: 4.4.3; role: section -->
# State the assumptions behind a successful learner
<!-- learning-navigation: start 4.4.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 8 of 12 in this chapter**
> 📍 Course step 72 of 579 · Current lesson 4.4.3
>
> **[Next → 4.4.4 Compare fixed parameters with stored examples](04-parametric-and-non-parametric.md#compare-fixed-parameters-with-stored-examples)**
>
> [← Previous · 4.4.2 Compare training success with new cases](02-generalization.md#compare-training-success-with-new-cases)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-4-3)

<!-- learning-navigation: end 4.4.3 top -->

[Home](../../README.md) · [Chapter](../README.md)

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

Why can a method work well on one task and poorly on another? Suppose an input can be A or B and its outcome is either zero or one. There are four possible complete labelings: 00, 01, 10 and 11. Seeing that A has label zero leaves two possibilities for B. A learner needs an assumption to prefer one. That preference is an **inductive bias**. Favoring simpler rules is one such preference, often associated with Occam’s razor. Simplicity must still be checked on the actual task.

The **No Free Lunch** idea concerns averaging performance across all possible labelings under particular uniform assumptions. It prevents claiming a universally superior learner without specifying task structure. Real problems have structure, which is exactly why domain assumptions can help. A method’s success still needs task-specific evidence.

The **curse of dimensionality** describes difficulties that arise as the number of input directions grows. If each direction has ten intervals, a grid with one direction has ten cells, two has one hundred, and six has one million. Keeping equal coverage by this grid requires far more observations. A real problem with low-dimensional structure may avoid that worst-case burden. Distances can also lose useful contrast in high dimensions. Feature selection and representation learning impose further assumptions to make estimation feasible.

Advanced bridge. **PAC learning** asks for probably approximately correct performance under a declared distribution and hypothesis class. Its probability qualifier concerns the random fitting sample, and its approximation qualifier concerns risk. **VC dimension** describes the largest point set on which a class can realize every binary labeling, called shattering. A class that realizes all four labelings on these two distinct points shatters them. This finite example alone does not determine its behavior on larger sets. Generalization bounds link sample size, confidence and class complexity under stated assumptions; they are usually bounds rather than exact forecasts of practical accuracy.

![Two points — 4 possible binary labelings. One observed label leaves 2 possible completions. Ten bins in each of six dimensions give 10⁶ = 1,000,000 cells.](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-3.png)

 Read the top box first, then follow the arrows. Two points — 4 possible binary labelings. One observed label leaves 2 possible completions. Ten bins in each of six dimensions give 10⁶ = 1,000,000 cells. The boxes summarize the declared example; their size has no numerical scale.

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-4-3.py) contains

```python
labelings = [(0, 0), (0, 1), (1, 0), (1, 1)]
print([pair for pair in labelings if pair[0] == 0])
for dimensions in [1, 2, 6]:
    print(dimensions, 10 ** dimensions)
```

Run

```text
python 04-machine-learning-fundamentals/04-core-concepts/examples/4-4-3.py
```

Expected output

```text
[(0, 0), (0, 1)]
1 10
2 100
6 1000000
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

<a id="quiz-4-4-3"></a>

## Practical quiz

> [!TIP]
> Now A has label one. List the remaining possibilities for B. With five bins in each of four directions, calculate the number of cells. Explain which assumption would let you prefer one completion. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-4-3.md) · [Fresh retry](practice/4-4-3.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)
<!-- learning-navigation: start 4.4.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 8 of 12 in this chapter**
> 📍 Course step 72 of 579 · Current lesson 4.4.3
>
> **[Next → 4.4.4 Compare fixed parameters with stored examples](04-parametric-and-non-parametric.md#compare-fixed-parameters-with-stored-examples)**
>
> [← Previous · 4.4.2 Compare training success with new cases](02-generalization.md#compare-training-success-with-new-cases)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-4-3)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-3.png)

<!-- learning-navigation: end 4.4.3 bottom -->
