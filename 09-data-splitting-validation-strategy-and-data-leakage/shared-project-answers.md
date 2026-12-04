# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-9"></a>

## 9 · Split data for the question you will answer

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why are four groups used in the project? | They separately teach the model, calibrate its scores, choose an action cutoff and check the final frozen procedure. |
| Practice | Design a split for predicting calls from later customers when each customer has two rows. | Keep a customer’s opportunities together, order cohorts by decision time, and ensure the training labels matured before the later predictions being simulated. |

**Interpretation.** Match the split to the intended deployment claim and reserve final outcomes until choices are frozen.

[Return to the lesson](README.md#split-data-for-the-question-you-will-answer)

<a id="answer-9-1"></a>

## 9.1 · Give every split a declared job

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can the calibration group select the final-test winner after observing final error? | That would reuse final evidence for selection. A revised candidate needs new independent evaluation. |
| Practice | Which cohort sets the contact cutoff, and which evaluates that frozen cutoff? | The policy cohort selects the threshold. The later final cohort evaluates it without changing the threshold. |

**Interpretation.** Write the role of each partition before any fitting or error inspection.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-purpose-of-splits/solutions/9.1.md).

[Return to the lesson](01-purpose-of-splits/README.md#give-every-split-a-declared-job)

<a id="answer-9-2"></a>

## 9.2 · Create a holdout from the intended population

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why is random call-level splitting risky when assessing new customers? | The same customer’s other opportunity could be in training. Keep their calls together. |
| Practice | Why might a random holdout of individual opportunities overstate performance on new customers? | The same customer may appear on both sides. A group-disjoint holdout matches the claim about unseen customers. |

**Interpretation.** Choose the unit that must be unseen in deployment before drawing a holdout.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-hold-out/solutions/9.2.md).

[Return to the lesson](02-hold-out/README.md#create-a-holdout-from-the-intended-population)

<a id="answer-9-2-1"></a>

## 9.2.1 · Choose split sizes for evidence precision

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Do 96 calls provide 96 independent customer histories? | There are 48 customers with two calls each. Precision depends on that grouping and on how rare the outcome is. |
| Practice | With 96 final opportunities, how much does one newly correct prediction change accuracy? | One out of 96 is about 1.04 percentage points. Repeated opportunities from the same customer also matter when interpreting uncertainty. |

**Interpretation.** Size an evaluation set for the precision of the claimed metric and its important subgroups.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-hold-out/solutions/9.2.1.md).

[Return to the lesson](02-hold-out/01-choose-split-sizes-for-evidence-precision.md#choose-split-sizes-for-evidence-precision)

<a id="answer-9-2-2"></a>

## 9.2.2 · Stratify when class proportions matter

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | May a later customer be moved into training just to equalize positive rates? | That would change the future-cohort claim. Preserve chronology and report actual class counts. |
| Practice | A split preserves the subscription rate but shares customer IDs between fitting and testing. What problem remains? | Stratification balances outcome proportions. It does not enforce customer independence or chronology. |

**Interpretation.** Stratification can balance class proportions if it is compatible with time and entity constraints.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-hold-out/solutions/9.2.2.md).

[Return to the lesson](02-hold-out/02-stratify-when-class-proportions-matter.md#stratify-when-class-proportions-matter)

<a id="answer-9-3"></a>

## 9.3 · Rotate development folds while preserving the contract

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which rows can estimate preprocessing in any of the three folds? | Only that fold’s fitting rows. The example creates and fits a fresh complete pipeline each time. |
| Practice | With three equal validation groups covering 48 training customers, how many customers are held out per round? | Sixteen. Each customer’s two opportunities stay together and should enter validation exactly once across the three rounds. |

**Interpretation.** Generate out-of-fold predictions to compare candidate families within development.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-cross-validation/solutions/9.3.md).

