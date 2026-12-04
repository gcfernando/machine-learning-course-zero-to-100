# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-10"></a>

## 10 · Supervised learning

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How would you decide which call prediction rule to trust for a new customer? | A decision is due before the call. Compare rules on customers the rules have never seen. |
| Practice | Two email calls with one prior contact have opposite labels. What can supervised learning still estimate from inputs like these? | It can estimate a conditional chance of subscription across comparable opportunities. Identical inputs to a fixed model give the same prediction even when the eventual outcomes differ. |

**Project check.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

[Return to the lesson](README.md#supervised-learning)

<a id="answer-10-1"></a>

## 10.1 · Regression baseline

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Where does the constant seven-day probability come from? | The constant predictor learns only the training subscription rate. A complicated model must earn its place against that number. |
| Practice | For illustrative continuous targets 2, 4 and 6 minutes, what constant minimizes squared training error? | The mean is 4 minutes. This regression baseline predicts a duration. The shared app instead predicts a binary event probability. |

**Project check.** The output includes `model_brier` = `0.215159`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-baselines/solutions/10.1.md).

[Return to the lesson](01-baselines/README.md#regression-baseline)

<a id="answer-10-2"></a>

## 10.2 · A fitted line on measured inputs

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why would a straight-line prediction be awkward as a percentage? | A line can predict a numerical amount outside its observed range. For a yes-or-no outcome we need a probability between zero and one. |
| Practice | For a miniature fitted line predicting minutes as 2 + 0.5 × prior contacts, what does one more contact do? | It increases the estimate by 0.5 minute anywhere on this line. That constant slope is an assumption of this example. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-linear-models-for-regression/solutions/10.2.md).

[Return to the lesson](02-linear-models-for-regression/README.md#a-fitted-line-on-measured-inputs)

<a id="answer-10-2-1"></a>

## 10.2.1 · Fit linear regression with a stable solver

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What happens to the columns if you use both channel flags and a constant column? | For every familiar channel the email flag plus the phone flag equals the constant column. Those three columns are linearly dependent, so ordinary least squares cannot identify three independent coefficients from them. |
| Practice | An intercept and both email and phone indicators are included, and every fitting row uses exactly one channel. What linear dependence appears? | Email indicator plus phone indicator equals the intercept column of ones. Use an appropriate coding or a solver that handles rank deficiency before interpreting individual coefficients. |

**Interpretation.** Fitting a straight line to both channel indicators and an intercept creates redundant columns. A stable solver matters even on a tiny table.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-linear-models-for-regression/solutions/10.2.1.md).

[Return to the lesson](02-linear-models-for-regression/01-fit-linear-regression-with-a-stable-solver.md#fit-linear-regression-with-a-stable-solver)

<a id="answer-10-2-2"></a>

## 10.2.2 · Expand a polynomial feature inside the pipeline

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | When should you fit scaling for a count and its square? | Squaring prior contacts creates another feature. Learn its scaling inside each training fold before judging whether curved responses help. |
| Practice | For a probe with three prior contacts, write the raw degree-one and degree-two terms. Which can capture curvature? | They are 3 and 9. A learned coefficient on the squared term lets the slope vary with count. Build and fit the expansion inside the training pipeline. |

**Project check.** The output includes `standardized_one` = `-0.982708`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-linear-models-for-regression/solutions/10.2.2.md).

[Return to the lesson](02-linear-models-for-regression/02-expand-a-polynomial-feature-inside-the-pipeline.md#expand-a-polynomial-feature-inside-the-pipeline)

<a id="answer-10-2-3"></a>

## 10.2.3 · Shrink a coefficient using training-fold evidence

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How could you choose the strength of coefficient shrinkage without using the final calls? | Shrinkage trades a closer fit to the training customers for a less sensitive response to new ones. Compare its strength using training folds. |
| Practice | Two regularization settings shrink the count coefficient by different amounts. Which rows decide how much shrinkage to use? | Compare their held-out development errors using the same folds. The final cohort evaluates the chosen setting. |

**Project check.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-linear-models-for-regression/solutions/10.2.3.md).

