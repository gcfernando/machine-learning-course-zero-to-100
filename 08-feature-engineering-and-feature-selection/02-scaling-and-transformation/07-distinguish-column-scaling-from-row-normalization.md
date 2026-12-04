<!-- node-id: 8.2.7; role: section -->
# Distinguish column scaling from row normalization
<!-- learning-navigation: start 8.2.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 14 of 31 in this chapter**
> 📍 Course step 149 of 579 · Current lesson 8.2.7
>
> **[Next → 8.3 Build a feature that exists at prediction time](../03-feature-construction/README.md#build-a-feature-that-exists-at-prediction-time)**
>
> [← Previous · 8.2.6 Inspect rank mapping and boundary behavior](06-inspect-rank-mapping-and-boundary-behavior.md#inspect-rank-mapping-and-boundary-behavior)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-2-7)

<!-- learning-navigation: end 8.2.7 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Should the whole row have length one? MaxAbsScaler divides each column by its largest fitted absolute value and preserves zeros, useful for sparse matrices. A row Normalizer instead divides each sample vector by its own length. For [3,4], the Euclidean length is the square root of nine plus sixteen, or five. Dividing by five yields [0.6,0.8].

Unit-length vectors support cosine comparisons such as text similarity. They discard the original row magnitude, so ten repeated events can become indistinguishable from one when all proportions are the same. The zero vector stays zero under sklearn's L2 normalizer. Say which kind of normalization is being used because min-max, row norm and neural layer normalization solve different problems.

![Input query → [3,4]. Fitting and representation → Distinguish column scaling from row normalization. Checked result → [[0.6, 0.8]].](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-7.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-2-7.py) contains

```python
import numpy as np
from sklearn.preprocessing import Normalizer,MaxAbsScaler
query = [3,4]
row=np.asarray([query],dtype=float)
normalized=Normalizer().transform(row)
print(np.round(normalized,3).tolist())
assert np.isclose(np.linalg.norm(normalized),1) or np.linalg.norm(row)==0
scaler=MaxAbsScaler().fit([[0,4],[-6,2]])
print(np.round(scaler.transform(row),3).tolist())
```

Run

```text
python 08-feature-engineering-and-feature-selection/02-scaling-and-transformation/examples/8-2-7.py
```

Expected output

```text
[[0.6, 0.8]]
[[0.5, 1.0]]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Row normalization uses the query row length. MaxAbs uses training column extrema. They preserve different information. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-2-7"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [6,8]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-2-7.md) · [Fresh retry](practice/8-2-7.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.2.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 14 of 31 in this chapter**
> 📍 Course step 149 of 579 · Current lesson 8.2.7
>
> **[Next → 8.3 Build a feature that exists at prediction time](../03-feature-construction/README.md#build-a-feature-that-exists-at-prediction-time)**
>
> [← Previous · 8.2.6 Inspect rank mapping and boundary behavior](06-inspect-rank-mapping-and-boundary-behavior.md#inspect-rank-mapping-and-boundary-behavior)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-2-7)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/02-scaling-and-transformation/figures/8-2-7.png)

<!-- learning-navigation: end 8.2.7 bottom -->
