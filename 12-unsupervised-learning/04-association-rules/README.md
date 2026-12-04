<!-- node-id: 12.4; role: topic -->
# Compute support, confidence and lift from baskets
<!-- learning-navigation: start 12.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 12 · 21 of 23 in this chapter**
> 📍 Course step 239 of 579 · Current lesson 12.4
>
> **[Next → 12.5 Fit a density and keep its units](../05-density-estimation/README.md#fit-a-density-and-keep-its-units)**
>
> [← Previous · 12.3.4 Compare novelty alerts under a fixed queue budget](../03-anomaly-detection/04-compare-novelty-alerts-under-a-fixed-queue-budget.md#compare-novelty-alerts-under-a-fixed-queue-budget)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-12-4)

<!-- learning-navigation: end 12.4 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Chapter 8 transformations, model fitting, and the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Does buying bread predict buying milk? Four baskets are {bread,milk}, {bread,milk}, {bread}, {eggs}. Bread appears in three baskets, milk in two and both in two. Support of the joint itemset is two out of four, or 0.5. Confidence of bread implies milk is two out of three. Divide by milk’s overall frequency 0.5 to get lift 4/3. Lift above one indicates association relative to the marginal frequency; it does not establish a causal recommendation benefit.

Apriori generates candidates level by level and prunes supersets of infrequent itemsets. FP-Growth compresses transaction prefixes in an FP-tree and mines patterns without Apriori’s candidate generation; speed depends on data and implementation. Eclat intersects transaction-ID sets. Sequential pattern mining additionally retains order and timing. Keep transaction units and denominators explicit. A zero antecedent count makes confidence undefined. A zero consequent frequency makes lift undefined. Test recommendations offline and under deployment feedback before claiming sales impact.

![Input or setting - "bread". Method - Compute support, confidence and lift from baskets. Checked result - 2 4 0.5.](../../assets/figures/12-unsupervised-learning/04-association-rules/figures/12-4.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the matching output below. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/12-4.py) contains

```python
query = "bread"
baskets=[{"bread","milk"},{"bread","milk"},{"bread"},{"eggs"}]
antecedent=sum(query in b for b in baskets)
consequent=sum("milk" in b for b in baskets)
joint=sum(query in b and "milk" in b for b in baskets)
support=joint/len(baskets)
confidence=joint/antecedent if antecedent else None
lift=confidence/(consequent/len(baskets)) if confidence is not None and consequent else None
print(joint,len(baskets),round(support,4))
print(round(confidence,4) if confidence is not None else None,round(lift,4) if lift is not None else None)
assert joint<=antecedent and joint<=consequent
```

Run

```text
python 12-unsupervised-learning/04-association-rules/examples/12-4.py
```

Expected output

```text
2 4 0.5
0.6667 1.3333
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Support uses all baskets; confidence uses antecedent baskets. An empty antecedent denominator is undefined, not zero-confidence evidence. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema, neighborhood or component settings with the declared example instead of silently reordering or dropping fields.

<a id="quiz-12-4"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "eggs"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the fresh input or the declared setting and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and all settings except the declared query variation. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/12-4.md) · [Fresh retry](practice/12-4.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 12.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 12 · 21 of 23 in this chapter**
> 📍 Course step 239 of 579 · Current lesson 12.4
>
> **[Next → 12.5 Fit a density and keep its units](../05-density-estimation/README.md#fit-a-density-and-keep-its-units)**
>
> [← Previous · 12.3.4 Compare novelty alerts under a fixed queue budget](../03-anomaly-detection/04-compare-novelty-alerts-under-a-fixed-queue-budget.md#compare-novelty-alerts-under-a-fixed-queue-budget)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-12) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-12-4)
> 🔎 [Open full-size figure](../../assets/figures/12-unsupervised-learning/04-association-rules/figures/12-4.png)

<!-- learning-navigation: end 12.4 bottom -->
