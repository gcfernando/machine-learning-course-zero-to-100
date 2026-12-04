<!-- node-id: 16.6.1; role: section -->
# Publish a versioned stability report
<!-- learning-navigation: start 16.6.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 16 · 8 of 8 in this chapter**
> 📍 Course step 305 of 579 · Current lesson 16.6.1
>
> **[Next → 17 Responsible AI: fairness, privacy and security](../../17-responsible-ai-fairness-privacy-and-security/README.md#responsible-ai-fairness-privacy-and-security)**
>
> [← Previous · 16.6 Test the limits before communicating an explanation](README.md#test-the-limits-before-communicating-an-explanation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-16-6-1)

<!-- learning-navigation: end 16.6.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What should a reviewer be able to reproduce? Keep a model identifier, input schema, output scale, example, background, method/version, random seed, approximation settings and stability evidence. Distinguish variability from changing models and variability from changing explanations of one fixed model.

For the explicit two-feature interaction model, compare point backgrounds (0,0) and (1,1). At input (2,3), the first gives baseline zero and contributions five/three. The second gives baseline two and contributions three/three. Both reconstruct output eight. A report that shows only the larger attribution without naming its background hides an important choice. Use the correlated-tree exercise in 16.6 to inspect seed variation separately.

The versioned JSON output below records both explanations and their additivity residual. For real deployments, include artifact fingerprints and valid held-out records, avoid using future outcomes or sensitive leakage fields in the explanation input, test a changed background and correlated-feature treatment, and communicate the scope in ordinary language. An explanation is a model-behavior statement, while causal effects need a separate design.

![Input query — [2,3]. Fitting and representation — Publish a versioned stability report. Checked result — 2 versioned backgrounds; additivity residual 0.](../../assets/figures/16-interpretability-and-explainable-ai-xai/06-limitations-and-practice/figures/16-6-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/16-6-1.py) contains

```python
import json
query = [2,3]
f=lambda a,b:a*b+a
reports=[]
for background in [(0,0),(1,1)]:
    x1,x2=query;b1,b2=background
    base=f(b1,b2);prediction=f(x1,x2)
    phi1=.5*((f(x1,b2)-base)+(prediction-f(b1,x2)))
    phi2=.5*((f(b1,x2)-base)+(prediction-f(x1,b2)))
    residual=prediction-base-phi1-phi2
    assert abs(residual)<1e-12
    reports.append(dict(model="interaction-v1",method="two-feature-point-Shapley",input=query,background=background,scale="score points",base=base,contributions=[phi1,phi2],prediction=prediction,residual=residual,interpretation="model behavior; no causal claim"))
print(json.dumps(reports,sort_keys=True))
```

Run

```text
python 16-interpretability-and-explainable-ai-xai/06-limitations-and-practice/examples/16-6-1.py
```

Expected output

```text
[{"background": [0, 0], "base": 0, "contributions": [5.0, 3.0], "input": [2, 3], "interpretation": "model behavior; no causal claim", "method": "two-feature-point-Shapley", "model": "interaction-v1", "prediction": 8, "residual": 0.0, "scale": "score points"}, {"background": [1, 1], "base": 2, "contributions": [3.0, 3.0], "input": [2, 3], "interpretation": "model behavior; no causal claim", "method": "two-feature-point-Shapley", "model": "interaction-v1", "prediction": 8, "residual": 0.0, "scale": "score points"}]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The two backgrounds describe different reference comparisons. Additivity does not make one causal or universally correct. Keep uncertainty and scope with the report. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-16-6-1"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [3,2]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/16-6-1.md) · [Fresh retry](practice/16-6-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 16.6.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 16 · 8 of 8 in this chapter**
> 📍 Course step 305 of 579 · Current lesson 16.6.1
>
> **[Next → 17 Responsible AI: fairness, privacy and security](../../17-responsible-ai-fairness-privacy-and-security/README.md#responsible-ai-fairness-privacy-and-security)**
>
> [← Previous · 16.6 Test the limits before communicating an explanation](README.md#test-the-limits-before-communicating-an-explanation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-16-6-1)
> 🔎 [Open full-size figure](../../assets/figures/16-interpretability-and-explainable-ai-xai/06-limitations-and-practice/figures/16-6-1.png)

<!-- learning-navigation: end 16.6.1 bottom -->
