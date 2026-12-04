<!-- node-id: 7.1; role: topic -->
# Was the shelf empty or unmeasured?
<!-- learning-navigation: start 7.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 2 of 33 in this chapter**
> 📍 Course step 104 of 579 · Current lesson 7.1
>
> **[Next → 7.1.1 Which tokens carry missing information?](01-identifying-missing-values.md#which-tokens-carry-missing-information)**
>
> [← Previous · 7 Data cleaning and preprocessing](../README.md#data-cleaning-and-preprocessing)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-1)

<!-- learning-navigation: end 7.1 top -->

A recorded zero means the recorder looked and saw an empty shelf. A blank means the count is unknown. If you count the blank as zero, the mean recorded quantity falls from two to one and a third. Begin by reporting how many observations exist.

![0 = measured; blank = unknown; 4 = measured](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/01-handling-missing-values/examples/7-1.py`. [Open the script](examples/7-1.py).

```python
raw = [0, None, 4]
recorded = [x for x in raw if x is not None]
print(len(recorded), sum(recorded)/len(recorded))
```

Expected output

```text
2 2.0
```



<a id="quiz-7-1"></a>

## Practical quiz

> [!TIP]
> For blank, 0, 0, 8, report the denominator and mean of recorded counts.

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-1.md) · [Fresh retry](practice/7-1.md)

Continue when you can give both the result and the reason for the action.

- [7.1.1 Identifying Missing Values](01-identifying-missing-values.md)
- [7.1.2 Understanding Missingness Mechanisms](02-understanding-missingness-mechanisms.md)
- [7.1.3 Handling Strategies](03-handling-strategies.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 2 of 33 in this chapter**
> 📍 Course step 104 of 579 · Current lesson 7.1
>
> **[Next → 7.1.1 Which tokens carry missing information?](01-identifying-missing-values.md#which-tokens-carry-missing-information)**
>
> [← Previous · 7 Data cleaning and preprocessing](../README.md#data-cleaning-and-preprocessing)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-1)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1.png)

<!-- learning-navigation: end 7.1 bottom -->