[Return to the lesson](02-linear-models-for-regression/03-shrink-a-coefficient-using-training-fold-evidence.md#shrink-a-coefficient-using-training-fold-evidence)

<a id="answer-10-2-4"></a>

## 10.2.4 · Reduce sensitivity to one large residual

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What limits the size of a probability residual on these calls? | One very large numerical residual can move a fitted line. Here the binary target bounds a probability residual between minus one and one. |
| Practice | In a duration miniature one prediction misses by 10 minutes and another by 1. Compare their absolute and squared contributions. | Absolute losses are 10 and 1 minutes. Squared losses are 100 and 1 square minutes. The squared objective gives the larger miss much more influence. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-linear-models-for-regression/solutions/10.2.4.md).

[Return to the lesson](02-linear-models-for-regression/04-reduce-sensitivity-to-one-large-residual.md#reduce-sensitivity-to-one-large-residual)

<a id="answer-10-2-5"></a>

## 10.2.5 · Distinguish count responses from multiple outputs

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does a count among the inputs make count regression the right model? | Prior contacts is a count supplied as input. The output is one yes-or-no event, so it calls for a different loss than predicting several future counts. |
| Practice | Would predicting the number of future contacts require the same target as predicting both contact count and duration? | The first is one nonnegative count target. The second requires two target components with different meanings and units and an evaluation for each. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-linear-models-for-regression/solutions/10.2.5.md).

[Return to the lesson](02-linear-models-for-regression/05-distinguish-count-responses-from-multiple-outputs.md#distinguish-count-responses-from-multiple-outputs)

<a id="answer-10-2-6"></a>

## 10.2.6 · Return a transformed target to currency units

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Should you exponentiate the subscription probability for display? | A probability has no currency unit. The client multiplies by 100 for display and never exponentiates this response. |
| Practice | A cost model predicts log(1 + cost). If its predicted value is log(11), what currency amount should the display show? | Invert the transformation: exp(log(11)) − 1 = 10 currency units. Evaluate errors after inversion when the decision is in currency. |

**Project check.** The output includes `p` = `0.330067`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-linear-models-for-regression/solutions/10.2.6.md).

[Return to the lesson](02-linear-models-for-regression/06-return-a-transformed-target-to-currency-units.md#return-a-transformed-target-to-currency-units)

<a id="answer-10-2-7"></a>

## 10.2.7 · Combine occurrence and positive count size

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What measurement would a two-part purchase-size model still need? | The file records whether a subscription occurred. It supplies no positive purchase amount with which to fit the second part of a two-part model. |
| Practice | Suppose the chance of any future contact is 0.4 and the expected count when positive is 3. What is the overall expected count? | Multiply the occurrence probability by the conditional size: 0.4 × 3 = 1.2 contacts per opportunity. |

**Project check.** The output includes `share` = `0.5`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-linear-models-for-regression/solutions/10.2.7.md).

[Return to the lesson](02-linear-models-for-regression/07-combine-occurrence-and-positive-count-size.md#combine-occurrence-and-positive-count-size)

<a id="answer-10-3"></a>

## 10.3 · Predict an event before choosing an action

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can different subscription probabilities produce the same action? | Ask how likely the event is before asking what to do. Many distinct likelihoods in this project lead to the same contact decision. |
| Practice | Can a change in contact policy reverse a yes-or-no recommendation while leaving a subscription probability of 0.33 untouched? | Yes. A cutoff of 0.1 recommends contact and a cutoff of 0.5 skips it. The probability model itself need not change. |

**Project check.** The output includes `p` = `0.330067`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-linear-models-for-classification/solutions/10.3.md).

[Return to the lesson](03-linear-models-for-classification/README.md#predict-an-event-before-choosing-an-action)

<a id="answer-10-3-1"></a>

## 10.3.1 · Trace logistic probability and its cutoff

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which returned field can change when only the cutoff moves? | Move a cutoff while keeping the fitted probability fixed. The returned action can change before the percentage on the screen does. |
| Practice | For a miniature logistic score of zero, calculate its uncalibrated probability and compare it with a cutoff of 0.6. | The logistic function gives 1/(1+exp(0)) = 0.5. It falls below 0.6. A separate calibration step, if present, must precede applying the serving cutoff. |

**Project check.** The output includes `marked_for_contact` = `96`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-linear-models-for-classification/solutions/10.3.1.md).

