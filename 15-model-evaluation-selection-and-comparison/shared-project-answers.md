# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-15"></a>

## 15 · Model Evaluation, Selection, and Comparison

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can two policies agree on every action and have different probability accuracy? | Compare probability accuracy and contact decisions separately. They answer different questions even on exactly the same 96 calls. |
| Practice | All 96 final calls receive a contact recommendation. Can accuracy of the actions alone tell you whether the probabilities are calibrated? | No. Compare predicted probabilities with observed frequencies and use a probability-sensitive metric. Many distinct probability vectors can produce the same actions. |

**Project check.** The output includes `model_brier` = `0.215159`.

[Return to the lesson](README.md#model-evaluation-selection-and-comparison)

<a id="answer-15-1"></a>

## 15.1 · Classification Metrics

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why attach a cutoff to an action-based classification report? | Count true and false outcomes for the chosen contact action. Record the 0.1 threshold next to every action-based metric. |
| Practice | If 29 of 96 final outcomes are positive and every call is recommended for contact, how many false positives are there? | There are 96 − 29 = 67 false positives when subscription is the positive class. |

**Project check.** The output includes `marked_for_contact` = `96`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-classification-metrics/solutions/15-1.md).

[Return to the lesson](01-classification-metrics/README.md#classification-metrics)

<a id="answer-15-1-1"></a>

## 15.1.1 · Confusion-Matrix-Based Metrics

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What does contacting every final call do to the missed-subscriber count? | There are zero missed subscribers because all 96 calls were marked. Recall is 29/29, while 67 non-subscribers also received the recommendation. |
| Practice | For the all-contact final policy, compute recall and precision from 29 positives among 96 calls. | Recall is 29/29 = 1. Precision is 29/96, about 0.302. The denominators answer different questions. |

**Interpretation.** With everyone marked for contact, all 29 positives are found and 67 non-subscribers also get contacted. Check denominators before naming a metric.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-classification-metrics/solutions/15-1-1.md).

