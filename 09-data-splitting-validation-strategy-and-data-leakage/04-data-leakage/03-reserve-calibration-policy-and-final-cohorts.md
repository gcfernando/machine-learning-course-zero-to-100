<!-- node-id: 9.4.3; role: section -->
# Reserve calibration, policy and final cohorts
<!-- learning-navigation: start 9.4.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 09 · 16 of 17 in this chapter**
> 📍 Course step 182 of 579 · Current lesson 9.4.3
>
> **[Next → 9.5 Evaluate the distribution you intend to serve](../05-distribution/README.md#evaluate-the-distribution-you-intend-to-serve)**
>
> [← Previous · 9.4.2 Fit every learned transformation on training only](02-fit-every-learned-transformation-on-training-only.md#fit-every-learned-transformation-on-training-only)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-9-4-3)

<!-- learning-navigation: end 9.4.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which examples choose an action threshold? The pre-call project has four cohorts:96 training,96 calibration,96 policy-selection and96 final records. Fit features and coefficients using the first, calibrate probabilities on independent predictions in the second, select actions in the third and freeze the workflow before final outcomes. This makes the role of each fitted choice visible.

With limited data use a carefully declared cross-fitting design for development predictions. Thresholds learned on in-sample fitted scores can be optimistic. A refit changes the score-producing model and can require new calibration and policy selection under a valid recipe. Keep a deliberately contaminated comparison in a separate activity, never as the valid result. Once final data informs redesign, obtain new final evidence for the changed workflow.

![Train96: fit model. Calibration96: fit probability map. Policy96: select actions. Final96: frozen evaluation.](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/figures/9.4.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/9.4.3.py), or save the following complete code at that path. Run `python 09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/examples/9.4.3.py`.

```python
cohorts = {name: list(range(start,start+96)) for name,start in [("train",0),("calibration",96),("policy",192),("final",288)]}
for role, ids in cohorts.items():
    print(role, len(ids), ids[0], ids[-1])
for left, ids in cohorts.items():
    for right, other in cohorts.items():
        if left != right:
            assert set(ids).isdisjoint(other)
```

Expected output

```text
train 96 0 95
calibration 96 96 191
policy 96 192 287
final 96 288 383
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-9-4-3"></a>

## Practical quiz

> [!TIP]
> Could final ID300 choose a threshold if its true outcome is visible? State the consequence of doing so. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/9.4.3.md) · [Fresh retry](practice/9.4.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 9.4.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 09 · 16 of 17 in this chapter**
> 📍 Course step 182 of 579 · Current lesson 9.4.3
>
> **[Next → 9.5 Evaluate the distribution you intend to serve](../05-distribution/README.md#evaluate-the-distribution-you-intend-to-serve)**
>
> [← Previous · 9.4.2 Fit every learned transformation on training only](02-fit-every-learned-transformation-on-training-only.md#fit-every-learned-transformation-on-training-only)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-09) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-9-4-3)
> 🔎 [Open full-size figure](../../assets/figures/09-data-splitting-validation-strategy-and-data-leakage/04-data-leakage/figures/9.4.3.png)

<!-- learning-navigation: end 9.4.3 bottom -->
