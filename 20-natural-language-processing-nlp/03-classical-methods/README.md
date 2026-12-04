<!-- node-id: 20.3; role: topic -->
# Build a classical text baseline before adding scale
<!-- learning-navigation: start 20.3 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 20 · 4 of 10 in this chapter**
> 📍 Course step 354 of 579 · Current lesson 20.3
>
> **[Next → 20.4 Trace attention with and without a future mask](../04-neural-and-transformer-nlp/README.md#trace-attention-with-and-without-a-future-mask)**
>
> [← Previous · 20.2 Fit a vocabulary on training documents](../02-text-representation/README.md#fit-a-vocabulary-on-training-documents)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-20-3)

<!-- learning-navigation: end 20.3 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Can a small bag-of-words baseline answer the question? Naive Bayes combines class/token likelihood assumptions. Logistic regression and a linear SVM fit different discriminative objectives on TF-IDF features. A simple baseline is fast to inspect and can reveal mislabeled data, leakage from duplicate documents or tokenization errors.

This fixture fits all three on four synthetic earlier documents. The labels say whether the message describes delay. The new query supplies no fitting outcome. Results are a smoke check, not an estimate of language understanding or future accuracy. Keep documents and source groups disjoint in real evaluation, and include challenging negation and distribution shifts.

For sequence labeling, Hidden Markov Models represent latent state transitions and emissions, while Conditional Random Fields model label-sequence relationships conditional on input. Topic LDA is a generative document-topic model; NMF factorizes nonnegative term weights and BERTopic combines representations/clustering with topic descriptions. These are different from discriminant LDA. N-gram language models estimate token sequences; smoothing reserves probability for unseen events. Perplexity is the exponential of average negative log token probability under a stated tokenizer and denominator. Smoothing and tokenization affect it.

![Input query — "late parcel". Fitting and representation — Build a classical text baseline before adding scale. Checked result — LinearSVC 1.](../../assets/figures/20-natural-language-processing-nlp/03-classical-methods/figures/20-3.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/20-3.py) contains

```python
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
query = "late parcel"
training=["late parcel delay","delivery very late","on time parcel","arrived early today"]
labels=[1,1,0,0]
for classifier in [MultinomialNB(),LogisticRegression(random_state=0),LinearSVC(random_state=0)]:
    model=make_pipeline(TfidfVectorizer(),classifier).fit(training,labels)
    print(type(classifier).__name__,int(model.predict([query])[0]))
```

Run

```text
python 20-natural-language-processing-nlp/03-classical-methods/examples/20-3.py
```

Expected output

```text
MultinomialNB 1
LogisticRegression 1
LinearSVC 1
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

Inspect the negation query before claiming understanding. Four synthetic texts cannot validate general NLP performance; vocabulary and model are fitted only on the training documents. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-20-3"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = "arrived early"`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/20-3.md) · [Fresh retry](practice/20-3.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)

> [!TIP]
> [Enumerate an HMM and a globally normalized CRF](../../docs/advanced-depth-workshop.md#hmm) before treating sequence-model names as implemented methods.
<!-- learning-navigation: start 20.3 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 20 · 4 of 10 in this chapter**
> 📍 Course step 354 of 579 · Current lesson 20.3
>
> **[Next → 20.4 Trace attention with and without a future mask](../04-neural-and-transformer-nlp/README.md#trace-attention-with-and-without-a-future-mask)**
>
> [← Previous · 20.2 Fit a vocabulary on training documents](../02-text-representation/README.md#fit-a-vocabulary-on-training-documents)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-20-3)
> 🔎 [Open full-size figure](../../assets/figures/20-natural-language-processing-nlp/03-classical-methods/figures/20-3.png)

<!-- learning-navigation: end 20.3 bottom -->
