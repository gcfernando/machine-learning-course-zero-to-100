<!-- node-id: 12.3.3; role: section -->
# Report alert precision with its denominator
<!-- learning-navigation: start 12.3.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 19 of 23 in this chapter**
> 📍 Course step 237 of 579 · Current lesson 12.3.3
>
> **[Next → 12.3.4 Compare novelty alerts under a fixed queue budget](04-compare-novelty-alerts-under-a-fixed-queue-budget.md#compare-novelty-alerts-under-a-fixed-queue-budget)**
>
> [← Previous · 12.3.2 Compare anomaly models under a novelty contract](02-compare-anomaly-models-under-a-novelty-contract.md#compare-anomaly-models-under-a-novelty-contract)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-3-3)

<!-- learning-navigation: end 12.3.3 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

How many reviewed alerts were confirmed? Order four distinct evaluation cases by decreasing anomaly score: .9,.8,.6,.1. Their independently known labels are 0,1,1,0, where one means a confirmed anomaly. At an alert budget of two, the top cases contain one anomaly, giving precision one out of two. At budget three, precision is two out of three. Scores can rank cases without being calibrated probabilities.

Average precision weights precision at score thresholds by recall increments. Trapezoidal area under the precision-recall curve uses a different interpolation and can differ. Say which quantity you report. Rare anomalies and selective labels make both uncertain. If only alerted records are checked, you can assess those reviewed alerts under their observation contract, but cannot estimate overall misses without an independent audit or appropriate observation design. Delayed unknown labels must remain pending.

![Input or setting - 2. Method - Report alert precision with its denominator. Checked result - 1 2 0.5.](../../assets/figures/12-unsupervised-learning/03-anomaly-detection/figures/12-3-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-3-3.py) contains

```python
import numpy as np
from sklearn.metrics import average_precision_score,precision_recall_curve,auc
query = 2
scores=np.array([.9,.8,.6,.1]);labels=np.array([0,1,1,0])
ordered=np.argsort(-scores,kind="stable")[:query]
print(int(labels[ordered].sum()),len(ordered),round(float(labels[ordered].mean()),4))
precision,recall,_=precision_recall_curve(labels,scores)
print(round(average_precision_score(labels,scores),4))
print(round(auc(recall,precision),4))
```

Run

```text
python 12-unsupervised-learning/03-anomaly-detection/examples/12-3-3.py
```

Expected output

```text
1 2 0.5
0.5833
0.4167
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The top-k denominator is the number of reviewed cases. AP and trapezoidal area have separate names and values. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-3-3"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 3`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-3-3.md) · [Fresh retry](practice/12-3-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 12.3.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 19 of 23 in this chapter**
> 📍 Course step 237 of 579 · Current lesson 12.3.3
>
> **[Next → 12.3.4 Compare novelty alerts under a fixed queue budget](04-compare-novelty-alerts-under-a-fixed-queue-budget.md#compare-novelty-alerts-under-a-fixed-queue-budget)**
>
> [← Previous · 12.3.2 Compare anomaly models under a novelty contract](02-compare-anomaly-models-under-a-novelty-contract.md#compare-anomaly-models-under-a-novelty-contract)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-3-3)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/03-anomaly-detection/figures/12-3-3.png)

<!-- learning-navigation: end 12.3.3 bottom -->
