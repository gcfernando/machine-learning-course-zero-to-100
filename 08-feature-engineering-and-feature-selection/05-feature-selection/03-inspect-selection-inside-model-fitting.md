<!-- node-id: 8.5.3; role: section -->
# Inspect selection inside model fitting
<!-- learning-navigation: start 8.5.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 25 of 31 in this chapter**
> 📍 Course step 160 of 579 · Current lesson 8.5.3
>
> **[Next → 8.5.4 Measure importance on a held-out development set](04-measure-importance-on-a-held-out-development-set.md#measure-importance-on-a-held-out-development-set)**
>
> [← Previous · 8.5.2 Compare feature subsets within development](02-compare-feature-subsets-within-development.md#compare-feature-subsets-within-development)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-5-3)

<!-- learning-navigation: end 8.5.3 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Can fitting itself shrink coefficients to zero? L1 regularization penalizes the sum of absolute coefficients. With a suitable penalty it can set some fitted weights to zero. Scaling matters because the penalty acts on coefficient magnitudes. Fit the scale and penalty choice within development. A zero coefficient in one sample does not establish that the raw feature has no relationship in the population.

Tree impurity importance assigns credit to splits and can favor high-cardinality inputs. It reflects how the fitted model uses features under its construction. Compare against held-out permutation importance, stability and costs. The fixture uses a centered numerical input related to the target and an irrelevant alternating column. The Lasso penalty is fixed in advance.

![Input query → [5,1]. Fitting and representation → Inspect selection inside model fitting. Checked result → [5.6446, 0.0].](../../assets/figures/08-feature-engineering-and-feature-selection/05-feature-selection/figures/8-5-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-5-3.py) contains

```python
import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Lasso
query = [5,1]
training=np.array([[i,i%2] for i in range(10)],dtype=float)
target=2*training[:,0]
model=make_pipeline(StandardScaler(),Lasso(alpha=.1,max_iter=10000)).fit(training,target)
coefs=model[-1].coef_
print(np.round(coefs,4).tolist())
print(round(float(model.predict([query])[0]),4))
assert abs(coefs[1])<1e-8
```

Run

```text
python 08-feature-engineering-and-feature-selection/05-feature-selection/examples/8-5-3.py
```

Expected output

```text
[5.6446, 0.0]
9.9826
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The coefficient belongs to the standardized feature space. The penalty shrinks predictions toward the fitted center. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-5-3"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [6,0]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-5-3.md) · [Fresh retry](practice/8-5-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.5.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 25 of 31 in this chapter**
> 📍 Course step 160 of 579 · Current lesson 8.5.3
>
> **[Next → 8.5.4 Measure importance on a held-out development set](04-measure-importance-on-a-held-out-development-set.md#measure-importance-on-a-held-out-development-set)**
>
> [← Previous · 8.5.2 Compare feature subsets within development](02-compare-feature-subsets-within-development.md#compare-feature-subsets-within-development)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-5-3)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/05-feature-selection/figures/8-5-3.png)

<!-- learning-navigation: end 8.5.3 bottom -->
