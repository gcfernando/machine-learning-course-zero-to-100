<!-- node-id: 4.4.1; role: section -->
# Name inputs, labels and the candidate family
<!-- learning-navigation: start 4.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 6 of 12 in this chapter**
> 📍 Course step 70 of 579 · Current lesson 4.4.1
>
> **[Next → 4.4.2 Compare training success with new cases](02-generalization.md#compare-training-success-with-new-cases)**
>
> [← Previous · 4.4 Separate choosing a model from checking it](README.md#separate-choosing-a-model-from-checking-it)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-4-1)

<!-- learning-navigation: end 4.4.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

What does one row represent? An **instance** or sample is one order observed at submission. Its **feature** is the number of items known at that moment. Its **target**, also called its label, says whether it was late after the delivery window ended. An input discovered after that moment cannot help a real prediction made earlier.

Our **hypothesis space** is the set of all rules under consideration. Here it contains two cutoffs, three and five. A **model** is one rule from that space. Its cutoff is a parameter when training selects it. A **hyperparameter** sets how the learning procedure searches or represents rules, such as a tree’s maximum depth. A project may choose candidate cutoffs manually, so record which choice was learned and which was fixed in advance.

Use training rows (1,No), (4,Yes), (6,Yes). Under cutoff three, all agree. Under five, four is wrongly predicted No. **Loss** measures the mistake on one example. Zero-one loss is zero for agreement and one for error. **Empirical risk** is the average loss on the fitting sample. Minimizing it over the declared candidate family is empirical risk minimization. Three has empirical risk zero and five has risk one third.

In notation, x names an input, y the observed answer and h(x) the rule’s output. “h of x” means apply h to x. The average loss is the sum of row losses divided by the row count. The i.i.d. assumption says observations are independent and follow the same underlying distribution. Repeated customers, nearby times or changing operating conditions can violate it. Later chapters select group/time splits to reflect the deployment question. Three rows cannot establish the assumption.

![Instance — one order at submission. Feature count → cutoff rule → predicted label. Observed outcome arrives after the horizon.](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-1.png)

 Read the top box first, then follow the arrows. Instance — one order at submission. Feature count → cutoff rule → predicted label. Observed outcome arrives after the horizon. The boxes summarize the declared example; their size has no numerical scale.

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-4-1.py) contains

```python
rows = [(1, False), (4, True), (6, True)]
for cutoff in [3, 5]:
    losses = [int((x >= cutoff) != y) for x, y in rows]
    print(cutoff, losses, round(sum(losses) / len(losses), 3))
```

Run

```text
python 04-machine-learning-fundamentals/04-core-concepts/examples/4-4-1.py
```

Expected output

```text
3 [0, 0, 0] 0.0
5 [0, 1, 0] 0.333
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

<a id="quiz-4-4-1"></a>

## Practical quiz

> [!TIP]
> For (2,No), (3,Yes), (7,Yes), calculate zero-one losses for cutoffs three and five. Name the feature, target and two-rule hypothesis space. Explain why delivery duration is forbidden as a pre-delivery feature. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-4-1.md) · [Fresh retry](practice/4-4-1.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)
<!-- learning-navigation: start 4.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 6 of 12 in this chapter**
> 📍 Course step 70 of 579 · Current lesson 4.4.1
>
> **[Next → 4.4.2 Compare training success with new cases](02-generalization.md#compare-training-success-with-new-cases)**
>
> [← Previous · 4.4 Separate choosing a model from checking it](README.md#separate-choosing-a-model-from-checking-it)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-4-1)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4-1.png)

<!-- learning-navigation: end 4.4.1 bottom -->