[Return to the lesson](03-linear-models-for-classification/01-trace-logistic-probability-and-its-cutoff.md#trace-logistic-probability-and-its-cutoff)

<a id="answer-10-3-2"></a>

## 10.3.2 · Compare a margin score with a probability

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can a signed margin be displayed as a percentage directly? | A large signed margin means a point is farther from a decision boundary. Displaying a percentage requires a separately checked probability conversion. |
| Practice | An alternative model gives a call a margin of 2. Can the browser label that value “200% chance”? | No. A margin ranks or separates cases and has no percentage interpretation. A probability display requires an appropriate fitted probability mapping and evaluation. |

**Project check.** The output includes `p` = `0.330067`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-linear-models-for-classification/solutions/10.3.2.md).

[Return to the lesson](03-linear-models-for-classification/02-compare-a-margin-score-with-a-probability.md#compare-a-margin-score-with-a-probability)

<a id="answer-10-4"></a>

## 10.4 · Use stored examples as the prediction rule

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What must a nearest-neighbor method retain to score another call? | A nearest-neighbor method needs earlier examples when serving. Evaluate its probabilities before accepting the additional storage requirement. |
| Practice | A three-neighbor classifier retrieves training outcomes 1, 0 and 1 for a call. What is the uniformly weighted neighbor vote? | Two of three vote positive, with an observed neighbor fraction of 2/3. Its reliability depends on whether the distance and reference set are meaningful. |

**Project check.** Across 96 held-out predictions per candidate, logistic regression gave 0.210364, the shallow tree 0.215851, and the forest 0.207995.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-instance-based-learning/solutions/10.4.md).

