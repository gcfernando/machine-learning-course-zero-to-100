# Chapter 16 sources, models and scope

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

Online records were read on 2026-12-03. The synthetic models, explanations, graphics and source code are original. No third-party image is reused. Code uses Python 3.12.10, NumPy 2.2.3 and scikit-learn 1.6.1 as needed. Most attribution arithmetic uses only Python or NumPy and has no mandatory SHAP, LIME, Captum or neural-runtime download.

| Source ID | Author and version | Supported claim and units |
|---|---|---|
| EXPLAIN-CURR31 | Supplied curriculum 3.1 Chapter 16 | Seven numbered outcomes, model families, tools and stability requirements. [Curriculum](../docs/reference/curriculum.md#16-interpretability-and-explainable-ai-xai) |
| EXPLAIN-INSPECT16 | scikit-learn developers, 1.6.1 inspection guide | 16.3, global inspection interfaces and references to held-out permutation/PDP/ICE methods. [Inspection](https://scikit-learn.org/1.6/inspection.html) |
| EXPLAIN-SHAP17 | Scott Lundberg and Su-In Lee, arXiv 1705.07874 v2, 2017-11-25 | Abstract and bibliographic record read. Supports additive local feature-importance framework in 16.4. The explicit two-feature calculation is original arithmetic for its declared value function. [Paper](https://arxiv.org/abs/1705.07874v2) |
| EXPLAIN-IG17 | Mukund Sundararajan, Ankur Taly and Qiqi Yan, arXiv 1703.01365 v2, 2017-06-13 | Abstract and record read. Integrated Gradients derives attributions under sensitivity/implementation principles. The path-gradient calculation in 16.5 is derived directly for the supplied smooth polynomial. [Paper](https://arxiv.org/abs/1703.01365v2) |
| EXPLAIN-ATT19 | Sarthak Jain and Byron C. Wallace, arXiv 1902.10186 v3, 2019-05-08 | Abstract and record read. Supports caution about using attention weights as faithful explanation by default in 16.5. [Paper](https://arxiv.org/abs/1902.10186v3) |

## Fixed models and independent exercises

The fixture record declares every worked, quiz and retry input, source and observed output. The scoring rule in 16.1 is fixed by the lesson. The logistic example interprets a declared coefficient and does not claim to fit or calibrate one. The PDP example uses a declared additive model and a fixed correlated reference sample. The local and gradient examples use f(x1,x2)=x1*x2+x1 with a point background at zero. The stability report compares that model with two declared point backgrounds. The separate correlated-tree diagnostic fits training-only synthetic rows under three fixed seeds.

All score contributions use the model output scale. The logistic example uses log odds/odds/probability distinctly. Additive attributions use score points. Every attributions-sum or path-completeness assertion has a tolerance of 1e-12 for these deterministic arithmetic examples. Shared background and input substitutions can be implausible when real features depend on each other. The lessons state this interpretation limit.

## Bounded applications

TreeSHAP, KernelSHAP, DeepSHAP, LIME, ALE, counterfactual search, Anchors, Grad-CAM, TCAV, mechanistic circuits/probes/sparse autoencoders and the named tool libraries are explained as distinct methods and assumptions. The local runnable substitute computes exact two-feature Shapley attributions; it is not a benchmark of those library implementations. The gradient example uses an analytic smooth network surrogate rather than a pretrained vision model. Full domain applications, human explanation usefulness tests, independent beginner transfer testing, browser rendering and PDF publication review remain pending. A correct additive sum alone cannot verify explanation faithfulness or causal validity.
