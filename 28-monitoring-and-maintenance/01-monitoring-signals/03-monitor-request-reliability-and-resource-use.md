<!-- node-id: 28.1.3; role: section -->
# Monitor request reliability and resource use
<!-- learning-navigation: start 28.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 5 of 12 in this chapter**
> 📍 Course step 448 of 579 · Current lesson 28.1.3
>
> **[Next → 28.1.4 Match late outcomes to frozen prediction identities](04-match-late-outcomes-to-frozen-prediction-identities.md#match-late-outcomes-to-frozen-prediction-identities)**
>
> [← Previous · 28.1.2 Distinguish observable shift from its cause](02-distinguish-observable-shift-from-its-cause.md#distinguish-observable-shift-from-its-cause)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-1-3)

<!-- learning-navigation: end 28.1.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

Are callers getting usable results on time? Track request counts,validity errors,latency quantiles,throughput,resource use and cost with a model/version label. Define which requests count in the service objective. A validation rejection can be correct behavior even though a caller needs recovery guidance.

CPU,GPU and memory measurements need a sampling interval and scope. Quantile aggregation across replicas requires an appropriate histogram or raw distribution;averaging per-replica p95values does not generally yield a global p95. Compare rates over windows and include low-volume uncertainty. The example counts deadline compliance under an inclusive100ms rule.

![Four valid requests. Three within100ms. One deadline miss. Two-second throughput2/sec.](../../assets/figures/28-monitoring-and-maintenance/01-monitoring-signals/figures/28.1.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.1.3.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/01-monitoring-signals/examples/28.1.3.py`.

```python
latencies = [20,30,50,150]
deadline = 100
print(sum(t<=deadline for t in latencies),len(latencies))
print("throughput",len(latencies)/2,"requests per second over2seconds")
```

Expected output

```text
3 4
throughput 2.0 requests per second over2seconds
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-28-1-3"></a>

## Practical quiz

> [!TIP]
> Use deadline50. Report timely count and explain the boundary. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.1.3.md) · [Fresh retry](practice/28.1.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

[Same-artifact HTTP monitor](../../projects/pre-call/monitor.py) · [Observed cohort report](../evidence/pre-call-monitor.json) · [Six-case operations ledger](../../projects/operations/README.md). Run `python projects/pre-call/monitor.py` from the course root for the exact artifact/cohort experiment.
<!-- learning-navigation: start 28.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 5 of 12 in this chapter**
> 📍 Course step 448 of 579 · Current lesson 28.1.3
>
> **[Next → 28.1.4 Match late outcomes to frozen prediction identities](04-match-late-outcomes-to-frozen-prediction-identities.md#match-late-outcomes-to-frozen-prediction-identities)**
>
> [← Previous · 28.1.2 Distinguish observable shift from its cause](02-distinguish-observable-shift-from-its-cause.md#distinguish-observable-shift-from-its-cause)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-1-3)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/01-monitoring-signals/figures/28.1.3.png)

<!-- learning-navigation: end 28.1.3 bottom -->
