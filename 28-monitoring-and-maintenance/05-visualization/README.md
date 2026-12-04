<!-- node-id: 28.5; role: topic -->
# Draw a dashboard with honest denominators
<!-- learning-navigation: start 28.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 11 of 12 in this chapter**
> 📍 Course step 454 of 579 · Current lesson 28.5
>
> **[Next → 28.6 Choose tools around evidence and ownership](../06-tools/README.md#choose-tools-around-evidence-and-ownership)**
>
> [← Previous · 28.4 Validate a replacement before promotion](../04-maintenance/README.md#validate-a-replacement-before-promotion)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-5)

<!-- learning-navigation: end 28.5 top -->

[Chapter](../README.md) · [Home](../../README.md)

Can the reader see which result is pending? A monitoring dashboard should put prediction volume,label coverage,performance date,model version anduncertainty near the displayed score. Use axis units,time windows andslice support. A sudden performance line jump can merely reflect a change in which labels arrived.

Grafana,Tableau,PowerBI andapplication frameworks support interactive dashboards. Matplotlib andSeaborn suit saved offline reports. The small series separates known andpending cases rather than plotting missing outcomes as zero error. A real-time display needs data refresh,permission,retention andstale-data behavior in addition to a chart.

![Day0known0,pending6. Day1known4,pending2. Day2known5,pending1. Display coverage beside score.](../../assets/figures/28-monitoring-and-maintenance/05-visualization/figures/28.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.5.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/05-visualization/examples/28.5.py`.

```python
days = [0,1,2]
known = [0,4,5]
total = 6
for day,count in zip(days,known):
    print(day,count,total-count,round(count/total,6))
```

Expected output

```text
0 0 6 0.0
1 4 2 0.666667
2 5 1 0.833333
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-28-5"></a>

## Practical quiz

> [!TIP]
> Use known[0,3,6]. Report coverage andpending values for each day. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.5.md) · [Fresh retry](practice/28.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections


<!-- learning-navigation: start 28.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 11 of 12 in this chapter**
> 📍 Course step 454 of 579 · Current lesson 28.5
>
> **[Next → 28.6 Choose tools around evidence and ownership](../06-tools/README.md#choose-tools-around-evidence-and-ownership)**
>
> [← Previous · 28.4 Validate a replacement before promotion](../04-maintenance/README.md#validate-a-replacement-before-promotion)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-5)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/05-visualization/figures/28.5.png)

<!-- learning-navigation: end 28.5 bottom -->
