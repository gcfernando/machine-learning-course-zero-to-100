<!-- node-id: 28.2; role: topic -->
# Choose a drift comparison with assumptions
<!-- learning-navigation: start 28.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 28 · 7 of 12 in this chapter**
> 📍 Course step 450 of 579 · Current lesson 28.2
>
> **[Next → 28.3 Tie alerts to an owner and a response](../03-alert-response/README.md#tie-alerts-to-an-owner-and-a-response)**
>
> [← Previous · 28.1.4 Match late outcomes to frozen prediction identities](../01-monitoring-signals/04-match-late-outcomes-to-frozen-prediction-identities.md#match-late-outcomes-to-frozen-prediction-identities)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-28-2)

<!-- learning-navigation: end 28.2 top -->

[Chapter](../README.md) · [Home](../../README.md)

What does a distribution test establish? Kolmogorov–Smirnov compares empirical cumulative distributions for two independent continuous samples. Chi-square compares category counts under a declared expected distribution. Wasserstein distance measures transport between numeric distributions. Jensen–Shannon divergence compares probability vectors. PSI uses fixed bins and can be sensitive to binning and zeros.

Window selection,sample size,dependencies and repeated tests affect alerts. A tiny p-value can reflect large volume rather than an important operational change. Domain classifiers test whether features distinguish cohorts,using their own held-out evaluation. None of these directly establishes degradation on the prediction task. The example reports a numeric distance andKSstatistic separately from outcome performance.

![Reference0,1,2,3. Current1,2,3,4. KSstatistic.25. Wasserstein distance1unit.](../../assets/figures/28-monitoring-and-maintenance/02-drift-methods/figures/28.2.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install scipy==1.15.1 scikit-learn==1.6.1`. Open the [supplied script](examples/28.2.py), or save the following complete code at that path. Run `python 28-monitoring-and-maintenance/02-drift-methods/examples/28.2.py`.

```python
from scipy.stats import ks_2samp,wasserstein_distance
reference = [0.,1.,2.,3.]
current = [1.,2.,3.,4.]
result = ks_2samp(reference,current)
print(round(result.statistic,6),round(result.pvalue,6))
print(wasserstein_distance(reference,current))
```

Expected output

```text
0.25 1.0
1.0
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-28-2"></a>

## Practical quiz

> [!TIP]
> Use current[0,1,2,3]. Compute both distances. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/28.2.md) · [Fresh retry](practice/28.2.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)

## Sections


<!-- learning-navigation: start 28.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 28 · 7 of 12 in this chapter**
> 📍 Course step 450 of 579 · Current lesson 28.2
>
> **[Next → 28.3 Tie alerts to an owner and a response](../03-alert-response/README.md#tie-alerts-to-an-owner-and-a-response)**
>
> [← Previous · 28.1.4 Match late outcomes to frozen prediction identities](../01-monitoring-signals/04-match-late-outcomes-to-frozen-prediction-identities.md#match-late-outcomes-to-frozen-prediction-identities)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-28) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-28-2)
> 🔎 [Open full-size figure](../../assets/figures/28-monitoring-and-maintenance/02-drift-methods/figures/28.2.png)

<!-- learning-navigation: end 28.2 bottom -->
