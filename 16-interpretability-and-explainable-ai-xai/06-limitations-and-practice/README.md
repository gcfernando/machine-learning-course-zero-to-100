<!-- node-id: 16.6; role: topic -->
# Test the limits before communicating an explanation
<!-- learning-navigation: start 16.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 16 · 7 of 8 in this chapter**
> 📍 Course step 304 of 579 · Current lesson 16.6
>
> **[Next → 16.6.1 Publish a versioned stability report](01-publish-a-versioned-stability-report.md#publish-a-versioned-stability-report)**
>
> [← Previous · 16.5 Check a gradient attribution against its output difference](../05-deep-learning/README.md#check-a-gradient-attribution-against-its-output-difference)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-16-6)

<!-- learning-navigation: end 16.6 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Can two accurate models disagree about importance? If two inputs are perfect copies, either can carry the same predictive information. A tree may choose one as its first split depending on its seed. A coefficient model may divide weight between them. Shuffling one copy can produce combinations never observed in the real population. Reporting one feature as the unique cause of the outcome would exceed that evidence.

Explanations can vary with sample, seed, background, correlation assumptions and approximation settings. They can also be manipulated by a model that behaves differently on the explainer’s synthetic neighborhood. Explanations describe a selected fitted system and output, so data leakage in the model can be faithfully explained while the model remains invalid. Check the original prediction workflow first.

SHAP, LIME, InterpretML, Captum, Alibi and sklearn.inspection provide different interfaces and assumptions. Choose tools for the explanation question, publish model/version/background details and assess fidelity and stability. A regulator- or user-facing account also needs the decision context, permitted actions and relevant rights; this technical lesson does not establish jurisdiction-specific compliance.

![Input query — [2,2]. Fitting and representation — Test the limits before communicating an explanation. Checked result — 3 model seeds; copied features can share predictive information.](../../assets/figures/16-interpretability-and-explainable-ai-xai/06-limitations-and-practice/figures/16-6.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/16-6.py) contains

```python
from sklearn.tree import DecisionTreeRegressor
query = [2,2]
X=[[0,0],[1,1],[2,2],[3,3]];y=[0,2,4,6]
for seed in [0,1,2]:
    model=DecisionTreeRegressor(max_depth=1,random_state=seed).fit(X,y)
    print(seed,model.feature_importances_.tolist(),model.predict([query]).tolist())
```

Run

```text
python 16-interpretability-and-explainable-ai-xai/06-limitations-and-practice/examples/16-6.py
```

Expected output

```text
0 [0.0, 1.0] [5.0]
1 [0.0, 1.0] [5.0]
2 [1.0, 0.0] [5.0]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Equal predictive information in copied features can give different individual importance allocations. This supports a correlation/stability caveat, not a causal ranking. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-16-6"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [1,1]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/16-6.md) · [Fresh retry](practice/16-6.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

## Sections

- [16.6.1 — Publish a versioned stability report](01-publish-a-versioned-stability-report.md)
<!-- learning-navigation: start 16.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 16 · 7 of 8 in this chapter**
> 📍 Course step 304 of 579 · Current lesson 16.6
>
> **[Next → 16.6.1 Publish a versioned stability report](01-publish-a-versioned-stability-report.md#publish-a-versioned-stability-report)**
>
> [← Previous · 16.5 Check a gradient attribution against its output difference](../05-deep-learning/README.md#check-a-gradient-attribution-against-its-output-difference)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-16-6)
> 🔎 [Open full-size figure](../../assets/figures/16-interpretability-and-explainable-ai-xai/06-limitations-and-practice/figures/16-6.png)

<!-- learning-navigation: end 16.6 bottom -->
