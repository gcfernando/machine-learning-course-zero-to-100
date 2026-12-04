<!-- node-id: 8.7.1; role: section -->
# Trace feature names, unknowns and schema at inference
<!-- learning-navigation: start 8.7.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 31 of 31 in this chapter**
> 📍 Course step 166 of 579 · Current lesson 8.7.1
>
> **[Next → 9 Split data for the question you will answer](../../09-data-splitting-validation-strategy-and-data-leakage/README.md#split-data-for-the-question-you-will-answer)**
>
> [← Previous · 8.7 Keep preprocessing and prediction together](README.md#keep-preprocessing-and-prediction-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-7-1)

<!-- learning-navigation: end 8.7.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Which raw field becomes which numerical column? Declare raw names items and service. Fit the median replacement on training item counts 1,2,4,5, so a missing count becomes three. The category vocabulary is express and std in the fitted library order. Numeric output comes first because the transformer lists that branch first. get_feature_names_out records the exact fitted order.

For an unknown drone service, handle_unknown=ignore produces zeros in both service indicators. This is a declared representation, and the raw unknown should remain visible to monitoring. A missing category may need a distinct code or imputation depending on the contract. Reject missing or extra raw field names before the model call when the endpoint contract requires exact fields. A DataFrame lets selection use column names; a positional array requires a strict positional schema.

The script checks rejection of an unexpected field, transforms the fresh query, serializes the fitted preprocessing and proves transform parity on reload. Extending it to a model requires the prediction-parity check in the parent topic. Changes in names, order, category policy or learned values create a new artifact version and require compatibility checks.

![Input query → (None,"drone"). Fitting and representation → Trace feature names, unknowns and schema at inference. Checked result → [[3.0, 0.0, 0.0]].](../../assets/figures/08-feature-engineering-and-feature-selection/07-pipelines/figures/8-7-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-7-1.py) contains

```python
import pickle
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
query = (None,"drone")
training=pd.DataFrame({"items":[1,2,4,5],"service":["std","express","std","express"]})
transform=ColumnTransformer([("number",SimpleImputer(strategy="median"),["items"]),("category",OneHotEncoder(handle_unknown="ignore",sparse_output=False),["service"])])
transform.fit(training)
request=dict(zip(["items","service"],query))
def validate_schema(raw):
    if set(raw)!={"items","service"}:
        raise ValueError("request needs items and service only")
validate_schema(request)
future=pd.DataFrame([request])
encoded=transform.transform(future)
restored=pickle.loads(pickle.dumps(transform))
assert np.allclose(encoded,restored.transform(future),atol=1e-12)
bad=dict(request,post_call_duration=99)
try:
    validate_schema(bad)
except ValueError:
    rejected=True
else:
    raise AssertionError("extra raw field accepted")
print(transform.get_feature_names_out().tolist())
print(encoded.tolist())
print("extra field rejected",rejected)
```

Run

```text
python 08-feature-engineering-and-feature-selection/07-pipelines/examples/8-7-1.py
```

Expected output

```text
['number__items', 'category__service_express', 'category__service_std']
[[3.0, 0.0, 0.0]]
extra field rejected True
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The schema check and output-column order are explicit. Unknown service indicators are zero while the training-only numeric replacement stays three. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-7-1"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = (6,"std")`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-7-1.md) · [Fresh retry](practice/8-7-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.7.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 31 of 31 in this chapter**
> 📍 Course step 166 of 579 · Current lesson 8.7.1
>
> **[Next → 9 Split data for the question you will answer](../../09-data-splitting-validation-strategy-and-data-leakage/README.md#split-data-for-the-question-you-will-answer)**
>
> [← Previous · 8.7 Keep preprocessing and prediction together](README.md#keep-preprocessing-and-prediction-together)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-7-1)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/07-pipelines/figures/8-7-1.png)

<!-- learning-navigation: end 8.7.1 bottom -->
