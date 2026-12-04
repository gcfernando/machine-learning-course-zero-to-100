<!-- node-id: 4.1; role: topic -->
# Decide whether examples should choose the rule
<!-- learning-navigation: start 4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 2 of 12 in this chapter**
> 📍 Course step 66 of 579 · Current lesson 4.1
>
> **[Next → 4.2 Match the learning setting to the available feedback](../02-learning-paradigms/README.md#match-the-learning-setting-to-the-available-feedback)**
>
> [← Previous · 4 Machine learning fundamentals](../README.md#machine-learning-fundamentals)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-1)

<!-- learning-navigation: end 4.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

Will a parcel order arrive late? You already used a cutoff in Chapter 32. A cutoff chosen by a person is a hand-written rule. A learning procedure compares candidate rules using recorded examples and selects one by a declared criterion. The task is predicting lateness. Experience consists of earlier orders with known outcomes. Performance here means the number of incorrect predictions on separate future orders.

Use training counts 1, 2, 4 and 5, with outcomes No, No, Yes and Yes. A cutoff of three predicts No, No, Yes, Yes and makes zero training mistakes. A cutoff of five misses the four-item late order and makes one mistake. Choose cutoff three using those training outcomes alone. Open the two evaluation orders only after that choice is fixed. Their counts are three and six, both late. Both predictions are Yes. Two examples give a small check and considerable uncertainty about future deliveries.

**Artificial intelligence (AI)** is the broader study of systems that perform tasks involving capabilities such as reasoning, perception or planning. **Machine learning (ML)** fits behavior using data and a learning criterion. **Deep learning** uses neural networks with multiple representation layers. **Data science** includes framing questions, collecting and analyzing data, communicating evidence and building useful systems. These activities overlap. A sorting algorithm can support an AI system without learning. A rule can be the appropriate tool when the decision is fully specified or data are sparse.

Common applications include predicting a number, choosing a category, ordering search results, grouping similar records, generating text or images, and controlling actions over time. Each needs its own meaningful check. A lawful shipping fee formula should usually be implemented directly. A forecast may need historical examples because the future outcome is uncertain.

![Training cutoff 3 — 0 mistakes. Training cutoff 5 — 1 mistake. Frozen cutoff 3 — 0 of 2 evaluation mistakes.](../../assets/figures/04-machine-learning-fundamentals/01-what-is-machine-learning/figures/4-1.png)

 Read the top box first, then follow the arrows. Training cutoff 3 — 0 mistakes. Training cutoff 5 — 1 mistake. Frozen cutoff 3 — 0 of 2 evaluation mistakes. The boxes summarize the declared example; their size has no numerical scale.

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-1.py) contains

```python
training = [(1, False), (2, False), (4, True), (5, True)]
for cutoff in [3, 5]:
    mistakes = sum((count >= cutoff) != late for count, late in training)
    print(cutoff, mistakes)
chosen = 3
evaluation = [(3, True), (6, True)]
print(sum((count >= chosen) != late for count, late in evaluation))
```

Run

```text
python 04-machine-learning-fundamentals/01-what-is-machine-learning/examples/4-1.py
```

Expected output

```text
3 0
5 1
0
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

**Relationships and differences between these disciplines.** A fixed rule can route a parcel without learning. A fitted classifier learns where to route it from examples. A neural classifier is one kind of fitted classifier. Data science also covers measuring how well either approach works. A generative model could instead write a proposed delivery note.

<a id="quiz-4-1"></a>

## Practical quiz

> [!TIP]
> A store charges exactly two currency units per parcel by policy. Another wants to predict tomorrow’s demand from historical demand. Decide which question warrants learning. For training rows (1,No), (3,Yes), (4,Yes), compare cutoffs two and four and freeze your choice. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-1.md) · [Fresh retry](practice/4-1.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)
<!-- learning-navigation: start 4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 2 of 12 in this chapter**
> 📍 Course step 66 of 579 · Current lesson 4.1
>
> **[Next → 4.2 Match the learning setting to the available feedback](../02-learning-paradigms/README.md#match-the-learning-setting-to-the-available-feedback)**
>
> [← Previous · 4 Machine learning fundamentals](../README.md#machine-learning-fundamentals)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-1)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/01-what-is-machine-learning/figures/4-1.png)

<!-- learning-navigation: end 4.1 bottom -->
