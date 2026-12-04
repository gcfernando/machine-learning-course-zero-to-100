<!-- node-id: 7.5.4; role: section -->
# Preserve an integer identifier exactly
<!-- learning-navigation: start 7.5.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 29 of 33 in this chapter**
> 📍 Course step 131 of 579 · Current lesson 7.5.4
>
> **[Next → 7.5.5 Check a media asset against its label](05-image-audio-and-video-data.md#check-a-media-asset-against-its-label)**
>
> [← Previous · 7.5.3 Put two clock readings on one timeline](03-date-and-time-data.md#put-two-clock-readings-on-one-timeline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-5-4)

<!-- learning-navigation: end 7.5.4 top -->

Consecutive large integers can map to the same 64-bit floating-point value. An identifier is a label, so keep its original text. For large measured counts choose a suitable integer type; log and scale only when useful for the modeled quantity. Printing in scientific notation does not repair lost precision.

![ID ends 992; ID ends 993; float can collide](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-4.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/examples/7-5-4.py`. [Open the script](examples/7-5-4.py).

```python
a = '9007199254740992'
b = '9007199254740993'
print(a==b)
print(float(a)==float(b))
```

Expected output

```text
False
True
```



<a id="quiz-7-5-4"></a>

## Practical quiz

> [!TIP]
> A rounded spreadsheet merges two IDs. Can casting its float column back to integer reconstruct both source IDs?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-5-4.md) · [Fresh retry](practice/7-5-4.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.5.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 29 of 33 in this chapter**
> 📍 Course step 131 of 579 · Current lesson 7.5.4
>
> **[Next → 7.5.5 Check a media asset against its label](05-image-audio-and-video-data.md#check-a-media-asset-against-its-label)**
>
> [← Previous · 7.5.3 Put two clock readings on one timeline](03-date-and-time-data.md#put-two-clock-readings-on-one-timeline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-5-4)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-4.png)

<!-- learning-navigation: end 7.5.4 bottom -->
