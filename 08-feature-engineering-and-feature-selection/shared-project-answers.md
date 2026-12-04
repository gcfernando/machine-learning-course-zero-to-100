# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-8"></a>

## 8 · Feature engineering and feature selection

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why does the model use three numbers when the form supplies two features? | The scaled count occupies one column and the two channel indicators occupy two more. |
| Practice | For one prior contact and planned email, list the model input names in saved order. Why does that order matter? | The standardized count comes first, followed by the email indicator and phone indicator. Each coefficient acts on a particular position. |

**Interpretation.** Build representations using facts available before contact and preserve their column order for deployment.

[Return to the lesson](README.md#feature-engineering-and-feature-selection)

<a id="answer-8-1"></a>

## 8.1 · Turn category names into model inputs

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Would assigning email=1 and phone=2 establish an ordering between channels? | Those numbers would be arbitrary names. The current representation gives the two channels separate indicators. |
| Practice | For the channels email and phone, why might the codes 0 and 1 mislead a model using numerical distance? | Those codes imply a numeric direction and spacing. Separate category indicators represent membership without inventing a ranking. |

**Interpretation.** Choose an encoding that matches the meaning of the category.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-categorical-encoding/solutions/8-1.md).

[Return to the lesson](01-categorical-encoding/README.md#turn-category-names-into-model-inputs)

<a id="answer-8-1-1"></a>

## 8.1.1 · Give an unordered category its own column

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What vector represents phone in the approved channel layout? | The order is email, phone, so phone becomes [0,1]. |
| Practice | Under the saved email, phone order, encode a phone call. Which entry would change for email? | Phone gives (0, 1) and email gives (1, 0). Both entries change because exactly one of these known categories applies. |

**Interpretation.** Use individual indicators for nominal names and record the training order.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-categorical-encoding/solutions/8-1-1.md).

[Return to the lesson](01-categorical-encoding/01-give-an-unordered-category-its-own-column.md#give-an-unordered-category-its-own-column)

<a id="answer-8-1-2"></a>

## 8.1.2 · Encode a true order explicitly

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does the order of channel names in the saved artifact imply priority? | No. It fixes column positions only. Neither phone nor email ranks above the other. |
| Practice | Could you justify the order phone < email from the subscription CSV? What sort of field would support ordinal encoding? | There is no declared order for these channels. A field such as a genuinely ordered service-priority tier could support ordinal encoding if the ordering were documented. |

**Interpretation.** Ordinal codes need a meaningful ordering documented before training.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-categorical-encoding/solutions/8-1-2.md).

[Return to the lesson](01-categorical-encoding/02-encode-a-true-order-explicitly.md#encode-a-true-order-explicitly)

<a id="answer-8-1-3"></a>

## 8.1.3 · Keep target information out of a row’s encoding

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why is a row’s own outcome unsuitable as part of its encoded channel average? | It passes future target information into the feature. Validation and incoming requests cannot reproduce that information. |
| Practice | An email opportunity has label 1. May its own outcome contribute to the target mean used as its training input? | Exclude that outcome from its encoded training value. Compute an out-of-fold estimate using other training groups, then fit a serving mapping on the permitted training data. |

**Interpretation.** Fit any target-based encoding from other training examples using folds that exclude the query customer.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-categorical-encoding/solutions/8-1-3.md).

[Return to the lesson](01-categorical-encoding/03-keep-target-information-out-of-a-row-s-encoding.md#keep-target-information-out-of-a-rows-encoding)

<a id="answer-8-1-4"></a>

## 8.1.4 · Control a growing category vocabulary

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What width does the approved channel vector have for an unseen channel? | It stays two columns. Both entries are zero and the response flags the unfamiliar value. |
| Practice | A new channel appears once during serving. Should the service append a new indicator column immediately? | Keep the saved feature width and order. The demo flags an unfamiliar channel. Adding a learned category requires a new fitted and evaluated pipeline. |

**Interpretation.** Plan for new or rare categories without expanding the serving matrix on sight.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-categorical-encoding/solutions/8-1-4.md).

[Return to the lesson](01-categorical-encoding/04-control-a-growing-category-vocabulary.md#control-a-growing-category-vocabulary)

<a id="answer-8-2"></a>

## 8.2 · Choose a scale in the fitting partition

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which quantities keep their original units after scaling the count? | The original records still express counts in contacts. The binary subscription target and the displayed probability retain their meanings. |
| Practice | Calculate the distance between counts 1 and 3 first in contacts and then as a share of the training range. | Calculate the distance between counts 1 and 3 first in contacts and then as a share of the training range. |

The original gap is 3 − 1 = 2 contacts. The min–max gap is 2/5 = 0.4.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-scaling-and-transformation/solutions/8-2.md).

