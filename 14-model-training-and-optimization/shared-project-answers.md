# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-14"></a>

## 14 · Model training and optimization

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What quantity would one numerical training step try to reduce? | Training begins with deciding what counts as an error. Squared probability error lets you check a small update with pencil and paper. |
| Practice | For a positive outcome, does moving a guessed probability from 0.25 to 0.5 increase or decrease squared error? | It decreases from (1 − 0.25)² = 0.5625 to (1 − 0.5)² = 0.25. An individual improvement still needs checking across other calls. |

**Project check.** The output includes `after` = `0.265625`.

[Return to the lesson](README.md#model-training-and-optimization)

<a id="answer-14-1"></a>

## 14.1 · Choose what an error costs

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which causes more squared error at a guess of 0.25, a zero or a one? | An outcome of one. At a guess of 0.25 it gives (0.25 − 1)² = 0.5625, whereas zero gives 0.0625. |
| Practice | Which objective directly reflects a large cost for a missed subscriber: an unweighted error count or an explicitly cost-weighted decision loss? | The cost-weighted loss can express the stated asymmetry. Specify the costs and distinguish action loss from probability accuracy. |

**Interpretation.** Predicting one quarter on a subscribed call gives a much larger squared error than predicting it on a non-subscribed call.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-loss-functions/solutions/14.1.md).

[Return to the lesson](01-loss-functions/README.md#choose-what-an-error-costs)

<a id="answer-14-1-1"></a>

## 14.1.1 · Compare regression losses on the same residuals

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What changes when you square a large residual instead of taking its absolute value? | Absolute and squared errors weigh a large mistake differently. Name the quantity and its unit before borrowing a regression loss. |
| Practice | For illustrative residuals of 1 and 3 minutes, find mean absolute error and mean squared error. | MAE is (1 + 3)/2 = 2 minutes. MSE is (1² + 3²)/2 = 5 square minutes. The larger miss has greater relative weight in MSE. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-loss-functions/solutions/14.1.1.md).

[Return to the lesson](01-loss-functions/01-compare-regression-losses-on-the-same-residuals.md#compare-regression-losses-on-the-same-residuals)

<a id="answer-14-1-2"></a>

## 14.1.2 · Read a probability loss before thresholding

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why evaluate a probability before applying its cutoff? | The probability can be wrong even if the cutoff happens to produce the desired action. Score it before applying the cutoff. |
| Practice | A positive call receives probability 0.8. What is its Brier contribution before applying a contact threshold? | (1 − 0.8)² = 0.04. Thresholding first would discard how close the probability was to the observed outcome. |

**Project check.** The output includes `p` = `0.330067`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-loss-functions/solutions/14.1.2.md).

