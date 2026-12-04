<!-- node-id: 28.1; role: topic -->
# Monitor data,decisions,outcomes and service together
<!-- learning-navigation: start 28.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 2 of 12 in this chapter**
> 📍 Course step 445 of 579 · Current lesson 28.1
>
> **[Next → 28.1.1 Score outcomes only when they are available](01-score-outcomes-only-when-they-are-available.md#score-outcomes-only-when-they-are-available)**
>
> [← Previous · 28 Monitoring and maintenance](../README.md#monitoring-and-maintenance)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-1)

<!-- learning-navigation: end 28.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which signal would reveal a stopped label pipeline? The service can return valid predictions while outcome counts remain zero. Track inputs,schema errors,prediction volume,model version,action policy,latency and label coverage alongside eventual performance. State the time window,observation unit and metric denominator for every panel.

A proxy such as score distribution can trigger investigation before labels mature,but it cannot establish true error. Monitoring therefore follows a cohort from prediction to its label arrival rather than comparing arbitrary calendar totals. The local pre-call monitor replays the same frozen HTTP artifact and reports zero,partial and complete label coverage at declared dates.

![Six valid predictions. Four labels available. Coverage4/6. Two pending;two separate rejects.](../../assets/figures/28-monitoring-and-maintenance/01-monitoring-signals/figures/28.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.1.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/01-monitoring-signals/examples/28.1.py`.

```python
counts = {"predictions":6,"labels":4,"invalid_inputs":2}
print("label coverage",counts["labels"]/counts["predictions"])
print("pending",counts["predictions"]-counts["labels"])
assert counts["labels"]<=counts["predictions"]
```

Expected output

```text
label coverage 0.6666666666666666
pending 2
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

**Industrial IoT.** An industrial sensor can send temperatures in a new unit after a firmware change. Track the schema version and physical units along with the reading. A jump caused by a unit change calls for a contract correction.

<a id="quiz-28-1"></a>

## Practical quiz

> [!TIP]
> Only three labels have arrived. Recompute coverage and pending counts. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.1.md) · [Fresh retry](practice/28.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [28.1.1 Score outcomes only when they are available](01-score-outcomes-only-when-they-are-available.md)
- [28.1.2 Distinguish observable shift from its cause](02-distinguish-observable-shift-from-its-cause.md)
- [28.1.3 Monitor request reliability and resource use](03-monitor-request-reliability-and-resource-use.md)
- [28.1.4 Match late outcomes to frozen prediction identities](04-match-late-outcomes-to-frozen-prediction-identities.md)

[Same-artifact HTTP monitor](../../projects/pre-call/monitor.py) · [Observed cohort report](../evidence/pre-call-monitor.json) · [Six-case operations ledger](../../projects/operations/README.md). Run `python projects/pre-call/monitor.py` from the course root for the exact artifact/cohort experiment.
<!-- learning-navigation: start 28.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 2 of 12 in this chapter**
> 📍 Course step 445 of 579 · Current lesson 28.1
>
> **[Next → 28.1.1 Score outcomes only when they are available](01-score-outcomes-only-when-they-are-available.md#score-outcomes-only-when-they-are-available)**
>
> [← Previous · 28 Monitoring and maintenance](../README.md#monitoring-and-maintenance)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-1)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/01-monitoring-signals/figures/28.1.png)

<!-- learning-navigation: end 28.1 bottom -->
