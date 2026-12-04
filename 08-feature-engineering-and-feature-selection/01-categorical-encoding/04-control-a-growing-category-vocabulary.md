<!-- node-id: 8.1.4; role: section -->
# Control a growing category vocabulary
<!-- learning-navigation: start 8.1.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 6 of 31 in this chapter**
> 📍 Course step 141 of 579 · Current lesson 8.1.4
>
> **[Next → 8.2 Choose a scale in the fitting partition](../02-scaling-and-transformation/README.md#choose-a-scale-in-the-fitting-partition)**
>
> [← Previous · 8.1.3 Keep target information out of a row’s encoding](03-keep-target-information-out-of-a-row-s-encoding.md#keep-target-information-out-of-a-rows-encoding)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-1-4)

<!-- learning-navigation: end 8.1.4 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What if there are thousands of names? Count encoding maps each category to its training count; frequency encoding divides by training row count. Here north appears twice among four rows, giving frequency 0.5. South and west each have 0.25. An unseen name gets zero under this policy. These counts need fitting within the permitted fold too.

Rare grouping replaces infrequent names with Other, using a training-only cutoff. Binary encoding converts category indices into bit columns. Hashing maps names into a fixed number of buckets, allowing collisions. Learned embeddings fit dense vectors with a model and need their own training boundaries. Similar frequencies do not make categories equivalent in meaning. A hash collision is a lossy representation, and Python's process-randomized built-in hash needs explicit handling when artifacts must be reproducible.

![Input query → "north". Fitting and representation → Control a growing category vocabulary. Checked result → 2 0.5 north.](../../assets/figures/08-feature-engineering-and-feature-selection/01-categorical-encoding/figures/8-1-4.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-1-4.py) contains

```python
from collections import Counter
query = "north"
training=["north","north","south","west"]
counts=Counter(training)
frequency=counts[query]/len(training)
group=query if counts[query]>=2 else "Other"
print(counts[query],frequency,group)
assert counts["north"]==2
```

Run

```text
python 08-feature-engineering-and-feature-selection/01-categorical-encoding/examples/8-1-4.py
```

Expected output

```text
2 0.5 north
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Only the training counts define frequency and rarity. A new value receives zero frequency and the Other group. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-1-4"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "south"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-1-4.md) · [Fresh retry](practice/8-1-4.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.1.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 6 of 31 in this chapter**
> 📍 Course step 141 of 579 · Current lesson 8.1.4
>
> **[Next → 8.2 Choose a scale in the fitting partition](../02-scaling-and-transformation/README.md#choose-a-scale-in-the-fitting-partition)**
>
> [← Previous · 8.1.3 Keep target information out of a row’s encoding](03-keep-target-information-out-of-a-row-s-encoding.md#keep-target-information-out-of-a-rows-encoding)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-1-4)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/01-categorical-encoding/figures/8-1-4.png)

<!-- learning-navigation: end 8.1.4 bottom -->
