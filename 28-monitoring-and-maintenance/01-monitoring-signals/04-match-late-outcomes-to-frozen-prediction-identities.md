<!-- node-id: 28.1.4; role: section -->
# Match late outcomes to frozen prediction identities
<!-- learning-navigation: start 28.1.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 6 of 12 in this chapter**
> 📍 Course step 449 of 579 · Current lesson 28.1.4
>
> **[Next → 28.2 Choose a drift comparison with assumptions](../02-drift-methods/README.md#choose-a-drift-comparison-with-assumptions)**
>
> [← Previous · 28.1.3 Monitor request reliability and resource use](03-monitor-request-reliability-and-resource-use.md#monitor-request-reliability-and-resource-use)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-1-4)

<!-- learning-navigation: end 28.1.4 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which four of six predictions can be scored today? A ledger stores P0throughP5once. Four labels arrive by reporting day11;P4arrives day12 andP5has not arrived. Match by prediction identity and the declared outcome window. A duplicate label must not double the denominator. An unmatched label needs review and stays outside the score. A revised conflicting label needs an explicit version/adjudication rule.

The code uses a small immutable score map and only accepts a repeated label when payload agrees. At day11,the report is4of6labelled,two pending. At day12,it is5of6,one pending. The operations project additionally tests interrupted batch replay with two rejected inputs;the pre-call monitor evaluates96frozen HTTP outputs under the same principle.

![PredictionsP0–P5. Day11 labelsP0–P3. DuplicateP0 counted once. Day12 P4arrives;P5pending.](../../assets/figures/28-monitoring-and-maintenance/01-monitoring-signals/figures/28.1.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.1.4.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/01-monitoring-signals/examples/28.1.4.py`.

```python
ledger = {f"P{i}":.5 for i in range(6)}
arrivals = [("P0",1,10),("P1",0,10),("P2",1,11),("P3",0,11),("P4",1,12),("P0",1,10),("unknown",0,10)]
for cutoff in [11,12]:
    seen = {}
    unmatched = []
    for key,label,day in arrivals:
        if day<=cutoff:
            if key not in ledger:
                unmatched.append(key)
                continue
            if key in seen:
                assert seen[key]==label
            seen[key]=label
    print(cutoff,len(seen),len(ledger)-len(seen),unmatched)
```

Expected output

```text
11 4 2 ['unknown']
12 5 1 ['unknown']
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-28-1-4"></a>

## Practical quiz

> [!TIP]
> Move P4arrival to day13. Report coverage on days11and12. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.1.4.md) · [Fresh retry](practice/28.1.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

[Same-artifact HTTP monitor](../../projects/pre-call/monitor.py) · [Observed cohort report](../evidence/pre-call-monitor.json) · [Six-case operations ledger](../../projects/operations/README.md). Run `python projects/pre-call/monitor.py` from the course root for the exact artifact/cohort experiment.
<!-- learning-navigation: start 28.1.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 6 of 12 in this chapter**
> 📍 Course step 449 of 579 · Current lesson 28.1.4
>
> **[Next → 28.2 Choose a drift comparison with assumptions](../02-drift-methods/README.md#choose-a-drift-comparison-with-assumptions)**
>
> [← Previous · 28.1.3 Monitor request reliability and resource use](03-monitor-request-reliability-and-resource-use.md#monitor-request-reliability-and-resource-use)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-1-4)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/01-monitoring-signals/figures/28.1.4.png)

<!-- learning-navigation: end 28.1.4 bottom -->
