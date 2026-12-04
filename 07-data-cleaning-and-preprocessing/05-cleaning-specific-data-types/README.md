<!-- node-id: 7.5; role: topic -->
# Give each field a contract
<!-- learning-navigation: start 7.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 25 of 33 in this chapter**
> 📍 Course step 127 of 579 · Current lesson 7.5
>
> **[Next → 7.5.1 Preserve meaning when cleaning text](01-text-data-cleaning.md#preserve-meaning-when-cleaning-text)**
>
> [← Previous · 7.4.3 Choose a robust response to an extreme value](../04-handling-outliers/03-choose-a-response.md#choose-a-robust-response-to-an-extreme-value)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-5)

<!-- learning-navigation: end 7.5 top -->

The characters 001, 0 and 1 belong to different fields. The first is a depot ID whose zeros matter, the second is a measured count, and the third is an approved true code. Reading all three as numbers destroys part of the ID. Retain input type, unit and mapping per field.

![ID: 001; Count: 0; Active: True](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/examples/7-5.py`. [Open the script](examples/7-5.py).

```python
row = ['001','0','1']
print(row[0],int(row[1]),{'1':True,'0':False}[row[2]])
```

Expected output

```text
001 0 True
```



**Noise reduction.** For three successive readings 5, 6 and 40, a median filter gives 6. Before replacing 40, check whether a real event occurred. A centered window also uses future readings, so it is unsuitable for a strictly online prediction.

<a id="quiz-7-5"></a>

## Practical quiz

> [!TIP]
> Parse ID 000, count 2 and active code 0.

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-5.md) · [Fresh retry](practice/7-5.md)

Continue when you can give both the result and the reason for the action.

- [7.5.1 Text Data Cleaning](01-text-data-cleaning.md)
- [7.5.2 Boolean Data](02-boolean-data.md)
- [7.5.3 Date and Time Data](03-date-and-time-data.md)
- [7.5.4 Large Numbers](04-large-numbers.md)
- [7.5.5 Image, Audio, and Video Data](05-image-audio-and-video-data.md)
- [7.5.6 Prepare Spatial and Graph Records](06-prepare-spatial-and-graph-records.md)

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 25 of 33 in this chapter**
> 📍 Course step 127 of 579 · Current lesson 7.5
>
> **[Next → 7.5.1 Preserve meaning when cleaning text](01-text-data-cleaning.md#preserve-meaning-when-cleaning-text)**
>
> [← Previous · 7.4.3 Choose a robust response to an extreme value](../04-handling-outliers/03-choose-a-response.md#choose-a-robust-response-to-an-extreme-value)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-5)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5.png)

<!-- learning-navigation: end 7.5 bottom -->
