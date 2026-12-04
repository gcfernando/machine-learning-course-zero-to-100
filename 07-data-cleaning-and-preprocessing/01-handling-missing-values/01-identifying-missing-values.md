<!-- node-id: 7.1.1; role: section -->
# Which tokens carry missing information?
<!-- learning-navigation: start 7.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 3 of 33 in this chapter**
> 📍 Course step 105 of 579 · Current lesson 7.1.1
>
> **[Next → 7.1.2 Why might values be absent?](02-understanding-missingness-mechanisms.md#why-might-values-be-absent)**
>
> [← Previous · 7.1 Was the shelf empty or unmeasured?](README.md#was-the-shelf-empty-or-unmeasured)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-1-1)

<!-- learning-navigation: end 7.1.1 top -->

The supplier reserves ? and an empty field for unknown quantity. Zero is valid. In a separate region field, NA names a region. A blanket rule replacing every zero or NA would destroy observations. Keep the raw value beside the parsed result.

![? → missing; 0 → zero; blank → missing; 4 → four](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-1.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/01-handling-missing-values/examples/7-1-1.py`. [Open the script](examples/7-1-1.py).

```python
raw = ['?', '0', '', '4']
parsed = [None if x in ('?', '') else int(x) for x in raw]
print(parsed)
print(parsed.count(None))
```

Expected output

```text
[None, 0, None, 4]
2
```



<a id="quiz-7-1-1"></a>

## Practical quiz

> [!TIP]
> A contract now allows a dash as missing. Parse dash, 0, ?, 8 and give the missing count.

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-1-1.md) · [Fresh retry](practice/7-1-1.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 3 of 33 in this chapter**
> 📍 Course step 105 of 579 · Current lesson 7.1.1
>
> **[Next → 7.1.2 Why might values be absent?](02-understanding-missingness-mechanisms.md#why-might-values-be-absent)**
>
> [← Previous · 7.1 Was the shelf empty or unmeasured?](README.md#was-the-shelf-empty-or-unmeasured)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-1-1)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-1.png)

<!-- learning-navigation: end 7.1.1 bottom -->
