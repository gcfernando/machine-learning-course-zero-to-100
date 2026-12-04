<!-- node-id: 20.4; role: topic -->
# Trace attention with and without a future mask
<!-- learning-navigation: start 20.4 top -->

> [!NOTE]
> 🟦 **Main route · Chapter 20 · 5 of 10 in this chapter**
> 📍 Course step 355 of 579 · Current lesson 20.4
>
> **[Next → 20.5 Specify the output contract of a language task](../05-core-tasks/README.md#specify-the-output-contract-of-a-language-task)**
>
> [← Previous · 20.3 Build a classical text baseline before adding scale](../03-classical-methods/README.md#build-a-classical-text-baseline-before-adding-scale)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#%71uiz-20-4)

<!-- learning-navigation: end 20.4 top -->

[Home](../../README.md) · [Chapter](../README.md)

Begin after Python arrays/tables, the [training-only cleaning project](../../40-clean-your-first-dataset/README.md) and [learning boundaries](../../04-machine-learning-fundamentals/05-lifecycle/README.md). Later fitting and validation chapters develop the model comparisons used in the advanced selection examples. Allow roughly 20 minutes to read and 20 to code and practice. These are estimates.

Which tokens may influence the current position? An encoder can attend to the whole permitted input. A causal decoder masks future positions while predicting the next token. An encoder–decoder model uses an encoded source and a causal target decoder with cross-attention. RNNs and LSTMs process sequential state; sequence-to-sequence systems can also use attention.

The tiny attention fixture has three declared two-dimensional vectors. For one query position, compute dot products with all keys, divide by the square root of dimension, apply softmax and take a weighted sum of values. The causal version assigns zero weight to positions after the query. These are declared matrices, not pretrained language representations. Positional information, learned Q/K/V maps, multi-head structure, residuals, normalization, feed-forward blocks and training objectives complete practical Transformer architectures.

BERT/RoBERTa/DeBERTa are encoder families, GPT-style models are decoders and T5/BART are encoder–decoder families. Fine-tuning with transformers requires the matching tokenizer, labels, attention masks, disjoint documents, task-specific head, versioned checkpoint and CPU/budget plan. This local attention contract is a bounded runnable bridge without a model download. Training and evaluating a pretrained checkpoint is advanced project work.

![Input query — 1. Fitting and representation — Trace attention with and without a future mask. Checked result — [0.3302, 0.6698].](../../assets/figures/20-natural-language-processing-nlp/04-neural-and-transformer-nlp/figures/20-4.png)

Read the top box first. It names the query. Follow the fitted representation to the last box and compare it with the program’s final output line. The box sizes encode no magnitude. Full outputs and their units are given below.

## Run and inspect

Use the course folder as the working directory. Install the pinned review dependencies with `python -m pip install -r requirements-review.txt` if needed. This batch ran on Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 on CPU. The [worked script](examples/20-4.py) contains

```python
import numpy as np
query = 1
vectors=np.array([[1.,0.],[0.,1.],[1.,1.]])
logits=vectors@vectors[query]/np.sqrt(2)
full=np.exp(logits-logits.max());full/=full.sum()
masked=np.where(np.arange(3)<=query,logits,-np.inf)
causal=np.exp(masked-np.max(masked));causal/=causal.sum()
print(np.round(full,4).tolist())
print(np.round(causal,4).tolist())
print(np.round(causal@vectors,4).tolist())
assert np.isclose(causal.sum(),1) and np.all(causal[query+1:]==0)
```

Run

```text
python 20-natural-language-processing-nlp/04-neural-and-transformer-nlp/examples/20-4.py
```

Expected output

```text
[0.1978, 0.4011, 0.4011]
[0.3302, 0.6698, 0.0]
[0.3302, 0.6698]
```

The `query` assignment names this lesson’s fresh input. Fitting lines use the explicitly declared training values. A `fit` call records learned statistics, category mappings or model parameters; `transform` reuses that state. Lists preserve row/column order, array brackets select coordinates, and `round` or NumPy `round` controls printed decimals. An `assert` checks a declared property and stops if it fails. Imported classes are provided by the pinned packages. Review [Python syntax](../../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/01-language-fundamentals.md) if a loop, conditional or function call is unfamiliar.

The causal mask blocks future positions. The attention weights are mechanism values and do not by themselves establish a faithful or causal explanation. Before changing a fitting line, identify the partition from which it may learn. If an import fails, check `python --version` and install the requirements using that interpreter. If a column name or shape fails, compare the raw schema with the declared example instead of silently reordering or dropping fields.

<a id="quiz-20-4"></a>

## Practical quiz

> [!TIP]
> In a copy of the worked program set `query = 0`. First predict one transformed value, selected feature, or output behavior by hand using the recorded fitting contract. Then run the program, record its complete output and explain why the result follows. State which values were fitted, which came from the query and one failure or limitation that matters for this method. Attempt this before opening the answer.

<details><summary><strong>Optional hint</strong></summary>

Keep the original fitting data and declared settings. Trace the query through one operation at a time. For a new category or boundary value, consult this lesson’s explicit policy before guessing the output.

</details>

[Worked answer](solutions/20-4.md) · [Fresh retry](practice/20-4.md)

**Readiness check.** Continue when you reproduce the output and can explain the input domain, fitted information boundary and a relevant limitation. If the result differs, revisit the hand example, verify package versions and try the fresh retry before opening its answer. Keep raw inputs alongside the transformed result for audit.

[Sources](../sources.md)
<!-- learning-navigation: start 20.4 bottom -->

> [!TIP]
> 🟦 **Main route · Chapter 20 · 5 of 10 in this chapter**
> 📍 Course step 355 of 579 · Current lesson 20.4
>
> **[Next → 20.5 Specify the output contract of a language task](../05-core-tasks/README.md#specify-the-output-contract-of-a-language-task)**
>
> [← Previous · 20.3 Build a classical text baseline before adding scale](../03-classical-methods/README.md#build-a-classical-text-baseline-before-adding-scale)
>
> 📚 [Course index · 00–40](../../docs/course-route.md#chapter-20) · 🧭 [Optional suggested routes](../../docs/beginner-route.md)
> 🧪 [Jump to practical quiz](#quiz-20-4)
> 🔎 [Open full-size figure](../../assets/figures/20-natural-language-processing-nlp/04-neural-and-transformer-nlp/figures/20-4.png)

<!-- learning-navigation: end 20.4 bottom -->
