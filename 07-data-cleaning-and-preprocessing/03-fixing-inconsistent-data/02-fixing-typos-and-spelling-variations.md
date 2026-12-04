<!-- node-id: 7.3.2; role: section -->
# Constrain a spelling repair
<!-- learning-navigation: start 7.3.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 16 of 33 in this chapter**
> 📍 Course step 118 of 579 · Current lesson 7.3.2
>
> **[Next → 7.3.3 Check values together](03-validating-data.md#check-values-together)**
>
> [← Previous · 7.3.1.1 Protect identifiers and literal codes](01-standardizing-formats.md#protect-identifiers-and-literal-codes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-3-2)

<!-- learning-navigation: end 7.3.2 top -->

An approved mapping connects STD and standard to the same service. An unfamiliar code could name a new service. Map known aliases deterministically and save original spelling. Send remaining values to review.

![STD → standard; standard → standard; standrd → review](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3-2.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/examples/7-3-2.py`. [Open the script](examples/7-3-2.py).

```python
aliases = {'std':'standard','standard':'standard'}
for raw in [' STD ','standard','standrd']:
    print(raw.strip(),aliases.get(raw.strip().lower(),'review'))
```

Expected output

```text
STD standard
standard standard
standrd review
```



<a id="quiz-7-3-2"></a>

## Practical quiz

> [!TIP]
> Add the approved alias st. Parse ST and STA. Why should the second remain unresolved?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-3-2.md) · [Fresh retry](practice/7-3-2.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.3.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 16 of 33 in this chapter**
> 📍 Course step 118 of 579 · Current lesson 7.3.2
>
> **[Next → 7.3.3 Check values together](03-validating-data.md#check-values-together)**
>
> [← Previous · 7.3.1.1 Protect identifiers and literal codes](01-standardizing-formats.md#protect-identifiers-and-literal-codes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-3-2)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/figures/7-3-2.png)

<!-- learning-navigation: end 7.3.2 bottom -->
