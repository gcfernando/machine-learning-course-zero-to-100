<!-- node-id: 29.2.2; role: section -->
# Measure communication and plan failure recovery
<!-- learning-navigation: start 29.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 29 · 5 of 9 in this chapter**
> 📍 Course step 460 of 579 · Current lesson 29.2.2
>
> **[Next → 29.2.3 Distribute trials without touching final evidence](03-distribute-trials-without-touching-final-evidence.md#distribute-trials-without-touching-final-evidence)**
>
> [← Previous · 29.2.1 Partition data,parameters or pipeline stages](01-partition-data-parameters-or-pipeline-stages.md#partition-dataparameters-or-pipeline-stages)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-29-2-2)

<!-- learning-navigation: end 29.2.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

What must every worker receive? All-reduce combines arrays and returns the aggregate to participants. NCCL optimizes collectives for supported accelerators and links such as NVLink or InfiniBand affect practical communication. Parameter servers centralize or shard parameter ownership. Synchronous training waits for the required participants;asynchronous training can apply stale gradients.

All workers must agree on collective order,shapes and membership. A stalled worker can block progress. Record rank ownership and checkpoint completeness before restarting. PyTorch Distributed,DeepSpeed,Megatron,Ray Train and JAX sharding offer different execution layers. The CPU simulation validates equal vector widths and a summed reduction before averaging.

![Worker vectors[1,2],[3,4]. Equal width2 required. All-reduce sum[4,6]. Mean gradient[2,3].](../../assets/figures/29-distributed-and-scalable-machine-learning/02-distributed-training/figures/29.2.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/29.2.2.py), or save the following complete code at that path. Run `python 29-distributed-and-scalable-machine-learning/02-distributed-training/examples/29.2.2.py`.

```python
gradients = [[1.,2.],[3.,4.]]
widths = {len(row) for row in gradients}
assert len(widths)==1
summed = [sum(parts) for parts in zip(*gradients)]
mean = [value/len(gradients) for value in summed]
print(summed,mean)
```

Expected output

```text
[4.0, 6.0] [2.0, 3.0]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-29-2-2"></a>

## Practical quiz

> [!TIP]
> Use gradients[1,2] and[5,6]. Compute sum and mean. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/29.2.2.md) · [Fresh retry](practice/29.2.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 29.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 29 · 5 of 9 in this chapter**
> 📍 Course step 460 of 579 · Current lesson 29.2.2
>
> **[Next → 29.2.3 Distribute trials without touching final evidence](03-distribute-trials-without-touching-final-evidence.md#distribute-trials-without-touching-final-evidence)**
>
> [← Previous · 29.2.1 Partition data,parameters or pipeline stages](01-partition-data-parameters-or-pipeline-stages.md#partition-dataparameters-or-pipeline-stages)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-29-2-2)
> 🔎 [Open full-size figure](../../assets/figures/29-distributed-and-scalable-machine-learning/02-distributed-training/figures/29.2.2.png)

<!-- learning-navigation: end 29.2.2 bottom -->
