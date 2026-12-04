<!-- node-id: 7.6.1; role: section -->
# Check the probability behind a high alert count
<!-- learning-navigation: start 7.6.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 07 · 33 of 33 in this chapter**
> 📍 Course step 135 of 579 · Current lesson 7.6.1
>
> **[Next → 8 Feature engineering and feature selection](../../08-feature-engineering-and-feature-selection/README.md#feature-engineering-and-feature-selection)**
>
> [← Previous · 7.6 Count the rare class before resampling](README.md#count-the-rare-class-before-resampling)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-7-6-1)

<!-- learning-navigation: end 7.6.1 top -->

An intercept-only classifier trained on two positives in twenty predicts 0.1 for everyone. After oversampling it predicts 0.5 on the same features. A separate realistic calibration cohort contains two positives in twenty. For a constant score its calibrated event rate is again 0.1. Calibration checks probability reliability. Selecting a threshold for action needs a separate policy cohort. See the accompanying prevalence lab for the untouched final check.

![Fit 0.1; Oversample 0.5; Calibrate on real mix](../../assets/figures/07-data-cleaning-and-preprocessing/06-handling-imbalanced-data/figures/7-6-1.png)

From the course folder run `python 07-data-cleaning-and-preprocessing/06-handling-imbalanced-data/examples/7-6-1.py`. [Open the script](examples/7-6-1.py).

```python
from sklearn.dummy import DummyClassifier
for y in [[1]*2+[0]*18,[1]*18+[0]*18]:
    model = DummyClassifier(strategy='prior').fit([[0]]*len(y),y)
    print(model.predict_proba([[0]])[0,1])
```

Expected output

```text
0.1
0.5
```

Run the [four-cohort lab](prevalence.py) and compare the reliability and alert denominators on the final records.

<a id="quiz-7-6-1"></a>

## Practical quiz

> [!TIP]
> Your final set has 10 positives among 100. At threshold 0.3 the uncalibrated 0.5 constant alerts on all 100. Find precision and recall.

<details><summary><strong>Optional hint</strong></summary>

Start with the exact source fields shown in the figure. Write the rule down before applying it to the new input.
</details>

[Worked answer](solutions/7-6-1.md) · [Fresh retry](practice/7-6-1.md)

Continue when you can give both the result and the reason for the action.

[Chapter](../README.md) · [Home](../../README.md)
<!-- learning-navigation: start 7.6.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 07 · 33 of 33 in this chapter**
> 📍 Course step 135 of 579 · Current lesson 7.6.1
>
> **[Next → 8 Feature engineering and feature selection](../../08-feature-engineering-and-feature-selection/README.md#feature-engineering-and-feature-selection)**
>
> [← Previous · 7.6 Count the rare class before resampling](README.md#count-the-rare-class-before-resampling)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-07) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-7-6-1)
> 🔎 [Open full-size figure](../../assets/figures/07-data-cleaning-and-preprocessing/06-handling-imbalanced-data/figures/7-6-1.png)

<!-- learning-navigation: end 7.6.1 bottom -->
