<!-- node-id: 13.3; role: topic -->
# Decide which scarce labels to acquire
<!-- learning-navigation: start 13.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 11 of 14 in this chapter**
> 📍 Course step 252 of 579 · Current lesson 13.3
>
> **[Next → 13.3.1 Evaluate before each incremental update](01-evaluate-before-each-incremental-update.md#evaluate-before-each-incremental-update)**
>
> [← Previous · 13.2.3 Freeze representations for a linear probe](../02-self-supervised/03-freeze-representations-for-a-linear-probe.md#freeze-representations-for-a-linear-probe)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-3)

<!-- learning-navigation: end 13.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which uncertainty deserves review? Active learning can request a label for the case closest to a decision boundary. Query-by-committee requests cases on which models disagree; diversity sampling avoids spending every query on near duplicates. Uncertainty selection changes the labeled population, so keep an independent audit set for performance claims.

Weak supervision combines noisy labeling rules with abstentions. Positive-unlabeled learning distinguishes known positives from examples whose status is unknown; treating all unlabeled rows as negative can bias results. Few-shot learning uses a handful of task examples, while zero-shot transfer uses a specified description or other prior knowledge without fitting on task labels. Their evaluation must reflect the actual task and support examples available.

![A .9,B .51,C .2. Closest to .5 is B. Request expert label. Keep independent audit cases.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/03-related-settings/figures/13.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.3.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/03-related-settings/examples/13.3.py`.

```python
scores = {"A": .9, "B": .51, "C": .2}
query = min(scores,key=lambda key: abs(scores[key]-.5))
print(query)
known = {"P1": "positive", "U1": "unlabeled"}
print(known["U1"])
```

Expected output

```text
B
unlabeled
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-13-3"></a>

## Practical quiz

> [!TIP]
> Set B=.8 and C=.49. Which uncertainty query wins? Explain why it cannot stand in for a random audit sample. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.3.md) · [Fresh retry](practice/13.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [13.3.1 Evaluate before each incremental update](01-evaluate-before-each-incremental-update.md)
- [13.3.2 Separate tasks, domains and federated clients](02-separate-tasks-domains-and-federated-clients.md)
- [13.3.3 Compare training orders with a fixed budget](03-compare-training-orders-with-a-fixed-budget.md)
<!-- learning-navigation: start 13.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 11 of 14 in this chapter**
> 📍 Course step 252 of 579 · Current lesson 13.3
>
> **[Next → 13.3.1 Evaluate before each incremental update](01-evaluate-before-each-incremental-update.md#evaluate-before-each-incremental-update)**
>
> [← Previous · 13.2.3 Freeze representations for a linear probe](../02-self-supervised/03-freeze-representations-for-a-linear-probe.md#freeze-representations-for-a-linear-probe)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-3)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/03-related-settings/figures/13.3.png)

<!-- learning-navigation: end 13.3 bottom -->
