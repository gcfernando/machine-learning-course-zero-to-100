<!-- node-id: 20.6.1; role: section -->
# Keep documents disjoint and align subwords to characters
<!-- learning-navigation: start 20.6.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 20 · 8 of 10 in this chapter**
> 📍 Course step 358 of 579 · Current lesson 20.6.1
>
> **[Next → 20.7 Inspect the sampling contract before a speech model](../07-speech-and-audio/README.md#inspect-the-sampling-contract-before-a-speech-model)**
>
> [← Previous · 20.6 Score complete entity spans separately from tokens](README.md#score-complete-entity-spans-separately-from-tokens)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-20-6-1)

<!-- learning-navigation: end 20.6.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Can pieces of the same document leak across partitions? Split at the unit of deployment: document, author, source group or time as appropriate. Repeated passages and translations can connect nominally different rows. Record the grouping rule, check cross-split overlap and use contamination audits before trusting a benchmark result.

Subword labels need alignment back to the original text. For “Ada Lane,” tokens Ada, La and ##ne correspond to character ranges [0,3),[4,6),[6,8). A person spanning all three pieces maps to [0,8), preserving the space in the original text. Special/padding tokens need an explicit ignore mask. Do not score a word several times merely because a tokenizer split it.

The fixture checks disjoint source IDs and summarizes exact-span correctness by language and input-length bucket on four independent evaluation documents. Its correctness flags are supplied diagnostic outcomes, not a trained model's achievement. Real translation, summary and labeling tasks need their meaningful metrics and independent human checks. Translation adequacy, summary factuality and entity boundaries do not share one universal score. Report small denominators before comparing slices.

![Input query — 5. Fitting and representation — Keep documents disjoint and align subwords to characters. Checked result — 0 8.](../../assets/figures/20-natural-language-processing-nlp/06-evaluation/figures/20-6-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/20-6-1.py) contains

```python
query = 5
train_sources={"train-en-a","train-sv-b"}
evaluation=[("eval-en-c","en",4,1),("eval-en-d","en",9,0),("eval-sv-e","sv",3,1),("eval-sv-f","sv",12,0)]
assert train_sources.isdisjoint(row[0] for row in evaluation)
for language in ["en","sv"]:
    rows=[r for r in evaluation if r[1]==language]
    print(language,sum(r[3] for r in rows),len(rows))
short=[r for r in evaluation if r[2]<=query]
print("short",sum(r[3] for r in short),len(short))
subword_offsets=[(0,3),(4,6),(6,8)]
print(min(a for a,b in subword_offsets),max(b for a,b in subword_offsets))
```

Run

```text
python 20-natural-language-processing-nlp/06-evaluation/examples/20-6-1.py
```

Expected output

```text
en 1 2
sv 1 2
short 2 2
0 8
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The length threshold is a predeclared reporting slice. Per-language and length denominators remain visible; they cannot establish broad multilingual fairness from four cases. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-20-6-1"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 10`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/20-6-1.md) · [Fresh retry](practice/20-6-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 20.6.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 20 · 8 of 10 in this chapter**
> 📍 Course step 358 of 579 · Current lesson 20.6.1
>
> **[Next → 20.7 Inspect the sampling contract before a speech model](../07-speech-and-audio/README.md#inspect-the-sampling-contract-before-a-speech-model)**
>
> [← Previous · 20.6 Score complete entity spans separately from tokens](README.md#score-complete-entity-spans-separately-from-tokens)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-20-6-1)
> 🔎 [Open full-size figure](../../assets/figures/20-natural-language-processing-nlp/06-evaluation/figures/20-6-1.png)

<!-- learning-navigation: end 20.6.1 bottom -->
