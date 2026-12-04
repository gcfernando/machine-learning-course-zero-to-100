<!-- node-id: 25.2; role: topic -->
# Choose batch,online or streaming by the deadline
<!-- learning-navigation: start 25.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 25 · 3 of 7 in this chapter**
> 📍 Course step 418 of 579 · Current lesson 25.2
>
> **[Next → 25.3 Keep online and historical features consistent](../03-data-infrastructure/README.md#keep-online-and-historical-features-consistent)**
>
> [← Previous · 25.1 Design the decision and its interfaces](../01-design-process/README.md#design-the-decision-and-its-interfaces)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-25-2)

<!-- learning-navigation: end 25.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

When must the feature and result be ready? Batch scoring processes a scheduled collection. Online scoring answers a request before a deadline. Streaming consumes an ongoing event log and maintains timely state. A recommendation system may retrieve candidates,rank them,then re-rank for policy constraints. Each stage trades recall,latency,cost and freshness.

Batch features can be stale for a fast-changing signal;on-demand computation can increase request latency. Lambda architectures combine batch and speed paths,creating reconciliation work. Kappa architectures emphasize a replayable stream path. Human review and a rule fallback need explicit capacity,queue and pending-state semantics. A cache must include feature/model versions and expire according to a declared freshness rule.

![Cached score.7 at time10. Now12;TTL3. Model version matchesv1. Age2:cache usable.](../../assets/figures/25-machine-learning-system-design/02-patterns/figures/25.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/25.2.py), or save the following complete code at that path. Run `python 25-machine-learning-system-design/02-patterns/examples/25.2.py`.

```python
cache = {"value":.7,"created":10,"model":"v1"}
now, ttl, active_model = 12,3,"v1"
usable = now-cache["created"]<=ttl and cache["model"]==active_model
print(usable)
print("route", "cache" if usable else "fresh prediction")
```

Expected output

```text
True
route cache
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-25-2"></a>

## Practical quiz

> [!TIP]
> Set now to14. Which route runs and why? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/25.2.md) · [Fresh retry](practice/25.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections


<!-- learning-navigation: start 25.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 25 · 3 of 7 in this chapter**
> 📍 Course step 418 of 579 · Current lesson 25.2
>
> **[Next → 25.3 Keep online and historical features consistent](../03-data-infrastructure/README.md#keep-online-and-historical-features-consistent)**
>
> [← Previous · 25.1 Design the decision and its interfaces](../01-design-process/README.md#design-the-decision-and-its-interfaces)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-25) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-25-2)
> 🔎 [Open full-size figure](../../assets/figures/25-machine-learning-system-design/02-patterns/figures/25.2.png)

<!-- learning-navigation: end 25.2 bottom -->
