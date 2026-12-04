# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-12"></a>

## 12 · Unsupervised learning

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which questions remain answerable if you cover the subscription column? | Ask what patterns remain when the subscription column is hidden. Explore those patterns before interpreting any group as a customer segment. |
| Practice | Hide all subscription outcomes. Which question can the remaining counts and channels answer: who will subscribe, or which observed inputs resemble one another? | They can support a similarity analysis. Without labels, cluster membership alone cannot establish subscription accuracy. |

**Project check.** The output includes `shape` = `[4, 2]`.

[Return to the lesson](README.md#unsupervised-learning)

<a id="answer-12-1"></a>

## 12.1 · Look for groups without outcome labels

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What might clustering four channel vectors recover? | The four calls occupy only two channel positions; grouping those points can recover channel without saying anything about subscription. |
| Practice | Two opportunities share count 1 and channel email but have opposite outcomes. Should their distinct outcomes force separate input-only clusters? | An input-only method cannot distinguish these identical vectors. Outcomes can be inspected afterward to understand the limits of the grouping. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-clustering/solutions/12-1.md).

[Return to the lesson](01-clustering/README.md#look-for-groups-without-outcome-labels)

<a id="answer-12-1-1"></a>

## 12.1.1 · Trace a K-Means assignment and center update

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How could rescaling count change its nearest center? | Compute distances after fixing the feature scale. Moving the count axis changes the nearest center even when no customer changes. |
| Practice | For illustrative count centers 1 and 5, assign count 2 by absolute distance. If its cluster contains counts 1 and 2, update the center. | The distances are 1 and 3. Assign the count to the first center and update that center to (1 + 2)/2 = 1.5. |

**Project check.** The output includes `standardized_one` = `-0.982708`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-clustering/solutions/12-1-1.md).

[Return to the lesson](01-clustering/01-trace-a-k-means-assignment-and-center-update.md#trace-a-k-means-assignment-and-center-update)

<a id="answer-12-1-2"></a>

## 12.1.2 · Inspect how a hierarchy joins nearby groups

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why are some early hierarchy joins tied? | A hierarchy of the four channel vectors joins identical rows first. Ties within a channel leave multiple equally valid early joins. |
| Practice | For counts 0, 1 and 5, which pair would agglomerative clustering merge first using ordinary distance? | Zero and one are closest. The linkage rule then determines how to measure the merged group’s distance to five. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-clustering/solutions/12-1-2.md).

