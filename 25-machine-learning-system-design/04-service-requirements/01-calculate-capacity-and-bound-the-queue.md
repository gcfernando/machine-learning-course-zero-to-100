<!-- node-id: 25.4.1; role: section -->
# Calculate capacity and bound the queue
<!-- learning-navigation: start 25.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 25 · 6 of 7 in this chapter**
> 📍 Course step 421 of 579 · Current lesson 25.4.1
>
> **[Next → 25.5 Apply one design method to different use cases](../05-case-studies/README.md#apply-one-design-method-to-different-use-cases)**
>
> [← Previous · 25.4 Specify reliability,cost and ownership](README.md#specify-reliabilitycost-and-ownership)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-25-4-1)

<!-- learning-navigation: end 25.4.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

Can arrivals outrun service? At40requests/second and.05seconds mean service time,the average in-service concurrency is about2 under stable conditions. A single worker supplies about20requests/second before overhead. Two workers at ideal full utilization leave no headroom for variance,so benchmark the intended workload and choose margin. Queueing time can grow sharply near saturation.

Backpressure can reject,defer or slow work according to the contract. A bounded queue prevents unbounded memory growth,but a rejection needs a recoverable status. Estimate memory from concurrency and model/request size,measure latency quantiles,and record cost per useful result. Recovery-time objective limits restoration delay;recovery-point objective limits data loss. Validate rollback and replay using the local project. Quantiles need a declared convention and realistic load.

![Arrivals40/sec. Mean service.05sec. Average concurrency2. Queue2:third task deferred.](../../assets/figures/25-machine-learning-system-design/04-service-requirements/figures/25.4.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/25.4.1.py), or save the following complete code at that path. Run `python 25-machine-learning-system-design/04-service-requirements/examples/25.4.1.py`.

```python
from queue import Queue,Full
qps, service_seconds = 40.,.05
print("mean concurrency",qps*service_seconds)
queue = Queue(maxsize=2)
for task in ["A","B","C"]:
    try:
        queue.put_nowait(task)
        print(task,"queued")
    except Full:
        print(task,"defer with retry status")
print("worker ideal qps",1/service_seconds)
```

Expected output

```text
mean concurrency 2.0
A queued
B queued
C defer with retry status
worker ideal qps 20.0
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-25-4-1"></a>

## Practical quiz

> [!TIP]
> Use queue capacity1. Which tasks defer? Explain why retries need stable identities. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/25.4.1.md) · [Fresh retry](practice/25.4.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 25.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 25 · 6 of 7 in this chapter**
> 📍 Course step 421 of 579 · Current lesson 25.4.1
>
> **[Next → 25.5 Apply one design method to different use cases](../05-case-studies/README.md#apply-one-design-method-to-different-use-cases)**
>
> [← Previous · 25.4 Specify reliability,cost and ownership](README.md#specify-reliabilitycost-and-ownership)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-25-4-1)
> 🔎 [Open full-size figure](../../assets/figures/25-machine-learning-system-design/04-service-requirements/figures/25.4.1.png)

<!-- learning-navigation: end 25.4.1 bottom -->