[Return to the lesson](02-scaling-and-transformation/README.md#choose-a-scale-in-the-fitting-partition)

<a id="answer-8-2-1"></a>

## 8.2.1 · Test min-max scaling beyond its fitted endpoints

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can a valid count produce a scaled value greater than one? | The fitted maximum describes the training sample. The demo accepts a count of six and the min–max experiment places it at 6/5 = 1.2. |
| Practice | With the training endpoints held at 0 and 5, calculate the coordinates of probes 4 and 7, then repeat with clipping to [0, 1]. | With the training endpoints held at 0 and 5, calculate the coordinates of probes 4 and 7, then repeat with clipping to [0, 1]. |

The coordinates are 0.8 and 1.4. Clipping gives 0.8 and 1.0; seven would then have the same coordinate as five.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-scaling-and-transformation/solutions/8-2-1.md).

[Return to the lesson](02-scaling-and-transformation/01-test-min-max-scaling-beyond-its-fitted-endpoints.md#test-min-max-scaling-beyond-its-fitted-endpoints)

<a id="answer-8-2-2"></a>

## 8.2.2 · Reuse the training mean and spread

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What does the minus sign mean for the caller with one prior contact? | The sign puts the count below the training mean. A negative coordinate is valid even though the raw count cannot be negative. |
| Practice | Compute the score for three contacts and compare it with the score for one. | Compute the score for three contacts and compare it with the score for one. |

(3 − 2.625)/1.653595 ≈ 0.226779. One contact gives about −0.982708.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-scaling-and-transformation/solutions/8-2-2.md).

[Return to the lesson](02-scaling-and-transformation/02-reuse-the-training-mean-and-spread.md#reuse-the-training-mean-and-spread)

<a id="answer-8-2-3"></a>

## 8.2.3 · State the logarithm base and its domain

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why does a recorded zero work with log1p? | Adding one makes the logarithm’s input one when the count is zero. Its logarithm is zero. |
| Practice | Calculate the gap from zero to one and the gap from five to six using the displayed coordinates. | Calculate the gap from zero to one and the gap from five to six using the displayed coordinates. |

The first gap is about 0.693147. The second is ln(7) − ln(6) ≈ 0.154151.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-scaling-and-transformation/solutions/8-2-3.md).

[Return to the lesson](02-scaling-and-transformation/03-state-the-logarithm-base-and-its-domain.md#state-the-logarithm-base-and-its-domain)

<a id="answer-8-2-4"></a>

## 8.2.4 · Measure robust scaling with an explicit quartile rule

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why do counts one and five have equal magnitude on this ruler? | Each count is two contacts from the median of three, on opposite sides. The same IQR divides both distances. |
| Practice | Calculate the robust coordinate of a constructed count of six. | Calculate the robust coordinate of a constructed count of six. |

(6 − 3)/3 = 1. One here means one interquartile range above the median.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-scaling-and-transformation/solutions/8-2-4.md).

[Return to the lesson](02-scaling-and-transformation/04-measure-robust-scaling-with-an-explicit-quartile-rule.md#measure-robust-scaling-with-an-explicit-quartile-rule)

<a id="answer-8-2-5"></a>

## 8.2.5 · Fit a power transform inside training

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why is the final coordinate of zero contacts different from zero? | The power operation gives zero, then the fitted standardization centers and scales it using the transformed training distribution. |
| Practice | Use the executed table to find the difference between the coordinates for counts one and three. | Use the executed table to find the difference between the coordinates for counts one and three. |

0.252253 − (−0.969306) = 1.221559 in the transformed coordinate.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-scaling-and-transformation/solutions/8-2-5.md).

[Return to the lesson](02-scaling-and-transformation/05-fit-a-power-transform-inside-training.md#fit-a-power-transform-inside-training)

<a id="answer-8-2-6"></a>

## 8.2.6 · Inspect rank mapping and boundary behavior

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why do the fitted rank rule and min–max rule disagree on six contacts? | The empirical ranks stop at their highest reference value, while min–max extends the fitted linear ruler. |
| Practice | Compare both rules on counts five and six. Which mapping lets you distinguish them afterward? | Compare both rules on counts five and six. Which mapping lets you distinguish them afterward? |

Both give 1 at five. At six the rank coordinate stays 1 and the min–max coordinate becomes 1.2; the latter distinguishes the two.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-scaling-and-transformation/solutions/8-2-6.md).

