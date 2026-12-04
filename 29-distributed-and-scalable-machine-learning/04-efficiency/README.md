<!-- node-id: 29.4; role: topic -->
# Profile cost per useful result
<!-- learning-navigation: start 29.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 29 · 9 of 9 in this chapter**
> 📍 Course step 464 of 579 · Current lesson 29.4
>
> **[Next → 30 Practice Datasets](../../30-practice-datasets/README.md#practice-datasets)**
>
> [← Previous · 29.3 Scale inference under a measured latency contract](../03-inference/README.md#scale-inference-under-a-measured-latency-contract)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-29-4)

<!-- learning-navigation: end 29.4 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which bottleneck deserves a faster machine? Measure loading,preprocessing,transfer,model computation and serialization separately. PyTorch Profiler and NVIDIA Nsight can expose different CPU/GPU timelines. A faster kernel may have little impact when data loading dominates. Compare wall time,memory,power and accuracy under the same workload.

Right-size hardware before buying capacity. Spot or preemptible workers can reduce price but need restartable checkpoints and a recovery budget. Energy per useful result depends on power,duration and completed requests. Carbon estimates need a stated emissions factor and scope. Report benchmark variance and warmup conditions. The tiny cost calculation includes a failed-work allowance rather than pretending every paid second produces a result.

![Price2/hour. 1800paid seconds. 1000useful results. Total1;cost.001per result.](../../assets/figures/29-distributed-and-scalable-machine-learning/04-efficiency/figures/29.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/29.4.py), or save the following complete code at that path. Run `python 29-distributed-and-scalable-machine-learning/04-efficiency/examples/29.4.py`.

```python
hourly_price = 2.
seconds = 1800.
completed = 1000
cost = hourly_price*seconds/3600
print(cost, cost/completed)
failed_seconds = 300.
print("including retry",hourly_price*(seconds+failed_seconds)/3600)
```

Expected output

```text
1.0 0.001
including retry 1.1666666666666667
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

**Performance benchmarking.** Compare end-to-end wall time at the same batch size, hardware and output tolerance. Include warm-up rules and repeated runs. Twice as many workers can leave throughput unchanged when serialization dominates.

<a id="quiz-29-4"></a>

## Practical quiz

> [!TIP]
> Use completed2000 with the same total duration. Compute cost per result. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/29.4.md) · [Fresh retry](practice/29.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections


<!-- learning-navigation: start 29.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 29 · 9 of 9 in this chapter**
> 📍 Course step 464 of 579 · Current lesson 29.4
>
> **[Next → 30 Practice Datasets](../../30-practice-datasets/README.md#practice-datasets)**
>
> [← Previous · 29.3 Scale inference under a measured latency contract](../03-inference/README.md#scale-inference-under-a-measured-latency-contract)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-29-4)
> 🔎 [Open full-size figure](../../assets/figures/29-distributed-and-scalable-machine-learning/04-efficiency/figures/29.4.png)

<!-- learning-navigation: end 29.4 bottom -->
