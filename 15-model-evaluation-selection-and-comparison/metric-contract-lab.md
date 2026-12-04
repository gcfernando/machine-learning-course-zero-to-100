# 📏 Metric contracts you can calculate and challenge

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Work the example and check the result</strong></p>

**Before you run the example.** What is the denominator of the metric, and which mistakes does it count? Use [the data in lesson 15](README.md#lesson-15-step-4) and [its worked reasoning](README.md#lesson-15-step-5) to make a prediction. After the lab, [trace the application response](README.md#lesson-15-step-7) and [try the lesson exercise](README.md#lesson-15-practice).

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../docs/course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

A model report must say what is being scored, which class is positive, which records have known outcomes and how undefined ratios are handled. Complete the arithmetic and probability bridges before this lab. The records below are small synthetic evaluation fixtures for a frozen predictor. The four probability scores follow the official AP example linked below. These cases teach metric calculations. Selecting a model or threshold needs separate development data.

Run the [complete standard-library program](metric-contract-lab.py) from the course root. The program prints three reports and the coordinates of the threshold curves.

```text
python 15-model-evaluation-selection-and-comparison/metric-contract-lab.py
```

## Binary decisions and their denominators

Use truth [0,0,1,1] and decisions [0,1,1,0], with one meaning late. There is one true positive (TP), one false positive (FP), one false negative (FN) and one true negative (TN). The confusion matrix has truth as rows and decisions as columns.

| Truth / decision | On time, 0 | Late, 1 |
|---|---:|---:|
| On time, 0 | TN = 1 | FP = 1 |
| Late, 1 | FN = 1 | TP = 1 |

| Measure | Formula | Fixture |
|---|---|---:|
| Accuracy | (TP+TN)/n | .5 |
| Precision | TP/(TP+FP) | .5 |
| Recall, sensitivity or TPR | TP/(TP+FN) | .5 |
| Specificity or TNR | TN/(TN+FP) | .5 |
| Balanced accuracy | (TPR+TNR)/2 | .5 |
| F1 | 2TP/(2TP+FP+FN) | .5 |
| Matthews correlation | (TP×TN−FP×FN)/sqrt((TP+FP)(TP+FN)(TN+FP)(TN+FN)) | 0 |

Accuracy can hide a rare class. Balanced accuracy gives the two class recalls equal weight under this binary definition. F1 omits TN, so its suitability depends on the decision question. More generally F?=(1+??)TP/((1+??)TP+??FN+FP), with ?>1 putting more relative weight on recall. MCC uses all four cells and reflects association between truth and prediction; zero does not establish a harmless decision policy. The program returns `None` for a zero denominator. It reports balanced accuracy only when both class recalls are defined. Library defaults can use different conventions, which must be recorded. [Scikit-learn metric definitions](https://scikit-learn.org/1.6/modules/model_evaluation.html#classification-metrics) · [MCC API](https://scikit-learn.org/1.6/modules/generated/sklearn.metrics.matthews_corrcoef.html)

Cohen's kappa compares observed agreement p_o with agreement p_e obtained from the two observed label marginals. It is (p_o−p_e)/(1−p_e). In this fixture each marginal is half positive, so p_e=.5 and kappa is zero. Kappa depends on the sample marginals and its agreement model. It is symmetric in the two label vectors and supplies no causal fairness guarantee. If p_e=1, this program reports `None`. [Kappa and empirical marginals](https://scikit-learn.org/1.6/modules/generated/sklearn.metrics.cohen_kappa_score.html)

> [!TIP]
> **Exercise.** Keep truth fixed and use decisions [0,0,1,0]. Calculate all four cells, accuracy, precision, recall, specificity, balanced accuracy, F1, MCC and kappa. State which mistakes remain.

<details><summary><strong>Worked solution</strong></summary>

TP=1, FP=0, FN=1 and TN=2. Accuracy and balanced accuracy are .75. Precision is one, recall .5 and specificity one. F1 is 2/3. MCC is 2/sqrt(12), approximately .577350. Marginal expected agreement is .5, so kappa is .5. The remaining error is a missed late order. An error count does not yet state the operational cost of that miss.

</details>

**Fresh retry.** Truth and prediction are both [0,0]. Which ratios are undefined under this program's contract?

<details><summary><strong>Retry solution</strong></summary>

Accuracy and specificity are one. Precision, recall, balanced accuracy, F1 and MCC have missing denominators and are `None`. Kappa is also `None` because expected agreement is one. Scikit-learn may substitute a conventional finite value for some cases. Retain the explicit policy when comparing reports.

</details>

## Probabilities, thresholds and score ordering

Now score truth [0,0,1,1] using probabilities [.1,.4,.35,.8]. Brier score averages (probability−outcome)², giving .158125. Binary log loss averages −log(p) for positive outcomes and −log(1−p) for negatives, giving approximately .472288 in natural-log units. A wrong probability exactly zero for the observed outcome has infinite exact log loss. The program keeps that mathematical limit visible; many libraries clip probabilities for numerical computation. [Log-loss API](https://scikit-learn.org/1.6/modules/generated/sklearn.metrics.log_loss.html) · [Brier-score API](https://scikit-learn.org/1.6/modules/generated/sklearn.metrics.brier_score_loss.html)

Sweep a threshold from above every score downward, selecting scores at least the threshold. Tied scores enter together. The ROC curve plots FPR against TPR. The PR curve plots recall and precision under the declared threshold convention.

| Threshold | Selected labels in score order | TPR / recall | FPR | Precision |
|---|---|---:|---:|---:|
| Above all scores | empty | 0 | 0 | undefined |
| .8 | 1 | .5 | 0 | 1 |
| .4 | 1,0 | .5 | .5 | .5 |
| .35 | 1,0,1 | 1 | .5 | 2/3 |
| .1 | 1,0,1,0 | 1 | 1 | .5 |

ROC-AUC also equals the probability that a uniformly selected positive outranks a uniformly selected negative, with half credit for a score tie. Three of the four positive-negative pairs here are correctly ordered, giving .75. Average precision sums precision at each distinct threshold times the increase in recall, giving .5×1 + .5×(2/3) = 5/6. Trapezoidal PR area uses another interpolation; label it explicitly instead of calling every value PR-AUC. The code reports both `average_precision` and `pr_auc_trapezoid`. For trapezoidal integration it starts at recall zero with precision one, then uses all distinct score thresholds. This yields 19/24, approximately .791667, in the fixture. The different AP value is 5/6. ROC-AUC needs both classes. AP needs positive reference cases under this program's explicit contract. [ROC-AUC API](https://scikit-learn.org/1.6/modules/generated/sklearn.metrics.roc_auc_score.html) · [AP convention](https://scikit-learn.org/1.6/modules/generated/sklearn.metrics.average_precision_score.html)

> [!TIP]
> **Exercise.** Use probabilities [.2,.2,.8,.8] for the same truth. Calculate Brier score, log loss, ROC-AUC and AP. Show how ties enter the curves.

<details><summary><strong>Worked solution</strong></summary>

Every squared error is .04, so Brier score is .04. Every observed-outcome probability is .8, so log loss is −log(.8), approximately .223144. ROC-AUC and AP are one. At threshold .8 both positives enter, with recall one, FPR zero and precision one. At .2 both negatives enter together, leaving precision .5.

</details>

**Fresh retry.** On truth [0,1], compare scores [.5,.5]. Then give the true positive probability zero. Explain both cases.

<details><summary><strong>Retry solution</strong></summary>

The tied scores give ROC-AUC .5, AP .5, Brier .25 and log loss log(2). Assigning probability zero to the true positive gives infinite exact log loss. Equal ranking does not imply useful probabilities, and a good score order does not automatically imply calibration.

</details>

## Numeric prediction and regression edge cases

For truth [1,2,3,4] and predictions [1,2,2,5], predicted-minus-observed residuals are [0,0,−1,1]. MAE averages absolute residuals and equals .5 target units. MSE averages squared residuals and equals .5 squared units. RMSE is its square root, approximately .707107 target units. The signed residual mean is zero, which can hide the two opposing errors. Inspect signs and patterns as well as an aggregate. [Regression metrics](https://scikit-learn.org/1.6/modules/model_evaluation.html#regression-metrics)

R² is 1−SSE/SST, where SSE sums squared residuals and SST sums squared deviations of truth from its own mean. Here SSE=2, SST=5 and R²=.6. This comparison uses the evaluation-cohort mean as the metric's mathematical reference. A deployable mean baseline must be fitted on training data. R² can be negative, and constant truth has SST zero. This program reports the undefined case as `None`. [R² and constant-target behavior](https://scikit-learn.org/1.6/modules/generated/sklearn.metrics.r2_score.html)

For an ordinary linear model with an intercept and k fitted predictor coefficients, adjusted R² is 1−(1−R²)(n−1)/(n−k−1). With n=4 and k=1 it is .4. The formula requires positive residual degrees of freedom and the stated model convention. Supplying an arbitrary feature count for a large nonlinear model does not justify this degrees-of-freedom correction. [Adjusted R² convention](https://www.statsmodels.org/stable/generated/statsmodels.regression.linear_model.RegressionResults.rsquared_adj.html)

MAPE here is mean absolute residual divided by the absolute observed value, expressed as a fraction. It is about .145833, or 14.5833%. This lab returns `None` if any target is zero. Near-zero targets can dominate it. Keep MAE or another suitable measure beside the percentage score and explain your treatment of zeros. [MAPE API and near-zero warning](https://scikit-learn.org/1.6/modules/generated/sklearn.metrics.mean_absolute_percentage_error.html)

> [!TIP]
> **Exercise.** Set predictions equal to [1,2,3,4]. Report residuals, MAE, MSE, RMSE, R², adjusted R² and MAPE. Then use constant truth [3,3] with predictions [2,3] and k=1.

<details><summary><strong>Worked solution</strong></summary>

Perfect predictions have zero residuals and zero absolute/squared errors, R² and adjusted R² one, and MAPE zero. The constant-target case has MAE .5, MSE .5 and RMSE sqrt(.5). R² is undefined because SST is zero. Adjusted R² is also undefined, with both a missing R² and no positive residual degrees of freedom.

</details>

**Fresh retry.** On truth [1,2,3,4], every prediction is one unit too high. Give residuals, MAE, MSE and R². Is a zero residual mean required for useful prediction?

<details><summary><strong>Retry solution</strong></summary>

Residuals are [1,1,1,1], MAE and MSE one, and R²=1−4/5=.2. A nonzero residual mean reveals a bias in this cohort. Its usefulness still depends on the decision and baseline; the mean alone cannot certify it. Conversely, a zero mean can conceal large opposing errors.

</details>

## Grade the reasoning and recover from a failed check

Award four points per exercise, one each for correct denominators/data roles, arithmetic, edge-case treatment and an interpretation tied to the decision. Twelve total points are available. At least one missing denominator or unit should trigger a targeted retry before continuing. For the larger task, compare two frozen prediction vectors on the same permitted cases and preserve both per-case error vectors for a paired comparison; averaging two unpaired means hides the matching.

The checker compares all 256 length-four binary truth/prediction pairs with the pinned library on defined cases, tests tied rankings and probabilities, and checks changed regression cases. Invalid lengths, labels and probabilities must fail, followed by a successful valid call. [Independent implementation checker](../tools/check_metric_contracts.py)

[Chapter](README.md) · [Subject depth review](../docs/advanced-depth-review.md) · [Course directory](../docs/chapters.md)


## Connection to the shared call project

Use the actual contact flag to compute precision on the 96 final calls. Then inspect probability error for the same opportunities. A cost in fictional points and mean squared probability error answer different questions.

From the course folder, run `python projects/pre-call/course_cases.py policy`. [Experiment code](../projects/pre-call/course_cases.py) · [Setup, data and client walkthrough](../projects/pre-call/lesson.md)