[Return to the lesson](02-scaling-and-transformation/06-inspect-rank-mapping-and-boundary-behavior.md#inspect-rank-mapping-and-boundary-behavior)

<a id="answer-8-2-7"></a>

## 8.2.7 · Distinguish column scaling from row normalization

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why does changing the count change the email coordinate under row normalization? | All three entries share the same denominator. A larger count changes the length of the entire vector. |
| Practice | For a constructed email with three earlier contacts, calculate the first two coordinates. | For a constructed email with three earlier contacts, calculate the first two coordinates. |

The length is √10. The count becomes 3/√10 ≈ 0.948683 and the email indicator becomes 1/√10 ≈ 0.316228.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-scaling-and-transformation/solutions/8-2-7.md).

[Return to the lesson](02-scaling-and-transformation/07-distinguish-column-scaling-from-row-normalization.md#distinguish-column-scaling-from-row-normalization)

<a id="answer-8-3"></a>

## 8.3 · Build a feature that exists at prediction time

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why exclude a very predictive post-call duration? | It reveals information from after the decision. An offline score using it cannot be reproduced before the call. |
| Practice | Which derived input can be computed before contact: the square of prior_contacts or the eventual call duration per prior contact? | The square can be computed from the known count after the missing-value rule. An expression using eventual duration crosses the prediction-time boundary. |

**Interpretation.** Construct features only from records already available at prediction time.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-feature-construction/solutions/8-3.md).

[Return to the lesson](03-feature-construction/README.md#build-a-feature-that-exists-at-prediction-time)

<a id="answer-8-3-1"></a>

## 8.3.1 · Declare bin edges and boundary inclusion

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Under bins [0,3) and [3,6), which bin receives three contacts? | The second. Library defaults and serving rules must agree on endpoint inclusion. |
| Practice | Define count bins as [0,2) and [2,5]. Which contains the count 2? Would 6 fit either? | Two belongs to the second bin because its lower edge is inclusive. Six requires an explicit overflow policy. |

**Interpretation.** Define interval edges and tell the learner where an exact boundary value goes.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-feature-construction/solutions/8-3-1.md).

[Return to the lesson](03-feature-construction/01-declare-bin-edges-and-boundary-inclusion.md#declare-bin-edges-and-boundary-inclusion)

<a id="answer-8-3-2"></a>

## 8.3.2 · Inspect polynomial terms and interactions

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What does count multiplied by the email indicator represent? | It preserves the count for an email and becomes zero for phone. A model using that term needs a corresponding coefficient. |
| Practice | For count 3 with email indicator 1, compute the squared count and their interaction. What happens to the interaction for phone? | The square is 9 and the count-by-email interaction is 3 × 1 = 3. With email indicator 0 the interaction becomes zero. |

**Interpretation.** Interaction terms can express different slopes across channels at the cost of more fitted terms.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-feature-construction/solutions/8-3-2.md).

[Return to the lesson](03-feature-construction/02-inspect-polynomial-terms-and-interactions.md#inspect-polynomial-terms-and-interactions)

<a id="answer-8-3-3"></a>

## 8.3.3 · Give domain features units and a cutoff

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What would “previous contacts in seven days” require beyond the supplied count? | A dated contact history available as of prediction. The existing field alone does not establish that window. |
| Practice | Specify a feature called contacts in the previous seven days. What unit and cutoff must its definition include? | Count distinct eligible contacts in a declared seven-day interval ending strictly before the prediction instant. Preserve the timezone and boundary convention. |

**Interpretation.** Give a history-derived feature an explicit unit and cutoff.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-feature-construction/solutions/8-3-3.md).

[Return to the lesson](03-feature-construction/03-give-domain-features-units-and-a-cutoff.md#give-domain-features-units-and-a-cutoff)

<a id="answer-8-3-4"></a>

## 8.3.4 · Bound automated feature generation

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which attractive generated feature must be discarded even if it predicts well? | Any feature of eventual call duration or a future outcome. Generation does not make an unavailable input permissible. |
| Practice | An automated feature generator proposes averaging call_duration_seconds by customer. What would you inspect before allowing it? | Check which calls and arrival times contribute, whether they predate the current opportunity, and whether serving can reconstruct the value. The current call’s eventual duration must be excluded. |

**Interpretation.** Limit automated feature generation to permitted source tables and timestamps.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-feature-construction/solutions/8-3-4.md).

