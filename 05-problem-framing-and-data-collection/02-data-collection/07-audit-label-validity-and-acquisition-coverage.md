<!-- node-id: 5.2.7; role: section -->
# Audit label validity and acquisition coverage
<!-- learning-navigation: start 5.2.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 15 of 16 in this chapter**
> 📍 Course step 91 of 579 · Current lesson 5.2.7
>
> **[Next → 5.2.8 Join tables while keeping one row per order](08-join-tables-while-keeping-one-row-per-order.md#join-tables-while-keeping-one-row-per-order)**
>
> [← Previous · 5.2.6 Build a dataset as it existed at prediction time](06-build-a-dataset-as-it-existed-at-prediction-time.md#build-a-dataset-as-it-existed-at-prediction-time)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-2-7)

<!-- learning-navigation: end 5.2.7 top -->

[Chapter](../README.md) · [Home](../../README.md)

How do you resolve a disagreement? Reviewers A and B label the second order differently. An adjudicator reads the original promise and delivery records using the written rule, records a final label and keeps both initial judgments. Record who reviewed which case and why. A disagreement log can reveal an ambiguous policy or a faulty source.

For a small audit, select a random sample from the intended eligible population, add a separate targeted sample of rare failures and report the two sampling purposes. Their pooled error rate will be biased if selection probabilities differ and are ignored. Estimate cost per audited case, coverage by subgroup and what remains unobserved before buying more labels. Model confidence can prioritize review, while an independent sample is needed to assess broader error.

![Two independent label lists. Disagreement at index 1. Read source with guide v1. Store final label and reason.](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.7.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.2.7.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/02-data-collection/examples/5.2.7.py`.

```python
a = [0, 0, 1, 1]
b = [0, 1, 1, 1]
disagreements = [i for i,(left,right) in enumerate(zip(a,b)) if left != right]
print(disagreements)
adjudicated = {1: {"label": 0, "reason": "one-day grace window", "guide": "v1"}}
print(adjudicated[1]["label"], adjudicated[1]["guide"])
```

Expected output

```text
[1]
0 v1
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-5-2-7"></a>

## Practical quiz

> [!TIP]
> Use reviewer B=[1,0,1,0]. Identify disagreements without adjudicating from majority alone. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.2.7.md) · [Fresh retry](practice/5.2.7.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 5.2.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 15 of 16 in this chapter**
> 📍 Course step 91 of 579 · Current lesson 5.2.7
>
> **[Next → 5.2.8 Join tables while keeping one row per order](08-join-tables-while-keeping-one-row-per-order.md#join-tables-while-keeping-one-row-per-order)**
>
> [← Previous · 5.2.6 Build a dataset as it existed at prediction time](06-build-a-dataset-as-it-existed-at-prediction-time.md#build-a-dataset-as-it-existed-at-prediction-time)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-2-7)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.7.png)

<!-- learning-navigation: end 5.2.7 bottom -->