[Return to the lesson](01-clustering/02-inspect-how-a-hierarchy-joins-nearby-groups.md#inspect-how-a-hierarchy-joins-nearby-groups)

<a id="answer-12-1-3"></a>

## 12.1.3 · Keep density noise distinct from a new-data decision

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does a training noise label define what to do with a new channel? | An unseen channel needs an explicit serving policy. A density algorithm's noise label on training data alone supplies none. |
| Practice | A training call receives a density-clustering noise label. Does that define how a new browser request must be assigned? | No. A training noise designation belongs to that fitted sample and rule. New-point assignment needs an explicit procedure and validation. |

**Project check.** The output includes `vectors` = `{"email": [1, 0], "phone": [0, 1], "post": [0, 0]}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-clustering/solutions/12-1-3.md).

[Return to the lesson](01-clustering/03-keep-density-noise-distinct-from-a-new-data-decision.md#keep-density-noise-distinct-from-a-new-data-decision)

<a id="answer-12-1-4"></a>

## 12.1.4 · Read soft assignments from a mixture

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What event does a mixture membership probability describe? | A mixture component probability describes membership in a fitted group. Its denominator differs from the subscription probability in the browser. |
| Practice | A fitted two-component mixture assigns an opportunity weights 0.7 and 0.3. Are those two possible subscription probabilities? | They are membership probabilities for the mixture components. Neither component is automatically a subscription outcome. |

**Project check.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-clustering/solutions/12-1-4.md).

[Return to the lesson](01-clustering/04-read-soft-assignments-from-a-mixture.md#read-soft-assignments-from-a-mixture)

<a id="answer-12-1-5"></a>

## 12.1.5 · Choose a clustering geometry before interpreting it

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which trade-off defines the distance between two call records? | Choose whether two additional contacts should outweigh a change of channel before interpreting distance-based groups. |
| Practice | You increase the weight of the channel mismatch in a distance function. Which call pairs can move farther apart? | Pairs using different channels. Pairs with the same channel keep that component zero. The choice changes the meaning of proximity and can alter the clusters. |

**Project check.** The output includes `standardized_one` = `-0.982708`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-clustering/solutions/12-1-5.md).

[Return to the lesson](01-clustering/05-choose-a-clustering-geometry-before-interpreting-it.md#choose-a-clustering-geometry-before-interpreting-it)

<a id="answer-12-1-6"></a>

## 12.1.6 · Measure separation and agreement without confusing them

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can two well-separated clusters both contain subscribers and non-subscribers? | Good separation between channels can coexist with both channels containing subscriptions and non-subscriptions. Compare the two questions separately. |
| Practice | A clustering has clear geometric separation but both groups contain subscribers and nonsubscribers. Which claim is justified? | The groups may be separated in the chosen representation. Separation alone does not establish agreement with outcomes or usefulness for predicting them. |

**Project check.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-clustering/solutions/12-1-6.md).

[Return to the lesson](01-clustering/06-measure-separation-and-agreement-without-confusing-them.md#measure-separation-and-agreement-without-confusing-them)

<a id="answer-12-1-7"></a>

## 12.1.7 · Hand-trace a responsibility and inspect stability

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What should happen to identical inputs under a fixed mixture? | Duplicated indicator vectors give identical responsibilities under a fixed mixture. Refit on a resample to explore assignment stability. |
| Practice | Two mixture components give equal feature likelihood for a call but have weights 0.8 and 0.2. What responsibilities result? | After normalization the responsibilities are 0.8 and 0.2. Repeat the fit across reasonable starts to see whether the component interpretation is stable. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-clustering/solutions/12-1-7.md).

[Return to the lesson](01-clustering/07-hand-trace-a-responsibility-and-inspect-stability.md#hand-trace-a-responsibility-and-inspect-stability)

<a id="answer-12-2"></a>

## 12.2 · Separate compression from grouping

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can four rows be compressed without establishing the number of segments? | Encoding four rows as two repeated patterns compresses their descriptions. It leaves the number of customer segments undecided. |
| Practice | Does representing the call inputs with two coordinates instead of three also assign a cluster label? | No. Compression yields a representation. Assigning a cluster requires a separate grouping rule. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-dimensionality-reduction/solutions/12-2.md).

[Return to the lesson](02-dimensionality-reduction/README.md#separate-compression-from-grouping)

<a id="answer-12-2-1"></a>

## 12.2.1 · Inspect a fitted linear decomposition

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What should you inspect before interpreting a principal direction? | Two indicator columns suffice for the four rows. Check rank and centering before interpreting a fitted principal direction. |
| Practice | A fitted direction places most weight on contact count. When projecting tomorrow’s callers, which center and direction should be used? | Use the training center and fitted direction. Re-estimating either on the incoming batch would change the coordinate system. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-dimensionality-reduction/solutions/12-2-1.md).

[Return to the lesson](02-dimensionality-reduction/01-inspect-a-fitted-linear-decomposition.md#inspect-a-fitted-linear-decomposition)

<a id="answer-12-2-2"></a>

## 12.2.2 · Treat a neighborhood embedding as a visualization

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What would a neighborhood plot need to handle a new request? | A two-dimensional plot of neighbors describes local relationships. A new customer needs a defined out-of-sample transformation to use it online. |
| Practice | Two points appear far apart in a two-dimensional neighborhood embedding. May you use that screen distance as a calibrated measure of dissimilarity? | No. Inspect neighborhood preservation, scaling, seed sensitivity and the original features. Such a display can distort global distances. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-dimensionality-reduction/solutions/12-2-2.md).

[Return to the lesson](02-dimensionality-reduction/02-treat-a-neighborhood-embedding-as-a-visualization.md#treat-a-neighborhood-embedding-as-a-visualization)

<a id="answer-12-2-3"></a>

## 12.2.3 · Train a small reconstruction network

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can a good reconstruction score certify a good subscription prediction? | A reconstruction network could reproduce channel indicators accurately while learning nothing about the later subscription. |
| Practice | An autoencoder reproduces the count accurately and loses the channel. What would an overall average reconstruction error conceal? | Per-feature errors can differ. Inspect the channel reconstruction separately and ask whether losing that information harms the intended use. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-dimensionality-reduction/solutions/12-2-3.md).

[Return to the lesson](02-dimensionality-reduction/03-train-a-small-reconstruction-network.md#train-a-small-reconstruction-network)

<a id="answer-12-2-4"></a>

## 12.2.4 · Identify the labels used by discriminant analysis

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why does discriminant analysis need the training labels? | Discriminant analysis needs class labels when fitting a projection. Hiding those labels changes which methods are feasible. |
| Practice | Could a discriminant projection that was fitted using subscription labels qualify as an entirely unsupervised representation? | No. Those labels influence the directions. Fit the projection inside training folds like any supervised transform. |

**Project check.** The output includes `visible_labels` = `48`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-dimensionality-reduction/solutions/12-2-4.md).

[Return to the lesson](02-dimensionality-reduction/04-identify-the-labels-used-by-discriminant-analysis.md#identify-the-labels-used-by-discriminant-analysis)

<a id="answer-12-2-5"></a>

## 12.2.5 · Compare a random projection with a fitted variance direction

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which projection depends on observed training variance? | A fixed random direction can be chosen without fitting. A variance-maximizing direction must be learned from the training customers alone. |
| Practice | What must be persisted for a random projection versus a principal-component projection of call features? | Keep the realized random mapping for the first. Keep fitted centering and component directions for the second. Both need the original feature order. |

**Project check.** The output includes `standardized_one` = `-0.982708`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-dimensionality-reduction/solutions/12-2-5.md).

[Return to the lesson](02-dimensionality-reduction/05-compare-a-random-projection-with-a-fitted-variance-direction.md#compare-a-random-projection-with-a-fitted-variance-direction)

<a id="answer-12-3"></a>

## 12.3 · Investigate an unusual observation before acting

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which unusual records should be accepted and which rejected? | Examine why a record looks unusual. A missing count is allowed, whereas a negative count violates the event contract. |
| Practice | A detector flags an email opportunity with six earlier contacts. Name one action you can take without assuming it is erroneous. | Inspect the source history, compare nearby training cases and record the reason for the alert. Keep the measurement unless evidence supports a correction. |

**Project check.** The output includes `disposition` = `{"accepted": 384, "duplicate": 2, "quarantine": 2}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-anomaly-detection/solutions/12-3.md).

