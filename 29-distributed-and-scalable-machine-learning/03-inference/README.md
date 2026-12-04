<!-- node-id: 29.3; role: topic -->
# Scale inference under a measured latency contract
<!-- learning-navigation: start 29.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 29 · 8 of 9 in this chapter**
> 📍 Course step 463 of 579 · Current lesson 29.3
>
> **[Next → 29.4 Profile cost per useful result](../04-efficiency/README.md#profile-cost-per-useful-result)**
>
> [← Previous · 29.2.4 Recover a complete simulated worker checkpoint](../02-distributed-training/04-recover-a-complete-simulated-worker-checkpoint.md#recover-a-complete-simulated-worker-checkpoint)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-29-3)

<!-- learning-navigation: end 29.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

Should extra requests use more replicas or a larger batch? Horizontal scaling adds service replicas behind a load balancer. Batching can improve throughput while adding waiting time. Caching needs feature/model versions and freshness. A model too large for one device may need sharding,which adds communication.

Autoscaling responds to measured demand with delay and a finite resource budget. GPUs,TPUs and specialized chips differ in supported operations,memory and deployment tooling. Compare latency quantiles,throughput,load,errors and cost on the intended hardware. The arithmetic below estimates ideal throughput only;it assumes each batch costs a fixed time and ignores preprocessing,queuing and transfer.

![Batch8requests. Time.04seconds. Ideal200requests/sec. Two replicas ideal400requests/sec.](../../assets/figures/29-distributed-and-scalable-machine-learning/03-inference/figures/29.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/29.3.py), or save the following complete code at that path. Run `python 29-distributed-and-scalable-machine-learning/03-inference/examples/29.3.py`.

```python
batch_size = 8
batch_seconds = .04
print("ideal batch throughput",batch_size/batch_seconds)
replicas = 2
print("ideal replicas",replicas*batch_size/batch_seconds)
```

Expected output

```text
ideal batch throughput 200.0
ideal replicas 400.0
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-29-3"></a>

## Practical quiz

> [!TIP]
> Use batch sizefour with unchanged measured duration. Compute ideal single/two-replica throughput. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/29.3.md) · [Fresh retry](practice/29.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections


<!-- learning-navigation: start 29.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 29 · 8 of 9 in this chapter**
> 📍 Course step 463 of 579 · Current lesson 29.3
>
> **[Next → 29.4 Profile cost per useful result](../04-efficiency/README.md#profile-cost-per-useful-result)**
>
> [← Previous · 29.2.4 Recover a complete simulated worker checkpoint](../02-distributed-training/04-recover-a-complete-simulated-worker-checkpoint.md#recover-a-complete-simulated-worker-checkpoint)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-29) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-29-3)
> 🔎 [Open full-size figure](../../assets/figures/29-distributed-and-scalable-machine-learning/03-inference/figures/29.3.png)

<!-- learning-navigation: end 29.3 bottom -->
