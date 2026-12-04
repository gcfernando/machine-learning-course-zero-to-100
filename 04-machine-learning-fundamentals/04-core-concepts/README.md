<!-- node-id: 4.4; role: topic -->
# Separate choosing a model from checking it
<!-- learning-navigation: start 4.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 5 of 12 in this chapter**
> 📍 Course step 69 of 579 · Current lesson 4.4
>
> **[Next → 4.4.1 Name inputs, labels and the candidate family](01-formal-setup.md#name-inputs-labels-and-the-candidate-family)**
>
> [← Previous · 4.3 Choose what form the prediction must take](../03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-4)

<!-- learning-navigation: end 4.4 top -->

[Home](../../README.md) · [Chapter](../README.md)

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

What evidence belongs in a model choice? A model turns inputs into an output through a rule. The rule may contain fitted values called parameters. Training chooses those values from permitted examples. Validation compares choices during development. A final test estimates performance after the workflow and action policy have been fixed. A later change needs a fresh test for claims about the changed design.

Suppose we compare two constant guesses for earlier packing times 2, 4 and 6 minutes. Guessing four misses by 2, 0 and 2 minutes. Guessing six misses by 4, 2 and 0. Mean absolute error adds those distances and divides by three. Four therefore has training error 4/3 minutes. Six has error two minutes. Choose four before opening a later time of five minutes. Its later absolute error is one minute.

The candidate family is small and easy to explain. It may underfit real variation. Its training success alone says little about new times. Expanding the candidates after seeing a failure spends that evidence in development. More flexible models, different distributions and unequal action costs need the formal setup and risk lessons below. Use the same observation unit and prediction horizon across comparisons.

![Guess 4 — total error 4 over 3 rows. Guess 6 — total error 6 over 3 rows. Frozen guess 4 — later error 1 minute.](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4.png)

 Read the top box first, then follow the arrows. Guess 4 — total error 4 over 3 rows. Guess 6 — total error 6 over 3 rows. Frozen guess 4 — later error 1 minute. The boxes summarize the declared example; their size has no numerical scale.

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-4.py) contains

```python
training = [2, 4, 6]
for guess in [4, 6]:
    errors = [abs(y - guess) for y in training]
    print(guess, sum(errors), len(errors))
chosen = 4
print(abs(5 - chosen))
```

Run

```text
python 04-machine-learning-fundamentals/04-core-concepts/examples/4-4.py
```

Expected output

```text
4 4 3
6 6 3
1
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

<a id="quiz-4-4"></a>

## Practical quiz

> [!TIP]
> Compare guesses five and seven using training times 3,5,7. Freeze the lower-error guess, then check a later time of eight. Show total and mean training error and later error. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-4.md) · [Fresh retry](practice/4-4.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)

## Sections

- [4.4.1 — Name inputs, labels and the candidate family](01-formal-setup.md)
- [4.4.2 — Compare training success with new cases](02-generalization.md)
- [4.4.3 — State the assumptions behind a successful learner](03-limits-and-principles.md)
- [4.4.4 — Compare fixed parameters with stored examples](04-parametric-and-non-parametric.md)
- [4.4.5 — Choose an action using expected loss](05-risk-and-decisions.md)
<!-- learning-navigation: start 4.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 5 of 12 in this chapter**
> 📍 Course step 69 of 579 · Current lesson 4.4
>
> **[Next → 4.4.1 Name inputs, labels and the candidate family](01-formal-setup.md#name-inputs-labels-and-the-candidate-family)**
>
> [← Previous · 4.3 Choose what form the prediction must take](../03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-4)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/04-core-concepts/figures/4-4.png)

<!-- learning-navigation: end 4.4 bottom -->