[Return to the lesson](03-feature-construction/04-bound-automated-feature-generation.md#bound-automated-feature-generation)

<a id="answer-8-3-5"></a>

## 8.3.5 · Check spline boundaries and historical windows

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why would a centered moving average be questionable at the moment of a call? | Its future half could contain information that has not yet arrived. |
| Practice | A rolling contact count includes the current opportunity itself. How would you change the window for a pre-contact prediction? | Use a window ending immediately before the prediction instant, with a stated left edge. Test an event exactly on each boundary. |

**Interpretation.** Fit spline knots on training values and compute historical windows using only earlier events.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-feature-construction/solutions/8-3-5.md).

[Return to the lesson](03-feature-construction/05-check-spline-boundaries-and-historical-windows.md#check-spline-boundaries-and-historical-windows)

<a id="answer-8-4"></a>

## 8.4 · Select a transformation for the task contract

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can a new transformation be installed only in the JavaScript form? | Doing so would disagree with direct API requests and training. A learned transform belongs with the model. |
| Practice | A transformation needs the future subscription flag to compute a new request. Can it be part of the serving pipeline? | No. A serving transform must use the request fields and saved training parameters. A later outcome can evaluate a prediction after it matures. |

**Interpretation.** Decide whether each operation changes a field’s meaning, type, availability or only its representation.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-choose-a-transformation/solutions/8-4.md).

[Return to the lesson](04-choose-a-transformation/README.md#select-a-transformation-for-the-task-contract)

<a id="answer-8-5"></a>

## 8.5 · Keep a feature only for a stated reason

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Would a smaller training loss alone justify keeping a feature? | It may reflect extra flexibility. Compare the candidate and baseline on common permitted development cases. |
| Practice | A feature scores highly during development but cannot be computed before the call. Should it survive selection? | Exclude it from the candidate serving model. Availability at the decision time is necessary even when a feature appears predictive. |

**Interpretation.** Specify how keeping a feature would improve the intended decision before running many searches.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-feature-selection/solutions/8-5.md).

[Return to the lesson](05-feature-selection/README.md#keep-a-feature-only-for-a-stated-reason)

<a id="answer-8-5-1"></a>

## 8.5.1 · Match a filter statistic to its inputs

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What makes a two-by-two count table useful for channel and subscription? | Both fields are categorical. The table exposes the marginal and joint counts behind an association measure. |
| Practice | Why would you avoid ranking channel names by their correlation with the target after arbitrarily numbering the channels? | Renumbering a nominal category can change the numerical correlation. Use a statistic suitable for categorical observations, within training data. |

**Interpretation.** Match a filter statistic to the input and target types and inspect the underlying counts.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-feature-selection/solutions/8-5-1.md).

[Return to the lesson](05-feature-selection/01-match-a-filter-statistic-to-its-inputs.md#match-a-filter-statistic-to-its-inputs)

<a id="answer-8-5-2"></a>

## 8.5.2 · Compare feature subsets within development

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What leaks if you rank features on all labels before cross-validation? | Validation labels influence the selected inputs. Recompute selection on each fold’s training portion. |
| Practice | Compare count-only and count-plus-channel candidates. What must stay fixed for a meaningful development comparison? | Use the same held-out calls, target definition and metric. Fit each candidate and its preprocessing only on the allowed training portion. |

**Interpretation.** Choose feature subsets within development data and include selection inside validation.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-feature-selection/solutions/8-5-2.md).

[Return to the lesson](05-feature-selection/02-compare-feature-subsets-within-development.md#compare-feature-subsets-within-development)

<a id="answer-8-5-3"></a>

## 8.5.3 · Inspect selection inside model fitting

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Is a coefficient that shrinks to zero proof a field is irrelevant to all customers? | No. It concerns a particular fitted representation, penalty and sample. |
| Practice | A selector saw outcomes from the entire CSV before cross-validation began. Where should it be moved? | Put the selector inside the fitted pipeline for each training fold. Validation rows then evaluate a feature set chosen without their outcomes. |

**Interpretation.** A model can select variables while fitting; the choice depends on penalty, data and representation.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-feature-selection/solutions/8-5-3.md).

