<!-- node-id: 17.2.3; role: section -->
# Mitigate a stated harm and verify side effects
<!-- learning-navigation: start 17.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 6 of 11 in this chapter**
> 📍 Course step 311 of 579 · Current lesson 17.2.3
>
> **[Next → 17.2.4 Audit intersections and uncertainty](04-audit-intersections-and-uncertainty.md#audit-intersections-and-uncertainty)**
>
> [← Previous · 17.2.2 Name the denominator in each fairness definition](02-name-the-denominator-in-each-fairness-definition.md#name-the-denominator-in-each-fairness-definition)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-2-3)

<!-- learning-navigation: end 17.2.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

Would changing a threshold reduce a particular harm? Preprocessing can reweight examples or change acquisition coverage. In-processing can constrain an optimization or discourage prediction of group membership. Postprocessing can change thresholds or route uncertain cases to review. Each intervention changes some decisions and can affect utility,calibration and other groups.

Removing proxies is difficult because many retained fields can encode similar information. Group-specific thresholds involve legal and operational questions as well as statistical trade-offs. Fairlearn and AIF360 provide assessment/mitigation tools, while the purpose and policy must be justified by the project. Compare candidates on development and report final effects under the frozen rule.

![Scores.2,.45,.6,.8. Threshold.5 ->2 selected. Threshold.4 ->3 selected. Evaluate harms and capacity.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.2.3.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/02-fairness/examples/17.2.3.py`.

```python
scores = [.2,.45,.6,.8]
for threshold in [.5,.4]:
    decisions = [int(score>=threshold) for score in scores]
    print(threshold,decisions,sum(decisions))
```

Expected output

```text
0.5 [0, 0, 1, 1] 2
0.4 [0, 1, 1, 1] 3
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-17-2-3"></a>

## Practical quiz

> [!TIP]
> Use threshold .7. Which decisions change relative to .5? Which labels are needed to judge benefit? Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.2.3.md) · [Fresh retry](practice/17.2.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 17.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 6 of 11 in this chapter**
> 📍 Course step 311 of 579 · Current lesson 17.2.3
>
> **[Next → 17.2.4 Audit intersections and uncertainty](04-audit-intersections-and-uncertainty.md#audit-intersections-and-uncertainty)**
>
> [← Previous · 17.2.2 Name the denominator in each fairness definition](02-name-the-denominator-in-each-fairness-definition.md#name-the-denominator-in-each-fairness-definition)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-2-3)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.3.png)

<!-- learning-navigation: end 17.2.3 bottom -->
