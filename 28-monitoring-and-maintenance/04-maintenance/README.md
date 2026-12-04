<!-- node-id: 28.4; role: topic -->
# Validate a replacement before promotion
<!-- learning-navigation: start 28.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 10 of 12 in this chapter**
> 📍 Course step 453 of 579 · Current lesson 28.4
>
> **[Next → 28.5 Draw a dashboard with honest denominators](../05-visualization/README.md#draw-a-dashboard-with-honest-denominators)**
>
> [← Previous · 28.3.1 Triage a changed cohort while labels mature](../03-alert-response/01-triage-a-changed-cohort-while-labels-mature.md#triage-a-changed-cohort-while-labels-mature)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-4)

<!-- learning-navigation: end 28.4 top -->

[Chapter](../README.md) · [Home](../../README.md)

When should a refreshed model replace the current one? Scheduled,triggered or continual retraining can consume new data,but each candidate must satisfy fresh split,data-contract,calibration,policy andoperational checks. Keep the current version available for rollback andrecord artifact/schema lineage.

Feedback loops can bias future fitting data because the current policy determines exposure or observed labels. Versioned acquisition andindependent audit data help identify that selection. A challenger needs a declared decision rule andevaluation plan before opening fresh final outcomes. Retirement includes downstream contracts,owners,retention andsafe fallbacks. The tiny rule promotes only when both a development utility gate andvalid contract pass.

![Candidate contract passes. Development utility gain2. Latency80ms<=100. Promote only after all gates.](../../assets/figures/28-monitoring-and-maintenance/04-maintenance/figures/28.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.4.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/04-maintenance/examples/28.4.py`.

```python
candidate = {"contract_ok":True,"utility_gain":2.,"latency_ms":80}
promote = candidate["contract_ok"] and candidate["utility_gain"]>=1 and candidate["latency_ms"]<=100
print(promote)
```

Expected output

```text
True
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-28-4"></a>

## Practical quiz

> [!TIP]
> Set latency150ms. Is promotion allowed by the same gate? Explain the trade-off. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.4.md) · [Fresh retry](practice/28.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections


<!-- learning-navigation: start 28.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 10 of 12 in this chapter**
> 📍 Course step 453 of 579 · Current lesson 28.4
>
> **[Next → 28.5 Draw a dashboard with honest denominators](../05-visualization/README.md#draw-a-dashboard-with-honest-denominators)**
>
> [← Previous · 28.3.1 Triage a changed cohort while labels mature](../03-alert-response/01-triage-a-changed-cohort-while-labels-mature.md#triage-a-changed-cohort-while-labels-mature)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-4)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/04-maintenance/figures/28.4.png)

<!-- learning-navigation: end 28.4 bottom -->
