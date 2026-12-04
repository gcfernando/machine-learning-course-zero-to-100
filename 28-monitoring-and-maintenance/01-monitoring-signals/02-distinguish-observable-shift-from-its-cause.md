<!-- node-id: 28.1.2; role: section -->
# Distinguish observable shift from its cause
<!-- learning-navigation: start 28.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 4 of 12 in this chapter**
> 📍 Course step 447 of 579 · Current lesson 28.1.2
>
> **[Next → 28.1.3 Monitor request reliability and resource use](03-monitor-request-reliability-and-resource-use.md#monitor-request-reliability-and-resource-use)**
>
> [← Previous · 28.1.1 Score outcomes only when they are available](01-score-outcomes-only-when-they-are-available.md#score-outcomes-only-when-they-are-available)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-1-2)

<!-- learning-navigation: end 28.1.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

What changed in the data-generating process? Input drift changes the feature distribution. Under a covariate-shift model,the conditional relation between features and outcomes stays fixed. Concept drift changes that relation. Prediction drift changes score or action distributions. Label shift assumes changed class proportions while inputs conditional on class remain stable. Observing more positives alone cannot establish that assumption.

Training-serving skew can arise from units,default values,late arrivals or feature-version mismatches. Begin with schema and provenance checks before attributing a changed histogram to the world. The toy compares a reference mean with a current mean;without outcomes it reports a detectable difference,not a confirmed model error change.

![Reference mean2.5. Current mean3.5. Input mean shift+1. Outcome effect requires labels.](../../assets/figures/28-monitoring-and-maintenance/01-monitoring-signals/figures/28.1.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.1.2.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/01-monitoring-signals/examples/28.1.2.py`.

```python
reference = [1.,2.,3.,4.]
current = [2.,3.,4.,5.]
mean = lambda values:sum(values)/len(values)
print(mean(reference),mean(current),mean(current)-mean(reference))
```

Expected output

```text
2.5 3.5 1.0
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-28-1-2"></a>

## Practical quiz

> [!TIP]
> Use current[1,2,3,4]. Does matching the mean prove the full distribution and conditional outcome relation are unchanged? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.1.2.md) · [Fresh retry](practice/28.1.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

[Same-artifact HTTP monitor](../../projects/pre-call/monitor.py) · [Observed cohort report](../evidence/pre-call-monitor.json) · [Six-case operations ledger](../../projects/operations/README.md). Run `python projects/pre-call/monitor.py` from the course root for the exact artifact/cohort experiment.
<!-- learning-navigation: start 28.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 4 of 12 in this chapter**
> 📍 Course step 447 of 579 · Current lesson 28.1.2
>
> **[Next → 28.1.3 Monitor request reliability and resource use](03-monitor-request-reliability-and-resource-use.md#monitor-request-reliability-and-resource-use)**
>
> [← Previous · 28.1.1 Score outcomes only when they are available](01-score-outcomes-only-when-they-are-available.md#score-outcomes-only-when-they-are-available)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-1-2)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/01-monitoring-signals/figures/28.1.2.png)

<!-- learning-navigation: end 28.1.2 bottom -->
