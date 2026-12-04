<!-- node-id: 16.4; role: topic -->
# Compute a local attribution and its baseline
<!-- learning-navigation: start 16.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 16 · 5 of 8 in this chapter**
> 📍 Course step 302 of 579 · Current lesson 16.4
>
> **[Next → 16.5 Check a gradient attribution against its output difference](../05-deep-learning/README.md#check-a-gradient-attribution-against-its-output-difference)**
>
> [← Previous · 16.3 Ask what a global perturbation changes](../03-global-methods/README.md#ask-what-a-global-perturbation-changes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-16-4)

<!-- learning-navigation: end 16.4 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Which reference makes a contribution meaningful? SHAP assigns additive feature attributions using a specified value function/background. For two inputs, average each feature’s marginal contribution across both possible feature-entry orders. With fixed background (0,0), model f(x1,x2)=x1*x2+x1, and input (2,3), the baseline output is zero. Entering x1 first adds two, while entering it after x2 adds eight. Its attribution is five. The second feature receives three. They add to the output difference of eight.

This explicit two-feature Shapley calculation uses a point background and independent missing-feature substitution. Real SHAP implementations choose backgrounds and dependence assumptions. TreeSHAP exploits tree structure, KernelSHAP approximates a weighted coalition problem and DeepSHAP uses network-specific approximations. Summary plots aggregate attributions, dependence plots inspect values and waterfall plots add local contributions to a baseline. Changing the background can change the answer.

LIME fits a local surrogate to weighted perturbations and needs neighborhood/fidelity checks. ICE plots show one instance’s response as one input changes. Counterfactual explanations search for a different model outcome under feasible changes; immutable fields and causal feasibility matter. Anchors are rules intended to stabilize local predictions under a perturbation distribution. These explain model behavior, and must be checked before being presented as actionable changes.

![Input query — [2,3]. Fitting and representation — Compute a local attribution and its baseline. Checked result — 0 5.0 3.0 8.](../../assets/figures/16-interpretability-and-explainable-ai-xai/04-local-methods/figures/16-4.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/16-4.py) contains

```python
query = [2,3]
x1,x2=query
f=lambda a,b:a*b+a
baseline=f(0,0)
phi1=.5*((f(x1,0)-baseline)+(f(x1,x2)-f(0,x2)))
phi2=.5*((f(0,x2)-baseline)+(f(x1,x2)-f(x1,0)))
print(baseline,phi1,phi2,f(x1,x2))
assert abs(baseline+phi1+phi2-f(x1,x2))<1e-12
```

Run

```text
python 16-interpretability-and-explainable-ai-xai/04-local-methods/examples/16-4.py
```

Expected output

```text
0 5.0 3.0 8
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Additivity verifies the chosen model/value-function calculation. It does not settle the correct background or causal interpretation. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-16-4"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [3,2]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/16-4.md) · [Fresh retry](practice/16-4.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 16.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 16 · 5 of 8 in this chapter**
> 📍 Course step 302 of 579 · Current lesson 16.4
>
> **[Next → 16.5 Check a gradient attribution against its output difference](../05-deep-learning/README.md#check-a-gradient-attribution-against-its-output-difference)**
>
> [← Previous · 16.3 Ask what a global perturbation changes](../03-global-methods/README.md#ask-what-a-global-perturbation-changes)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-16-4)
> 🔎 [Open full-size figure](../../assets/figures/16-interpretability-and-explainable-ai-xai/04-local-methods/figures/16-4.png)

<!-- learning-navigation: end 16.4 bottom -->
