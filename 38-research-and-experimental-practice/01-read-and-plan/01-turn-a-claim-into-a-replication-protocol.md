<!-- node-id: 38.1.1; role: section -->
# Turn a Claim Into a Replication Protocol
<!-- learning-navigation: start 38.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 38 · 3 of 9 in this chapter**
> 📍 Course step 551 of 579 · Current lesson 38.1.1
>
> **[Next → 38.2 Execute and Report](../02-execute-and-report/README.md#execute-and-report)**
>
> [← Previous · 38.1 Read and Plan](README.md#read-and-plan)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-38-1-1)

<!-- learning-navigation: end 38.1.1 top -->

**Did any evaluation examples enter training?** Match immutable sample IDs before a run. Repeated IDs reveal direct leakage. For images or text also check near-duplicates and shared sources, since different IDs can carry the same content. Record the version, seed, resource budget and failure rules.

![test_ids = ['c', 'd'] gives [].](../../assets/figures/38-research-and-experimental-practice/01-read-and-plan/figures/38-1-1.png)

Follow the input into the calculation. If the evaluation sample influenced training decisions, rebuild the split and report the incident.

From the course folder run `python 38-research-and-experimental-practice/01-read-and-plan/examples/38-1-1.py`. [Open the script](examples/38-1-1.py).

```python
test_ids = ['c', 'd']
training={'a','b'}
print(sorted(training.intersection(test_ids)))
```

Expected output

```text
[]
```

<a id="quiz-38-1-1"></a>

## Practical quiz

> [!TIP]
> Change `test_ids` to `['b', 'c']`. Predict the printed result before running the script. Explain what it tells you about the question above.

<details><summary><strong>Optional hint</strong></summary>

Keep the other inputs fixed and work through the operation on the changed value.
</details>

[Worked answer](solutions/38-1-1.md) · [Fresh retry](practice/38-1-1.md). Move on when you can justify your output on a new case.

[Chapter](../README.md) · [Home](../../README.md) · [Parent](README.md)
<!-- learning-navigation: start 38.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 38 · 3 of 9 in this chapter**
> 📍 Course step 551 of 579 · Current lesson 38.1.1
>
> **[Next → 38.2 Execute and Report](../02-execute-and-report/README.md#execute-and-report)**
>
> [← Previous · 38.1 Read and Plan](README.md#read-and-plan)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-38) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-38-1-1)
> 🔎 [Open full-size figure](../../assets/figures/38-research-and-experimental-practice/01-read-and-plan/figures/38-1-1.png)

<!-- learning-navigation: end 38.1.1 bottom -->
