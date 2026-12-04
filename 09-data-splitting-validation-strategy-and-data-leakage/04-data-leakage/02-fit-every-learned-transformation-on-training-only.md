<!-- node-id: 9.4.2; role: section -->
# Fit every learned transformation on training only
<!-- learning-navigation: start 9.4.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 15 of 17 in this chapter**
> 📍 Course step 181 of 579 · Current lesson 9.4.2
>
> **[Next → 9.4.3 Reserve calibration, policy and final cohorts](03-reserve-calibration-policy-and-final-cohorts.md#reserve-calibration-policy-and-final-cohorts)**
>
> [← Previous · 9.4.1 Trace leakage through data and identities](01-trace-leakage-through-data-and-identities.md#trace-leakage-through-data-and-identities)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-4-2)

<!-- learning-navigation: end 9.4.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which median fills a blank evaluation value? Training values two and four give median three. An evaluation value of100 must not move that rule. A SimpleImputer fitted on training fills its blank with three. Fitting on all observed values would use four, which leaks evaluation inputs even without looking at labels.

Apply the same discipline to scaling, encoders, feature selection, resampling and model parameters in every fold. A pipeline fits preprocessing using only the rows passed to its fit method. It cannot repair an already contaminated source table or invalid split. Point-in-time features and group/time boundaries remain separate contracts. Save the fitted transformer and schema for serving.

![Training2,4,blank. Fit median3. Evaluation100,blank. Apply ->100,3.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/figures/9.4.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.4.2.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/examples/9.4.2.py`.

```python
import numpy as np
from sklearn.impute import SimpleImputer
train = np.array([[2.],[4.],[np.nan]])
evaluation = np.array([[100.],[np.nan]])
imputer = SimpleImputer(strategy="median").fit(train)
print("training median", imputer.statistics_.tolist())
print(imputer.transform(evaluation).ravel().tolist())
contaminated = SimpleImputer(strategy="median").fit(np.vstack([train,evaluation]))
print("INVALID all-data median", contaminated.statistics_.tolist())
assert imputer.statistics_[0] == 3
```

Expected output

```text
training median [3.0]
[100.0, 3.0]
INVALID all-data median [4.0]
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-9-4-2"></a>

## Practical quiz

> [!TIP]
> Change the evaluation100 to1000. Show the valid median and filled evaluation blank. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.4.2.md) · [Fresh retry](practice/9.4.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 9.4.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 15 of 17 in this chapter**
> 📍 Course step 181 of 579 · Current lesson 9.4.2
>
> **[Next → 9.4.3 Reserve calibration, policy and final cohorts](03-reserve-calibration-policy-and-final-cohorts.md#reserve-calibration-policy-and-final-cohorts)**
>
> [← Previous · 9.4.1 Trace leakage through data and identities](01-trace-leakage-through-data-and-identities.md#trace-leakage-through-data-and-identities)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-4-2)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/figures/9.4.2.png)

<!-- learning-navigation: end 9.4.2 bottom -->
