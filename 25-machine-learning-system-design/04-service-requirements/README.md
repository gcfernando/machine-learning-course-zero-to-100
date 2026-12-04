<!-- node-id: 25.4; role: topic -->
# Specify reliability,cost and ownership
<!-- learning-navigation: start 25.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 25 · 5 of 7 in this chapter**
> 📍 Course step 420 of 579 · Current lesson 25.4
>
> **[Next → 25.4.1 Calculate capacity and bound the queue](01-calculate-capacity-and-bound-the-queue.md#calculate-capacity-and-bound-the-queue)**
>
> [← Previous · 25.3 Keep online and historical features consistent](../03-data-infrastructure/README.md#keep-online-and-historical-features-consistent)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-25-4)

<!-- learning-navigation: end 25.4 top -->

[Chapter](../README.md) · [Home](../../README.md)

What does healthy mean to a caller? Define a service-level indicator such as the fraction of valid requests answered within100ms and an objective over a stated window. Latency,throughput,availability and freshness can fail independently. Cost includes training,inference,storage and operations. Privacy,security,interpretability and maintainability also constrain the design.

Hidden feedback loops can change which labels exist. Entangled pipelines can let one feature change alter several models. Assign owners,version contracts and test failure behavior. A small dependency graph and reversible promotion can reduce operational uncertainty. Availability percentages need explicit request denominators and exclusions rather than a single uptime statement.

![Valid requests4. Within100ms:3. SLI3/4=.75. Define time window and exclusions.](../../assets/figures/25-machine-learning-system-design/04-service-requirements/figures/25.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/25.4.py), or save the following complete code at that path. Run `python 25-machine-learning-system-design/04-service-requirements/examples/25.4.py`.

```python
latencies_ms = [30,40,50,150]
deadline = 100
good = sum(value<=deadline for value in latencies_ms)
print(good,len(latencies_ms),good/len(latencies_ms))
print("budget for99percent",len(latencies_ms)*.01)
```

Expected output

```text
3 4 0.75
budget for99percent 0.04
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

**Fault tolerance.** After a worker commits two rows and stops, replay using stable event IDs. Verify that both rows still appear once and later rows are processed. A successful retry count alone cannot show whether data were duplicated.

<a id="quiz-25-4"></a>

## Practical quiz

> [!TIP]
> Use deadline50ms. Compute the good-request fraction and explain the inclusive boundary. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/25.4.md) · [Fresh retry](practice/25.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [25.4.1 Calculate capacity and bound the queue](01-calculate-capacity-and-bound-the-queue.md)
<!-- learning-navigation: start 25.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 25 · 5 of 7 in this chapter**
> 📍 Course step 420 of 579 · Current lesson 25.4
>
> **[Next → 25.4.1 Calculate capacity and bound the queue](01-calculate-capacity-and-bound-the-queue.md#calculate-capacity-and-bound-the-queue)**
>
> [← Previous · 25.3 Keep online and historical features consistent](../03-data-infrastructure/README.md#keep-online-and-historical-features-consistent)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-25-4)
> 🔎 [Open full-size figure](../../assets/figures/25-machine-learning-system-design/04-service-requirements/figures/25.4.png)

<!-- learning-navigation: end 25.4 bottom -->
