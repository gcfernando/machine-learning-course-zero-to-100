<!-- node-id: 7.5.5; role: section -->
# Check a media asset against its label
<!-- learning-navigation: start 7.5.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 30 of 33 in this chapter**
> 📍 Course step 132 of 579 · Current lesson 7.5.5
>
> **[Next → 7.5.6 Validate coordinates and links](06-prepare-spatial-and-graph-records.md#validate-coordinates-and-links)**
>
> [← Previous · 7.5.4 Preserve an integer identifier exactly](04-large-numbers.md#preserve-an-integer-identifier-exactly)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-5-5)

<!-- learning-navigation: end 7.5.5 top -->

This tiny grayscale image has two rows of three pixels. Each pixel must have an integer intensity from 0 to 255. Check the dimensions and value range before resizing or training. A byte hash can catch exact duplicate files; view a labeled sample to detect tags that the file checks cannot validate. For audio also check sample rate and duration; for video check frame order and source identity.

![Row 1: 10 20 30; Row 2: 0 255 90](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-5.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/examples/7-5-5.py`. [Open the script](examples/7-5-5.py).

```python
pixels = [[10,20,30],[0,255,90]]
print(len(pixels),len(pixels[0]))
print(all(0<=v<=255 for row in pixels for v in row))
```

Expected output

```text
2 3
True
```



<a id="quiz-7-5-5"></a>

## Practical quiz

> [!TIP]
> Replace 255 with 300 under the same eight-bit contract. How should the importer respond?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-5-5.md) · [Fresh retry](practice/7-5-5.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.5.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 30 of 33 in this chapter**
> 📍 Course step 132 of 579 · Current lesson 7.5.5
>
> **[Next → 7.5.6 Validate coordinates and links](06-prepare-spatial-and-graph-records.md#validate-coordinates-and-links)**
>
> [← Previous · 7.5.4 Preserve an integer identifier exactly](04-large-numbers.md#preserve-an-integer-identifier-exactly)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-5-5)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-5.png)

<!-- learning-navigation: end 7.5.5 bottom -->
