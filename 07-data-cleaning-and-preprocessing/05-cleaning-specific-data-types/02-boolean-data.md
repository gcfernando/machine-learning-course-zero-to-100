<!-- node-id: 7.5.2; role: section -->
# Do not turn every nonempty string into true
<!-- learning-navigation: start 7.5.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 27 of 33 in this chapter**
> 📍 Course step 129 of 579 · Current lesson 7.5.2
>
> **[Next → 7.5.3 Put two clock readings on one timeline](03-date-and-time-data.md#put-two-clock-readings-on-one-timeline)**
>
> [← Previous · 7.5.1 Preserve meaning when cleaning text](01-text-data-cleaning.md#preserve-meaning-when-cleaning-text)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-5-2)

<!-- learning-navigation: end 7.5.2 top -->

The string No contains characters, so Python bool('No') returns True. Interpret documented token meanings explicitly. Keep an unknown code and a missing value distinguishable from a known false value.

![Y → true; N → false; blank → absent](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-2.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/examples/7-5-2.py`. [Open the script](examples/7-5-2.py).

```python
mapping = {'y':True,'n':False}
for raw in ['Y','N','']:
    print(repr(raw),mapping.get(raw.lower()))
```

Expected output

```text
'Y' True
'N' False
'' None
```



<a id="quiz-7-5-2"></a>

## Practical quiz

> [!TIP]
> Map yes, no and blank after adding the two full words. How many known positives are there?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-5-2.md) · [Fresh retry](practice/7-5-2.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.5.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 27 of 33 in this chapter**
> 📍 Course step 129 of 579 · Current lesson 7.5.2
>
> **[Next → 7.5.3 Put two clock readings on one timeline](03-date-and-time-data.md#put-two-clock-readings-on-one-timeline)**
>
> [← Previous · 7.5.1 Preserve meaning when cleaning text](01-text-data-cleaning.md#preserve-meaning-when-cleaning-text)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-5-2)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-2.png)

<!-- learning-navigation: end 7.5.2 bottom -->
