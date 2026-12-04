<!-- node-id: 8.1.3; role: section -->
# Keep target information out of a row’s encoding
<!-- learning-navigation: start 8.1.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 5 of 31 in this chapter**
> 📍 Course step 140 of 579 · Current lesson 8.1.3
>
> **[Next → 8.1.4 Control a growing category vocabulary](04-control-a-growing-category-vocabulary.md#control-a-growing-category-vocabulary)**
>
> [← Previous · 8.1.2 Encode a true order explicitly](02-encode-a-true-order-explicitly.md#encode-a-true-order-explicitly)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-1-3)

<!-- learning-navigation: end 8.1.3 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Can a category encoding reveal its own label? A target mean assigns a category the average target among fitting rows. With nearly unique IDs, computing a mean on the same row can copy its outcome directly. Cross-fitting builds each training row’s representation from a different fitting fold. For a held-out row, use the mapping fitted on the permitted complete training cohort.

This explicit two-fold fixture has four A rows with labels 0,0,1,1. The first fold contains the two zero labels and receives mean one from the other fold. The second receives zero. The same-row full-training mean would be 0.5. This contrast shows information flow, not a guarantee of prediction quality. For grouped/time data, both the outer evaluation and the encoding folds must respect those boundaries. Smoothing adds a declared amount of global-mean evidence for rare categories. scikit-learn TargetEncoder.fit_transform performs internal cross-fitting; fit followed by transform on the same rows uses full-training encodings.

![Input query → [0,0,1,1]. Fitting and representation → Keep target information out of a row’s encoding. Checked result → [1.0, 1.0, 0.0, 0.0].](../../assets/figures/08-feature-engineering-and-feature-selection/01-categorical-encoding/figures/8-1-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-1-3.py) contains

```python
query = [0,0,1,1]
labels=query
folds=[[0,1],[2,3]]
encoded=[None]*4
for held in folds:
    fitting=[i for i in range(4) if i not in held]
    mean=sum(labels[i] for i in fitting)/len(fitting)
    for i in held:
        encoded[i]=mean
print(encoded)
training_mean=sum(labels)/len(labels)
print(training_mean)
assert all(v is not None for v in encoded)
```

Run

```text
python 08-feature-engineering-and-feature-selection/01-categorical-encoding/examples/8-1-3.py
```

Expected output

```text
[1.0, 1.0, 0.0, 0.0]
0.5
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The changed training-label fixture must be cross-fitted anew. No row may supply its own fold’s target encoding. Inference uses the new complete-training mean. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-1-3"></a>

## Practical quiz

> [!TIP]
> This exercise replaces the complete training-label fixture while keeping the two fold memberships fixed. Recompute the encodings without using the held fold's labels. In a copy of the worked program set `query = [0,1,1,1]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-1-3.md) · [Fresh retry](practice/8-1-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.1.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 5 of 31 in this chapter**
> 📍 Course step 140 of 579 · Current lesson 8.1.3
>
> **[Next → 8.1.4 Control a growing category vocabulary](04-control-a-growing-category-vocabulary.md#control-a-growing-category-vocabulary)**
>
> [← Previous · 8.1.2 Encode a true order explicitly](02-encode-a-true-order-explicitly.md#encode-a-true-order-explicitly)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-1-3)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/01-categorical-encoding/figures/8-1-3.png)

<!-- learning-navigation: end 8.1.3 bottom -->
