<!-- node-id: 28.3.1; role: section -->
# Triage a changed cohort while labels mature
<!-- learning-navigation: start 28.3.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 9 of 12 in this chapter**
> 📍 Course step 452 of 579 · Current lesson 28.3.1
>
> **[Next → 28.4 Validate a replacement before promotion](../04-maintenance/README.md#validate-a-replacement-before-promotion)**
>
> [← Previous · 28.3 Tie alerts to an owner and a response](README.md#tie-alerts-to-an-owner-and-a-response)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-3-1)

<!-- learning-navigation: end 28.3.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

Would immediate retraining use the right evidence? A current cohort has a changed mean input value,but no mature labels on dayzero. At day16,some labels arrive;at day26,all96are available in the pre-call fixture. Keep each prediction frozen andevaluate only visible labels at each date. Compare coverage,calibration,error slices and action outcomes with valid reference cohorts.

An input shift with stable eventual performance can justify monitoring andsource investigation. A broken unit adapter can justify restoring the correct preprocessing version. Confirmed unacceptable behavior without a viable repair can justify retiring the system andusing an approved baseline. Any redesign informed by final outcomes requires fresh final evidence for the changed workflow.

![Day0:no mature labels. Day16:partial coverage. Day26:complete cohort. Decision follows valid evidence.](../../assets/figures/28-monitoring-and-maintenance/03-alert-response/figures/28.3.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.3.1.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/03-alert-response/examples/28.3.1.py`.

```python
snapshots = [(0,0,5),(16,35,96),(26,96,96)]
for day,known,total in snapshots:
    decision = "await labels" if known==0 else "evaluate labelled subset; report coverage"
    print(day,known,total-known,decision)
```

Expected output

```text
0 0 5 await labels
16 35 61 evaluate labelled subset; report coverage
26 96 0 evaluate labelled subset; report coverage
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-28-3-1"></a>

## Practical quiz

> [!TIP]
> Suppose day16has60labels instead. Report pending count andexplain whether comparison with a fully labelled reference is automatically unbiased. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.3.1.md) · [Fresh retry](practice/28.3.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

[Same-artifact HTTP monitor](../../projects/pre-call/monitor.py) · [Observed cohort report](../evidence/pre-call-monitor.json) · [Six-case operations ledger](../../projects/operations/README.md). Run `python projects/pre-call/monitor.py` from the course root for the exact artifact/cohort experiment.
<!-- learning-navigation: start 28.3.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 9 of 12 in this chapter**
> 📍 Course step 452 of 579 · Current lesson 28.3.1
>
> **[Next → 28.4 Validate a replacement before promotion](../04-maintenance/README.md#validate-a-replacement-before-promotion)**
>
> [← Previous · 28.3 Tie alerts to an owner and a response](README.md#tie-alerts-to-an-owner-and-a-response)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-3-1)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/03-alert-response/figures/28.3.1.png)

<!-- learning-navigation: end 28.3.1 bottom -->