[Return to the lesson](03-anomaly-detection/README.md#investigate-an-unusual-observation-before-acting)

<a id="answer-12-3-1"></a>

## 12.3.1 · Use a covariance-aware distance with its assumptions

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What makes a covariance-adjusted direction redundant here? | A covariance-adjusted distance needs estimable variation in each retained direction. Two complementary channel indicators are redundant. |
| Practice | Why would two correlated measurements affect a covariance-aware anomaly distance differently from independent scaled distances? | A covariance-aware distance discounts variation along common directions and emphasizes departures across them. Estimate the covariance on representative training data and handle singularity. |

**Project check.** The output includes `standardized_one` = `-0.982708`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-anomaly-detection/solutions/12-3-1.md).

[Return to the lesson](03-anomaly-detection/01-use-a-covariance-aware-distance-with-its-assumptions.md#use-a-covariance-aware-distance-with-its-assumptions)

<a id="answer-12-3-2"></a>

## 12.3.2 · Compare anomaly models under a novelty contract

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What does the unknown-category warning establish? | A previously unobserved category is a novelty for the encoder. Whether it warrants an alert requires a separate criterion. |
| Practice | When testing a novelty detector, should the candidate call be used to fit the boundary before it is scored? | Fit on the approved reference cohort, freeze the detector, then score the candidate. Including the candidate changes the boundary being tested. |

**Project check.** The output includes `vectors` = `{"email": [1, 0], "phone": [0, 1], "post": [0, 0]}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-anomaly-detection/solutions/12-3-2.md).

[Return to the lesson](03-anomaly-detection/02-compare-anomaly-models-under-a-novelty-contract.md#compare-anomaly-models-under-a-novelty-contract)

<a id="answer-12-3-3"></a>

## 12.3.3 · Report alert precision with its denominator

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What denominator do you need to measure alert precision? | A queue of flagged records needs confirmed outcomes and an explicit denominator. Counting flags alone cannot measure alert precision. |
| Practice | Suppose a reviewer checks ten flagged calls and confirms three as anomalous. What is alert precision, and what remains unknown? | Precision among reviewed alerts is 3/10 = 30%. Anomalies missed among unflagged calls are still unknown. |

**Project check.** The output includes `marked_for_contact` = `96`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-anomaly-detection/solutions/12-3-3.md).

[Return to the lesson](03-anomaly-detection/03-report-alert-precision-with-its-denominator.md#report-alert-precision-with-its-denominator)

<a id="answer-12-3-4"></a>

## 12.3.4 · Compare novelty alerts under a fixed queue budget

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How does a fixed queue budget differ from marking all calls above a threshold? | At a fixed queue capacity, order candidates and document ties. The demo threshold marks all 96 final calls and supplies no queue limit. |
| Practice | Two detectors flag 12 and 50 calls but reviewers can inspect only ten. How would you make their comparison useful? | Apply the same ten-review budget to each, using a defined ranking and tie policy. Compare confirmed findings under that common budget. |

**Project check.** The output includes `marked_for_contact` = `96`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-anomaly-detection/solutions/12-3-4.md).

[Return to the lesson](03-anomaly-detection/04-compare-novelty-alerts-under-a-fixed-queue-budget.md#compare-novelty-alerts-under-a-fixed-queue-budget)

<a id="answer-12-4"></a>

## 12.4 · Compute support, confidence and lift from baskets

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How would you distinguish the joint frequency of email and subscription from the conditional frequency? | Fifteen email subscriptions support a joint event. Divide by the correct population before calling the result support, confidence or lift. |
| Practice | In a basket miniature, 4 of 10 baskets contain A, 3 contain B, and 2 contain both. Find confidence for A → B and lift. | Confidence is 2/4 = 0.5. B occurs in 3/10, so lift is 0.5/0.3 ≈ 1.67. Co-occurrence does not establish causation. |

**Project check.** The output includes `positive_given_email` = `0.3125`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-association-rules/solutions/12-4.md).

[Return to the lesson](04-association-rules/README.md#compute-support-confidence-and-lift-from-baskets)

<a id="answer-12-5"></a>

## 12.5 · Fit a density and keep its units

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why do density heights need units? | A density on a contact axis changes its numerical height if the axis is rescaled. A probability over a region remains interpretable. |
| Practice | A continuous density curve for a duration has height 0.2 per minute. Is that a 20% probability of exactly that duration? | No. Probability comes from the area over an interval. Density height carries inverse-duration units. |

**Project check.** The output includes `standardized_one` = `-0.982708`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-density-estimation/solutions/12-5.md).

[Return to the lesson](05-density-estimation/README.md#fit-a-density-and-keep-its-units)

<a id="answer-12-6"></a>

## 12.6 · Select the unsupervised task before the algorithm

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | When would you choose counting over a geometric clustering method? | Use occurrence counts for frequent combinations, distances for geometry and delayed labels for prediction. The table supports different questions. |
| Practice | Match three aims to a task: compress a feature vector, find similar callers, and flag an unfamiliar request. | Use dimensionality reduction for compression, clustering or similarity search for grouping, and novelty detection for unfamiliar inputs. Each needs its own evaluation. |

**Project check.** The output includes `count1_phone` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-algorithm-summary/solutions/12-6.md).

[Return to the lesson](06-algorithm-summary/README.md#select-the-unsupervised-task-before-the-algorithm)
