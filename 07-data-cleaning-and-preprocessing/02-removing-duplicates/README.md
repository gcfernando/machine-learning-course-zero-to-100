<!-- node-id: 7.2; role: topic -->
# Define one observation before deduplicating
<!-- learning-navigation: start 7.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 10 of 33 in this chapter**
> 📍 Course step 112 of 579 · Current lesson 7.2
>
> **[Next → 7.2.1 Prove replay safety](01-exact-duplicates.md#prove-replay-safety)**
>
> [← Previous · 7.1.3.4 Distinguish observed and filled values](../01-handling-missing-values/03-handling-strategies.md#distinguish-observed-and-filled-values)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-2)

<!-- learning-navigation: end 7.2 top -->

A courier can deliver two parcels of the same size. Two rows with equal quantity describe distinct events when their delivery IDs differ. An identical replay of an existing ID can be removed under a declared ingest contract. Retain the rejected row and reason for audit.

![A,4; A,4 replay; B,4 distinct](../../assets/figures/07-data-cleaning-and-preprocessing/02-removing-duplicates/figures/7-2.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/02-removing-duplicates/examples/7-2.py`. [Open the script](examples/7-2.py).

```python
rows = [('A',4),('A',4),('B',4)]
print(list(dict.fromkeys(rows)))
```

Expected output

```text
[('A', 4), ('B', 4)]
```



<a id="quiz-7-2"></a>

## Practical quiz

> [!TIP]
> Rows X,2; Y,2; X,2 arrive. Give accepted IDs and reason for the last row.

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-2.md) · [Fresh retry](practice/7-2.md)

Continue when you can give both the result and the reason for the action.

- [7.2.1 Exact Duplicates](01-exact-duplicates.md)
- [7.2.2 Near-Duplicates](02-near-duplicates.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 10 of 33 in this chapter**
> 📍 Course step 112 of 579 · Current lesson 7.2
>
> **[Next → 7.2.1 Prove replay safety](01-exact-duplicates.md#prove-replay-safety)**
>
> [← Previous · 7.1.3.4 Distinguish observed and filled values](../01-handling-missing-values/03-handling-strategies.md#distinguish-observed-and-filled-values)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-2)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/02-removing-duplicates/figures/7-2.png)

<!-- learning-navigation: end 7.2 bottom -->
