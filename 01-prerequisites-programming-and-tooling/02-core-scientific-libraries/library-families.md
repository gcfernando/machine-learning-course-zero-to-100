# Library families and a small CPU comparison

<link rel="stylesheet" href="../../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Supporting material</strong></p>

**Before you run the example.** Which library fits the estimator and which one serves its prediction? Use [the data in lesson 1.2.4](04-machine-learning-libraries.md#lesson-1-2-4-step-4) and [its worked reasoning](04-machine-learning-libraries.md#lesson-1-2-4-step-5) to make a prediction. After the lab, [trace the application response](04-machine-learning-libraries.md#lesson-1-2-4-step-7) and [try the lesson exercise](04-machine-learning-libraries.md#lesson-1-2-4-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../../docs/course-route.md)**
>
> - [🏠 Course home](../../README.md)

<!-- /reader-cue -->

Finish the estimator example before choosing another library. A library supplies reusable operations. It does not choose the prediction cutoff, split, label or cost for your project. Keep the same evaluation records when comparing candidates.

| Family | What its interface helps you express | Named examples |
|---|---|---|
| Classical estimators | Fit table features and apply a learned rule | scikit-learn |
| Boosted trees | Add trees that improve a declared objective | XGBoost, LightGBM, CatBoost |
| Neural computation | Tensor operations, parameters and derivatives | PyTorch, TensorFlow/Keras, JAX |
| Statistical models | Distributions, parameter estimates and uncertainty under assumptions | SciPy, statsmodels |
| Text and foundation model components | Dataset access, token encodings and model architectures | Hugging Face datasets, tokenizers, transformers |

XGBoost and LightGBM expose tree-boosting estimators and training settings. CatBoost also has explicit handling of declared categorical features. Their objectives, defaults, category rules and prediction outputs need checking separately. The course's representative CPU demonstration fits scikit-learn's HistGradientBoostingRegressor on the declared training rows. More trees cannot establish better generalization without a separate evaluation.

PyTorch uses tensors, modules and automatic differentiation. Keras provides layers and models on a backend, including the TensorFlow distribution's tf.keras interface. JAX supplies array functions, differentiation and compilation transformations. For a first neuron, calculate input times weight plus bias. With input three, weight two and bias one the result is seven. The CPU NumPy demonstration below verifies that calculation before adding derivative machinery in Chapter 18. A GPU is unnecessary for this calculation.

A tokenizer maps text pieces to integer identifiers according to a fixed vocabulary and normalization scheme. The same integer has different meanings under different vocabularies. Datasets organizes examples, schemas, mapping and splits. Transformers implements architectures and pretrained model interfaces. A model's tokenizer, attention mask and task interface must agree. Avoid downloading a large pretrained model for this library tour. The tiny CPU word-count example demonstrates a vocabulary learned from training text, and applies that unchanged vocabulary to later text.

Run from the course folder with the chapter requirements installed.

```powershell
python 01-prerequisites-programming-and-tooling/02-core-scientific-libraries/examples/library_families.py
```

The program prints the fitted boosting prediction on input five, the statistical linear prediction eleven, neuron output seven, and the number of known words in later text. The boosting value is an observed fitted result rather than the hand-computed line because the two models impose different rules. These few synthetic records provide a software interface check.

**Try it.** Predict the neuron output when input becomes four. Change only that literal and run. Then add an unseen word to the later text and inspect the feature count. The neuron gives nine. An unseen word has no column in this trained word-count vocabulary. For a fresh retry, use input five to get eleven.

The named optional backends have their own installation and compatibility requirements. Their native runs remain pending in this chapter's environment. The verified CPU alternatives above support the introduction. Before using a backend in a specialization, follow its recorded environment, run a small interface check and inspect its output type and shape.

Sources accessed 2026-12-03. The library comparison derives from official interfaces and uses original examples. [scikit-learn pipeline guide](https://scikit-learn.org/1.6/modules/compose.html) · [Keras Dense layer](https://www.tensorflow.org/api_docs/python/tf/keras/layers/Dense) · [PyTorch Linear](https://docs.pytorch.org/docs/stable/generated/torch.nn.Linear.html) · [JAX quick start](https://docs.jax.dev/en/latest/quickstart.html) · [Transformers BERT](https://huggingface.co/docs/transformers/main/en/model_doc/bert)

[Return to the worked estimator lesson](04-machine-learning-libraries.md)

[Chapter completion sources](../completion-sources.md)
