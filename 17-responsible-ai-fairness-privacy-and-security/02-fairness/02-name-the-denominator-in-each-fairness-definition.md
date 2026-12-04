<!-- node-id: 17.2.2; role: section -->
# Name the denominator in each fairness definition
<!-- learning-navigation: start 17.2.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 5 of 11 in this chapter**
> 📍 Course step 310 of 579 · Current lesson 17.2.2
>
> **[Next → 17.2.3 Mitigate a stated harm and verify side effects](03-mitigate-a-stated-harm-and-verify-side-effects.md#mitigate-a-stated-harm-and-verify-side-effects)**
>
> [← Previous · 17.2.1 Locate bias through the full data lifecycle](01-locate-bias-through-the-full-data-lifecycle.md#locate-bias-through-the-full-data-lifecycle)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-2-2)

<!-- learning-navigation: end 17.2.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

What does equality compare? Demographic parity compares selection rates among all group members. Equal opportunity compares true-positive rates among actual positives. Equalized odds compares both true-positive and false-positive rates. Predictive parity compares positive predictive values among selected people. Calibration within groups compares predicted probabilities with frequencies.

Individual fairness requires a justified similarity measure. Counterfactual fairness asks about decisions under changes to a sensitive attribute in a causal model, requiring causal assumptions. These questions differ. With unequal base rates, imperfect predictors generally cannot simultaneously satisfy all familiar calibration and error-rate parity constraints. State the particular conditions and trade-offs rather than promising every criterion at once. Undefined denominators must remain visible.

![TPR denominator actual positive. FPR denominator actual negative. PPV denominator predicted positive. Undefined denominators stay explicit.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.2.2.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/02-fairness/examples/17.2.2.py`.

```python
counts = {"A": (3,1,1,3), "B": (1,1,3,3)}
for group,(tp,fp,fn,tn) in counts.items():
    print(group,"TPR",tp/(tp+fn),"FPR",fp/(fp+tn),"PPV",tp/(tp+fp))
```

Expected output

```text
A TPR 0.75 FPR 0.25 PPV 0.75
B TPR 0.25 FPR 0.25 PPV 0.5
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-17-2-2"></a>

## Practical quiz

> [!TIP]
> For B use TP=2,FP=1,FN=2,TN=3. Compute all three rates and name the denominators. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.2.2.md) · [Fresh retry](practice/17.2.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 17.2.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 5 of 11 in this chapter**
> 📍 Course step 310 of 579 · Current lesson 17.2.2
>
> **[Next → 17.2.3 Mitigate a stated harm and verify side effects](03-mitigate-a-stated-harm-and-verify-side-effects.md#mitigate-a-stated-harm-and-verify-side-effects)**
>
> [← Previous · 17.2.1 Locate bias through the full data lifecycle](01-locate-bias-through-the-full-data-lifecycle.md#locate-bias-through-the-full-data-lifecycle)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-2-2)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.2.png)

<!-- learning-navigation: end 17.2.2 bottom -->
