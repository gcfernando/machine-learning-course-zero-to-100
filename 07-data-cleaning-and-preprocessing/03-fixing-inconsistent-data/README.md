<!-- node-id: 7.3; role: topic -->
# Normalize units before comparing values
<!-- learning-navigation: start 7.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 13 of 33 in this chapter**
> 📍 Course step 115 of 579 · Current lesson 7.3
>
> **[Next → 7.3.1 Decode a date from the supplier's contract](01-standardizing-formats.md#decode-a-date-from-the-suppliers-contract)**
>
> [← Previous · 7.2.2 Use a similarity match as a review candidate](../02-removing-duplicates/02-near-duplicates.md#use-a-similarity-match-as-a-review-candidate)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-3)

<!-- learning-navigation: end 7.3 top -->

A crate reported as 2 kg and another as 750 g cannot be averaged as 2 and 750. Convert both to kilograms with the source unit beside the value. Unknown units should fail validation.

![2 kg = 2 kg; 750 g = 0.75 kg](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/examples/7-3.py`. [Open the script](examples/7-3.py).

```python
original = [(2,'kg'),(750,'g')]
factors = {'kg':1,'g':0.001}
print([value*factors[unit] for value,unit in original])
```

Expected output

```text
[2, 0.75]
```



**Formatting problems.** Two strings such as “2 kg” and “2000 g” represent the same mass. Parse magnitude and unit, convert to a canonical value and retain the original string for audit. Removing unit letters without conversion would change the measurement.

<a id="quiz-7-3"></a>

## Practical quiz

> [!TIP]
> Convert 500 g and 3 kg; compute their mean in kg.

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-3.md) · [Fresh retry](practice/7-3.md)

Continue when you can give both the result and the reason for the action.

- [7.3.1 Standardizing Formats](01-standardizing-formats.md)
- [7.3.2 Fixing Typos and Spelling Variations](02-fixing-typos-and-spelling-variations.md)
- [7.3.3 Validating Data](03-validating-data.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 13 of 33 in this chapter**
> 📍 Course step 115 of 579 · Current lesson 7.3
>
> **[Next → 7.3.1 Decode a date from the supplier's contract](01-standardizing-formats.md#decode-a-date-from-the-suppliers-contract)**
>
> [← Previous · 7.2.2 Use a similarity match as a review candidate](../02-removing-duplicates/02-near-duplicates.md#use-a-similarity-match-as-a-review-candidate)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-3)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3.png)

<!-- learning-navigation: end 7.3 bottom -->
