<!-- node-id: 20.6; role: topic -->
# Score complete entity spans separately from tokens
<!-- learning-navigation: start 20.6 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 20 · 7 of 10 in this chapter**
> 📍 Course step 357 of 579 · Current lesson 20.6
>
> **[Next → 20.6.1 Keep documents disjoint and align subwords to characters](01-keep-documents-disjoint-and-align-subwords-to-characters.md#keep-documents-disjoint-and-align-subwords-to-characters)**
>
> [← Previous · 20.5 Specify the output contract of a language task](../05-core-tasks/README.md#specify-the-output-contract-of-a-language-task)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-20-6)

<!-- learning-navigation: end 20.6 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What counts as a correct entity? In “Ada Lane met Acme,” the gold person entity spans characters [0,8) with type PER. A prediction [0,3) recognizes only Ada and fails exact entity matching. At entity level there is one false positive and one false negative. Precision and recall are both zero. Token accuracy can still be high because outside tokens are easy or numerous.

This explicit local protocol requires matching start, end and type. CoNLL-style benchmark evaluation uses its annotation and boundary conventions; follow the selected protocol exactly rather than substituting a token score. State micro/macro aggregation and undefined denominators. An exact boundary with the wrong type also fails.

BLEU compares modified n-gram precision with a brevity penalty under tokenization/reference conventions; chrF uses character n-grams and can be useful for inflection. ROUGE measures reference overlap, often recall-oriented, for summaries. BERTScore compares contextual token representations and depends on its encoder. None alone proves factual consistency, adequacy or utility. Perplexity depends on tokenizer, probability normalization and token count. Human evaluation needs a rubric and uncertainty; LLM judging needs leakage, bias and agreement checks in Chapter 23.5. Report language/length slices and use disjoint documents.

![Input query (0, 3, "PER") predicts only part of the gold entity. Exact entity precision, recall and F1 are 0.0; token accuracy is 0.75.](../../assets/figures/20-natural-language-processing-nlp/06-evaluation/figures/20-6.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

![The gold person span starts at index 0 and stops before index 8. The prediction stops before index 3 and misses Lane.](../../assets/figures/20-natural-language-processing-nlp/06-evaluation/figures/entity-boundary.png)

Both intervals begin at zero in the original text. The gold interval stops before index eight, while the prediction stops before index three. The shorter span fails exact-entity matching even though Ada is recognized.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/20-6.py) contains

```python
query = (0,3,"PER")
gold={(0,8,"PER")}
predicted={query}
tp=len(gold&predicted)
precision=tp/len(predicted) if predicted else None
recall=tp/len(gold) if gold else None
f1=2*precision*recall/(precision+recall) if precision is not None and recall is not None and precision+recall else 0.0
print(tp,len(predicted)-tp,len(gold)-tp)
print(precision,recall,f1)
tokens=[(0,3),(4,8),(9,12),(13,17)]
actual=["B-PER","I-PER","O","O"]
a,b,kind=query
labels=[("B-"+kind if start==a else "I-"+kind) if a<=start and end<=b else "O" for start,end in tokens]
print(sum(x==y for x,y in zip(actual,labels))/len(tokens))
```

Run

```text
python 20-natural-language-processing-nlp/06-evaluation/examples/20-6.py
```

Expected output

```text
0 1 1
0.0 0.0 0.0
0.75
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

An entity requires the exact span and type. Token accuracy is a diagnostic with a different unit and can obscure boundary errors. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-20-6"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = (0,8,"PER")`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/20-6.md) · [Fresh retry](practice/20-6.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

## Sections

- [20.6.1 — Keep documents disjoint and align subwords to characters](01-keep-documents-disjoint-and-align-subwords-to-characters.md)
<!-- learning-navigation: start 20.6 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 20 · 7 of 10 in this chapter**
> 📍 Course step 357 of 579 · Current lesson 20.6
>
> **[Next → 20.6.1 Keep documents disjoint and align subwords to characters](01-keep-documents-disjoint-and-align-subwords-to-characters.md#keep-documents-disjoint-and-align-subwords-to-characters)**
>
> [← Previous · 20.5 Specify the output contract of a language task](../05-core-tasks/README.md#specify-the-output-contract-of-a-language-task)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-20-6)
> 🔎 [Open full-size figure](../../assets/figures/20-natural-language-processing-nlp/06-evaluation/figures/20-6.png)

<!-- learning-navigation: end 20.6 bottom -->
