<!-- node-id: 13.1.2; role: section -->
# Compare classical label-sharing methods
<!-- learning-navigation: start 13.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 4 of 14 in this chapter**
> 📍 Course step 245 of 579 · Current lesson 13.1.2
>
> **[Next → 13.1.3 Use consistency without inventing target evidence](03-use-consistency-without-inventing-target-evidence.md#use-consistency-without-inventing-target-evidence)**
>
> [← Previous · 13.1.1 Check smoothness and cluster assumptions](01-check-smoothness-and-cluster-assumptions.md#check-smoothness-and-cluster-assumptions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-1-2)

<!-- learning-navigation: end 13.1.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which predictions should become training labels? Self-training fits labeled rows, predicts unlabeled rows and adds only sufficiently confident pseudo-labels. A model can reinforce its own mistakes, so inspect calibration and class coverage on independent development data. Co-training asks models using different feature views to teach each other; useful views and appropriate conditional assumptions matter.

Label propagation diffuses labels through a similarity graph. Label spreading adds regularization and can soften labeled-node influence. Transductive SVMs choose a low-density margin using unlabeled points, producing a harder nonconvex optimization problem. The numerical example demonstrates confidence selection only; a full self-training loop must preserve original-label provenance and fixed evaluation.

![Probabilities.95,.6,.9 maximum. Confidence threshold.9. Keep rows0 and2. Record pseudo-label provenance.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.1.2.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/01-semi-supervised/examples/13.1.2.py`.

```python
probabilities = [[.95,.05],[.6,.4],[.1,.9]]
threshold = .9
selected = [(i,max(range(len(p)),key=p.__getitem__)) for i,p in enumerate(probabilities) if max(p)>=threshold]
print(selected)
```

Expected output

```text
[(0, 0), (2, 1)]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-13-1-2"></a>

## Practical quiz

> [!TIP]
> Raise threshold to .96. Which pseudo-labels remain? Explain whether fewer selected rows guarantees greater correctness. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.1.2.md) · [Fresh retry](practice/13.1.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 13.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 4 of 14 in this chapter**
> 📍 Course step 245 of 579 · Current lesson 13.1.2
>
> **[Next → 13.1.3 Use consistency without inventing target evidence](03-use-consistency-without-inventing-target-evidence.md#use-consistency-without-inventing-target-evidence)**
>
> [← Previous · 13.1.1 Check smoothness and cluster assumptions](01-check-smoothness-and-cluster-assumptions.md#check-smoothness-and-cluster-assumptions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-1-2)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/01-semi-supervised/figures/13.1.2.png)

<!-- learning-navigation: end 13.1.2 bottom -->
