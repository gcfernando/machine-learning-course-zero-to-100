<!-- node-id: 29.2; role: topic -->
# Synchronize one declared training objective
<!-- learning-navigation: start 29.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 29 · 3 of 9 in this chapter**
> 📍 Course step 458 of 579 · Current lesson 29.2
>
> **[Next → 29.2.1 Partition data,parameters or pipeline stages](01-partition-data-parameters-or-pipeline-stages.md#partition-dataparameters-or-pipeline-stages)**
>
> [← Previous · 29.1 Process data in bounded chunks](../01-data-processing/README.md#process-data-in-bounded-chunks)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-29-2)

<!-- learning-navigation: end 29.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

Do separate workers optimize the same model? In synchronous data parallelism,replicas process disjoint batch pieces,aggregate gradients and apply the same update. If each worker reports its local mean gradient,uneven batch sizes require sample weighting. Unsynchronized updates can diverge from the declared global-batch algorithm.

A simulated two-worker example makes aggregation explicit without requiring a cluster. It illustrates the mathematical update contract;communication failures and true concurrent execution are later infrastructure concerns. Keep worker data partitions,seed,sampling,optimizer state and checkpoint ownership in the run record.

![Worker1 count2,mean gradient1. Worker2 count6,mean gradient3. Weighted gradient2.5. Weight1 ->.75 at rate.1.](../../assets/figures/29-distributed-and-scalable-machine-learning/02-distributed-training/figures/29.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/29.2.py), or save the following complete code at that path. Run `python 29-distributed-and-scalable-machine-learning/02-distributed-training/examples/29.2.py`.

```python
workers = [(2,1.),(6,3.)]
gradient = sum(n*g for n,g in workers)/sum(n for n,g in workers)
weight,rate = 1.,.1
print(gradient,weight-rate*gradient)
```

Expected output

```text
2.5 0.75
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-29-2"></a>

## Practical quiz

> [!TIP]
> Change second gradient to five. Compute global gradient and next weight. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/29.2.md) · [Fresh retry](practice/29.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [29.2.1 Partition data,parameters or pipeline stages](01-partition-data-parameters-or-pipeline-stages.md)
- [29.2.2 Measure communication and plan failure recovery](02-measure-communication-and-plan-failure-recovery.md)
- [29.2.3 Distribute trials without touching final evidence](03-distribute-trials-without-touching-final-evidence.md)
- [29.2.4 Recover a complete simulated worker checkpoint](04-recover-a-complete-simulated-worker-checkpoint.md)
<!-- learning-navigation: start 29.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 29 · 3 of 9 in this chapter**
> 📍 Course step 458 of 579 · Current lesson 29.2
>
> **[Next → 29.2.1 Partition data,parameters or pipeline stages](01-partition-data-parameters-or-pipeline-stages.md#partition-dataparameters-or-pipeline-stages)**
>
> [← Previous · 29.1 Process data in bounded chunks](../01-data-processing/README.md#process-data-in-bounded-chunks)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-29-2)
> 🔎 [Open full-size figure](../../assets/figures/29-distributed-and-scalable-machine-learning/02-distributed-training/figures/29.2.png)

<!-- learning-navigation: end 29.2 bottom -->
