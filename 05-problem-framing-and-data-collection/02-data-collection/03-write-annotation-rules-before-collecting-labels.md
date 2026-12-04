<!-- node-id: 5.2.3; role: section -->
# Write annotation rules before collecting labels
<!-- learning-navigation: start 5.2.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 05 · 11 of 16 in this chapter**
> 📍 Course step 87 of 579 · Current lesson 5.2.3
>
> **[Next → 5.2.4 Audit quality beyond missing cells](04-audit-quality-beyond-missing-cells.md#audit-quality-beyond-missing-cells)**
>
> [← Previous · 5.2.2 Keep version, metadata and lineage](02-keep-version-metadata-and-lineage.md#keep-version-metadata-and-lineage)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-5-2-3)

<!-- learning-navigation: end 5.2.3 top -->

[Chapter](../README.md) · [Home](../../README.md)

Would two reviewers give the same answer? A label guide for our orders says late means delivered more than one day after the promise. It also says how to treat missing deliveries, cancellations and ambiguous scans. Ask reviewers to label independently, then compare and adjudicate disagreements against source evidence. Agreement can be high while both reviewers use the wrong definition.

Experts supply domain judgments; crowdsourcing scales simpler tasks; programmatic labeling uses rules that can conflict; model assistance can accelerate review while introducing anchoring. Cohen's kappa adjusts two-reviewer agreement for marginal label frequencies; Fleiss' kappa generalizes a related idea to multiple raters. Undefined chance-agreement denominators need explicit reporting. Active learning chooses informative unlabeled cases but changes the reviewed population. Synthetic and augmented examples need provenance and a check that their labels remain valid.

![Reviewer A: 0,0,1,1. Reviewer B: 0,1,1,1. Agree on 3 of 4. Adjudicate item 2 from source.](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.3.png)

Read the boxes from top to bottom. Start with the inputs and follow the calculation. The labels give a complete text equivalent.

## Run the calculation

Work in the course root, the folder containing README.md. After the [setup and notation bridge](../../33-math-bridge/README.md), install CPU dependencies with `python -m pip install pandas==2.2.3 scikit-learn==1.6.1`. Open the [supplied script](examples/5.2.3.py), or save the following complete code at that path. Run `python 05-problem-framing-and-data-collection/02-data-collection/examples/5.2.3.py`.

```python
from sklearn.metrics import cohen_kappa_score
rater_a = [0, 0, 1, 1]
rater_b = [0, 1, 1, 1]
print(sum(a == b for a,b in zip(rater_a,rater_b)), "of", len(rater_a))
print(round(cohen_kappa_score(rater_a, rater_b), 6))
```

Expected output

```text
3 of 4
0.5
```

Read each record in input order. A dictionary names fields, a list stores ordered records, and `for` repeats a check across them. `if` retains records meeting the stated condition. `assert` stops on a broken contract. Counts are synthetic educational examples. Check the original row whenever a count or category disagrees with the source. If an import is missing, install the stated dependency into the Python used by the command. If the file cannot be found, return to the course root and rerun.

<a id="quiz-5-2-3"></a>

## Practical quiz

> [!TIP]
> Change rater B to [0,0,1,1]. Compute observed agreement and kappa, then name one reason the labels could still be invalid. Save your changed code in a personal copy. Predict its output before running and explain what the result means.

<details><summary><strong>Optional hint</strong></summary>

Keep the untouched inputs fixed. Trace one entry or operation before doing the whole calculation.

</details>

[Worked answer](solutions/5.2.3.md) · [Fresh retry](practice/5.2.3.md)

You are ready when your arithmetic, code output and explanation agree. Otherwise revisit the small example and use the fresh retry before continuing. Allow roughly 20–35 minutes including practice. The script runs in seconds or less on an ordinary CPU.

[Source record](../sources.md)
<!-- learning-navigation: start 5.2.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 05 · 11 of 16 in this chapter**
> 📍 Course step 87 of 579 · Current lesson 5.2.3
>
> **[Next → 5.2.4 Audit quality beyond missing cells](04-audit-quality-beyond-missing-cells.md#audit-quality-beyond-missing-cells)**
>
> [← Previous · 5.2.2 Keep version, metadata and lineage](02-keep-version-metadata-and-lineage.md#keep-version-metadata-and-lineage)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-05) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-5-2-3)
> 🔎 [Open full-size figure](../../assets/figures/05-problem-framing-and-data-collection/02-data-collection/figures/5.2.3.png)

<!-- learning-navigation: end 5.2.3 bottom -->
