<!-- node-id: 12.3.4; role: section -->
# Compare novelty alerts under a fixed queue budget
<!-- learning-navigation: start 12.3.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 20 of 23 in this chapter**
> 📍 Course step 238 of 579 · Current lesson 12.3.4
>
> **[Next → 12.4 Compute support, confidence and lift from baskets](../04-association-rules/README.md#compute-support-confidence-and-lift-from-baskets)**
>
> [← Previous · 12.3.3 Report alert precision with its denominator](03-report-alert-precision-with-its-denominator.md#report-alert-precision-with-its-denominator)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-3-4)

<!-- learning-navigation: end 12.3.4 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

How many cases can a reviewer handle? Declare a budget before examining evaluation outcomes. Fit a normal-reference covariance detector and an Isolation Forest on earlier unlabeled normal data. Score a separate batch, order by decreasing abnormality and break ties with fixed case position. Select only as many alerts as the budget permits.

This evaluation fixture includes a pending outcome. Report total queue volume, known labels among selected cases and confirmed anomalies among those known labels. Precision on known alerts can be biased if label availability depends on the event. Overall misses remain unknown for unobserved cases. Novelty detection assumes the fitting reference represents normal behavior; fitting a contaminated sample requires an outlier-setting interpretation. Compare detector assumptions and utility on development batches before freezing a final policy.

![Input or setting - 2. Method - Compare novelty alerts under a fixed queue budget. Checked result - EllipticEnvelope [4, 1] 2 2 0.](../../assets/figures/12-unsupervised-learning/03-anomaly-detection/figures/12-3-4.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-3-4.py) contains

```python
import numpy as np
from sklearn.covariance import EllipticEnvelope
from sklearn.ensemble import IsolationForest
query = 2
rng=np.random.default_rng(7)
training=rng.normal(size=(50,2))
later=np.array([[0,0],[6,6],[1,1],[-.2,.3],[-7,5]])
labels=[0,1,None,0,1]
models=[EllipticEnvelope(contamination=.1,random_state=0),IsolationForest(contamination=.1,random_state=0)]
for model in models:
    model.fit(training)
    scores=-model.score_samples(later)
    ordered=sorted(range(len(later)),key=lambda i:(-scores[i],i))[:query]
    known=[labels[i] for i in ordered if labels[i] is not None]
    print(type(model).__name__,ordered,len(known),sum(known),len(ordered)-len(known))
    assert len(ordered)<=query
```

Run

```text
python 12-unsupervised-learning/03-anomaly-detection/examples/12-3-4.py
```

Expected output

```text
EllipticEnvelope [4, 1] 2 2 0
IsolationForest [4, 1] 2 2 0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Queue size, known-label denominator, confirmed anomalies and pending count are separate quantities. A pending case is not a negative label. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-3-4"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 3`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-3-4.md) · [Fresh retry](practice/12-3-4.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 12.3.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 20 of 23 in this chapter**
> 📍 Course step 238 of 579 · Current lesson 12.3.4
>
> **[Next → 12.4 Compute support, confidence and lift from baskets](../04-association-rules/README.md#compute-support-confidence-and-lift-from-baskets)**
>
> [← Previous · 12.3.3 Report alert precision with its denominator](03-report-alert-precision-with-its-denominator.md#report-alert-precision-with-its-denominator)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-3-4)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/03-anomaly-detection/figures/12-3-4.png)

<!-- learning-navigation: end 12.3.4 bottom -->
