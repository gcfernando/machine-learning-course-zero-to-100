# Chapter 12 sources and fixture scope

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

Online sources were opened and their relevant sections read on 2026-12-03. The supplied curriculum version 3.1 controls the twenty-two numbered units. Examples, wording, code, figures and synthetic data are original and may be reused for course work. The programs use pinned NumPy and scikit-learn versions, declared seeds and CPU-only local data.

| Source ID | Source and version | Relevant claims and nodes |
|---|---|---|
| UNSUP-CURR31 | Supplied curriculum 3.1 Chapter 12 | All numbered outcomes, families and correction requirements. [Curriculum](../docs/reference/curriculum.md#12-unsupervised-learning) |
| UNSUP-CLUSTER16 | scikit-learn developers, 1.6.1 clustering guide | 12.1 and sections. Inertia/center objectives, clustering geometry, transductive versus new-data methods and metric roles. [Clustering](https://scikit-learn.org/1.6/modules/clustering.html) |
| UNSUP-DECOMP16 | scikit-learn developers, 1.6.1 decomposition guide | 12.2 and sections. Centered variance directions, SVD, incremental representation, factorization objectives and output shapes. [Decomposition](https://scikit-learn.org/1.6/modules/decomposition.html) |
| UNSUP-OUTLIER16 | scikit-learn developers, 1.6.1 novelty/outlier guide | 12.3 and sections. Fitting-reference distinction, score orientation, label convention and LOF novelty restrictions. [Novelty detection](https://scikit-learn.org/1.6/modules/outlier_detection.html) |
| UNSUP-DENSITY16 | scikit-learn developers, 1.6.1 density guide | 12.5. KDE kernels, bandwidth and log-density output. [Density estimation](https://scikit-learn.org/1.6/modules/density.html) |

## Information and data contracts

The fixture record in evidence/fixtures.json gives each worked program, fresh exercise and retry with its query/setting, expected output and source. The run record contains actual process commands and hashes. The standard six-point clustering sample measures one dimension on a shared arbitrary unit scale. Cluster IDs are nominal and their numerical order is not interpreted as a severity ranking. The Gaussian-mixture example orders components by mean before comparing responsibilities.

Some queries are new observations. Others are explicitly varied development settings such as linkage, eps, k, perplexity, component count or review capacity. Such variations are development experiments and never use final outcomes to select a configuration. The novelty examples fit on a declared normal reference, then score separate later rows. Reference labels appear only in evaluation examples. Known, pending and unobserved outcomes have different denominators. A pending outcome is not assigned the negative class.

The resampling example has distinct synthetic independent sample units. Its simple splitter is not a prescription for time-series or repeated-entity data. Full project work must use valid group/time separation. Projection signs and cluster IDs can vary across environments, so the pinned run and structural checks are the evidence for this revision. Numerical inverse/reconstruction checks use their stated tolerance and dimensions.

## Bounded depth

K-Medoids, K-Modes/K-Prototypes, HDBSCAN, OPTICS, Mean Shift, spectral/affinity models, ICA, NMF, factor analysis, UMAP, Isomap/LLE/MDS, FP-Growth, Eclat and flows are explained as distinct objectives and applications. The chapter's local demonstrations prioritize K-Means, agglomeration, DBSCAN, mixture responsibilities, BIRCH, PCA/SVD, t-SNE, a small reconstruction network, supervised LDA, seeded projection, covariance/Isolation/LOF/One-Class SVM, queue metrics, basket arithmetic and KDE. Full applications of the remaining families are deeper follow-on work. Autoencoder engineering is developed in Chapter 18.6, time anomalies in Chapter 19.6 and learned density flows in Chapter 23.6.

No learned anomaly score is asserted to be a calibrated probability. A density has inverse units and can exceed one. AP and trapezoidal PR area are named separately. One illustrated distance pair cannot establish a global random-projection guarantee. No external labels are used to tune a cluster while describing the exercise as blind fitting.

The [additional classical-method workshop](../docs/classical-method-depth-workshop.md) executes seven clustering estimators and seven decomposition interfaces. It supplies separate changed-input checks for density noise, PCA reconstruction and NMF input validation. The named families still have different objective-specific transfer depth, recorded in the [K1-K20 review](../docs/k01-k20-depth-review.md).
