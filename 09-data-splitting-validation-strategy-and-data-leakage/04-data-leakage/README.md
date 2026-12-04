<!-- node-id: 9.4; role: topic -->
# Recognize an unfair look at the answer
<!-- learning-navigation: start 9.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 13 of 17 in this chapter**
> 📍 Course step 179 of 579 · Current lesson 9.4
>
> **[Next → 9.4.1 Trace leakage through data and identities](01-trace-leakage-through-data-and-identities.md#trace-leakage-through-data-and-identities)**
>
> [← Previous · 9.3.6 Weight evaluation for the intended population](../03-cross-validation/06-weight-evaluation-for-the-intended-population.md#weight-evaluation-for-the-intended-population)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-4)

<!-- learning-navigation: end 9.4 top -->

[Chapter](../README.md) · [Home](../../README.md)

Why did a model suddenly score perfectly? A post-outcome field such as delivered status may encode the target. A duplicate held-out record can reveal its own answer through a fitting copy. Feature selection across all rows can use the final labels indirectly. A high score should trigger a provenance and timing audit.

A target must be known to evaluate predictions later, but it cannot be a prediction-time feature. The following demonstration deliberately uses the label itself and prints a perfect score. It is an invalid comparison retained to recognize the failure. Genuine validation evaluates only fields available at the cutoff and refits every learned step inside its allowed training partition.

![Outcome truth0,1,1,0. Copy outcome into feature. Perfect4/4 is invalid. Audit feature provenance.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/figures/9.4.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.4.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/examples/9.4.py`.

```python
truth = [0,1,1,0]
leaky_feature = truth.copy()
leaky_prediction = leaky_feature
print("INVALID demonstration correct", sum(a==b for a,b in zip(truth,leaky_prediction)), "of", len(truth))
allowed = {"items", "prior_contacts"}
assert "delivery_status" not in allowed
```

Expected output

```text
INVALID demonstration correct 4 of 4
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-9-4"></a>

## Practical quiz

> [!TIP]
> A feature is call duration and the prediction is made before the call. Explain the problem and choose a field to audit for eligibility. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.4.md) · [Fresh retry](practice/9.4.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections

- [9.4.1 Trace leakage through data and identities](01-trace-leakage-through-data-and-identities.md)
- [9.4.2 Fit every learned transformation on training only](02-fit-every-learned-transformation-on-training-only.md)
- [9.4.3 Reserve calibration, policy and final cohorts](03-reserve-calibration-policy-and-final-cohorts.md)
<!-- learning-navigation: start 9.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 13 of 17 in this chapter**
> 📍 Course step 179 of 579 · Current lesson 9.4
>
> **[Next → 9.4.1 Trace leakage through data and identities](01-trace-leakage-through-data-and-identities.md#trace-leakage-through-data-and-identities)**
>
> [← Previous · 9.3.6 Weight evaluation for the intended population](../03-cross-validation/06-weight-evaluation-for-the-intended-population.md#weight-evaluation-for-the-intended-population)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-4)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/figures/9.4.png)

<!-- learning-navigation: end 9.4 bottom -->
