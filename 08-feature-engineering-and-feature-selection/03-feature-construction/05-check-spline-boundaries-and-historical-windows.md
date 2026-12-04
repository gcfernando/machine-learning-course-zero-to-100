<!-- node-id: 8.3.5; role: section -->
# Check spline boundaries and historical windows
<!-- learning-navigation: start 8.3.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 08 · 20 of 31 in this chapter**
> 📍 Course step 155 of 579 · Current lesson 8.3.5
>
> **[Next → 8.4 Select a transformation for the task contract](../04-choose-a-transformation/README.md#select-a-transformation-for-the-task-contract)**
>
> [← Previous · 8.3.4 Bound automated feature generation](04-bound-automated-feature-generation.md#bound-automated-feature-generation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-8-3-5)

<!-- learning-navigation: end 8.3.5 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What happens between and beyond fitted knots? A linear spline joins straight segments at knots. The truncated-power basis x, max(x-2,0), max(x-4,0) changes slope at two and four. At x=3 the columns are [3,1,0]. This explicit basis extrapolates linearly beyond the final knot unless the model or input contract restricts it. A fitted B-spline basis such as SplineTransformer uses a different representation with a declared extrapolation policy.

Time aggregates must use records known at the prediction cutoff and inside the declared historical window. Feature age is the time since the newest permitted event. Missing history should produce a named missing result or an agreed default. Knots and window lengths chosen from data belong to development. Freeze both before final use.

![Input query → 3. Fitting and representation → Check spline boundaries and historical windows. Checked result → [3, 1, 0].](../../assets/figures/08-feature-engineering-and-feature-selection/03-feature-construction/figures/8-3-5.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching result in the program output. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/8-3-5.py) contains

```python
query = 3
knots=[2,4]
basis=[query]+[max(query-k,0) for k in knots]
print(basis)
cutoff=5
known_events=[(1,1,2),(4,6,8),(3,3,4)]
window=[value for event,available,value in known_events if cutoff-3<event<=cutoff and available<=cutoff]
print(window,sum(window)/len(window) if window else None)
assert window==[4]
```

Run

```text
python 08-feature-engineering-and-feature-selection/03-feature-construction/examples/8-3-5.py
```

Expected output

```text
[3, 1, 0]
[4] 4.0
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The hinge basis is explicit and extrapolates linearly. The historical mean excludes the event whose arrival is after the cutoff. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-8-3-5"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 5`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/8-3-5.md) · [Fresh retry](practice/8-3-5.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 8.3.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 08 · 20 of 31 in this chapter**
> 📍 Course step 155 of 579 · Current lesson 8.3.5
>
> **[Next → 8.4 Select a transformation for the task contract](../04-choose-a-transformation/README.md#select-a-transformation-for-the-task-contract)**
>
> [← Previous · 8.3.4 Bound automated feature generation](04-bound-automated-feature-generation.md#bound-automated-feature-generation)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-08) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-8-3-5)
> 🔎 [Open full-size figure](../../assets/figures/08-feature-engineering-and-feature-selection/03-feature-construction/figures/8-3-5.png)

<!-- learning-navigation: end 8.3.5 bottom -->