[Return to the lesson](01-classification-metrics/01-confusion-matrix-based-metrics.md#confusion-matrix-based-metrics)

<a id="answer-15-1-2"></a>

## 15.1.2 · Threshold-Independent Metrics

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can identical inputs affect a ranking metric? | Ranking metrics judge score order over pairs; identical requests tie. A tie can contain one positive and one negative call. |
| Practice | Would raising the policy cutoff alone change the ROC AUC of the same unaltered probability scores? | No. AUC uses the ordering across thresholds. Changing the operating cutoff changes the confusion matrix at that point. |

**Project check.** The output includes `observed_outcomes` = `[0, 1]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-classification-metrics/solutions/15-1-2.md).

[Return to the lesson](01-classification-metrics/02-threshold-independent-metrics.md#threshold-independent-metrics)

<a id="answer-15-1-3"></a>

## 15.1.3 · Probability Calibration

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can a single successful call prove a 33% forecast was calibrated? | A 33% estimate concerns a group of similar opportunities. One subscription alone cannot tell whether that probability is calibrated. |
| Practice | Suppose 20 calls each receive a probability near 0.3 and six subscribe. Compare their observed and predicted rates. | The observed fraction is 6/20 = 0.3, close to the stated probabilities in this group. One small group cannot establish calibration everywhere. |

**Project check.** The output includes `p` = `0.330067`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-classification-metrics/solutions/15-1-3.md).

[Return to the lesson](01-classification-metrics/03-probability-calibration.md#probability-calibration)

<a id="answer-15-1-4"></a>

## 15.1.4 · Decision Thresholds

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | When can the decision change while the number on screen stays fixed? | If the cutoff crosses a probability, the action can flip while the probability remains fixed. Write down the costs that justify a cutoff. |
| Practice | For probability 0.33, compare actions at thresholds 0.1 and 0.4 using the demo’s greater-than-or-equal rule. | It is contact at 0.1 and skip at 0.4. The estimated probability remains 0.33. |

**Project check.** The output includes `marked_for_contact` = `96`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-classification-metrics/solutions/15-1-4.md).

[Return to the lesson](01-classification-metrics/04-decision-thresholds.md#decision-thresholds)

<a id="answer-15-1-5"></a>

## 15.1.5 · Measure Calibration and Choose a Decision

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which cohorts serve calibration and threshold selection? | Use the second cohort to calibrate probabilities and the third to choose the action threshold. Save both decisions before the final test. |
| Practice | Where would you fit a probability calibration mapping, and where would you select a contact policy using that mapping? | Use the calibration cohort for the mapping and the subsequent policy cohort for the threshold. Freeze both before final evaluation. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-classification-metrics/solutions/15-1-5.md).

[Return to the lesson](01-classification-metrics/05-measure-calibration-and-choose-a-decision.md#measure-calibration-and-choose-a-decision)

<a id="answer-15-1-6"></a>

## 15.1.6 · Evaluate a Policy That Sends Some Cases to People

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What would the app need to represent a human-review action? | A human-review policy would need a review action, capacity and cost. The current boolean response has only contact or skip. |
| Practice | Suppose a policy sends 12 of 60 calls to a reviewer. What are review rate and automated coverage? | Review rate is 12/60 = 20%. Automated coverage is 48/60 = 80%. Report outcomes for both routes when available. |

**Project check.** The output includes `marked_for_contact` = `96`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-classification-metrics/solutions/15-1-6.md).

[Return to the lesson](01-classification-metrics/06-evaluate-a-policy-that-sends-some-cases-to-people.md#evaluate-a-policy-that-sends-some-cases-to-people)

<a id="answer-15-2"></a>

## 15.2 · Regression Metrics

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What does squared error measure when the target is zero or one? | Work one numerical residual by hand. For binary events the squared residual measures probability error even though the outcome is zero or one. |
| Practice | A duration estimate is 7 minutes and the observation is 5. What are its absolute and squared errors? | Absolute error is 2 minutes and squared error is 4 square minutes. The shared subscription probability requires an outcome-appropriate metric instead. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-regression-metrics/solutions/15-2.md).

[Return to the lesson](02-regression-metrics/README.md#regression-metrics)

<a id="answer-15-2-1"></a>

## 15.2.1 · Check Regression Metric Edge Cases

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why is percentage error relative to an observed zero undefined? | A percentage error divided by an observed zero has no finite value. The subscription table has genuine zero outcomes. |
| Practice | Two observed duration targets both equal 4. Why is the usual R-squared denominator zero? | Their mean is 4 and both squared deviations from that mean are zero. Report an error in the original units and state the handling of this R-squared edge case. |

**Project check.** The output includes `share` = `0.5`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-regression-metrics/solutions/15-2-1.md).

[Return to the lesson](02-regression-metrics/01-check-regression-metric-edge-cases.md#check-regression-metric-edge-cases)

<a id="answer-15-3"></a>

## 15.3 · Metrics for Other Tasks

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can you score boxes or search relevance from this subscription target? | Choose a metric that scores the output actually produced. The call file lacks relevance judgments, boxes and ordered ratings. |
| Practice | Would a transcript, a ranked list and a subscription probability all use the same definition of an error? | Each needs its own reference and metric: word edits for transcripts, ranked relevance for lists, and errors against observed binary outcomes for probabilities. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-metrics-for-other-tasks/solutions/15-3.md).

[Return to the lesson](03-metrics-for-other-tasks/README.md#metrics-for-other-tasks)

<a id="answer-15-3-1"></a>

## 15.3.1 · Measure Mistakes on Ordered Ratings

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why is the distance between ordered rating levels an extra assumption? | Ordered ratings need a definition of distance between levels. Here there are just two labels for the event within seven days. |
| Practice | For ordered ratings 1 through 5, compare predicting 4 versus 1 when the reference is 5. | Both miss the exact class. Their absolute ordinal differences are 1 and 4, so a distance-sensitive evaluation distinguishes the mistakes. |

**Project check.** The output includes `visible_labels` = `48`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-metrics-for-other-tasks/solutions/15-3-1.md).

[Return to the lesson](03-metrics-for-other-tasks/01-measure-mistakes-on-ordered-ratings.md#measure-mistakes-on-ordered-ratings)

<a id="answer-15-4"></a>

## 15.4 · Visualization for Model Evaluation

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What belongs beside two plotted channel rates? | Put channel denominators beside rates on a plot. A small visual gap between fractions does not establish a stable population difference. |
| Practice | What should a reliability plot label on its two axes, and why show group sizes? | Plot average predicted probability against observed outcome frequency for each bin. Sizes reveal which estimates rest on very few calls. |

**Project check.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-visualization-for-model-evaluation/solutions/15-4.md).

[Return to the lesson](04-visualization-for-model-evaluation/README.md#visualization-for-model-evaluation)

<a id="answer-15-5"></a>

## 15.5 · Error Analysis

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can you infer why a customer subscribed from a pair with equal inputs? | Trace two identical requests with opposite outcomes. Observing an error is easier than attributing it to a particular input. |
| Practice | How would you investigate whether blank contact counts are associated with larger prediction errors? | With the model frozen, compare labeled error and sample sizes for originally blank versus observed counts. Preserve the missingness flag from before imputation. |

**Project check.** The output includes `observed_outcomes` = `[0, 1]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-error-analysis/solutions/15-5.md).

[Return to the lesson](05-error-analysis/README.md#error-analysis)

<a id="answer-15-6"></a>

## 15.6 · Model Selection and Comparison

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What is the first reference to inspect before selecting the trained model? | Inspect the baseline before accepting any trained predictor. The fixed final comparison favors the baseline on probability error. |
| Practice | One candidate has lower error and another has lower latency. When should their trade-off be specified? | Set the metric, latency constraint and selection rule before inspecting the final data. Then apply that rule to development evidence. |

**Project check.** The output includes `model_brier` = `0.215159`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-model-selection-and-comparison/solutions/15-6.md).

