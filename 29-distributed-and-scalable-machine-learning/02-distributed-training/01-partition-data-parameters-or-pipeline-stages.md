<!-- node-id: 29.2.1; role: section -->
# Partition data,parameters or pipeline stages
<!-- learning-navigation: start 29.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 29 · 4 of 9 in this chapter**
> 📍 Course step 459 of 579 · Current lesson 29.2.1
>
> **[Next → 29.2.2 Measure communication and plan failure recovery](02-measure-communication-and-plan-failure-recovery.md#measure-communication-and-plan-failure-recovery)**
>
> [← Previous · 29.2 Synchronize one declared training objective](README.md#synchronize-one-declared-training-objective)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-29-2-1)

<!-- learning-navigation: end 29.2.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

What runs out first:memory or compute? Data parallelism replicates parameters and splits examples. Tensor parallelism shards operations within layers. Pipeline parallelism splits layers into stages and uses micro-batches to improve utilization. Sharded data parallelism partitions optimizer states,gradients and possibly parameters;ZeRO and FSDP implement related memory-saving strategies.

Expert parallelism places mixture-of-expert components on different workers and routes tokens to them,creating load imbalance and communication needs. Combined strategies can use several axes at once. Estimate each state's bytes before implementation. Mixed precision changes arithmetic and may require loss scaling;it does not automatically halve all optimizer memory.

![1000parameters x4bytes. Replica stores4000bytes. 4 equal ideal shards. 1000parameter bytes per shard.](../../assets/figures/29-distributed-and-scalable-machine-learning/02-distributed-training/figures/29.2.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/29.2.1.py), or save the following complete code at that path. Run `python 29-distributed-and-scalable-machine-learning/02-distributed-training/examples/29.2.1.py`.

```python
parameters = 1000
bytes_per_parameter = 4
workers = 4
replicated = parameters*bytes_per_parameter
sharded = replicated/workers
print("parameter bytes per replica",replicated)
print("ideal shard bytes",sharded)
```

Expected output

```text
parameter bytes per replica 4000
ideal shard bytes 1000.0
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-29-2-1"></a>

## Practical quiz

> [!TIP]
> Use2000parameters with four workers. Report parameter-only replicated and ideal shard bytes. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/29.2.1.md) · [Fresh retry](practice/29.2.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 29.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 29 · 4 of 9 in this chapter**
> 📍 Course step 459 of 579 · Current lesson 29.2.1
>
> **[Next → 29.2.2 Measure communication and plan failure recovery](02-measure-communication-and-plan-failure-recovery.md#measure-communication-and-plan-failure-recovery)**
>
> [← Previous · 29.2 Synchronize one declared training objective](README.md#synchronize-one-declared-training-objective)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-29-2-1)
> 🔎 [Open full-size figure](../../assets/figures/29-distributed-and-scalable-machine-learning/02-distributed-training/figures/29.2.1.png)

<!-- learning-navigation: end 29.2.1 bottom -->
