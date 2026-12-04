<!-- node-id: 7.4; role: topic -->
# Handling outliers
<!-- learning-navigation: start 7.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 18 of 33 in this chapter**
> 📍 Course step 120 of 579 · Current lesson 7.4
>
> **[Next → 7.4.1 Detection methods](01-detection-methods.md#detection-methods)**
>
> [← Previous · 7.3.3 Check values together](../03-fixing-inconsistent-data/03-validating-data.md#check-values-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7.4)

<!-- learning-navigation: end 7.4 top -->

What should you do when a meter reports 40 beside readings of 10, 12, 14, 16 and 18? A reading is one observation from the meter, measured in units. Compare the numbers before deciding whether to change anything. The ordinary group rises by two units each time. From 18 to 40 is a jump of 22 units. An outlier is unusual relative to a stated group. It asks for investigation. A change in the source process can produce a real extreme.

![Meter readings at 10, 12, 14, 16, 18 and 40 units. The gap from 18 to 40 is 22 units.](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.png)

Look first at the marks from 10 to 18, then follow the empty gap to 40. Each dot represents one reading. The horizontal axis starts at zero units. The marks share one scale.

Work in the course folder. Run `python examples/cleaning/7.4.py` to execute these lines.

```python
readings = [10, 12, 14, 16, 18, 40]
print(40 - 18)
print(40 > 30)
```

Expected output

```text
22
True
```

The square brackets hold readings in order. A comma separates them. `print` displays the result. The greater-than sign asks whether the left value is larger. `True` answers yes and `False` answers no. `for` repeats the indented action for each reading. In the gap calculation `-1` selects the last item and `-2` the one before it. The minus between them subtracts. Imported `mean` and `median` functions calculate the summaries described above. `round` displays two decimal places. If a name is unknown, check its spelling and run every line from the top.

<a id="quiz-7.4"></a>

## Practical quiz

> [!TIP]
> With a declared practice review limit of 30 units, classify new readings 14 and 42. A source log confirms 42 during a pressure test. Explain your next action. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Compare each value with 30, then use the source evidence.

</details>

[Worked answer](solutions/7.4.md) · [Fresh retry](practice/7.4.md)

**Ready?** Explain the result and the source check it supports. If you need help, revisit this worked example and try the linked fresh case. Change one value first, predict the output and run the code to check it.

[Research record](../../docs/cleaning-sources.md) · [Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

## Continue

[Detection and visual methods](01-detection-methods.md) · [Handling strategies](02-handling-strategies.md) · [Compare summaries](03-choose-a-response.md) · [Clean the order files](../../40-clean-your-first-dataset/README.md)

Statistical and model-based detection extensions follow the visual methods on the detection page. Read the worked prerequisite bridges before using them.
<!-- learning-navigation: start 7.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 18 of 33 in this chapter**
> 📍 Course step 120 of 579 · Current lesson 7.4
>
> **[Next → 7.4.1 Detection methods](01-detection-methods.md#detection-methods)**
>
> [← Previous · 7.3.3 Check values together](../03-fixing-inconsistent-data/03-validating-data.md#check-values-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7.4)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.png)

<!-- learning-navigation: end 7.4 bottom -->
