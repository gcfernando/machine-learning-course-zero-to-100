<!-- node-id: 13.3.2; role: section -->
# Separate tasks, domains and federated clients
<!-- learning-navigation: start 13.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 13 of 14 in this chapter**
> 📍 Course step 254 of 579 · Current lesson 13.3.2
>
> **[Next → 13.3.3 Compare training orders with a fixed budget](03-compare-training-orders-with-a-fixed-budget.md#compare-training-orders-with-a-fixed-budget)**
>
> [← Previous · 13.3.1 Evaluate before each incremental update](01-evaluate-before-each-incremental-update.md#evaluate-before-each-incremental-update)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-3-2)

<!-- learning-navigation: end 13.3.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

What is the evaluation unit? One-shot learning uses one labeled support example per class or task as declared. Meta-learning trains across tasks to improve adaptation to a new task. Multiple-instance learning supplies a label for a bag whose members have unknown labels. Domain generalization tests a held-out environment without adapting to its test labels. These require different partitions.

Federated learning leaves local records on clients and aggregates updates. A client with two observations and another with six need sample-weighted averaging to reproduce their combined mean when that is the declared objective. Equal-client weighting targets a different population. Updates can reveal information; keeping raw records local alone does not establish privacy. Secure aggregation, threat models and differential privacy require explicit assumptions and accounting. Uneven client distributions also make local and global performance differ.

![Client1:2 records mean1. Client2:6 records mean3. Sample-weighted mean2.5. Equal-client mean2.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/03-related-settings/figures/13.3.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.3.2.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/03-related-settings/examples/13.3.2.py`.

```python
clients = [(2,1.),(6,3.)]
weighted = sum(n*value for n,value in clients)/sum(n for n,value in clients)
equal = sum(value for n,value in clients)/len(clients)
print(weighted,equal)
print("client squared errors", [(weighted-value)**2 for n,value in clients])
```

Expected output

```text
2.5 2.0
client squared errors [2.25, 0.25]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-13-3-2"></a>

## Practical quiz

> [!TIP]
> Change second client mean to five. Compute weighted and equal-client means and explain their objectives. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.3.2.md) · [Fresh retry](practice/13.3.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 13.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 13 of 14 in this chapter**
> 📍 Course step 254 of 579 · Current lesson 13.3.2
>
> **[Next → 13.3.3 Compare training orders with a fixed budget](03-compare-training-orders-with-a-fixed-budget.md#compare-training-orders-with-a-fixed-budget)**
>
> [← Previous · 13.3.1 Evaluate before each incremental update](01-evaluate-before-each-incremental-update.md#evaluate-before-each-incremental-update)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-3-2)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/03-related-settings/figures/13.3.2.png)

<!-- learning-navigation: end 13.3.2 bottom -->
