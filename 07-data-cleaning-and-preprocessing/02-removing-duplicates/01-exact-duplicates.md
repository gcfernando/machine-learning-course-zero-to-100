<!-- node-id: 7.2.1; role: section -->
# Prove replay safety
<!-- learning-navigation: start 7.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 11 of 33 in this chapter**
> 📍 Course step 113 of 579 · Current lesson 7.2.1
>
> **[Next → 7.2.2 Use a similarity match as a review candidate](02-near-duplicates.md#use-a-similarity-match-as-a-review-candidate)**
>
> [← Previous · 7.2 Define one observation before deduplicating](README.md#define-one-observation-before-deduplicating)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-2-1)

<!-- learning-navigation: end 7.2.1 top -->

An importer tracks event ID and payload. The same record can arrive twice after a network retry. A second run over the same file must leave the canonical set unchanged. A conflicting payload for the same ID requires source review or a versioned correction policy.

![First load: P1,P2; Replay: P1; Final: P1,P2](../../assets/figures/07-data-cleaning-and-preprocessing/02-removing-duplicates/figures/7-2-1.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/02-removing-duplicates/examples/7-2-1.py`. [Open the script](examples/7-2-1.py).

```python
first = {('P1',2),('P2',2)}
replay = {('P1',2)}
print(sorted(first | replay))
print(len(first | replay)==len(first))
```

Expected output

```text
[('P1', 2), ('P2', 2)]
True
```



<a id="quiz-7-2-1"></a>

## Practical quiz

> [!TIP]
> Load P3 twice with identical quantity and P4 once. How many accepted IDs and replay notices?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-2-1.md) · [Fresh retry](practice/7-2-1.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 11 of 33 in this chapter**
> 📍 Course step 113 of 579 · Current lesson 7.2.1
>
> **[Next → 7.2.2 Use a similarity match as a review candidate](02-near-duplicates.md#use-a-similarity-match-as-a-review-candidate)**
>
> [← Previous · 7.2 Define one observation before deduplicating](README.md#define-one-observation-before-deduplicating)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-2-1)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/02-removing-duplicates/figures/7-2-1.png)

<!-- learning-navigation: end 7.2.1 bottom -->
