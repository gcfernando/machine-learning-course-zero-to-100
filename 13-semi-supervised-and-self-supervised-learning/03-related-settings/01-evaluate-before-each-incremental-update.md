<!-- node-id: 13.3.1; role: section -->
# Evaluate before each incremental update
<!-- learning-navigation: start 13.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 13 · 12 of 14 in this chapter**
> 📍 Course step 253 of 579 · Current lesson 13.3.1
>
> **[Next → 13.3.2 Separate tasks, domains and federated clients](02-separate-tasks-domains-and-federated-clients.md#separate-tasks-domains-and-federated-clients)**
>
> [← Previous · 13.3 Decide which scarce labels to acquire](README.md#decide-which-scarce-labels-to-acquire)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-13-3-1)

<!-- learning-navigation: end 13.3.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

Did the model predict before seeing the answer? Prequential evaluation predicts an arriving observation, records its outcome once available and only then updates. Delayed labels stay pending; a performance report must disclose coverage. An incremental API updates an existing estimator, while continual learning additionally addresses changing tasks and retention.

A model can forget earlier tasks when trained only on recent examples. Replay mixes retained examples into later updates, but memory limits and consent/retention policies matter. The running-mean toy below predicts before updating and compares errors with a constant baseline. A sudden change from0 to10 reveals adaptation lag. Replay and drift detection require separate, budget-matched comparisons.

![Stream0,0,10,10. Predict before seeing each label. Errors0,0,10,6.666667. Update running mean after scoring.](../../assets/figures/13-semi-supervised-and-self-supervised-learning/03-related-settings/figures/13.3.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/13.3.1.py), or save the following complete code at that path. Run `python 13-semi-supervised-and-self-supervised-learning/03-related-settings/examples/13.3.1.py`.

```python
stream = [0.,0.,10.,10.]
mean, count = 0., 0
errors = []
for truth in stream:
    prediction = mean
    errors.append(abs(truth-prediction))
    count += 1
    mean += (truth-mean)/count
print([round(e,6) for e in errors])
print(round(sum(errors)/len(errors),6))
```

Expected output

```text
[0.0, 0.0, 10.0, 6.666667]
4.166667
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-13-3-1"></a>

## Practical quiz

> [!TIP]
> Use stream[0,10,10,10]. Compute predictions and mean absolute error in evaluation-before-update order. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/13.3.1.md) · [Fresh retry](practice/13.3.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 13.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 13 · 12 of 14 in this chapter**
> 📍 Course step 253 of 579 · Current lesson 13.3.1
>
> **[Next → 13.3.2 Separate tasks, domains and federated clients](02-separate-tasks-domains-and-federated-clients.md#separate-tasks-domains-and-federated-clients)**
>
> [← Previous · 13.3 Decide which scarce labels to acquire](README.md#decide-which-scarce-labels-to-acquire)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-13) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-13-3-1)
> 🔎 [Open full-size figure](../../assets/figures/13-semi-supervised-and-self-supervised-learning/03-related-settings/figures/13.3.1.png)

<!-- learning-navigation: end 13.3.1 bottom -->
