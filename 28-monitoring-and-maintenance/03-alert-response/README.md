<!-- node-id: 28.3; role: topic -->
# Tie alerts to an owner and a response
<!-- learning-navigation: start 28.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 8 of 12 in this chapter**
> 📍 Course step 451 of 579 · Current lesson 28.3
>
> **[Next → 28.3.1 Triage a changed cohort while labels mature](01-triage-a-changed-cohort-while-labels-mature.md#triage-a-changed-cohort-while-labels-mature)**
>
> [← Previous · 28.2 Choose a drift comparison with assumptions](../02-drift-methods/README.md#choose-a-drift-comparison-with-assumptions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-3)

<!-- learning-navigation: end 28.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

What will happen when an alert fires? State the condition,window,severity,owner and first diagnostic query. A schema error can warrant immediate input rejection. A sustained drift distance can warrant investigation while labels mature. A confirmed safety or error regression can warrant fallback or rollback under a declared policy.

Separate data-pipeline failures from changed world conditions. Inspect units,versions,label latency,segments and recent releases before deciding to retrain. Avoid alert storms by grouping symptoms and defining persistence or suppression rules. A runbook needs a reversible action and a recovery check,not just a notification. The local service exercises artifact rejection and approved rollback.

![Schema valid. Drift alert present. No confirmed harm yet. Investigate before retraining.](../../assets/figures/28-monitoring-and-maintenance/03-alert-response/figures/28.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.3.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/03-alert-response/examples/28.3.py`.

```python
incident = {"schema_ok":True,"drift_alert":True,"confirmed_harm":False}
if not incident["schema_ok"]:
    action = "reject inputs and investigate pipeline"
elif incident["confirmed_harm"]:
    action = "activate approved fallback and review rollback"
elif incident["drift_alert"]:
    action = "investigate; await valid outcome evidence"
else:
    action = "continue monitoring"
print(action)
```

Expected output

```text
investigate; await valid outcome evidence
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-28-3"></a>

## Practical quiz

> [!TIP]
> Set confirmed_harmTrue. Which action runs and what evidence should be preserved? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.3.md) · [Fresh retry](practice/28.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [28.3.1 Triage a changed cohort while labels mature](01-triage-a-changed-cohort-while-labels-mature.md)

[Same-artifact HTTP monitor](../../projects/pre-call/monitor.py) · [Observed cohort report](../evidence/pre-call-monitor.json) · [Six-case operations ledger](../../projects/operations/README.md). Run `python projects/pre-call/monitor.py` from the course root for the exact artifact/cohort experiment.
<!-- learning-navigation: start 28.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 8 of 12 in this chapter**
> 📍 Course step 451 of 579 · Current lesson 28.3
>
> **[Next → 28.3.1 Triage a changed cohort while labels mature](01-triage-a-changed-cohort-while-labels-mature.md#triage-a-changed-cohort-while-labels-mature)**
>
> [← Previous · 28.2 Choose a drift comparison with assumptions](../02-drift-methods/README.md#choose-a-drift-comparison-with-assumptions)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-3)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/03-alert-response/figures/28.3.png)

<!-- learning-navigation: end 28.3 bottom -->
