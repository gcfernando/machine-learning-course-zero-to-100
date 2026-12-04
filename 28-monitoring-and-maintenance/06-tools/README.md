<!-- node-id: 28.6; role: topic -->
# Choose tools around evidence and ownership
<!-- learning-navigation: start 28.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 12 of 12 in this chapter**
> 📍 Course step 455 of 579 · Current lesson 28.6
>
> **[Next → 29 Distributed and scalable machine learning](../../29-distributed-and-scalable-machine-learning/README.md#distributed-and-scalable-machine-learning)**
>
> [← Previous · 28.5 Draw a dashboard with honest denominators](../05-visualization/README.md#draw-a-dashboard-with-honest-denominators)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-6)

<!-- learning-navigation: end 28.6 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which monitoring layer owns this signal? Infrastructure tools such as Prometheus collect time series,andGrafana visualizes them. ML-oriented platforms such as Evidently,NannyML,whylogs,Arize andFiddler provide different data/performance analysis workflows. Generative-system tracing such as Langfuse,LangSmith andPhoenix adds retrieval,tool andgeneration context. Their features anddeployment options change over time.

Choose based on required signals,labels,privacy,retention,ownership andcost. A tool cannot infer ground truth that was never collected. Keep high-cardinality or sensitive user identifiers out of metric labels;use controlled event logs when case-level analysis is required. The fixture demonstrates bounded version/status dimensions rather than exposing request IDs in a time-series label.

![Counter prediction_requests_total. Labels modelv1,statusok. Value6. No customer identifier label.](../../assets/figures/28-monitoring-and-maintenance/06-tools/figures/28.6.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.6.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/06-tools/examples/28.6.py`.

```python
metric = {"name":"prediction_requests_total","labels":{"model":"v1","status":"ok"},"value":6}
allowed = {"model","status"}
print(set(metric["labels"])<=allowed)
assert "customer_id" not in metric["labels"]
```

Expected output

```text
True
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-28-6"></a>

## Practical quiz

> [!TIP]
> Add customer_id as a metric label. Which check rejects it andwhy? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.6.md) · [Fresh retry](practice/28.6.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections


<!-- learning-navigation: start 28.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 12 of 12 in this chapter**
> 📍 Course step 455 of 579 · Current lesson 28.6
>
> **[Next → 29 Distributed and scalable machine learning](../../29-distributed-and-scalable-machine-learning/README.md#distributed-and-scalable-machine-learning)**
>
> [← Previous · 28.5 Draw a dashboard with honest denominators](../05-visualization/README.md#draw-a-dashboard-with-honest-denominators)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-6)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/06-tools/figures/28.6.png)

<!-- learning-navigation: end 28.6 bottom -->
