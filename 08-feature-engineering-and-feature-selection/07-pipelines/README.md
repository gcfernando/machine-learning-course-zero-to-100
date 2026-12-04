<!-- node-id: 8.7; role: topic -->
# Keep preprocessing and prediction together
<!-- learning-navigation: start 8.7 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 30 of 31 in this chapter**
> 📍 Course step 165 of 579 · Current lesson 8.7
>
> **[Next → 8.7.1 Trace feature names, unknowns and schema at inference](01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)**
>
> [← Previous · 8.6 Reduce dimensions without using future outcomes](../06-dimensionality-reduction/README.md#reduce-dimensions-without-using-future-outcomes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-7)

<!-- learning-navigation: end 8.7 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What exactly must a serving process reload? A fitted model expects the same numerical representation used during fitting. A pipeline ties fitted preprocessing and prediction into one artifact. ColumnTransformer applies numeric and category transformations to selected columns. The numeric branch imputes missing counts from training and standardizes them. The category branch produces named indicators. Text could have a separate fitted vocabulary/vectorizer.

The fixture's observation is one order at submission, with item count and service as known inputs. Outcome labels are synthetic. We fit on four development-training rows only. A future query is transformed by the fitted branches and predicted without refitting. Persist the complete fitted object and model version. Feature stores add reusable, point-in-time-correct features with lineage and freshness controls; they do not automatically prevent training–serving skew.

This lesson serializes only an artifact generated in the same process, checks its byte digest, reloads it and proves prediction parity. Pickle/joblib can execute code when loaded, so this demonstration's trust condition matters. Use a reviewed artifact source, fixed environment and explicit schema before deploying a stored model. A matching digest verifies expected bytes, while the trustworthiness of the approved source needs its own control.

![Input query → (3,"express"). Fitting and representation → Keep preprocessing and prediction together. Checked result → [[0.5227, 0.4773]].](../../assets/figures/08-feature-engineering-and-feature-selection/07-pipelines/figures/8-7.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-7.py) contains

```python
import pickle,hashlib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
query = (3,"express")
training=pd.DataFrame({"items":[1,2,4,5],"service":["std","express","std","express"]})
features=ColumnTransformer([("number",make_pipeline(SimpleImputer(strategy="median"),StandardScaler()),["items"]),("category",OneHotEncoder(handle_unknown="ignore",sparse_output=False),["service"])])
model=make_pipeline(features,LogisticRegression(random_state=0)).fit(training,[0,0,1,1])
future=pd.DataFrame([query],columns=["items","service"])
before=model.predict_proba(future)
blob=pickle.dumps(model)
approved=hashlib.sha256(blob).hexdigest()
assert hashlib.sha256(blob).hexdigest()==approved
restored=pickle.loads(blob)
assert np.allclose(before,restored.predict_proba(future),atol=1e-12)
print(np.round(before,4).tolist())
print("reload parity",True)
```

Run

```text
python 08-feature-engineering-and-feature-selection/07-pipelines/examples/8-7.py
```

Expected output

```text
[[0.5227, 0.4773]]
reload parity True
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Numeric imputation/scaling and category columns travel with the model. The same bytes must produce the same probability for a fixed raw request. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-7"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = (4,"std")`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-7.md) · [Fresh retry](practice/8-7.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

## Sections

- [8.7.1 — Trace feature names, unknowns and schema at inference](01-trace-feature-names-unknowns-and-schema-at-inference.md)
<!-- learning-navigation: start 8.7 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 30 of 31 in this chapter**
> 📍 Course step 165 of 579 · Current lesson 8.7
>
> **[Next → 8.7.1 Trace feature names, unknowns and schema at inference](01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)**
>
> [← Previous · 8.6 Reduce dimensions without using future outcomes](../06-dimensionality-reduction/README.md#reduce-dimensions-without-using-future-outcomes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-7)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/07-pipelines/figures/8-7.png)

<!-- learning-navigation: end 8.7 bottom -->
