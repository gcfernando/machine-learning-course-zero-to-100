# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-11"></a>

## 11 · Ensemble Learning

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What must be held fixed when comparing a fitted ensemble with a single rule? | Ask several predictors for an estimate on exactly the same customers. Averaging helps only if the combined mistakes become smaller. |
| Practice | Two candidate models give illustrative subscription probabilities of 0.3 and 0.7. What would equal-weight averaging display before rounding? | Their mean is 0.5 or 50%. Score both on the same calls before evaluating whether the combination improves probability error. |

**Project check.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

[Return to the lesson](README.md#ensemble-learning)

<a id="answer-11-1"></a>

## 11.1 · Ensemble Principles

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | When does averaging two identical predictions fail to improve them? | If the two predictions on a call are both 0.3, their average is (0.3 + 0.3)/2 = 0.3. Averaging cannot reduce that call’s error when it leaves the prediction identical. |
| Practice | Three call classifiers vote contact, skip, contact. What does majority voting retain and what information does it lose? | The ensemble recommends contact by two votes to one. The binary votes discard how confident each member was. |

**Interpretation.** Two models that always make the same error gain nothing by averaging. Compare the soft vote with its component rules.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-ensemble-principles/solutions/11-1.md).

[Return to the lesson](01-ensemble-principles/README.md#ensemble-principles)

<a id="answer-11-2"></a>

## 11.2 · Bagging

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How does bagging combine predictions from resampled training sets? | Fit several shallow trees on resampled training calls. Bagging averages their probability estimates before the evaluation. |
| Practice | When bagging correlated calls, why draw customers along with their associated rows rather than treating every row as independent? | Resampling customer groups preserves the dependence of repeated opportunities within a customer. Each fitted member can then be evaluated with the intended group boundary. |

**Project check.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-bagging/solutions/11-2.md).

[Return to the lesson](02-bagging/README.md#bagging)

<a id="answer-11-2-1"></a>

## 11.2.1 · Bootstrap Aggregating

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why take both calls when a customer is picked in the group bootstrap? | Sampling with replacement can repeat one customer. In the uncertainty experiment draw both calls together to preserve that dependency. |
| Practice | In a bootstrap draw of four training customer IDs A, A, C, D, which original ID from A through D is out of bag? | B was never drawn. Both occurrences of A remain part of that member’s bootstrap training sample. |

**Project check.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-bagging/solutions/11-2-1.md).

[Return to the lesson](02-bagging/01-bootstrap-aggregating.md#bootstrap-aggregating)

<a id="answer-11-2-2"></a>

## 11.2.2 · Random Forest

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why does the lowest forest error on training folds require further evaluation? | Forests combine randomized trees. The small forest's within-training result is a candidate comparison, not a deployment decision. |
| Practice | Why might a forest sample a subset of features at each split even when count is the strongest feature? | It gives trees opportunities to use different signals and reduces dependence between their errors. Check whether that helps on held-out customers. |

**Project check.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-bagging/solutions/11-2-2.md).

[Return to the lesson](02-bagging/02-random-forest.md#random-forest)

<a id="answer-11-3"></a>

## 11.3 · Boosting

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How is a boosting round related to earlier mistakes? | Boosting builds the next learner in response to mistakes made so far. Reserve entire customers for measuring the combined rule. |
| Practice | How does the information used to fit the second boosting stage differ from fitting the second bagged tree? | The boosting stage responds to the current ensemble’s errors or loss gradients. Bagging fits members to resampled data without that sequential error correction. |

**Project check.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-boosting/solutions/11-3.md).

[Return to the lesson](03-boosting/README.md#boosting)

<a id="answer-11-3-1"></a>

## 11.3.1 · AdaBoost

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why might reweighting misclassified events fail to remove every error? | AdaBoost increases the influence of difficult training examples. Opposite outcomes for identical inputs show why some mistakes persist. |
| Practice | In a binary AdaBoost exercise, a labeled opportunity was misclassified by the latest learner. What happens to its relative training weight in the usual successful update? | It receives greater relative weight for the next learner than a correctly classified opportunity. A mislabeled example can consequently attract excessive attention. |

**Project check.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-boosting/solutions/11-3-1.md).

[Return to the lesson](03-boosting/01-adaboost.md#adaboost)

<a id="answer-11-3-2"></a>

## 11.3.2 · Gradient Boosting Machines (GBM)

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What is a small boosting correction trying to change? | Repeated small corrections can reduce an objective. Inspect one correction manually before comparing a boosted model with a single tree. |
| Practice | For a squared-error miniature, a current prediction is 0.2 and the observed value is 1. What residual should the next stage try to explain? | The residual is 1 − 0.2 = 0.8. Other loss functions use their own negative gradient in place of this simple residual. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-boosting/solutions/11-3-2.md).

[Return to the lesson](03-boosting/02-gradient-boosting-machines-gbm.md#gradient-boosting-machines-gbm)

<a id="answer-11-3-3"></a>

## 11.3.3 · Modern Gradient Boosting Libraries

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How would you compare two boosting implementations on a fair basis? | Keep inputs, customers and scoring rules fixed across implementations. Library names alone cannot determine which probability estimate to serve. |
| Practice | Two boosting libraries achieve different scores. Which settings would you align before treating that difference as evidence about the algorithms? | Match folds, inputs, metric, search budget, stopping policy and permitted data. Library defaults can differ in more than the boosting procedure. |

**Project check.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-boosting/solutions/11-3-3.md).

[Return to the lesson](03-boosting/03-modern-gradient-boosting-libraries.md#modern-gradient-boosting-libraries)

<a id="answer-11-4"></a>

## 11.4 · Stacking and Blending

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why must a model that combines predictors see held-out base predictions? | A learner that combines other models needs predictions for rows excluded from their fitting. Otherwise it learns from overly optimistic scores. |
| Practice | A stacking model sees base predictions made on the same rows the base learner fitted. What comparison would reveal the problem? | Build stacking inputs from predictions made while each training customer was held out. Compare development performance with the in-sample construction. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-stacking-and-blending/solutions/11-4.md).

[Return to the lesson](04-stacking-and-blending/README.md#stacking-and-blending)

<a id="answer-11-4-1"></a>

## 11.4.1 · Build and Verify an Out-of-Fold Stack

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can you assemble a second-stage training table without exposing its labels to the base fits? | For each held-out customer, fit every base pipeline on the other folds. Join those predictions by event ID before fitting the combiner. |
| Practice | For 48 training customers and three group folds, how many out-of-fold predictions should each two-call customer contribute per candidate? | Two, one for each opportunity, both from a model fitted without that customer. Check every event ID occurs exactly once in the stacking table. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-stacking-and-blending/solutions/11-4-1.md).

[Return to the lesson](04-stacking-and-blending/01-build-and-verify-an-out-of-fold-stack.md#build-and-verify-an-out-of-fold-stack)

<a id="answer-11-5"></a>

## 11.5 · Practical Considerations

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which parts of an ensemble would you have to save for the browser to reproduce its result? | An ensemble has several fitted pieces. Every component, its order and its preprocessing must survive a reload before it can replace the compact model. |
| Practice | An ensemble improves development error slightly but doubles serving time. What would you compare before changing the call app? | Measure its benefit and variation on representative calls, then compare latency, memory and recovery behavior against the same deployment requirements. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-practical-considerations/solutions/11-5.md).

[Return to the lesson](05-practical-considerations/README.md#practical-considerations)
