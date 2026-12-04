<!-- node-id: 7.3.3; role: section -->
# Check values together
<!-- learning-navigation: start 7.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 17 of 33 in this chapter**
> 📍 Course step 119 of 579 · Current lesson 7.3.3
>
> **[Next → 7.4 Handling outliers](../04-handling-outliers/README.md#handling-outliers)**
>
> [← Previous · 7.3.2 Constrain a spelling repair](02-fixing-typos-and-spelling-variations.md#constrain-a-spelling-repair)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-3-3)

<!-- learning-navigation: end 7.3.3 top -->

A trip's finish time cannot precede its start. Each timestamp might be valid alone yet the pair can be impossible. Check identity, unit, field limits and cross-field relationships before learning any model-dependent rule.

![A: 2 → 5; B: 8 → 6](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3-3.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/examples/7-3-3.py`. [Open the script](examples/7-3-3.py).

```python
trips = [('A',2,5),('B',8,6)]
for key,start,end in trips:
    print(key,'accept' if end>=start else 'end_before_start')
```

Expected output

```text
A accept
B end_before_start
```



<a id="quiz-7-3-3"></a>

## Practical quiz

> [!TIP]
> Under a contract allowing zero-duration jobs, classify (5,5) and (7,4).

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-3-3.md) · [Fresh retry](practice/7-3-3.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 17 of 33 in this chapter**
> 📍 Course step 119 of 579 · Current lesson 7.3.3
>
> **[Next → 7.4 Handling outliers](../04-handling-outliers/README.md#handling-outliers)**
>
> [← Previous · 7.3.2 Constrain a spelling repair](02-fixing-typos-and-spelling-variations.md#constrain-a-spelling-repair)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-3-3)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3-3.png)

<!-- learning-navigation: end 7.3.3 bottom -->
