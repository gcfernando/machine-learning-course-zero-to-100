<!-- node-id: 20.1; role: topic -->
# Preserve text meaning before normalizing it
<!-- learning-navigation: start 20.1 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 20 · 2 of 10 in this chapter**
> 📍 Course step 352 of 579 · Current lesson 20.1
>
> **[Next → 20.2 Fit a vocabulary on training documents](../02-text-representation/README.md#fit-a-vocabulary-on-training-documents)**
>
> [← Previous · 20 Natural language processing](../README.md#natural-language-processing)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-20-1)

<!-- learning-navigation: end 20.1 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What counts as the same visible word? The final letter in cafe with an accent can be stored as one precomposed character or an e followed by a combining accent. Unicode NFC normalization makes these canonically equivalent forms comparable. It does not authorize discarding accents or translating scripts. Case, punctuation, numbers, URLs and emojis can carry task information, so define a policy for each.

This classical-tokenization fixture normalizes NFC, lowercases and extracts word-like runs. The combining form Cafe\u0301 becomes a single accented final character. The code prints escaped text so its underlying representation is inspectable in an ASCII terminal. It keeps numerical runs and drops punctuation under the stated toy policy. A contraction may split, so inspect it before using the tokenizer for sentiment or extraction.

Word, character and subword tokenizers define different units. BPE merges frequent symbol pairs, WordPiece uses a learned vocabulary and SentencePiece can operate directly on raw text with BPE or unigram models. Stop-word removal, Porter/Snowball stemming and lemmatization may support classical retrieval or classification, but dropping “not” can reverse meaning. Part-of-speech tags and dependency parses provide grammatical structure through separate models. Pretrained Transformer pipelines usually require the model’s own tokenizer and normalization contract; arbitrary stemming or stop-word stripping can invalidate its inputs. Keep original text for offsets and audit.

![Input query — "Cafe\u0301 parcel 12!". Fitting and representation — Preserve text meaning before normalizing it. Checked result — 16 15.](../../assets/figures/20-natural-language-processing-nlp/01-text-preprocessing/figures/20-1.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/20-1.py) contains

```python
import unicodedata,re
query = "Cafe\u0301 parcel 12!"
normalized=unicodedata.normalize("NFC",query).lower()
tokens=re.findall(r"\w+",normalized)
print(normalized.encode("unicode_escape").decode("ascii"))
print([t.encode("unicode_escape").decode("ascii") for t in tokens])
print(len(query),len(normalized))
assert unicodedata.normalize("NFC",normalized)==normalized
```

Run

```text
python 20-natural-language-processing-nlp/01-text-preprocessing/examples/20-1.py
```

Expected output

```text
caf\xe9 parcel 12!
['caf\\xe9', 'parcel', '12']
16 15
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The declared tokenizer is a small classical policy. Preserve the raw string and offsets; a pretrained model requires its matching tokenizer contract. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-20-1"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "Not late, parcel 2."`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/20-1.md) · [Fresh retry](practice/20-1.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 20.1 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 20 · 2 of 10 in this chapter**
> 📍 Course step 352 of 579 · Current lesson 20.1
>
> **[Next → 20.2 Fit a vocabulary on training documents](../02-text-representation/README.md#fit-a-vocabulary-on-training-documents)**
>
> [← Previous · 20 Natural language processing](../README.md#natural-language-processing)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-20-1)
> 🔎 [Open full-size figure](../../assets/figures/20-natural-language-processing-nlp/01-text-preprocessing/figures/20-1.png)

<!-- learning-navigation: end 20.1 bottom -->