[Return to the lesson](03-cross-validation/README.md#rotate-development-folds-while-preserving-the-contract)

<a id="answer-9-3-1"></a>

## 9.3.1 · Compare standard cross-validation schemes

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What question do the three grouped folds answer here? | They compare performance on unseen customers within the first cohort. They do not measure future-time performance. |
| Practice | For randomly ordered independent rows and a rare binary outcome, what advantage could stratified folds offer over ordinary folds? | They help retain both classes in each validation group. For the shared calls, customer grouping and time constraints still need explicit handling. |

**Interpretation.** Choose ordinary, stratified, grouped or time-based folds according to what would constitute a genuinely new case.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-cross-validation/solutions/9.3.1.md).

[Return to the lesson](03-cross-validation/01-compare-standard-cross-validation-schemes.md#compare-standard-cross-validation-schemes)

<a id="answer-9-3-2"></a>

## 9.3.2 · Respect group and time structure

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which observed dates verify that the earliest group’s labels had arrived before calibration began? | January 27 is its latest label date, before the next group’s first prediction on February 5. |
| Practice | A training opportunity predates the validation period but its outcome arrives afterward. Is it eligible as labeled training data at the simulated cutoff? | No. Both the opportunity and the released training answer must be available by the fitting cutoff. |

**Interpretation.** Respect both customer boundaries and label availability when constructing evaluation groups.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-cross-validation/solutions/9.3.2.md).

[Return to the lesson](03-cross-validation/02-respect-group-and-time-structure.md#respect-group-and-time-structure)

<a id="answer-9-3-3"></a>

## 9.3.3 · Keep candidate selection inside nested validation

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Is the lowest of the nine displayed development scores an unbiased final score for the selected method? | Selection favors favorable variation. Use an outer evaluation or a separately reserved later test. |
| Practice | In nested validation, may an outer held-out customer decide which regularization strength is used? | No. Choose the strength in the inner training comparison. The outer customer contributes only to evaluation of the selection process. |

**Interpretation.** Nested validation separates choosing a candidate from estimating the quality of that choice.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-cross-validation/solutions/9.3.3.md).

[Return to the lesson](03-cross-validation/03-keep-candidate-selection-inside-nested-validation.md#keep-candidate-selection-inside-nested-validation)

<a id="answer-9-3-4"></a>

## 9.3.4 · Choose the partition for your deployment claim

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What is new in the final cohort of the deployed exercise? | Its customers are disjoint and its events occur later. The within-training candidate folds make a narrower claim. |
| Practice | Which split supports the stronger claim about future unseen customers: random rows or later disjoint customer groups? | Later disjoint groups match both novelty and time. Check that all earlier training outcomes were available at the simulated decision boundary. |

**Interpretation.** State whether an evaluation estimates generalization across time, people, or both.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-cross-validation/solutions/9.3.4.md).

[Return to the lesson](03-cross-validation/04-choose-the-partition-for-your-deployment-claim.md#choose-the-partition-for-your-deployment-claim)

<a id="answer-9-3-5"></a>

## 9.3.5 · Distinguish future existing and new customers

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Would recognizing a returning customer demonstrate performance on new customers? | No. Define the intended population before choosing the grouping rule. |
| Practice | For two January opportunities from one customer, what question does holding out only the second opportunity address? | It can represent a later event for an already-known customer if all historical inputs and labels were available in time. It does not test a new customer. |

**Interpretation.** A future opportunity for a known customer and a first opportunity for a new customer are different targets for evaluation.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-cross-validation/solutions/9.3.5.md).

[Return to the lesson](03-cross-validation/05-distinguish-future-existing-and-new-customers.md#distinguish-future-existing-and-new-customers)

<a id="answer-9-3-6"></a>

## 9.3.6 · Weight evaluation for the intended population

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why do equal customer weights match equal call weights in this particular training fixture? | Each customer has exactly two events. That equivalence fails if call counts differ across people. |
| Practice | One customer contributes ten scored calls and another contributes one. How could you give each customer equal influence in evaluation? | Average loss within each customer, then average the two customer means. Averaging all eleven calls equally would weight the first customer ten times as heavily. |

**Interpretation.** Match per-call or per-person weighting to the population the reported number describes.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-cross-validation/solutions/9.3.6.md).

