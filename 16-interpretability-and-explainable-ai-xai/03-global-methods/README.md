<!-- node-id: 16.3; role: topic -->
# Ask what a global perturbation changes
<!-- learning-navigation: start 16.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 16 · 4 of 8 in this chapter**
> 📍 Course step 301 of 579 · Current lesson 16.3
>
> **[Next → 16.4 Compute a local attribution and its baseline](../04-local-methods/README.md#compute-a-local-attribution-and-its-baseline)**
>
> [← Previous · 16.2 Read coefficients on the scale they were fitted](../02-interpretable-models/README.md#read-coefficients-on-the-scale-they-were-fitted)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-16-3)

<!-- learning-navigation: end 16.3 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What does a partial dependence curve average? It replaces one feature with a grid value while keeping the other features from the reference rows, then averages model predictions. With model f(x1,x2)=x1+x2 and reference rows (0,0),(1,1),(2,2), fixing x1=3 gives predictions three,four,five and mean four. Several of these synthetic combinations are outside the observed x1=x2 relationship.

Permutation importance shuffles a feature on held-out development data and measures score degradation, as implemented in Chapter 8.5.4. Correlated substitutes can hide reliance or create unrealistic combinations. PDP shares the marginal-replacement problem for correlated inputs. Accumulated Local Effects averages local changes within observed neighborhoods and accumulates them, reducing some extrapolation issues while still relying on a fitted model and binning choices. A global surrogate fits a simpler model to the original model’s predictions and needs a fidelity check; it can omit important behavior.

Always state reference population, output scale, score units and validity of generated combinations. A global model response does not imply a causal intervention in the real process.

![Input query — 3. Fitting and representation — Ask what a global perturbation changes. Checked result — observed relation x1=x2 False.](../../assets/figures/16-interpretability-and-explainable-ai-xai/03-global-methods/figures/16-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/16-3.py) contains

```python
query = 3
reference=[(0,0),(1,1),(2,2)]
predictions=[query+x2 for x1,x2 in reference]
print(predictions)
print(sum(predictions)/len(predictions))
print("observed relation x1=x2",all(query==x2 for x1,x2 in reference))
```

Run

```text
python 16-interpretability-and-explainable-ai-xai/03-global-methods/examples/16-3.py
```

Expected output

```text
[3, 4, 5]
4.0
observed relation x1=x2 False
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The PDP mean uses the reference distribution of the other input. It can evaluate combinations absent from the observed data. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-16-3"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 1`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/16-3.md) · [Fresh retry](practice/16-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 16.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 16 · 4 of 8 in this chapter**
> 📍 Course step 301 of 579 · Current lesson 16.3
>
> **[Next → 16.4 Compute a local attribution and its baseline](../04-local-methods/README.md#compute-a-local-attribution-and-its-baseline)**
>
> [← Previous · 16.2 Read coefficients on the scale they were fitted](../02-interpretable-models/README.md#read-coefficients-on-the-scale-they-were-fitted)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-16-3)
> 🔎 [Open full-size figure](../../assets/figures/16-interpretability-and-explainable-ai-xai/03-global-methods/figures/16-3.png)

<!-- learning-navigation: end 16.3 bottom -->
