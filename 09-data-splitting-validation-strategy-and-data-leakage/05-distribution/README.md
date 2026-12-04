<!-- node-id: 9.5; role: topic -->
# Evaluate the distribution you intend to serve
<!-- learning-navigation: start 9.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 17 of 17 in this chapter**
> 📍 Course step 183 of 579 · Current lesson 9.5
>
> **[Next → 10 Supervised learning](../../10-supervised-learning/README.md#supervised-learning)**
>
> [← Previous · 9.4.3 Reserve calibration, policy and final cohorts](../04-data-leakage/03-reserve-calibration-policy-and-final-cohorts.md#reserve-calibration-policy-and-final-cohorts)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-5)

<!-- learning-navigation: end 9.5 top -->

[Chapter](../README.md) · [Home](../../README.md)

What if tomorrow's inputs look different? A change in the distribution of features is covariate shift. A model trained on small orders may face larger ones later. This does not by itself prove a performance decline. Concept shift changes the relation between features and outcomes. Class-mix changes can also affect calibration and decision costs.

Compare production-like validation and deliberately shifted stress sets separately. Adversarial validation trains a classifier to distinguish training from evaluation inputs using its own held-out records. Success can signal detectable differences, but does not identify their cause or establish error on the original task. Keep that analysis within development if it informs design. Investigate units, sources, group mix and outcome labels before retraining.

![Train counts1,2,3,4. Future5,6,7,8. All4 outside train range. Investigate; collect outcome evidence.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/05-distribution/figures/9.5.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.5.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/05-distribution/examples/9.5.py`.

```python
from statistics import mean
train_items = [1,2,3,4]
future_items = [5,6,7,8]
print("means", mean(train_items), mean(future_items))
print("outside training range", sum(x>max(train_items) for x in future_items), "of", len(future_items))
```

Expected output

```text
means 2.5 6.5
outside training range 4 of 4
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-9-5"></a>

## Practical quiz

> [!TIP]
> Use future items [2,3,4,5]. Count observations outside the training range and explain the performance claim available. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.5.md) · [Fresh retry](practice/9.5.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections


<!-- learning-navigation: start 9.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 17 of 17 in this chapter**
> 📍 Course step 183 of 579 · Current lesson 9.5
>
> **[Next → 10 Supervised learning](../../10-supervised-learning/README.md#supervised-learning)**
>
> [← Previous · 9.4.3 Reserve calibration, policy and final cohorts](../04-data-leakage/03-reserve-calibration-policy-and-final-cohorts.md#reserve-calibration-policy-and-final-cohorts)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-5)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/05-distribution/figures/9.5.png)

<!-- learning-navigation: end 9.5 bottom -->