[Return to the lesson](03-cross-validation/06-weight-evaluation-for-the-intended-population.md#weight-evaluation-for-the-intended-population)

<a id="answer-9-4"></a>

## 9.4 · Recognize an unfair look at the answer

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which field could yield a deceptively perfect retrospective rule? | Eventual duration is generated directly from the outcome. It is unavailable before contact. |
| Practice | A feature predicts the training labels perfectly. Which question about its provenance would you ask before trusting it? | Ask whether its exact value was available at prediction time and how it was generated. A later outcome-derived field can produce spurious perfection. |

**Interpretation.** Check when each field was observable, including information encoded indirectly in data preparation.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-data-leakage/solutions/9.4.md).

[Return to the lesson](04-data-leakage/README.md#recognize-an-unfair-look-at-the-answer)

<a id="answer-9-4-1"></a>

## 9.4.1 · Trace leakage through data and identities

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why remove a replay before assigning observations to groups? | Copies across a boundary can expose the same event on both sides and give it double weight. |
| Practice | What two distinct checks catch leakage from a repeated customer and from eventual call duration? | Check group overlap by customer ID across splits. Separately audit each feature’s availability and lineage before the opportunity. |

**Interpretation.** Trace leakage through IDs, duplicate records and joins as well as through individual columns.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-data-leakage/solutions/9.4.1.md).

[Return to the lesson](04-data-leakage/01-trace-leakage-through-data-and-identities.md#trace-leakage-through-data-and-identities)

<a id="answer-9-4-2"></a>

## 9.4.2 · Fit every learned transformation on training only

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What would a median calculated from the final cohort reveal during model training? | It exposes the future cohort’s feature distribution and changes how blanks are filled. |
| Practice | If the final cohort changes tomorrow, should the training median stored in today’s model change? | No. Its value depends only on the training cohort. Recomputing it with the revised final rows would leak evaluation information. |

**Interpretation.** Learn every statistical transformation using training data alone and apply it unchanged to held-out inputs.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-data-leakage/solutions/9.4.2.md).

[Return to the lesson](04-data-leakage/02-fit-every-learned-transformation-on-training-only.md#fit-every-learned-transformation-on-training-only)

<a id="answer-9-4-3"></a>

## 9.4.3 · Reserve calibration, policy and final cohorts

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which step chooses the 0.1 threshold? | The third cohort supplies outcomes for the declared utility comparison after calibration. |
| Practice | Why separate the calls used to calibrate probabilities from those used to set a decision threshold? | Probability adjustment and action selection are two fitted choices. Separate cohorts limit reuse of the same outcomes and leave the final cohort untouched. |

**Interpretation.** Reserve separate data for probability calibration, decision policy and final evaluation.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-data-leakage/solutions/9.4.3.md).

[Return to the lesson](04-data-leakage/03-reserve-calibration-policy-and-final-cohorts.md#reserve-calibration-policy-and-final-cohorts)

<a id="answer-9-5"></a>

## 9.5 · Evaluate the distribution you intend to serve

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can similar overall error hide a shift in which channel dominates? | Yes. Report channel denominators and errors alongside the aggregate before claiming transfer. |
| Practice | A new deployment channel accounts for half of incoming requests but was absent during fitting. What additional evaluation would you need? | Collect representative labeled opportunities from the new channel and report its coverage and error separately. The historical pooled metric does not establish performance there. |

**Interpretation.** Evaluate on the mixture of people and opportunities you actually intend to serve.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-distribution/solutions/9.5.md).

[Return to the lesson](05-distribution/README.md#evaluate-the-distribution-you-intend-to-serve)
