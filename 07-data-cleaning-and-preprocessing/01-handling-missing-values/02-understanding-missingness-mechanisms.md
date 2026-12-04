<!-- node-id: 7.1.2; role: section -->
# Why might values be absent?
<!-- learning-navigation: start 7.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 4 of 33 in this chapter**
> 📍 Course step 106 of 579 · Current lesson 7.1.2
>
> **[Next → 7.1.3 Choose a rule you can reuse tomorrow](03-handling-strategies.md#choose-a-rule-you-can-reuse-tomorrow)**
>
> [← Previous · 7.1.1 Which tokens carry missing information?](01-identifying-missing-values.md#which-tokens-carry-missing-information)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-1-2)

<!-- learning-navigation: end 7.1.2 top -->

A sensor fails on one of two night shifts and none of two day shifts. A pattern by shift suggests examining power and staffing logs. MCAR assumes absence is unrelated to relevant values. Under MAR the probability of missingness may depend on recorded shift but no longer on the unrecorded count after conditioning. MNAR allows remaining dependence on that count. A field for a pool's water depth is structurally inapplicable at a site without a pool. Observed rates alone cannot identify the mechanism.

![Day 0 of 2; Night 1 of 2](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-2.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/01-handling-missing-values/examples/7-1-2.py`. [Open the script](examples/7-1-2.py).

```python
for shift,values in [('day',[2,3]),('night',[None,5])]:
    print(shift, values.count(None)/len(values))
```

Expected output

```text
day 0.0
night 0.5
```



<a id="quiz-7-1-2"></a>

## Practical quiz

> [!TIP]
> If all three blank night counts lie between 1 and 9 and the only observed night count is 5, bound the four-shift mean.

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-1-2.md) · [Fresh retry](practice/7-1-2.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 4 of 33 in this chapter**
> 📍 Course step 106 of 579 · Current lesson 7.1.2
>
> **[Next → 7.1.3 Choose a rule you can reuse tomorrow](03-handling-strategies.md#choose-a-rule-you-can-reuse-tomorrow)**
>
> [← Previous · 7.1.1 Which tokens carry missing information?](01-identifying-missing-values.md#which-tokens-carry-missing-information)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-1-2)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/01-handling-missing-values/figures/7-1-2.png)

<!-- learning-navigation: end 7.1.2 bottom -->
