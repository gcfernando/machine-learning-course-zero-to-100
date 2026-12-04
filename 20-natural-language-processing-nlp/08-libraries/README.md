<!-- node-id: 20.8; role: topic -->
# Choose a library by its task and artifact contract
<!-- learning-navigation: start 20.8 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 20 · 10 of 10 in this chapter**
> 📍 Course step 360 of 579 · Current lesson 20.8
>
> **[Next → 21 Computer vision from pixels to deployment contracts](../../21-computer-vision-cv/README.md#computer-vision-from-pixels-to-deployment-contracts)**
>
> [← Previous · 20.7 Inspect the sampling contract before a speech model](../07-speech-and-audio/README.md#inspect-the-sampling-contract-before-a-speech-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-20-8)

<!-- learning-navigation: end 20.8 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

What should a library provide for this project? NLTK supplies classical text resources and algorithms, spaCy emphasizes linguistic pipelines and annotations, Gensim supports distributional/topic representations, and Hugging Face transformers/datasets/tokenizers coordinate model, data and tokenization workflows. Sentence-Transformers focuses on sentence/document representation and related training objectives. These projects overlap and evolve; choose using the required task and current official documentation.

A reproducible NLP run records interpreter, package versions, tokenizer/checkpoint identifier and revision, dataset version/rights, split groups, preprocessing, label schema, seed and output/evaluation contract. Some language resources or pretrained weights require separate downloads. Do not assume that installing a library installs or licenses every model. The default local examples in this chapter use standard Python, NumPy and sklearn.

This inspection example reports whether a named package distribution is available without importing a model or accessing a paid service. A missing optional package is an explicit result. It does not silently substitute a different tokenizer or checkpoint. Use the same interpreter for pip installation and the script, and verify any artifact source before loading it.

![Input query — "scikit-learn". Fitting and representation — Choose a library by its task and artifact contract. Checked result — available True.](../../assets/figures/20-natural-language-processing-nlp/08-libraries/figures/20-8.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/20-8.py) contains

```python
from importlib.metadata import version,PackageNotFoundError
query = "scikit-learn"
try:
    installed=version(query)
except PackageNotFoundError:
    installed=None
print(query,installed)
print("available",installed is not None)
```

Run

```text
python 20-natural-language-processing-nlp/08-libraries/examples/20-8.py
```

Expected output

```text
scikit-learn 1.6.1
available True
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Availability is environment evidence. It does not establish a model download, task quality, licensing permission or compatibility with every other package. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-20-8"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "numpy"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/20-8.md) · [Fresh retry](practice/20-8.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 20.8 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 20 · 10 of 10 in this chapter**
> 📍 Course step 360 of 579 · Current lesson 20.8
>
> **[Next → 21 Computer vision from pixels to deployment contracts](../../21-computer-vision-cv/README.md#computer-vision-from-pixels-to-deployment-contracts)**
>
> [← Previous · 20.7 Inspect the sampling contract before a speech model](../07-speech-and-audio/README.md#inspect-the-sampling-contract-before-a-speech-model)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-20-8)
> 🔎 [Open full-size figure](../../assets/figures/20-natural-language-processing-nlp/08-libraries/figures/20-8.png)

<!-- learning-navigation: end 20.8 bottom -->
