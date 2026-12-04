<!-- node-id: 4.2; role: topic -->
# Match the learning setting to the available feedback
<!-- learning-navigation: start 4.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 04 · 3 of 12 in this chapter**
> 📍 Course step 67 of 579 · Current lesson 4.2
>
> **[Next → 4.3 Choose what form the prediction must take](../03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take)**
>
> [← Previous · 4.1 Decide whether examples should choose the rule](../01-what-is-machine-learning/README.md#decide-whether-examples-should-choose-the-rule)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-4-2)

<!-- learning-navigation: end 4.2 top -->

[Home](../../README.md) · [Chapter](../README.md)

You need the [first prediction exercise](../../32-getting-started-from-zero/03-first-prediction/01-threshold-rule.md), [counting and units](../../33-math-bridge/01-arithmetic/README.md) and basic Python lists and loops for this lesson. Read the worked arithmetic before running the program. Allow about 20 minutes for the explanation and 15 for independent practice. These are study estimates.

What feedback can a learner use? Start with four parcel counts and two recorded outcomes. In **supervised learning**, each fitting example has an input and a label, the answer to predict. Linear or logistic regression, trees, random forests, SVMs, nearest neighbors, Naive Bayes and boosting are examples. Chapter 10 teaches their assumptions.

In **unsupervised learning**, examples have no target labels for the structure being explored. Clustering groups records, dimensionality reduction represents them with fewer coordinates, and anomaly detection finds unusual cases. Examples include K-Means, DBSCAN, hierarchical clustering, Gaussian mixtures, PCA, t-SNE, Isolation Forest, One-Class SVM and Apriori association rules. Chapter 12 explains their different objectives. A discovered group needs interpretation and validation.

**Semi-supervised learning** combines a few labeled examples with additional unlabeled ones. Self-training, co-training and label propagation depend on assumptions linking unlabeled structure to the target. An incorrect pseudo-label can reinforce itself. **Self-supervised learning** derives a training task from the data itself, such as hiding a word and predicting it, predicting the next token, or comparing related views. Chapter 13 develops representation learning before adaptation to a labeled task.

**Reinforcement learning** learns a policy, a rule for choosing actions, from interactions and rewards over time. A delivery robot may receive rewards for safe arrival and costs for collisions. Q-learning, DQN and policy gradients learn from such feedback. Monte Carlo Tree Search is a planning procedure that can use a learned model or value estimate. Chapter 24 distinguishes planning from learning. Immediate reward alone can miss delayed consequences.

Batch learning fits on a fixed dataset. Online learning updates as examples arrive. Transfer learning reuses learned information for a new task. Multi-task learning fits related tasks jointly. Active learning selects examples whose labels should be requested. Federated learning coordinates fitting across data held at separate sites. It needs explicit privacy and security controls because shared updates can expose information.

In the code, None marks an outcome not yet supplied. Two labeled rows can support a tiny supervised exercise. The two unlabeled rows do not become known answers merely because a model guesses them.

![Known outcomes — 2. Unlabeled records — 2. Hidden-word target — the.](../../assets/figures/04-machine-learning-fundamentals/02-learning-paradigms/figures/4-2.png)

 Compare the three learning settings. Known outcomes — 2. Unlabeled records — 2. Hidden-word target — the. The boxes summarize the declared example; their size has no numerical scale.

## Run and inspect

Open a terminal in the course folder containing the main README.md. Python 3.12.10 on Windows was tested. The example uses only the standard library. The [supplied script](examples/4-2.py) contains

```python
outcomes = [False, True, None, None]
print(sum(value is not None for value in outcomes))
print(sum(value is None for value in outcomes))
words = ["deliver", "the", "parcel"]
print(words[1])
```

Run

```text
python 04-machine-learning-fundamentals/02-learning-paradigms/examples/4-2.py
```

Expected output

```text
2
2
the
```

The example uses plain Python. Square brackets hold a list or select an item. Parentheses after a function name pass its inputs. `for` repeats the indented action. `sum` adds values, `len` counts them and `abs` gives distance without a sign. `==` compares values and `!=` asks whether they differ. `>=` means at least. A stored name receives a value with `=`. In a compact list expression the loop builds one result per input. Boolean True contributes one and False zero when counted with sum. A `lambda` names a short calculation for sorting or comparison. `round(value, 3)` displays a value to three decimal places. Revisit the [Python fundamentals](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) for first-use examples of these constructs.

Trace the first value in the output back to the inputs in the explanation. If the file cannot be found, check the current folder and use the exact relative path above. If you see a name or indentation error, compare the spelling and spaces with the supplied file. Keep the declared training/evaluation roles when changing an example. Use the fresh case below for your next calculation.

<a id="quiz-4-2"></a>

## Practical quiz

> [!TIP]
> You have outcomes [Yes,None,No,None,None]. Count known and missing labels. A second job hides the middle word in “pack this box.” Name both settings and identify where the second target comes from. Show your calculation, run the changed program and interpret the result in one or two sentences. Use only the fitting inputs for choices. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Write one row of the calculation on paper first. Identify its unit, output contract and permitted information before repeating it for the rest.

</details>

[Worked answer](solutions/4-2.md) · [Fresh retry](practice/4-2.md)

**Readiness check.** Continue when your output agrees with the checked answer and you can explain the modeling or action choice. If you needed help, revisit this worked example, close the answer and attempt the fresh retry before opening its solution.

[Sources](../sources.md)
<!-- learning-navigation: start 4.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 04 · 3 of 12 in this chapter**
> 📍 Course step 67 of 579 · Current lesson 4.2
>
> **[Next → 4.3 Choose what form the prediction must take](../03-supervised-task-types/README.md#choose-what-form-the-prediction-must-take)**
>
> [← Previous · 4.1 Decide whether examples should choose the rule](../01-what-is-machine-learning/README.md#decide-whether-examples-should-choose-the-rule)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-04) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-4-2)
> 🔎 [Open full-size figure](../../assets/figures/04-machine-learning-fundamentals/02-learning-paradigms/figures/4-2.png)

<!-- learning-navigation: end 4.2 bottom -->
