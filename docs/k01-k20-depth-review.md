# 🔎 K1-K20 instructional depth and source review

<!-- reader-cue: review -->

> [!IMPORTANT]
> 🟪 🔍 **Review evidence.** Read completed checks together with their stated limits. Follow the linked evidence before treating a requirement as accepted.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

> [!IMPORTANT]
> All 663 K1-K20 requirements received a content judgment against their original canonical units or an explicitly recorded supporting activity. This is an agent review by the ML Expert Tutor. The ledger records source comparison separately from instructional depth.

The reviewer read the original units in topic groups, compared explanations with their practical prompts, inspected the relevant computations and added teaching where a characteristic operation was absent. The role also covers objectives, prerequisite bridges, worked explanations, fresh exercises, feedback and source coverage under ML_PROMPT section A.1. Human learner or assistive-technology trials require their own observations.

| Content judgment | Requirements |
|---|---:|
| introductory | 168 |
| substantial | 495 |
| unresolved mismatch | 0 |

Fresh comparison with a primary source or a fully expanded original derivation is recorded for **89** requirements. **574** retain a source-gap flag for objective-level reconciliation. Existing chapter source records were read for their declared scope, versions and access limits. That provenance has a different evidentiary scope from individually checking every supported technical statement.

**Substantial** means a characteristic operation connects to an explicit practical task at the unit's stated scope. **Introductory** means a correct definition, family comparison or worked interface has limited assessment of that specific objective. **Mismatch** means the original canonical destination teaches another operation. The [exact ledger](../evidence/scope-k01-k20-review.json) stores every requirement, initial destination, page fingerprint, prompt excerpt, judgment and rationale. Proposed replacement routes are preserved separately so the lead can integrate them without erasing the original finding.

## Work added and verified

| Activity | Scope | Observed evidence |
|---|---|---|
| [Foundation workshop](foundation-depth-workshop.md) | Orthonormal bases, null spaces, factorizations, pseudoinverse diagnostics, Jacobians/reverse derivatives, KKT/dual gap, optimizer comparisons, information measures, credible intervals, mean-field VI, causal smoothing and weighted gradient accumulation | Eleven standalone examples and eleven changed-input solution checks. [Run evidence](../evidence/foundation-depth-runs.json) |
| [Classical methods workshop](classical-method-depth-workshop.md) | Seven fitted clustering methods, seven decomposition interfaces and seven optimizer traces | Six worked cases and changed-input checks, including SMOTE interpolation, fitted class weights, training decision costs and numerical nearest-neighbor regression. Manual optimizer steps match installed PyTorch 2.6.0 under explicit settings. [Run evidence](../evidence/method-depth-runs.json) |
| [Gamma, quantile and sequence supplement](../10-supervised-learning/labs/target-and-sequence.md) | Positive-response means, upper conditional quantiles and coupled sequence decisions | The reviewer replayed fitted scales 1 and 1.5 and checked 50 new three-state sequence cases against exhaustive enumeration. [Independent evidence](../evidence/k16-target-sequence-cross-review.json) |

## Source inspection

The reviewer inspected NumPy 2.2 linear algebra, QR, pseudoinverse and Cholesky references, SciPy LU, minimization, entropy and Beta references, and the Boyd/Vandenberghe constrained-optimality framework. scikit-learn 1.6 clustering, decomposition, GammaRegressor and QuantileRegressor and the NLTK sequence-decoding overview supplied interface checks. The Blei et al. VI abstract supports density approximation by optimization. The Gaussian objective and its analytic optimum are expanded original derivations. Individual generated PyTorch 2.6 documentation URLs failed to open, so the official tagged implementation source supplied update conventions.

- [NumPy linear algebra](https://numpy.org/doc/2.2/reference/routines.linalg.html) and [SciPy LU](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.lu.html) support the factorization contracts.
- [Boyd and Vandenberghe, Chapter 5](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf) supplies the duality framework. The workshop derives a scalar certificate.
- [scikit-learn clustering](https://scikit-learn.org/1.6/modules/clustering.html) and [decomposition](https://scikit-learn.org/1.6/modules/decomposition.html) supply the comparative interfaces.
- [PyTorch Adam source](https://github.com/pytorch/pytorch/blob/v2.6.0/torch/optim/adam.py), [AdamW](https://github.com/pytorch/pytorch/blob/v2.6.0/torch/optim/adamw.py), [SGD](https://github.com/pytorch/pytorch/blob/v2.6.0/torch/optim/sgd.py) and [RMSProp](https://github.com/pytorch/pytorch/blob/v2.6.0/torch/optim/rmsprop.py) were inspected for bias correction, decay order, momentum and epsilon placement.

## Reconciled routes and remaining depth

The reviewer corrected **24 exact inventory routes**, including all **16 original canonical mismatches**. Changes point cross-entropy to the entropy calculation, weak supervision to noisy-rule votes, out-of-fold prediction to held-fold means, physical conversion to units, expected-cost decisions to their action table, PAC/VC/bounds to the theory bridge, and regression neighbors to a numerical prediction. The ledger preserves original judgments and proposed/current destinations with fingerprints.

Five of the sixteen reconciled destinations retain introductory depth for the wider objective: PAC, VC dimension, generalization bounds, SMOTE variants and learned metric representations. They now lead to relevant bridges or operations. Their full formal or family-specific treatment remains a material depth limit. The posterior-interval, variational, smoothing and accumulation additions supply the characteristic calculations that were absent at their earlier destinations.

The K2 optional library guide uses declared CPU alternatives. This review establishes their named interface scope and the explicitly declared CPU alternatives. Native TensorFlow, JAX, XGBoost, LightGBM, CatBoost and Hugging Face model executions have no new evidence from this reviewer. Their optional interface scope is explicit in the guide. The new clustering exercise tests HDBSCAN and OPTICS on a changed sample. Other fitted clustering interfaces and several decomposition families still need their own characteristic transfer tasks.

## Reader-facing corrections

A corrupted section reference in the Chapter 01 plotting page now reads correctly. Three older sentences saying Git branch practice, table extensions and plotting-library introductions were pending contradicted the working extensions directly below them. Those sentences now point to the completed activities. The new optimizer parity evidence also replaces an obsolete pending-native-parity statement in the Chapter 14 source record.

[Subject inventory](subject-inventory.md) · [Release review](continuation-review.md)