[Return to the lesson](06-model-selection-and-comparison/README.md#model-selection-and-comparison)

<a id="answer-15-6-1"></a>

## 15.6.1 · Selection Principles

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why keep repeated opportunities together during selection? | Separate candidate selection from the final assessment. Holding customers together guards against repeated events inflating the result. |
| Practice | Can a candidate chosen for best final-cohort score use that same score as its independent performance estimate? | No. The final cohort has become selection data. Obtain new untouched evaluation evidence for the selected candidate. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-model-selection-and-comparison/solutions/15-6-1.md).

[Return to the lesson](06-model-selection-and-comparison/01-selection-principles.md#selection-principles)

<a id="answer-15-6-2"></a>

## 15.6.2 · Statistical Comparison

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why resample by customer when comparing results? | Resample customers as pairs of calls when estimating variation. An interval from individual call draws ignores the paired design. |
| Practice | Both candidates score the same customers twice. What should stay together in a resampling comparison? | Keep paired candidate results together, and resample customer groups with their opportunities. Separate resampling would lose the pairing or within-customer dependence. |

**Project check.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-model-selection-and-comparison/solutions/15-6-2.md).

[Return to the lesson](06-model-selection-and-comparison/02-statistical-comparison.md#statistical-comparison)

<a id="answer-15-6-3"></a>

## 15.6.3 · Information Criteria (Statistical Models)

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can you derive an information criterion from a list of Brier scores alone? | Comparing information criteria requires a compatible likelihood and parameter count. The available Brier ranking answers another question. |
| Practice | What information does an information criterion need beyond a fitted model’s classification accuracy? | A suitable fitted likelihood and a complexity term, with the assumptions of the chosen criterion. Accuracy alone cannot supply either calculation. |

**Project check.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-model-selection-and-comparison/solutions/15-6-3.md).

[Return to the lesson](06-model-selection-and-comparison/03-information-criteria-statistical-models.md#information-criteria-statistical-models)

<a id="answer-15-6-4"></a>

## 15.6.4 · Compare Paired Results and Practical Effects

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which two effects should a paired score-and-policy comparison report? | The fitted model’s mean squared probability error exceeds the baseline’s by about 0.004221. Both policies contact everyone, so their contact decisions and final utility are identical. |
| Practice | For three illustrative calls, candidate loss minus baseline loss is −0.01, 0.02 and −0.04. What is the average paired change? | The sum is −0.03 and the average is −0.01. Evaluate its uncertainty and whether that improvement matters operationally. |

**Interpretation.** Compare both methods on the very same calls. The observed Brier difference and the zero difference in contact actions tell complementary stories.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-model-selection-and-comparison/solutions/15-6-4.md).

[Return to the lesson](06-model-selection-and-comparison/04-compare-paired-results-and-practical-effects.md#compare-paired-results-and-practical-effects)

<a id="answer-15-7"></a>

## 15.7 · Robustness and Reliability Testing

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How is a synthetic invalid request different from a wrong prediction? | Use deliberately malformed requests to check reliability separately from scoring clean held-out events. |
| Practice | Compare two robustness probes: six earlier contacts and a negative earlier-contact count. What behavior should each test? | Six is a valid, unfamiliar numerical input relative to fitting. The negative count violates the contract and should receive a validation error. |

**Project check.** The output includes `rejected` = `2`.

For the original practical quiz, compare your result with the [worked answer for the miniature](07-robustness-and-reliability-testing/solutions/15-7.md).

[Return to the lesson](07-robustness-and-reliability-testing/README.md#robustness-and-reliability-testing)

<a id="answer-15-8"></a>

## 15.8 · Offline vs. Online Evaluation

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What is missing when trying to infer intervention effects offline? | Offline data show outcomes for recorded opportunities. The effect of changing the contact policy requires additional evidence about treatment assignment. |
| Practice | Historical evaluation looks good. What additional question would a controlled deployment experiment answer? | It can estimate the effect of using the recommendation on actual decisions and outcomes under deployment conditions, subject to valid assignment and observation. |

**Project check.** The output includes `count1_phone` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](08-offline-vs-online-evaluation/solutions/15-8.md).

[Return to the lesson](08-offline-vs-online-evaluation/README.md#offline-vs-online-evaluation)

<a id="answer-15-8-1"></a>

## 15.8.1 · Check Which Outcomes You Can Observe

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why can an unfinished follow-up window not supply a confirmed negative? | An unfinished seven-day window cannot provide a confirmed negative. Inspect outcome availability before comparing a running policy with its history. |
| Practice | If only contacted customers receive follow-up, can precision among their recorded outcomes establish the benefit of contacting everyone? | No. Outcomes are selectively observed, and the alternative action is unobserved. Describe coverage and the assignment or study design needed for a causal comparison. |

**Project check.** The output includes `outcome_available_after_days` = `10`.

For the original practical quiz, compare your result with the [worked answer for the miniature](08-offline-vs-online-evaluation/solutions/15-8-1.md).

[Return to the lesson](08-offline-vs-online-evaluation/01-check-which-outcomes-you-can-observe.md#check-which-outcomes-you-can-observe)
