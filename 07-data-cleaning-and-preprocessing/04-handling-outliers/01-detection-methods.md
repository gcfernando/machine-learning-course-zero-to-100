<!-- node-id: 7.4.1; role: section -->
# Detection methods
<!-- learning-navigation: start 7.4.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 19 of 33 in this chapter**
> 📍 Course step 121 of 579 · Current lesson 7.4.1
>
> **[Next → 7.4.1.1 Visual methods](#visual-methods)**
>
> [← Previous · 7.4 Handling outliers](README.md#handling-outliers)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7.4.1)

<!-- learning-navigation: end 7.4.1 top -->

How can a simple review policy point you toward an unusual value? Freeze a practice review limit of 30 units before checking these observations. For 18, ask whether 18 is greater than 30. It is smaller, so it receives no flag. For 40 the answer is yes. This policy tells a person where to look first. Choosing a statistical or learned detector requires the later methods in the curriculum.

![Meter readings at 10, 12, 14, 16, 18 and 40 units. The gap from 18 to 40 is 22 units.](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.1.png)

Look first at the marks from 10 to 18, then follow the empty gap to 40. Each dot represents one reading. The horizontal axis starts at zero units. The marks share one scale.

Work in the course folder. Run `python examples/cleaning/7.4.1.py` to execute these lines.

```python
readings = [10, 12, 14, 16, 18, 40]
for value in readings:
    print(value, value > 30)
```

Expected output

```text
10 False
12 False
14 False
16 False
18 False
40 True
```

The square brackets hold readings in order. A comma separates them. `print` displays the result. The greater-than sign asks whether the left value is larger. `True` answers yes and `False` answers no. `for` repeats the indented action for each reading. In the gap calculation `-1` selects the last item and `-2` the one before it. The minus between them subtracts. Imported `mean` and `median` functions calculate the summaries described above. `round` displays two decimal places. If a name is unknown, check its spelling and run every line from the top.

<a id="quiz-7.4.1"></a>

## Practical quiz

> [!TIP]
> Use the same limit on 29, 30 and 31. Write the three flags and explain which value exactly at the boundary receives. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Greater than excludes equality.

</details>

[Worked answer](solutions/7.4.1.md) · [Fresh retry](practice/7.4.1.md)

**Ready?** Explain the result and the source check it supports. If you need help, revisit this worked example and try the linked fresh case. Change one value first, predict the output and run the code to check it.

[Research record](../../docs/cleaning-sources.md) · [Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

<!-- learning-navigation: start 7.4.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 19 of 33 in this chapter**
> 📍 Course step 121 of 579 · Current lesson 7.4.1
>
> **[Next → 7.4.1.1 Visual methods](#visual-methods)**
>
> [← Previous · 7.4 Handling outliers](README.md#handling-outliers)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7.4.1)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.1.png)

<!-- learning-navigation: end 7.4.1 bottom -->
<!-- node-id: 7.4.1.1; role: subsection -->
## Visual methods
<!-- learning-navigation: start 7.4.1.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 20 of 33 in this chapter**
> 📍 Course step 122 of 579 · Current lesson 7.4.1.1
>
> **[Next → 7.4.1.2 Statistical methods](#statistical-methods)**
>
> [← Previous · 7.4.1 Detection methods](#detection-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7.4.1.1)

<!-- learning-navigation: end 7.4.1.1 top -->

Where should you look first on the number line? Start at zero, then follow the marks to 10 through 18. The mark at 40 is separated by a large empty gap. All marks measure the same kind of meter reading. A picture can suggest a question about the source or unit. It cannot prove the last reading is wrong.

![Meter readings at 10, 12, 14, 16, 18 and 40 units. The gap from 18 to 40 is 22 units.](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.1.1.png)

Look first at the marks from 10 to 18, then follow the empty gap to 40. Each dot represents one reading. The horizontal axis starts at zero units. The marks share one scale.

Work in the course folder. Run `python examples/cleaning/7.4.1.1.py` to execute these lines.

```python
readings = [10, 12, 14, 16, 18, 40]
print(readings[-1] - readings[-2])
```

Expected output

```text
22
```

The square brackets hold readings in order. A comma separates them. `print` displays the result. The greater-than sign asks whether the left value is larger. `True` answers yes and `False` answers no. `for` repeats the indented action for each reading. In the gap calculation `-1` selects the last item and `-2` the one before it. The minus between them subtracts. Imported `mean` and `median` functions calculate the summaries described above. `round` displays two decimal places. If a name is unknown, check its spelling and run every line from the top.

<a id="quiz-7.4.1.1"></a>

### Practical quiz

> [!TIP]
> Draw marks at 11, 13, 15, 17 and 39 on a scale from zero to 45. Describe the largest adjacent gap with its unit. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Compare neighboring values in sorted order.

</details>

[Worked answer](solutions/7.4.1.1.md) · [Fresh retry](practice/7.4.1.1.md)

**Ready?** Explain the result and the source check it supports. If you need help, revisit this worked example and try the linked fresh case. Change one value first, predict the output and run the code to check it.

[Research record](../../docs/cleaning-sources.md) · [Home](../../README.md) · [Chapter](../README.md) · [Topic](README.md)

<!-- learning-navigation: start 7.4.1.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 20 of 33 in this chapter**
> 📍 Course step 122 of 579 · Current lesson 7.4.1.1
>
> **[Next → 7.4.1.2 Statistical methods](#statistical-methods)**
>
> [← Previous · 7.4.1 Detection methods](#detection-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7.4.1.1)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.1.1.png)

<!-- learning-navigation: end 7.4.1.1 bottom -->
<!-- node-id: 7.4.1.2; role: subsection -->
## Statistical methods
<!-- learning-navigation: start 7.4.1.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 21 of 33 in this chapter**
> 📍 Course step 123 of 579 · Current lesson 7.4.1.2
>
> **[Next → 7.4.1.3 Model-based methods](#model-based-methods)**
>
> [← Previous · 7.4.1.1 Visual methods](#visual-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7.4.1.2)

<!-- learning-navigation: end 7.4.1.2 top -->

Can the largest value hide inside the average used to detect it? This extension needs the [mean and median bridge](../../33-math-bridge/01-arithmetic/01-compare-units.md) and [compare summaries](03-choose-a-response.md). A distance says how far apart numbers lie. The absolute value, written `abs` in Python, makes a distance nonnegative. Subtract the center from an observation, then divide by a measure of spread to express its distance in spread-sized steps.

For 10, 15, 20 and 1000 units, add to get 1045 and divide by four to get a mean of 261.25 units. The population standard deviation is the square root of the mean squared distances from this mean. Squaring means multiplying a number by itself. A square root reverses squaring. This summary of spread is about 426.53 units. The z-score for 1000 is `(1000 - 261.25) / 426.53`, about 1.732. A rule flagging absolute z-scores above three misses 1000. The extreme moved both the center and the spread used to judge it. This is masking. The familiar three-spread policy needs a suitable distributional context, such as a roughly bell-shaped stable population. Skew, small samples and multiple unusual points undermine a simple interpretation.

The median is halfway between 15 and 20, giving 17.5. Distances from it are 7.5, 2.5, 2.5 and 982.5. Their median is 5, called the median absolute deviation or MAD. A modified z-score multiplies the distance divided by MAD by 0.6745. For 1000 it is about 132.539. The conventional absolute cutoff 3.5 flags it. The constant aligns MAD with standard deviation in a normal distribution. This policy still needs context and a nonzero MAD.

Quartiles split a sorted distribution into four parts. For this demonstration, Python's inclusive interpolation places the first quartile one quarter through the gap from 10 to 15, at 13.75. Its third quartile is one quarter through the gap from 20 to 1000, at 265. The difference is 251.25, the interquartile range or IQR. Subtract 1.5 IQR from the first quartile and add 1.5 IQR to the third. The fences are -363.125 and 641.875 units. The value 1000 is beyond the upper fence. Quantile conventions differ, especially on four values. Record the convention before comparing results. This fixture uses population spread and inclusive quartiles. In a predictive workflow compute permitted statistical thresholds from fitting data only and save them.

![For the sample 10, 15, 20, 1000, z-score has no flag, modified z-score and IQR each flag 1000.](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.1.2.png)

Read each rule and its result. The ordinary z-score flags no reading. The modified z-score and the IQR rule both flag 1000.

Run `python examples/cleaning/7.4.1.2.py` from the course folder. The supplied [script](../../examples/cleaning/7.4.1.2.py) contains these lines.

```python
from statistics import mean, median, pstdev, quantiles
readings = [10, 15, 20, 1000]
center = mean(readings)
spread = pstdev(readings)
z = (1000 - center) / spread
middle = median(readings)
mad = median([abs(value - middle) for value in readings])
modified_z = 0.6745 * (1000 - middle) / mad
q1, _, q3 = quantiles(readings, method="inclusive")
iqr = q3 - q1
lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr
print("mean", center, "z", round(z, 3), "flag", abs(z) > 3)
print("median", middle, "MAD", mad, "modified", round(modified_z, 3))
print("quartiles", q1, q3, "fences", lower, upper)
print("IQR flag", 1000 < lower or 1000 > upper)
```

Expected output

```text
mean 261.25 z 1.732 flag False
median 17.5 MAD 5.0 modified 132.539
quartiles 13.75 265.0 fences -363.125 641.875
IQR flag True
```

Python evaluates the multiplication `*` and division `/` in the written expressions. `abs` makes a distance nonnegative. `round` controls printed decimal places. An underscore receives a result this calculation does not use. The double brackets in model inputs mean a table containing one row per observation and one column per feature. `.fit` learns from the supplied training table. `.predict` applies the stored model. If Python cannot import sklearn, install the pinned packages above into the interpreter used for this command.

<a id="quiz-7.4.1.2"></a>

### Practical quiz

> [!TIP]
> Use the same calculations on [2, 4, 6, 40]. Report the z flag, modified-z flag and IQR flag. Include the inclusive fences and explain why the flags may disagree. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

The z score uses the mean and spread of all four fitting readings. Sorting places the median between 4 and 6.

</details>

[Worked answer](solutions/7.4.1.2.md) · [Fresh retry](practice/7.4.1.2.md)

**Ready?** Continue when you can reproduce the result and explain what the rule can establish. Otherwise revisit the calculation, change one number, and use the fresh retry before opening its answer.

[Research record](../../docs/cleaning-sources.md) · [Compare responses](03-choose-a-response.md) · [Topic](README.md) · [Home](../../README.md)

<!-- learning-navigation: start 7.4.1.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 21 of 33 in this chapter**
> 📍 Course step 123 of 579 · Current lesson 7.4.1.2
>
> **[Next → 7.4.1.3 Model-based methods](#model-based-methods)**
>
> [← Previous · 7.4.1.1 Visual methods](#visual-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7.4.1.2)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.1.2.png)

<!-- learning-navigation: end 7.4.1.2 bottom -->
<!-- node-id: 7.4.1.3; role: subsection -->
## Model-based methods
<!-- learning-navigation: start 7.4.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 22 of 33 in this chapter**
> 📍 Course step 124 of 579 · Current lesson 7.4.1.3
>
> **[Next → 7.4.2 Handling strategies](02-handling-strategies.md#handling-strategies)**
>
> [← Previous · 7.4.1.2 Statistical methods](#statistical-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7.4.1.3)

<!-- learning-navigation: end 7.4.1.3 top -->

Can a fitted detector help identify an unfamiliar reading? Begin with the training-only rule principle from [the saved cleaning contract](../../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/01-apply-the-saved-contract-without-fitting-again.md). This extension uses a small installed library and CPU. From the course folder run `python -m pip install scikit-learn==1.6.1 numpy==2.2.3 scipy==1.15.1 joblib==1.4.2 threadpoolctl==3.5.0` if the production environment is unavailable. These are the versions used for the checked example. Internet access is needed for installation. The installed demonstration runs offline.

Isolation Forest repeatedly splits training observations using randomly selected features and split values. An observation isolated in fewer splits tends to be more unusual. A feature is a value available when you make the decision. Here each observation has one feature, its meter reading. The seed 7 fixes the random choices for this example. The 100 estimators are 100 trees whose scores are combined. `contamination=0.1` sets the training-score cutoff using a stated expected unusual share of one tenth. It is an assumption used by this demonstration. It cannot certify that one tenth of a future batch is erroneous.

Fit using only readings 10 through 18. Freeze the detector before checking later readings 14 and 40. The returned code 1 means within the fitted boundary and -1 means flagged. A positive decision score is inside the boundary. A negative decision score is flagged. These scores are distances from this detector's decision boundary, with no physical unit and no direct probability interpretation. The later value 40 lies beyond the fitted training range. A trained tree detector can assign similar scores to different far-away values, so magnitude outside that range needs additional inspection.

Local Outlier Factor compares local density with neighboring observations. Use `novelty=True` when fitting a model intended to score new rows and apply its prediction interface to new rows. Its default training outlier interface serves a different job. One-Class SVM fits a boundary around a chosen training population and needs attention to feature scale, kernel and regularization. An autoencoder learns to reconstruct its inputs through a restricted internal representation. Large reconstruction errors may flag unusual patterns, while successful reconstruction can also occur on anomalies. It needs a separately checked error threshold. Each method depends on its data, assumptions and settings. Each output leads to a source check. Chapter 12 develops the methods and their model-selection choices.

![Later 14 has positive score 0.129. Later 40 has negative score -0.010 and receives the review flag.](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.1.3.png)

Find zero on the horizontal score axis. The later reading of 14 scores 0.129, to the right of zero. The reading of 40 scores −0.01, to the left. The plot displays the program’s decision scores rounded to three decimal places.

Run `python examples/cleaning/7.4.1.3.py` from the course folder. The supplied [script](../../examples/cleaning/7.4.1.3.py) contains these lines.

```python
from sklearn.ensemble import IsolationForest
training = [[10], [12], [14], [16], [18]]
detector = IsolationForest(random_state=7, n_estimators=100, contamination=0.1)
detector.fit(training)
later = [[14], [40]]
print(detector.predict(later).tolist())
print([round(value, 3) for value in detector.decision_function(later)])
```

Expected output

```text
[1, -1]
[np.float64(0.129), np.float64(-0.01)]
```

Python evaluates the multiplication `*` and division `/` in the written expressions. `abs` makes a distance nonnegative. `round` controls printed decimal places. An underscore receives a result this calculation does not use. The double brackets in model inputs mean a table containing one row per observation and one column per feature. `.fit` learns from the supplied training table. `.predict` applies the stored model. If Python cannot import sklearn, install the pinned packages above into the interpreter used for this command.

<a id="quiz-7.4.1.3"></a>

### Practical quiz

> [!TIP]
> Keep training and settings fixed. Replace later rows by [[12], [50]]. Predict the two returned codes, run the script, and explain which values were allowed to fit the detector. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

The new normal reading lies inside the training range. The large reading lies outside.

</details>

[Worked answer](solutions/7.4.1.3.md) · [Fresh retry](practice/7.4.1.3.md)

**Ready?** Continue when you can reproduce the result and explain what the rule can establish. Otherwise revisit the calculation, change one number, and use the fresh retry before opening its answer.

[Research record](../../docs/cleaning-sources.md) · [Compare responses](03-choose-a-response.md) · [Topic](README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.4.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 22 of 33 in this chapter**
> 📍 Course step 124 of 579 · Current lesson 7.4.1.3
>
> **[Next → 7.4.2 Handling strategies](02-handling-strategies.md#handling-strategies)**
>
> [← Previous · 7.4.1.2 Statistical methods](#statistical-methods)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7.4.1.3)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.1.3.png)

<!-- learning-navigation: end 7.4.1.3 bottom -->
