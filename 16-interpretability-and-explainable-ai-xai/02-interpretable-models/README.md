<!-- node-id: 16.2; role: topic -->
# Read coefficients on the scale they were fitted
<!-- learning-navigation: start 16.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 16 · 3 of 8 in this chapter**
> 📍 Course step 300 of 579 · Current lesson 16.2
>
> **[Next → 16.3 Ask what a global perturbation changes](../03-global-methods/README.md#ask-what-a-global-perturbation-changes)**
>
> [← Previous · 16.1 State what an explanation is allowed to explain](../01-foundations/README.md#state-what-an-explanation-is-allowed-to-explain)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-16-2)

<!-- learning-navigation: end 16.2 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What does one coefficient measure? A linear coefficient multiplies its input in the fitted representation. If item count was standardized, its coefficient describes a one-training-standard-deviation change while other modeled inputs are held fixed. Original-unit and standardized coefficients have different meanings. Correlated inputs can make individual weights unstable.

Logistic regression models log odds as a linear sum. A coefficient of log(2) multiplies the fitted odds by two for a one-unit feature increase, holding other inputs fixed. Starting log odds zero gives odds one and probability one half. Add log(2) once to get odds two and probability two thirds. This is an association within the model and representation. A probability change depends on its starting value.

Small decision trees and rule lists expose paths or conditions. Generalized Additive Models sum separate feature functions; Explainable Boosting Machines fit flexible additive shapes and selected interactions. Scorecards convert declared contributions into points. Their usefulness depends on size, feature meaning, constraints and validation. A large tree or opaque feature can defeat readability despite the model family’s label.

![Input query — 1. Fitting and representation — Read coefficients on the scale they were fitted. Checked result — 0.6931 2.0 0.6667.](../../assets/figures/16-interpretability-and-explainable-ai-xai/02-interpretable-models/figures/16-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/16-2.py) contains

```python
import math
query = 1
coefficient=math.log(2)
log_odds=coefficient*query
odds=math.exp(log_odds)
probability=odds/(1+odds)
print(round(log_odds,4),round(odds,4),round(probability,4))
assert 0<probability<1
```

Run

```text
python 16-interpretability-and-explainable-ai-xai/02-interpretable-models/examples/16-2.py
```

Expected output

```text
0.6931 2.0 0.6667
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

An odds multiplier is not a fixed probability increase. Interpret coefficients with units, preprocessing, reference levels and correlation assumptions. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-16-2"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 2`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/16-2.md) · [Fresh retry](practice/16-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 16.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 16 · 3 of 8 in this chapter**
> 📍 Course step 300 of 579 · Current lesson 16.2
>
> **[Next → 16.3 Ask what a global perturbation changes](../03-global-methods/README.md#ask-what-a-global-perturbation-changes)**
>
> [← Previous · 16.1 State what an explanation is allowed to explain](../01-foundations/README.md#state-what-an-explanation-is-allowed-to-explain)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-16-2)
> 🔎 [Open full-size figure](../../assets/figures/16-interpretability-and-explainable-ai-xai/02-interpretable-models/figures/16-2.png)

<!-- learning-navigation: end 16.2 bottom -->
