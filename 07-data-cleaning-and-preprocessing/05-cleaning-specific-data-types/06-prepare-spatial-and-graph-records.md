<!-- node-id: 7.5.6; role: section -->
# Validate coordinates and links
<!-- learning-navigation: start 7.5.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 31 of 33 in this chapter**
> 📍 Course step 133 of 579 · Current lesson 7.5.6
>
> **[Next → 7.6 Count the rare class before resampling](../06-handling-imbalanced-data/README.md#count-the-rare-class-before-resampling)**
>
> [← Previous · 7.5.5 Check a media asset against its label](05-image-audio-and-video-data.md#check-a-media-asset-against-its-label)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-5-6)

<!-- learning-navigation: end 7.5.6 top -->

A latitude in degrees is between −90 and 90. A longitude is between −180 and 180. First check the coordinate reference system, axis order and units. Graph links also need stable endpoints; a link to a missing node is an unresolved reference. Keep related locations or connected entities together if their overlap would leak information during evaluation.

![A: 51°,10°; B: 92°,11°; Edge A → C](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-6.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/examples/7-5-6.py`. [Open the script](examples/7-5-6.py).

```python
places = {'A':(51,10),'B':(92,11)}
for key,(lat,lon) in places.items():
    print(key, -90<=lat<=90 and -180<=lon<=180)
print('C' in places)
```

Expected output

```text
A True
B False
False
```



<a id="quiz-7-5-6"></a>

## Practical quiz

> [!TIP]
> A location reads (12,95). Does passing the range test establish that the axes and reference system were supplied correctly?

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-5-6.md) · [Fresh retry](practice/7-5-6.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.5.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 31 of 33 in this chapter**
> 📍 Course step 133 of 579 · Current lesson 7.5.6
>
> **[Next → 7.6 Count the rare class before resampling](../06-handling-imbalanced-data/README.md#count-the-rare-class-before-resampling)**
>
> [← Previous · 7.5.5 Check a media asset against its label](05-image-audio-and-video-data.md#check-a-media-asset-against-its-label)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-5-6)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/figures/7-5-6.png)

<!-- learning-navigation: end 7.5.6 bottom -->