[Return to the lesson](05-feature-selection/03-inspect-selection-inside-model-fitting.md#inspect-selection-inside-model-fitting)

<a id="answer-8-5-4"></a>

## 8.5.4 · Measure importance on a held-out development set

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What does shuffling the channel column actually test? | It measures how the chosen model’s metric changes under that perturbation. Implausible count/channel combinations can complicate interpretation. |
| Practice | To measure the importance of channel, where would you shuffle it and what quantity would you observe? | Shuffle channel values on held-out development rows while keeping the fitted pipeline fixed. Measure the change in the chosen metric, with repeats to assess variability. |

**Interpretation.** Measure permutation importance on held-out development rows while respecting dependencies.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-feature-selection/solutions/8-5-4.md).

[Return to the lesson](05-feature-selection/04-measure-importance-on-a-held-out-development-set.md#measure-importance-on-a-held-out-development-set)

<a id="answer-8-5-5"></a>

## 8.5.5 · Read a feature comparison with its units

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does one unit of standardized count equal one additional contact? | No. One standardized unit corresponds to one fitted standard deviation of about 1.65 contacts. |
| Practice | A coefficient is expressed per standardized count. May you describe it as a change per one raw contact? | Convert through the stored scale first and respect the model’s output scale. One standardized unit corresponds to one fitted standard deviation in raw counts. |

**Interpretation.** Interpret a coefficient with the units of its fitted input before comparing magnitudes.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-feature-selection/solutions/8-5-5.md).

[Return to the lesson](05-feature-selection/05-read-a-feature-comparison-with-its-units.md#read-a-feature-comparison-with-its-units)

<a id="answer-8-5-6"></a>

## 8.5.6 · Measure how a selected feature changes across folds

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why vary the customers included when checking selection stability? | A feature chosen only for one customer mix may not be a reliable design choice for a new cohort. |
| Practice | In an illustrative five-fold study, channel is selected in three folds. What does 3/5 tell you? | Its observed selection frequency is 60% under this procedure. The result signals instability to inspect. It does not by itself measure predictive value. |

**Interpretation.** Repeat feature selection across appropriate training folds to see whether choices are stable.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-feature-selection/solutions/8-5-6.md).

[Return to the lesson](05-feature-selection/06-measure-how-a-selected-feature-changes-across-folds.md#measure-how-a-selected-feature-changes-across-folds)

<a id="answer-8-6"></a>

## 8.6 · Reduce dimensions without using future outcomes

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Are the two channel indicators compressed without loss by dropping an arbitrary singular direction? | In the four-row example both singular values match. Their sizes supply no preferred direction for that choice. |
| Practice | If a projection is fitted using all future call inputs but no labels, is the final evaluation independent of future data? | The representation still used future input distributions. Fit the projection on training rows and apply the frozen mapping to later rows. |

**Interpretation.** Fit a projection inside the training boundary and save the projection if later inputs use it.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-dimensionality-reduction/solutions/8-6.md).

[Return to the lesson](06-dimensionality-reduction/README.md#reduce-dimensions-without-using-future-outcomes)

<a id="answer-8-7"></a>

## 8.7 · Keep preprocessing and prediction together

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What would two identical coefficient arrays fail to establish about two services? | One could use a different median, scale or category order and produce different scores. |
| Practice | A service loads fitted coefficients but estimates a fresh count mean from incoming traffic. What can change for the same caller? | The caller’s standardized count changes and may yield a different score with identical raw inputs. Persist and reuse the preprocessing together with the coefficients. |

**Interpretation.** Persist feature construction and scoring parameters together to prevent a mismatch at serving time.

For the original practical quiz, compare your result with the [worked answer for the miniature](07-pipelines/solutions/8-7.md).

[Return to the lesson](07-pipelines/README.md#keep-preprocessing-and-prediction-together)

<a id="answer-8-7-1"></a>

## 8.7.1 · Trace feature names, unknowns and schema at inference

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What would a third channel column do to the current estimator? | It would change the expected width. The frozen unknown-category path uses two zero indicators instead. |
| Practice | Send the constructed valid channel sms with one earlier contact. Which part of the representation stays fixed and which response field signals unfamiliarity? | Feature order and width stay fixed. Both known channel indicators are zero, and unknown_channel is true. The unfamiliar string does not trigger a new fit. |

**Interpretation.** Trace a named feature through validation, its saved encoded position and the response warning.

For the original practical quiz, compare your result with the [worked answer for the miniature](07-pipelines/solutions/8-7-1.md).

[Return to the lesson](07-pipelines/01-trace-feature-names-unknowns-and-schema-at-inference.md#trace-feature-names-unknowns-and-schema-at-inference)
