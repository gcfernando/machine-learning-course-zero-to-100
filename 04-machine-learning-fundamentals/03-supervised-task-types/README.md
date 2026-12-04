<!-- node-id: 4.3; role: topic -->
# Choose what form the prediction must take
<!-- learning-navigation: start 4.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 4 of 12 in this chapter**
> 📍 Course step 68 of 579 · Current lesson 4.3
>
> **[Next → 4.4 Separate choosing a model from checking it](../04-core-concepts/README.md#separate-choosing-a-model-from-checking-it)**
>
> [← Previous · 4.2 Match the learning setting to the available feedback](../02-learning-paradigms/README.md#match-the-learning-setting-to-the-available-feedback)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-3)

<!-- learning-navigation: end 4.3 top -->

[Home](../../README.md) · [Chapter](../README.md)

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

What exactly must your program output? A **regression** target is a numerical quantity such as tomorrow’s temperature or sale price. Its errors have units. Predicting 12 minutes when the actual duration is 15 misses by three minutes. A **classification** target chooses categories. Binary classification has two categories such as late/on time. Multiclass classification chooses one among several categories. Multilabel classification can attach several tags to the same record.

An **ordinal** target has an order, such as ratings one through five. A mistake from five to four may have a different consequence than five to one. Define the cost before treating class steps as equal. **Ranking** outputs an ordering, such as documents from most to least useful for a query. Its unit of evaluation is often a query and its candidate list. **Structured prediction** outputs related parts, such as a sequence of entity tags or one category per image pixel. Correctness depends on the structure and label contract.

Here a parcel record needs three outputs for different questions. Twelve minutes is a duration. The string “late” is one binary outcome. The pair fragile and refrigerated contains two independent tags. These target forms require distinct data and evaluation rules. Decide which fields are available when the prediction is made and when the answer can be observed.

![Duration — error 3 minutes. Classification — late. Multilabel — fragile + refrigerated.](../../assets/figures/04-machine-learning-fundamentals/03-supervised-task-types/figures/4-3.png)

 Compare the three kinds of prediction. Duration — error 3 minutes. Classification — late. Multilabel — fragile + refrigerated. The boxes summarize the declared example; their size has no numerical scale.

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-3.py) contains

```python
predicted_minutes = 12
actual_minutes = 15
print(abs(actual_minutes - predicted_minutes))
print("late")
print(["fragile", "refrigerated"])
```

Run

```text
python 04-machine-learning-fundamentals/03-supervised-task-types/examples/4-3.py
```

Expected output

```text
3
late
['fragile', 'refrigerated']
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

<a id="quiz-4-3"></a>

## Practical quiz

> [!TIP]
> For a new order predict 9 minutes when the actual duration is 13. Calculate the absolute error with its unit. Explain whether selecting one service tier from economy/standard/express is multiclass or multilabel. Specify the target for ordering three search hits. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-3.md) · [Fresh retry](practice/4-3.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)
<!-- learning-navigation: start 4.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 4 of 12 in this chapter**
> 📍 Course step 68 of 579 · Current lesson 4.3
>
> **[Next → 4.4 Separate choosing a model from checking it](../04-core-concepts/README.md#separate-choosing-a-model-from-checking-it)**
>
> [← Previous · 4.2 Match the learning setting to the available feedback](../02-learning-paradigms/README.md#match-the-learning-setting-to-the-available-feedback)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-3)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/03-supervised-task-types/figures/4-3.png)

<!-- learning-navigation: end 4.3 bottom -->