[Return to the lesson](04-instance-based-learning/README.md#use-stored-examples-as-the-prediction-rule)

<a id="answer-10-4-1"></a>

## 10.4.1 · Inspect the nearest neighbors before trusting a prediction

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can the closest training call have exactly the same inputs and a different label? | Both email rows carry identical inputs and different outcomes. A zero-distance neighbor supplies evidence without guaranteeing its label. |
| Practice | Two nearest training calls have identical inputs and opposite outcomes. What should you inspect before trusting a one-neighbor decision? | Inspect ties, the tie-breaking rule and how the estimate changes when both neighbors are included. One stored neighbor hides their outcome disagreement. |

**Project check.** The output includes `observed_outcomes` = `[0, 1]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-instance-based-learning/solutions/10.4.1.md).

[Return to the lesson](04-instance-based-learning/01-inspect-the-nearest-neighbors-before-trusting-a-prediction.md#inspect-the-nearest-neighbors-before-trusting-a-prediction)

<a id="answer-10-5"></a>

## 10.5 · Use a probability model for the observed features

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which probability reverses the order of channel and outcome? | Separate the chance of subscription from the chance of observing a particular channel given subscription. |
| Practice | A probabilistic classifier compares how likely a caller’s features are under each outcome class. What other quantity enters the class comparison? | The prior probability of each class also matters. Combine class priors and feature likelihoods, then normalize when reporting probabilities. |

**Project check.** The output includes `positive_given_email` = `0.3125`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-probabilistic-models/solutions/10.5.md).

[Return to the lesson](05-probabilistic-models/README.md#use-a-probability-model-for-the-observed-features)

<a id="answer-10-5-1"></a>

## 10.5.1 · Inspect the conditional-independence assumption

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why inspect the combinations of channel and count when using naive Bayes? | In the training calls one prior contact occurs with email and never with phone. Treating count and channel as independent within classes needs evidence. |
| Practice | If the exact contact count is copied into a second feature, what concern arises for a naive Bayes model? | The two copies remain dependent even within an outcome class. Treating them as independent can count the same evidence twice. |

**Project check.** The output includes `count1_phone` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-probabilistic-models/solutions/10.5.1.md).

[Return to the lesson](05-probabilistic-models/01-inspect-the-conditional-independence-assumption.md#inspect-the-conditional-independence-assumption)

<a id="answer-10-5-2"></a>

## 10.5.2 · Compare a shared covariance with separate class covariance

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why might directly inverting a covariance matrix of the two flags fail? | The email and phone indicators always add to one on familiar channels. This dependence can make a covariance matrix singular. |
| Practice | Two outcome classes have different spreads in a pair of numerical features. What changes if each class estimates its own covariance? | Class-specific covariances can give a quadratic boundary and require more parameters. A shared covariance pools evidence and imposes a more constrained boundary. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-probabilistic-models/solutions/10.5.2.md).

[Return to the lesson](05-probabilistic-models/02-compare-a-shared-covariance-with-separate-class-covariance.md#compare-a-shared-covariance-with-separate-class-covariance)

<a id="answer-10-6"></a>

## 10.6 · Fit a margin on a scaled feature

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why scale counts before interpreting the margin? | Distance to a separating boundary depends on feature units. Preserve the training scale before interpreting any margin. |
| Practice | Why can changing a count from individual contacts to hundreds of contacts affect a margin model with a fixed penalty? | It changes feature scale, distances and the effective coefficient penalty. Fit scaling inside each training fold when comparing margin candidates. |

**Project check.** The output includes `standardized_one` = `-0.982708`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-support-vector-machines-svm/solutions/10.6.md).

[Return to the lesson](06-support-vector-machines-svm/README.md#fit-a-margin-on-a-scaled-feature)

<a id="answer-10-7"></a>

## 10.7 · Read a root split and its leaves

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What determines a shallow classification tree's probability for a new call? | Follow each split from the root using the request’s features. In this unweighted classification tree the training class fraction in the reached leaf determines its probability. Check that estimate using customers held out of fitting. |
| Practice | An illustrative tree asks whether prior contacts are at most two. Which leaf receives a count of exactly two? What must happen first for a blank? | Two follows the at-most-two branch. Apply the declared missing-value rule before comparing a missing input with the threshold. |

**Interpretation.** A shallow tree splits the training calls and assigns one probability per leaf. Read its held-out error against the logistic rule.

For the original practical quiz, compare your result with the [worked answer for the miniature](07-decision-trees/solutions/10.7.md).

[Return to the lesson](07-decision-trees/README.md#read-a-root-split-and-its-leaves)

<a id="answer-10-8"></a>

## 10.8 · Choose whether labels can occur together

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Do two events per customer make this a multilabel task? | One subscription flag per event needs a single binary prediction. Two calls by one customer do not make a multilabel target. |
| Practice | Could subscription and a complaint both occur for one opportunity? How would that change the target representation? | They can co-occur. Use separately defined binary targets for a multilabel task. A single mutually exclusive class would discard their possible combination. |

**Project check.** The output includes `visible_labels` = `48`.

For the original practical quiz, compare your result with the [worked answer for the miniature](08-multi-class-and-multi-label-strategies/solutions/10.8.md).

[Return to the lesson](08-multi-class-and-multi-label-strategies/README.md#choose-whether-labels-can-occur-together)

<a id="answer-10-8-1"></a>

## 10.8.1 · Declare the shape and cost of structured answers

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What contract changes if one scalar answer becomes several answers? | Adding a vector of responses would require a definition for each entry and changes to both the response and its display. |
| Practice | A new service returns two probabilities instead of one. What must its response contract and evaluation specify? | Name and order both outcomes, define each observation window, and state how each error matters. A client expecting one subscription probability needs a versioned contract. |

**Project check.** The output includes `rejected` = `2`.

For the original practical quiz, compare your result with the [worked answer for the miniature](08-multi-class-and-multi-label-strategies/solutions/10.8.1.md).

[Return to the lesson](08-multi-class-and-multi-label-strategies/01-declare-the-shape-and-cost-of-structured-answers.md#declare-the-shape-and-cost-of-structured-answers)

<a id="answer-10-9"></a>

## 10.9 · Choose from evidence and constraints

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which comparisons matter if two methods recommend exactly the same actions? | Use held-out probability error and the actual decision costs together. Equal contact decisions can hide different probability accuracy. |
| Practice | Two candidate classifiers tie on development probability error but one exceeds the browser latency budget. What evidence should determine the choice? | Check latency under the same load and hardware, then apply the predeclared performance and latency criteria. Reserve final outcomes for the selected candidate. |

**Project check.** The output includes `model_brier` = `0.215159`.

For the original practical quiz, compare your result with the [worked answer for the miniature](09-algorithm-selection-guide/solutions/10.9.md).

[Return to the lesson](09-algorithm-selection-guide/README.md#choose-from-evidence-and-constraints)
