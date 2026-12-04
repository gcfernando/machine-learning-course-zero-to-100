# Training sources

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / References and provenance</strong></p>

<!-- reader-cue: sources -->

> [!NOTE]
> 🟦 📚 **Source record.** Use each reference with its stated claim, version and review limits. A linked source and a tested local example provide different kinds of evidence.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

Read 2026-12-03. All numerical fixtures and figures are original.

- Ilya Loshchilov and Frank Hutter, Decoupled Weight Decay Regularization, ICLR 2019, arXiv v3. Supports the difference between coupled penalties and decoupled decay in 14.3.1. [Paper](https://arxiv.org/abs/1711.05101)
- scikit-learn 1.6.1, tuning estimators. Supports training cross-validation, bounded candidate spaces and local search interfaces in 14.4. [Official guide](https://scikit-learn.org/1.6/modules/grid_search.html)
- scikit-learn 1.6.1, learning and validation curves. Supports curve axes and the bias/variance diagnostic discussion in 14.5. [Official guide](https://scikit-learn.org/1.6/modules/learning_curve.html)
- The [classical-method workshop](../docs/classical-method-depth-workshop.md#method-adaptive) now traces SGD, momentum, Nesterov, AdaGrad, RMSProp, Adam and AdamW under explicit settings. Its checker compares every update with the installed PyTorch 2.6.0 implementation and tests zero-gradient behavior. The [run record](../evidence/method-depth-runs.json) supplies observed parity for that fixture.
- The [curriculum](../docs/reference/curriculum.md#14-model-training-and-optimization) fixes the remaining algorithm inventory. Named advanced optimizers, distributed tuners and managed experiment services receive interface orientation with a CPU scalar or scikit-learn alternative.

The examples use standard-library math, NumPy and Matplotlib. The search additionally uses SciPy and scikit-learn. No paid service or credential is required.
