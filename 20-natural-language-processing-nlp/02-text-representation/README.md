<!-- node-id: 20.2; role: topic -->
# Fit a vocabulary on training documents
<!-- learning-navigation: start 20.2 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 20 · 3 of 10 in this chapter**
> 📍 Course step 353 of 579 · Current lesson 20.2
>
> **[Next → 20.3 Build a classical text baseline before adding scale](../03-classical-methods/README.md#build-a-classical-text-baseline-before-adding-scale)**
>
> [← Previous · 20.1 Preserve text meaning before normalizing it](../01-text-preprocessing/README.md#preserve-text-meaning-before-normalizing-it)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-20-2)

<!-- learning-navigation: end 20.2 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

How does a sentence become a numerical row? A bag-of-words representation counts vocabulary terms and discards most order. An n-gram preserves a short run of tokens: “not late” differs from its single words. TF-IDF weights terms using frequency within a document and rarity across fitting documents, then may normalize rows. The vocabulary and inverse-document-frequency statistics are fitted on training documents alone.

For training texts “red parcel” and “blue parcel,” there are three vocabulary terms under the selected tokenizer: blue,parcel,red. A query “red parcel” has counts [0,1,1]. An unseen token such as green adds no column under this frozen vocabulary, although parcel still contributes. This is a representational limitation to monitor.

Word2Vec’s CBOW/skip-gram, GloVe and fastText learn static vectors with different objectives; fastText uses subword information. Contextual models such as ELMo/BERT produce token representations that depend on surrounding text. Sentence/document embeddings such as SBERT are trained for sequence-level representations or similarity tasks. Cosine similarity in an embedding space is model evidence, not proof of semantic equivalence, truth or entailment. Choose and version the representation using development retrieval/classification evidence.

![Input query — "red parcel". Fitting and representation — Fit a vocabulary on training documents. Checked result — [[0.0, 0.5797, 0.8148]].](../../assets/figures/20-natural-language-processing-nlp/02-text-representation/figures/20-2.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/20-2.py) contains

```python
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer,TfidfVectorizer
query = "red parcel"
training=["red parcel","blue parcel"]
counts=CountVectorizer().fit(training)
weights=TfidfVectorizer().fit(training)
print(counts.get_feature_names_out().tolist())
print(counts.transform([query]).toarray().tolist())
print(np.round(weights.transform([query]).toarray(),4).tolist())
assert "green" not in counts.vocabulary_
```

Run

```text
python 20-natural-language-processing-nlp/02-text-representation/examples/20-2.py
```

Expected output

```text
['blue', 'parcel', 'red']
[[0, 1, 1]]
[[0.0, 0.5797, 0.8148]]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

A frozen vocabulary handles later text consistently but can omit new words. Fit IDF and vocabulary inside each permitted development partition. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-20-2"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "green parcel"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/20-2.md) · [Fresh retry](practice/20-2.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 20.2 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 20 · 3 of 10 in this chapter**
> 📍 Course step 353 of 579 · Current lesson 20.2
>
> **[Next → 20.3 Build a classical text baseline before adding scale](../03-classical-methods/README.md#build-a-classical-text-baseline-before-adding-scale)**
>
> [← Previous · 20.1 Preserve text meaning before normalizing it](../01-text-preprocessing/README.md#preserve-text-meaning-before-normalizing-it)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-20-2)
> 🔎 [Open full-size figure](../../assets/figures/20-natural-language-processing-nlp/02-text-representation/figures/20-2.png)

<!-- learning-navigation: end 20.2 bottom -->
