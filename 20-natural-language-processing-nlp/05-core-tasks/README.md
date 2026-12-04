<!-- node-id: 20.5; role: topic -->
# Specify the output contract of a language task
<!-- learning-navigation: start 20.5 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 20 · 6 of 10 in this chapter**
> 📍 Course step 356 of 579 · Current lesson 20.5
>
> **[Next → 20.6 Score complete entity spans separately from tokens](../06-evaluation/README.md#score-complete-entity-spans-separately-from-tokens)**
>
> [← Previous · 20.4 Trace attention with and without a future mask](../04-neural-and-transformer-nlp/README.md#trace-attention-with-and-without-a-future-mask)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-20-5)

<!-- learning-navigation: end 20.5 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What must a language system return? Classification returns labels or scores, while NER returns exact spans and types in the original text. Extraction can return relations or structured fields. Extractive QA selects a source span; generative QA produces text requiring grounding checks. Machine translation maps meaning between languages. Extractive summarization selects source material; abstractive summarization generates a new account whose factual consistency needs review.

Semantic similarity measures a representation-dependent relationship. Natural language inference asks entailment, contradiction or neutrality under a defined protocol. Generation/dialogue systems need conversational context, safe tool/permission boundaries and human utility checks. These output contracts require different datasets and metrics.

This tiny rule extractor recognizes a capitalized two-word person followed by “met” and a capitalized organization. On “Ada Lane met Acme,” the person spans [0,8) and the organization [13,17). A half-open span includes its start and stops before its end. This is a bounded pattern demonstration, not a trained general NER model. Keeping offsets in original text lets a reviewer verify exactly what was returned.

![Input query — "Ada Lane met Acme". Fitting and representation — Specify the output contract of a language task. Checked result — ['Ada Lane', 'Acme'].](../../assets/figures/20-natural-language-processing-nlp/05-core-tasks/figures/20-5.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/20-5.py) contains

```python
import re
query = "Ada Lane met Acme"
pattern=re.compile(r"([A-Z][a-z]+ [A-Z][a-z]+) met ([A-Z][a-z]+)")
match=pattern.search(query)
if not match:
    print([])
else:
    entities=[(match.start(1),match.end(1),"PER"),(match.start(2),match.end(2),"ORG")]
    print(entities)
    print([query[a:b] for a,b,kind in entities])
    assert all(0<=a<b<=len(query) for a,b,kind in entities)
```

Run

```text
python 20-natural-language-processing-nlp/05-core-tasks/examples/20-5.py
```

Expected output

```text
[(0, 8, 'PER'), (13, 17, 'ORG')]
['Ada Lane', 'Acme']
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

A rule can fail on lowercase names, new syntax or different languages. The output preserves exact original spans and a declared pattern scope. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-20-5"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "Noah Reed met Beta"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/20-5.md) · [Fresh retry](practice/20-5.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 20.5 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 20 · 6 of 10 in this chapter**
> 📍 Course step 356 of 579 · Current lesson 20.5
>
> **[Next → 20.6 Score complete entity spans separately from tokens](../06-evaluation/README.md#score-complete-entity-spans-separately-from-tokens)**
>
> [← Previous · 20.4 Trace attention with and without a future mask](../04-neural-and-transformer-nlp/README.md#trace-attention-with-and-without-a-future-mask)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-20-5)
> 🔎 [Open full-size figure](../../assets/figures/20-natural-language-processing-nlp/05-core-tasks/figures/20-5.png)

<!-- learning-navigation: end 20.5 bottom -->
