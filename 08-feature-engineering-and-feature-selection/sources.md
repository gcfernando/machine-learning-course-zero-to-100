# Chapter 08 sources, fixtures and limits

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

All online sources below were opened and their relevant sections read on 2026-12-03. The curriculum supplies the topic inventory and correction requirements. Explanations, example code, synthetic fixtures and images are original. No third-party image is reused. The worked examples run offline on CPU after dependencies are installed.

| Source ID | Source and version | Relevant units and verified claims |
|---|---|---|
| FEATURE-CURR31 | Supplied course curriculum, version 3.1 Chapter 8 | All thirty numbered nodes, source corrections, edge cases and inference-parity requirement. [Local curriculum](../docs/reference/curriculum.md#8-feature-engineering-and-feature-selection) |
| FEATURE-PRE16 | scikit-learn developers, version 1.6.1 preprocessing guide | 8.1–8.3. Category representations, fitted column scaling, power/quantile transformation and row normalization contracts. [Preprocessing](https://scikit-learn.org/1.6/modules/preprocessing.html) |
| FEATURE-SELECT16 | scikit-learn developers, version 1.6.1 feature-selection guide | 8.5 and its sections. Filter, wrapper and embedded selection interfaces and fitting boundaries. [Feature selection](https://scikit-learn.org/1.6/modules/feature_selection.html) |
| FEATURE-COMPOSE16 | scikit-learn developers, version 1.6.1 composite-estimator guide | 8.7 and 8.7.1. Different column transformations within a pipeline, stable selection and output ordering. [Composite estimators](https://scikit-learn.org/1.6/modules/compose.html) |
| FEATURE-TARGET16 | scikit-learn developers, version 1.6.1 target-encoder cross-fitting example | 8.1.3. fit_transform uses internal cross-fitting; fit followed by transform on the fitting rows uses complete-training mappings. Internal folds also need the project's group/time validity. [Cross-fitting example](https://scikit-learn.org/1.6/auto_examples/preprocessing/plot_target_encoder_cross_val.html) |

## Data, conventions and information boundaries

Every node has a versioned fixture in [evidence/fixtures.json](evidence/fixtures.json). It records the actual worked, quiz and retry inputs, code and observed outputs. [evidence/run.json](evidence/run.json) records commands, source hashes and environment. Category vocabularies, numeric fitting arrays, inference queries, fold rules and constant-feature policies are visible on the owning page. Toy data may be reused and modified for educational work.

All model and transformation fitting uses the explicitly named synthetic development-training rows. Later query values never change the fitted parameters. The target-encoding exercise changes the full training-label fixture for its independent quiz and retry; it recomputes cross-fitting within those fixed two-fold boundaries. The validation permutation and stability examples have their own distinct development-validation rows or folds. No final-test outcomes choose a mask, transform, penalty or threshold.

Library examples use NumPy 2.2.3, pandas 2.2.3 and scikit-learn 1.6.1 with Python 3.12.10 on Windows. Randomized procedures declare seeds. Display precision is recorded in each code block. Exact categorical/schema assertions and numerical invariants are executed. Floating inverse/reload parity uses a declared tolerance. The PCA basis may have an arbitrary sign, so its example checks reconstruction instead of asserting one sign.

The robust example uses linearly interpolated quartiles. The min-max constant and unseen-value cases are executed against the installed library. The inference example uses a self-created pickle artifact in the same process, with trusted bytes for the model. Loading externally supplied pickle/joblib files requires establishing artifact trust first.

## Bounded applications and pending depth

Featuretools, tsfresh, learned embeddings, SHAP, autoencoder training and federated feature stores are explained as applications and linked to their later canonical modules. The automated-feature lesson provides a local count/sum/mean contract, not a run of Featuretools or tsfresh. The model-agnostic lesson runs permutation importance; SHAP requires the later Chapter 16 treatment. The reduction lesson runs PCA; full SVD, LDA and autoencoder learning belong in their canonical modules. Advanced resampling for real grouped/time-dependent data and human learner transfer reviews remain pending for broader project validation.

These boundaries keep the chapter's small demonstrations reproducible and honest about what the code establishes. Task-level utility and robustness still need representative development and final evaluation data.
