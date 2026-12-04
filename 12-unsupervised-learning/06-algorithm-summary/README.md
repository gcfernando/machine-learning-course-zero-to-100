<!-- node-id: 12.6; role: topic -->
# Select the unsupervised task before the algorithm
<!-- learning-navigation: start 12.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 23 of 23 in this chapter**
> 📍 Course step 241 of 579 · Current lesson 12.6
>
> **[Next → 13 Learn with scarce labels and reusable representations](../../13-semi-supervised-and-self-supervised-learning/README.md#learn-with-scarce-labels-and-reusable-representations)**
>
> [← Previous · 12.5 Fit a density and keep its units](../05-density-estimation/README.md#fit-a-density-and-keep-its-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-6)

<!-- learning-navigation: end 12.6 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Are you seeking groups, compressed coordinates or an investigation queue? Start from the intended output. Customer segmentation needs groups with a defensible distance, compression needs a representation and reconstruction/downstream check, anomaly screening needs scores plus a review policy, baskets need itemset counts, and likelihood estimation needs a density with units.

K-Means, hierarchical methods, density clustering, mixtures and spectral models offer different grouping assumptions. PCA/SVD/ICA/NMF, manifold maps and autoencoders provide different representations. Isolation, covariance, One-Class SVM and LOF define different normality regions. Apriori/FP-Growth/Eclat discover transactions patterns. KDE, mixtures and flows estimate density. Every case requires its own boundary and validation plan. A projection does not become a cluster assignment merely because its plot shows islands. Clustering scores do not establish deployment utility.

The local dispatcher below makes that output contract visible for the same tiny input. Choose grouping, compression or screening, run it and describe what the output means before using it in a project.

![Input or setting - "group". Method - Select the unsupervised task before the algorithm. Checked result - [1, 1, 1, 0, 0, 0].](../../assets/figures/12-unsupervised-learning/06-algorithm-summary/figures/12-6.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-6.py) contains

```python
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.ensemble import IsolationForest
query = "group"
X=[[0,0],[.1,.2],[.2,.1],[3,3],[3.1,3.2],[3.2,3.1]]
if query=="group":
    result=KMeans(2,n_init=10,random_state=0).fit_predict(X).tolist()
elif query=="compress":
    result=PCA(1).fit_transform(X).round(3).tolist()
elif query=="screen":
    result=IsolationForest(contamination=.2,random_state=0).fit_predict(X).tolist()
else:
    raise ValueError("choose group, compress or screen")
print(query)
print(result)
assert len(result)==len(X)
```

Run

```text
python 12-unsupervised-learning/06-algorithm-summary/examples/12-6.py
```

Expected output

```text
group
[1, 1, 1, 0, 0, 0]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Each branch returns a different kind of evidence: nominal labels, continuous coordinates or model-defined flags. Match interpretation and evaluation to that output. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-6"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "compress"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-6.md) · [Fresh retry](practice/12-6.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 12.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 23 of 23 in this chapter**
> 📍 Course step 241 of 579 · Current lesson 12.6
>
> **[Next → 13 Learn with scarce labels and reusable representations](../../13-semi-supervised-and-self-supervised-learning/README.md#learn-with-scarce-labels-and-reusable-representations)**
>
> [← Previous · 12.5 Fit a density and keep its units](../05-density-estimation/README.md#fit-a-density-and-keep-its-units)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-6)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/06-algorithm-summary/figures/12-6.png)

<!-- learning-navigation: end 12.6 bottom -->
