<!-- node-id: 7.4.2; role: section -->
# Handling strategies
<!-- learning-navigation: start 7.4.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 23 of 33 in this chapter**
> 📍 Course step 125 of 579 · Current lesson 7.4.2
>
> **[Next → 7.4.3 Choose a robust response to an extreme value](03-choose-a-response.md#choose-a-robust-response-to-an-extreme-value)**
>
> [← Previous · 7.4.1.3 Model-based methods](01-detection-methods.md#model-based-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7.4.2)

<!-- learning-navigation: end 7.4.2 top -->

Should a large value stay? Use the same meter readings. A technician confirms 40 during a pressure test. Keep it with the test context. In a separate record a reported negative count of items is impossible under the counting contract. Put that row aside for investigation. Capping replaces large values with a boundary and loses their original magnitude, so approve it for a stated task and retain raw data. Here clipping 40 to 30 changes ten units.

![Meter readings at 10, 12, 14, 16, 18 and 40 units. The gap from 18 to 40 is 22 units.](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.2.png)

Look first at the marks from 10 to 18, then follow the empty gap to 40. Each dot represents one reading. The horizontal axis starts at zero units. The marks share one scale.

Work in the course folder. Run `python examples/cleaning/7.4.2.py` to execute these lines.

```python
original = 40
capped = min(original, 30)
print(original, capped)
print(original - capped)
```

Expected output

```text
40 30
10
```

The square brackets hold readings in order. A comma separates them. `print` displays the result. The greater-than sign asks whether the left value is larger. `True` answers yes and `False` answers no. `for` repeats the indented action for each reading. In the gap calculation `-1` selects the last item and `-2` the one before it. The minus between them subtracts. Imported `mean` and `median` functions calculate the summaries described above. `round` displays two decimal places. If a name is unknown, check its spelling and run every line from the top.

<a id="quiz-7.4.2"></a>

## Practical quiz

> [!TIP]
> A meter reading of 45 is confirmed by its source. A count field contains the text many. Decide how each is handled and preserve the original values. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Check validity and unusualness separately.

</details>

[Worked answer](solutions/7.4.2.md) · [Fresh retry](practice/7.4.2.md)

**Ready?** Explain the result and the source check it supports. If you need help, revisit this worked example and try the linked fresh case. Change one value first, predict the output and run the code to check it.

[Research record](../../docs/cleaning-sources.md) · [Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)
<!-- learning-navigation: start 7.4.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 23 of 33 in this chapter**
> 📍 Course step 125 of 579 · Current lesson 7.4.2
>
> **[Next → 7.4.3 Choose a robust response to an extreme value](03-choose-a-response.md#choose-a-robust-response-to-an-extreme-value)**
>
> [← Previous · 7.4.1.3 Model-based methods](01-detection-methods.md#model-based-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7.4.2)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.2.png)

<!-- learning-navigation: end 7.4.2 bottom -->
