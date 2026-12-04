<!-- node-id: 28.1.1; role: section -->
# Score outcomes only when they are available
<!-- learning-navigation: start 28.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 3 of 12 in this chapter**
> 📍 Course step 446 of 579 · Current lesson 28.1.1
>
> **[Next → 28.1.2 Distinguish observable shift from its cause](02-distinguish-observable-shift-from-its-cause.md#distinguish-observable-shift-from-its-cause)**
>
> [← Previous · 28.1 Monitor data,decisions,outcomes and service together](README.md#monitor-datadecisionsoutcomes-and-service-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-1-1)

<!-- learning-navigation: end 28.1.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

What does an interim Brier score describe? Frozen probabilities[.2,.8,.6,.4] and available labels[0,1,1,0] give squared errors.04,.04,.16,.16. Their mean is.1. Pending cases supply no scored outcome and must remain outside that denominator. Show coverage beside the metric.

Report slices when sample counts support them and investigate systematic label delays. A biased labeled subset can produce a misleading interim score. Distinguish pending labels expected later from permanently unobserved outcomes determined by the action policy. Preserve the prediction made at the original cutoff so a later model cannot overwrite the evaluated score.

![Frozen probabilities.2,.8,.6,.4. Available labels0,1,1,0. Squared errors.04,.04,.16,.16. Brier.1 on4labelled cases.](../../assets/figures/28-monitoring-and-maintenance/01-monitoring-signals/figures/28.1.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.1.1.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/01-monitoring-signals/examples/28.1.1.py`.

```python
probabilities = [.2,.8,.6,.4]
labels = [0,1,1,0]
errors = [(p-y)**2 for p,y in zip(probabilities,labels)]
print([round(e,6) for e in errors])
print(round(sum(errors)/len(errors),6),"on",len(errors),"labelled cases")
```

Expected output

```text
[0.04, 0.04, 0.16, 0.16]
0.1 on 4 labelled cases
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-28-1-1"></a>

## Practical quiz

> [!TIP]
> Change the last label to one. Compute the new squared error and mean. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.1.1.md) · [Fresh retry](practice/28.1.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

[Same-artifact HTTP monitor](../../projects/pre-call/monitor.py) · [Observed cohort report](../evidence/pre-call-monitor.json) · [Six-case operations ledger](../../projects/operations/README.md). Run `python projects/pre-call/monitor.py` from the course root for the exact artifact/cohort experiment.
<!-- learning-navigation: start 28.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 3 of 12 in this chapter**
> 📍 Course step 446 of 579 · Current lesson 28.1.1
>
> **[Next → 28.1.2 Distinguish observable shift from its cause](02-distinguish-observable-shift-from-its-cause.md#distinguish-observable-shift-from-its-cause)**
>
> [← Previous · 28.1 Monitor data,decisions,outcomes and service together](README.md#monitor-datadecisionsoutcomes-and-service-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-1-1)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/01-monitoring-signals/figures/28.1.1.png)

<!-- learning-navigation: end 28.1.1 bottom -->
