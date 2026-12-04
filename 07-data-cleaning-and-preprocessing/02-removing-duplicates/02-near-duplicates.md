<!-- node-id: 7.2.2; role: section -->
# Use a similarity match as a review candidate
<!-- learning-navigation: start 7.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 12 of 33 in this chapter**
> 📍 Course step 114 of 579 · Current lesson 7.2.2
>
> **[Next → 7.3 Normalize units before comparing values](../03-fixing-inconsistent-data/README.md#normalize-units-before-comparing-values)**
>
> [← Previous · 7.2.1 Prove replay safety](01-exact-duplicates.md#prove-replay-safety)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-2-2)

<!-- learning-navigation: end 7.2.2 top -->

North Dock and north  dock differ only in case and spaces. Normalizing both gives one candidate. North Docks is another plausible name and may belong to another depot. Fuzzy matching, text signatures and image embeddings generate candidates; approval should use additional identifiers. Keep related entities within the intended data partition.

![North Dock; north  dock; North Docks](../../assets/figures/07-data-cleaning-and-preprocessing/02-removing-duplicates/figures/7-2-2.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/02-removing-duplicates/examples/7-2-2.py`. [Open the script](examples/7-2-2.py).

```python
names = ['North Dock','north  dock','North Docks']
print([' '.join(x.casefold().split()) for x in names])
```

Expected output

```text
['north dock', 'north dock', 'north docks']
```



<a id="quiz-7-2-2"></a>

## Practical quiz

> [!TIP]
> Two source rows normalize to river lane but have different postal codes. What would you compare before linking?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-2-2.md) · [Fresh retry](practice/7-2-2.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 12 of 33 in this chapter**
> 📍 Course step 114 of 579 · Current lesson 7.2.2
>
> **[Next → 7.3 Normalize units before comparing values](../03-fixing-inconsistent-data/README.md#normalize-units-before-comparing-values)**
>
> [← Previous · 7.2.1 Prove replay safety](01-exact-duplicates.md#prove-replay-safety)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-2-2)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/02-removing-duplicates/figures/7-2-2.png)

<!-- learning-navigation: end 7.2.2 bottom -->
