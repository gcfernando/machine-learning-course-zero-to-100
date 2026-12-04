<!-- node-id: 7.4.3; role: section -->
# Choose a robust response to an extreme value
<!-- learning-navigation: start 7.4.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 24 of 33 in this chapter**
> 📍 Course step 126 of 579 · Current lesson 7.4.3
>
> **[Next → 7.5 Give each field a contract](../05-cleaning-specific-data-types/README.md#give-each-field-a-contract)**
>
> [← Previous · 7.4.2 Handling strategies](02-handling-strategies.md#handling-strategies)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7.4.3)

<!-- learning-navigation: end 7.4.3 top -->

How does 40 change a typical reading? Add 10, 12, 14, 16, 18 and 40 to get 110. Share across six readings to get about 18.33 units. The two middle readings are 14 and 16. Their equal share is 15 units, the median. Compare the mean with the median before choosing a summary for your question. These numbers alone cannot decide how a future prediction model should handle extremes. Estimate any learned rule inside its permitted training partition.

![Meter readings at 10, 12, 14, 16, 18 and 40 units. The gap from 18 to 40 is 22 units.](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.3.png)

Look first at the marks from 10 to 18, then follow the empty gap to 40. Each dot represents one reading. The horizontal axis starts at zero units. The marks share one scale.

Work in the course folder. Run `python examples/cleaning/7.4.3.py` to execute these lines.

```python
from statistics import mean, median
readings = [10, 12, 14, 16, 18, 40]
print(sum(readings))
print(round(mean(readings), 2))
print(median(readings))
```

Expected output

```text
110
18.33
15.0
```

The square brackets hold readings in order. A comma separates them. `print` displays the result. The greater-than sign asks whether the left value is larger. `True` answers yes and `False` answers no. `for` repeats the indented action for each reading. In the gap calculation `-1` selects the last item and `-2` the one before it. The minus between them subtracts. Imported `mean` and `median` functions calculate the summaries described above. `round` displays two decimal places. If a name is unknown, check its spelling and run every line from the top.

## Check zero spread and compare decisions

Repeated values can make a scale equal zero. For 5, 5, 5 and 5, all distances from the median are zero. MAD and IQR are both zero. Dividing by either scale would be undefined. Preserve the raw data, report zero spread and use an approved domain rule or request more representative training data. Adding a tiny number to the denominator silently changes the policy. A later departure may deserve review, but it does not have a meaningful standardized score under this zero-spread fit.

Use the six training meter readings to fit three simple constant predictions. A constant prediction gives the same answer for each future reading. The retained-mean fit uses every verified observation. A cap of 30 is a declared practice policy fixed before this comparison. Its fit uses 30 in place of the training 40 while retaining raw 40 in the audit. The median fit gives 15 and is the constant that minimizes the sum of absolute training errors. An absolute error is the distance from a prediction to the actual answer, measured in units.

For separate development answers 14, 16 and 40, calculate the distance from each constant prediction to each answer. Add the three distances and divide by three. This mean absolute error lets us compare candidate summaries for this tiny development case. It does not assess a final untouched test. A verified rare 40 remains in the development answer file for all candidates. Removing it would change the target population.

![Retained mean gives 18.333 units with development mean absolute error 9.444. Capped mean gives 16.667 and error 8.889. Median gives 15 and error 9.0.](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.3-comparison.png)

Read the bar labels first. Lower values mean smaller average prediction distances for these three development answers. The three errors are close and use only three cases. This exercise cannot establish a dependable deployment advantage. A real decision needs a declared loss, representative fitting/development partitions, investigation of genuine rare cases, and uncertainty. Fit candidate thresholds and any scaling separately inside each permitted fold. Lock the chosen policy before final evaluation.

Run `python examples/cleaning/7.4.3-comparison.py` from the course folder.

```python
from statistics import mean, median, quantiles
training = [10, 12, 14, 16, 18, 40]
development = [14, 16, 40]
predictions = [mean(training), mean([min(x, 30) for x in training]), median(training)]
for name, prediction in zip(["retain mean", "cap mean", "median"], predictions):
    error = mean([abs(actual - prediction) for actual in development])
    print(name, round(prediction, 3), round(error, 3))
same = [5, 5, 5, 5]
mad = median([abs(x - median(same)) for x in same])
q1, _, q3 = quantiles(same, method="inclusive")
print("MAD", mad, "IQR", q3 - q1)
if mad == 0 or q3 == q1:
    print("Zero spread: source review; no division")
```

Expected output

```text
retain mean 18.333 9.444
cap mean 16.667 8.889
median 15.0 9.0
MAD 0.0 IQR 0.0
Zero spread: source review; no division
```

`min` returns the smaller of a reading and the cap. `zip` visits each label with its matching prediction. A list comprehension computes one distance per development answer. `or` requires the protective branch if either scale is zero. Keep the candidate comparison distinct from the question of whether an observation is valid.

<a id="quiz-7.4.3"></a>

## Practical quiz

> [!TIP]
> For readings 2, 4, 6, 8 and 40, calculate the total, mean and median. Explain which summary moves less when 40 becomes 400. Then fit retained mean, cap-20 mean and median constants on the original five values. Compare their mean absolute errors on separate development answers 4, 6 and 40. Explain what happens if a fitting sample is [7, 7, 7, 7]. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Sort first and locate the third reading.

</details>

[Worked answer](solutions/7.4.3.md) · [Fresh retry](practice/7.4.3.md)

**Ready?** Explain the result and the source check it supports. If you need help, revisit this worked example and try the linked fresh case. Change one value first, predict the output and run the code to check it.

[Research record](../../docs/cleaning-sources.md) · [Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)
<!-- learning-navigation: start 7.4.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 24 of 33 in this chapter**
> 📍 Course step 126 of 579 · Current lesson 7.4.3
>
> **[Next → 7.5 Give each field a contract](../05-cleaning-specific-data-types/README.md#give-each-field-a-contract)**
>
> [← Previous · 7.4.2 Handling strategies](02-handling-strategies.md#handling-strategies)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7.4.3)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.3.png)

<!-- learning-navigation: end 7.4.3 bottom -->
