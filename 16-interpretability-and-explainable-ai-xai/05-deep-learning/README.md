<!-- node-id: 16.5; role: topic -->
# Check a gradient attribution against its output difference
<!-- learning-navigation: start 16.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 16 · 6 of 8 in this chapter**
> 📍 Course step 303 of 579 · Current lesson 16.5
>
> **[Next → 16.6 Test the limits before communicating an explanation](../06-limitations-and-practice/README.md#test-the-limits-before-communicating-an-explanation)**
>
> [← Previous · 16.4 Compute a local attribution and its baseline](../04-local-methods/README.md#compute-a-local-attribution-and-its-baseline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-16-5)

<!-- learning-navigation: end 16.5 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Can a gradient explain a saturated network? A saliency map is a local derivative of a selected output with respect to inputs. Its magnitude depends on the output scale and point. Integrated Gradients accumulates derivatives along a path from a declared baseline and multiplies by the input change. Under the appropriate differentiability/integration conditions, attributions sum to the output difference.

Use a tiny smooth model f(x1,x2)=x1*x2+x1 and zero baseline. Along the straight path to (2,3), its gradients are [3a+1,2a] at path fraction a. Averaging over a from zero to one gives [2.5,1], which multiplied by [2,3] gives [5,3]. The implementation uses midpoint integration, which is exact here because the gradient along the path is linear.

Grad-CAM uses gradients and convolutional activations for a spatial class map. TCAV uses concept directions and directional sensitivity. Attention weights describe one mechanism’s weighting and are not automatically faithful explanations. Mechanistic interpretability investigates internal features, circuits, sparse autoencoders and probes; probes can detect decodable information without proving the model causally uses it. Model randomization, baseline changes, perturbation tests and stability checks help assess an explanation. This analytic bridge is CPU-runnable and does not claim to validate a large vision model.

![Input query — [2,3]. Fitting and representation — Check a gradient attribution against its output difference. Checked result — 8.0 8.0.](../../assets/figures/16-interpretability-and-explainable-ai-xai/05-deep-learning/figures/16-5.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/16-5.py) contains

```python
import numpy as np
query = [2,3]
x=np.asarray(query,dtype=float)
alphas=(np.arange(100)+.5)/100
path=alphas[:,None]*x
average_gradient=np.column_stack([path[:,1]+1,path[:,0]]).mean(axis=0)
attribution=x*average_gradient
output=x[0]*x[1]+x[0]
print(np.round(attribution,4).tolist())
print(round(float(attribution.sum()),4),float(output))
assert np.isclose(attribution.sum(),output,atol=1e-12)
```

Run

```text
python 16-interpretability-and-explainable-ai-xai/05-deep-learning/examples/16-5.py
```

Expected output

```text
[5.0, 3.0]
8.0 8.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The baseline and selected output determine the path attribution. A successful completeness check still needs model-faithfulness and data-plausibility assessment. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-16-5"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = [3,2]`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/16-5.md) · [Fresh retry](practice/16-5.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 16.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 16 · 6 of 8 in this chapter**
> 📍 Course step 303 of 579 · Current lesson 16.5
>
> **[Next → 16.6 Test the limits before communicating an explanation](../06-limitations-and-practice/README.md#test-the-limits-before-communicating-an-explanation)**
>
> [← Previous · 16.4 Compute a local attribution and its baseline](../04-local-methods/README.md#compute-a-local-attribution-and-its-baseline)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-16) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-16-5)
> 🔎 [Open full-size figure](../../assets/figures/16-interpretability-and-explainable-ai-xai/05-deep-learning/figures/16-5.png)

<!-- learning-navigation: end 16.5 bottom -->