[Return to the lesson](01-loss-functions/02-read-a-probability-loss-before-thresholding.md#read-a-probability-loss-before-thresholding)

<a id="answer-14-1-3"></a>

## 14.1.3 · Keep ranking and distance objectives distinct

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can the model rank the two identical email requests differently? | Ranking asks which call should come first. Two identical requests tie even if their observed outcomes differ. |
| Practice | Two scoring rules produce the same ordering of customers but very different numerical probabilities. Which kind of loss can distinguish them? | A probability-sensitive loss such as squared probability error can distinguish them. A purely rank-based criterion may give both the same result. |

**Project check.** The output includes `observed_outcomes` = `[0, 1]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-loss-functions/solutions/14.1.3.md).

[Return to the lesson](01-loss-functions/03-keep-ranking-and-distance-objectives-distinct.md#keep-ranking-and-distance-objectives-distinct)

<a id="answer-14-2"></a>

## 14.2 · Take a step using the objective slope

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which direction does a negative loss slope suggest for the next update? | Move upward. Subtracting a negative slope multiplied by a positive step size adds to the current guess. Here 0.25 − 0.25 × (−0.5) = 0.375. |
| Practice | For a miniature weight of 2, slope 3 and learning rate 0.1, what is one gradient-descent update? | Subtract rate times slope: 2 − 0.1 × 3 = 1.7. Recompute the slope at the new weight for the next step. |

**Interpretation.** A slope tells which small change locally lowers error. Trace the initial guess through one update on the four known answers.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-optimization-algorithms/solutions/14.2.md).

[Return to the lesson](02-optimization-algorithms/README.md#take-a-step-using-the-objective-slope)

<a id="answer-14-2-1"></a>

## 14.2.1 · Compare full and sequential gradients

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why can sequential updates differ from a full-batch update? | Full-batch and sequential updates read the same four labels but use different intermediate predictions. Record the order before comparing them. |
| Practice | Why can two sequential single-call updates differ from one update using the average gradient of those calls? | The second sequential gradient is evaluated at a changed parameter. The batch gradient uses one common starting parameter. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-optimization-algorithms/solutions/14.2.1.md).

[Return to the lesson](02-optimization-algorithms/01-compare-full-and-sequential-gradients.md#compare-full-and-sequential-gradients)

<a id="answer-14-2-2"></a>

## 14.2.2 · Track a remembered gradient

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What extra state does a remembered gradient introduce? | Keeping a running gradient can change the next step from the same starting probability. Include that memory in any training checkpoint. |
| Practice | If the previous velocity is 2, its retention factor is 0.5 and the current gradient is 1, find the new velocity under v = 0.5v_old + g. | It is 0.5 × 2 + 1 = 2. State the convention before using this velocity to update the parameter. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-optimization-algorithms/solutions/14.2.2.md).

[Return to the lesson](02-optimization-algorithms/02-track-a-remembered-gradient.md#track-a-remembered-gradient)

<a id="answer-14-2-3"></a>

## 14.2.3 · Declare the learning-rate schedule

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What unit does a learning-rate schedule need? | The step size scales the slope. A schedule needs a stated unit such as updates or epochs before two runs can be compared. |
| Practice | A learning rate starts at 0.2 and halves after each epoch. What rate is used in the third epoch? | The first three rates are 0.2, 0.1 and 0.05. Saving the scheduler position matters when resuming. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-optimization-algorithms/solutions/14.2.3.md).

[Return to the lesson](02-optimization-algorithms/03-declare-the-learning-rate-schedule.md#declare-the-learning-rate-schedule)

<a id="answer-14-2-4"></a>

## 14.2.4 · Check finite values and clip a gradient deliberately

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What would you inspect before clipping a gradient? | Clipping changes the proposed update. Inspect the unclipped value and check that all arithmetic is finite before trusting the correction. |
| Practice | A scalar gradient of −8 is clipped to magnitude 2. What value enters the update, and what would you log? | Use −2, preserving the direction. Log the original magnitude and clipping frequency so persistent instability remains visible. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-optimization-algorithms/solutions/14.2.4.md).

[Return to the lesson](02-optimization-algorithms/04-check-finite-values-and-clip-a-gradient-deliberately.md#check-finite-values-and-clip-a-gradient-deliberately)

<a id="answer-14-3"></a>

## 14.3 · Choose which complexity you constrain

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can tree depth limit model complexity? | A shallow tree limits how finely the training calls can be divided. Evaluate the limit using customers omitted from fitting. |
| Practice | Would limiting a tree’s depth and penalizing the size of logistic coefficients constrain the same property? | Both control complexity, but one limits decision-tree structure and the other constrains weight magnitudes. Tune each on its own training/development procedure. |

**Project check.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-regularization-techniques/solutions/14.3.md).

[Return to the lesson](03-regularization-techniques/README.md#choose-which-complexity-you-constrain)

<a id="answer-14-3-1"></a>

## 14.3.1 · Compare coupled and decoupled adaptive decay

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why record which adaptive decay rule a training run used? | Shrinking a parameter directly and adding a penalty to a gradient can produce different updates under adaptive scaling. Log the chosen rule. |
| Practice | Does adding a weight penalty to an adaptively scaled gradient always equal multiplying the weight by a fixed shrinkage factor? | No. Adaptive scaling can change the penalty’s effective size. State whether decay is coupled to the gradient or applied separately. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-regularization-techniques/solutions/14.3.1.md).

[Return to the lesson](03-regularization-techniques/01-compare-coupled-and-decoupled-adaptive-decay.md#compare-coupled-and-decoupled-adaptive-decay)

<a id="answer-14-3-2"></a>

## 14.3.2 · Save a checkpoint using development performance

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which customers should select a checkpoint? | A checkpoint is selected using development evidence. Looking at final-cohort loss after each update turns it into selection data. |
| Practice | Training loss improves through epoch 8 but held-out loss is lowest at epoch 5. Which checkpoint follows a predeclared minimum-validation-loss policy? | Save epoch 5, including preprocessing and model state. Use fresh final data for the final estimate. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-regularization-techniques/solutions/14.3.2.md).

[Return to the lesson](03-regularization-techniques/02-save-a-checkpoint-using-development-performance.md#save-a-checkpoint-using-development-performance)

<a id="answer-14-3-3"></a>

## 14.3.3 · Constrain a tree before comparing errors

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can you measure whether restricting a tree helped? | A depth-two tree can separate only a limited set of call patterns. Compare its out-of-fold Brier score with another restricted candidate. |
| Practice | Two trees fit the same calls. One allows unlimited depth and one permits two levels. Which result would help choose between them? | Compare their errors on the same held-out development customers. Training accuracy alone can favor memorization by the deeper tree. |

**Project check.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-regularization-techniques/solutions/14.3.3.md).

[Return to the lesson](03-regularization-techniques/03-constrain-a-tree-before-comparing-errors.md#constrain-a-tree-before-comparing-errors)

<a id="answer-14-4"></a>

## 14.4 · Count the comparisons in a search budget

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How many fits do nine candidates and three folds require? | Nine candidates times three held-out folds require 27 fits, each including its own learned preprocessing. |
| Practice | Three learning rates and four penalty values are evaluated across three folds. How many candidate fits does that require? | 3 × 4 × 3 = 36 fits, before any final refit. |

**Interpretation.** Nine candidates each receive the same three customer-group folds. Count the resulting 27 fits before budgeting another search.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-hyperparameter-optimization/solutions/14.4.md).

[Return to the lesson](04-hyperparameter-optimization/README.md#count-the-comparisons-in-a-search-budget)

<a id="answer-14-4-1"></a>

## 14.4.1 · Choose a candidate under a fixed metric

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | When should you choose the candidate-selection metric? | Choose the metric before viewing the candidate table. Lower Brier scores reward probabilities nearer to the observed outcomes. |
| Practice | A search declares lower Brier score better. Two development scores are 0.20 and 0.22. Which candidate wins under that rule? | Choose the candidate with 0.20, subject to any predeclared constraints. Evaluate the frozen choice on the final cohort. |

**Project check.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-hyperparameter-optimization/solutions/14.4.1.md).

[Return to the lesson](04-hyperparameter-optimization/01-choose-a-candidate-under-a-fixed-metric.md#choose-a-candidate-under-a-fixed-metric)

<a id="answer-14-4-2"></a>

## 14.4.2 · Sample a scale and preserve the final test

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why should a random search leave the final cohort sealed? | Sample settings inside the earliest cohort. A large search over final outcomes compromises the fixed test even when the code is automated. |
| Practice | Why might you sample learning rates across powers of ten rather than uniformly between zero and one? | Multiplicative changes can matter over several orders of magnitude. Use development data for the search and reserve the final cohort. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-hyperparameter-optimization/solutions/14.4.2.md).

[Return to the lesson](04-hyperparameter-optimization/02-sample-a-scale-and-preserve-the-final-test.md#sample-a-scale-and-preserve-the-final-test)

<a id="answer-14-4-3"></a>

## 14.4.3 · Audit an automated selection result

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What evidence would you request before approving an automated winner? | Trace an automated winner back to the exact folds, input transformations and objective. The training-cohort winner has no automatic release authority. |
| Practice | An automated search reports a winner without its fold IDs or preprocessing settings. What is missing for a credible replay? | Record the candidates, split identities, fitting boundaries, metric, seeds and selected settings. Without them the reported comparison cannot be independently reproduced. |

**Project check.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-hyperparameter-optimization/solutions/14.4.3.md).

[Return to the lesson](04-hyperparameter-optimization/03-audit-an-automated-selection-result.md#audit-an-automated-selection-result)

<a id="answer-14-5"></a>

## 14.5 · Compare training progress with development behavior

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which comparison can reveal problems despite falling training loss? | Falling training error alone says little about later customers. Compare held-out error against the constant subscription rate. |
| Practice | Training loss keeps falling while held-out loss rises for several epochs. What decision would a predeclared early-stopping rule make? | Stop after its specified patience and restore the best held-out checkpoint. The final cohort stays out of that decision. |

**Project check.** The output includes `model_brier` = `0.215159`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-training-workflow-and-diagnostics/solutions/14.5.md).

[Return to the lesson](05-training-workflow-and-diagnostics/README.md#compare-training-progress-with-development-behavior)

<a id="answer-14-5-1"></a>

## 14.5.1 · Check a gradient and its update before tuning

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How do the sign of a slope and a checked numerical update help debug training? | A negative slope at the initial guess calls for an upward step. Compare the direction and the numerical change before tuning parameters. |
| Practice | For loss w² at w = 2, compare the analytic slope with a small centered numerical difference. | The analytic slope is 2w = 4. The centered difference of (2+h)² and (2−h)² divided by 2h is also 4 in exact arithmetic. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-training-workflow-and-diagnostics/solutions/14.5.1.md).

[Return to the lesson](05-training-workflow-and-diagnostics/01-check-a-gradient-and-its-update-before-tuning.md#check-a-gradient-and-its-update-before-tuning)
