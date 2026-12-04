<!-- node-id: 17.2.1; role: section -->
# Locate bias through the full data lifecycle
<!-- learning-navigation: start 17.2.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 17 · 4 of 11 in this chapter**
> 📍 Course step 309 of 579 · Current lesson 17.2.1
>
> **[Next → 17.2.2 Name the denominator in each fairness definition](02-name-the-denominator-in-each-fairness-definition.md#name-the-denominator-in-each-fairness-definition)**
>
> [← Previous · 17.2 Compare harms using an explicit decision policy](README.md#compare-harms-using-an-explicit-decision-policy)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-17-2-1)

<!-- learning-navigation: end 17.2.1 top -->

[Chapter](../README.md) · [Home](../../README.md)

Which people never entered the table? Historical decisions can encode earlier exclusion. A sample can underrepresent a group even when every collected record is accurate. Measurement can differ across devices or languages. Labels can reflect reviewer judgments or an intervention's effects. One model pooled across groups can hide meaningful differences, and deployment feedback can determine which later outcomes are observed.

Count representation before fitting, then audit how the source collected each field and label. A selection ratio flags coverage to investigate; it does not identify a causal discrimination mechanism. Removing an explicit group column does not remove correlated proxies or historic selection.

![Target A80%,B20%. Observed sample A90%,B10%. B coverage falls. Investigate selection process.](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.1.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/17.2.1.py), or save the following complete code at that path. Run `python 17-responsible-ai-fairness-privacy-and-security/02-fairness/examples/17.2.1.py`.

```python
population = {"A": 80,"B": 20}
sample = {"A": 90,"B": 10}
for group in population:
    print(group, sample[group]/sum(sample.values()), population[group]/sum(population.values()))
```

Expected output

```text
A 0.9 0.8
B 0.1 0.2
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-17-2-1"></a>

## Practical quiz

> [!TIP]
> Use sample counts A=95,B=5. Compare sample and target shares. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/17.2.1.md) · [Fresh retry](practice/17.2.1.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 17.2.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 17 · 4 of 11 in this chapter**
> 📍 Course step 309 of 579 · Current lesson 17.2.1
>
> **[Next → 17.2.2 Name the denominator in each fairness definition](02-name-the-denominator-in-each-fairness-definition.md#name-the-denominator-in-each-fairness-definition)**
>
> [← Previous · 17.2 Compare harms using an explicit decision policy](README.md#compare-harms-using-an-explicit-decision-policy)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-17) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-17-2-1)
> 🔎 [Open full-size figure](../../assets/figures/17-responsible-ai-fairness-privacy-and-security/02-fairness/figures/17.2.1.png)

<!-- learning-navigation: end 17.2.1 bottom -->
