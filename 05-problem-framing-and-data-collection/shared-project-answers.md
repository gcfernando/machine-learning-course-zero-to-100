# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-5"></a>

## 5 · Problem framing and data collection

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What is one row in the project? | One opportunity to contact a customer at a particular time. A customer can have several such rows. |
| Practice | A table includes call duration and the result of the call. Which question makes both unusable as input at serving time? | The app asks for a prediction before the contact starts. Neither eventual duration nor eventual subscription is known then. |

**Interpretation.** Frame a question around an identifiable event before collecting explanatory fields.

[Return to the lesson](README.md#problem-framing-and-data-collection)

<a id="answer-5-1"></a>

## 5.1 · Define the decision before fitting a model

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does “contact” mean that a subscription was observed? | It means the model’s estimate reached the stored cutoff. A later observation supplies the target. |
| Practice | Who uses the pre-call estimate, what can they do with it, and by when must it arrive? | An operator can decide whether to contact a customer. The estimate must arrive before contact, when only the earlier-contact count and planned channel are available. |

**Interpretation.** Separate the decision to make contact from the uncertainty about a future subscription.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-problem-definition/solutions/5.1.md).

[Return to the lesson](01-problem-definition/README.md#define-the-decision-before-fitting-a-model)

<a id="answer-5-1-1"></a>

## 5.1.1 · Understand the use case and its baseline

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Where does the constant probability come from? | Only the first 96 calls supply its 28 positives. Future outcomes may evaluate this baseline but cannot set it. |
| Practice | Propose a baseline that can score a new call with no customer details and explain how you would fit it. | Use the fraction of subscriptions in the training cohort. It gives the same probability for every request and offers a reproducible baseline. |

**Interpretation.** Ask whether a constant rate or existing rule already meets the stated need before adding an estimator.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-problem-definition/solutions/5.1.1.md).

[Return to the lesson](01-problem-definition/01-understand-the-use-case-and-its-baseline.md#understand-the-use-case-and-its-baseline)

<a id="answer-5-1-2"></a>

## 5.1.2 · Choose a task, target and observation unit

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can we collapse both email events into one customer row without changing the task? | No. One person has two opportunities and two different outcomes. A per-person target needs its own definition. |
| Practice | Two rows share a customer ID and have different call IDs. How many prediction opportunities do they represent? | Two. The observation unit is the opportunity, with its own inputs and seven-day target. The customer ID matters when splitting the records. |

**Interpretation.** Fix the prediction unit before counting labels or splitting examples.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-problem-definition/solutions/5.1.2.md).

[Return to the lesson](01-problem-definition/02-choose-a-task-target-and-observation-unit.md#choose-a-task-target-and-observation-unit)

<a id="answer-5-1-3"></a>

## 5.1.3 · Connect model errors to decision costs

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why can two models with different probability errors earn identical utility? | They can make identical threshold decisions. In the final cohort both policies contact every opportunity. |
| Practice | Under illustrative costs of two units per unwanted contact and five per missed positive, what do three unwanted contacts and one missed positive cost? | Three times two plus one times five equals eleven cost units. Counting the four errors without their costs answers a different question. |

**Interpretation.** Describe each action/outcome combination in units meaningful to the decision maker.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-problem-definition/solutions/5.1.3.md).

[Return to the lesson](01-problem-definition/03-connect-model-errors-to-decision-costs.md#connect-model-errors-to-decision-costs)

<a id="answer-5-1-4"></a>

## 5.1.4 · Make constraints measurable

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can the count constraint be exercised without changing observations? | Send a constructed negative count directly to the backend and check the validation response. Leave the CSV intact. |
| Practice | Turn “the browser should be fast” into a constraint another learner could test. | For example, require 95% of responses within 200 milliseconds at a declared request rate. Specify the timing start and end. These are illustrative acceptance criteria, not measured demo performance. |

**Interpretation.** Turn a constraint into a measurable boundary, such as a permitted integer range or maximum request delay.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-problem-definition/solutions/5.1.4.md).

[Return to the lesson](01-problem-definition/04-make-constraints-measurable.md#make-constraints-measurable)

<a id="answer-5-1-5"></a>

## 5.1.5 · Draw the prediction and label timeline

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | On which day can the evaluator use the January 1 event’s label? | January 11. The seven-day outcome window and ten-day delivery delay are distinct. |
| Practice | Place a January 1 prediction, the end of its seven-day window and a January 11 label release on a timeline. | Predict on January 1. The seven-day window ends January 8. The recorded label is usable for evaluation on January 11, after both earlier events. |

**Interpretation.** Give prediction, end of the observation window and label availability their own timestamps.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-problem-definition/solutions/5.1.5.md).

[Return to the lesson](01-problem-definition/05-draw-the-prediction-and-label-timeline.md#draw-the-prediction-and-label-timeline)

<a id="answer-5-2"></a>

## 5.2 · Collect data for a declared observation

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can 388 records describe only 384 usable calls? | Two repeat already recorded events, and two have invalid input. Each source row receives an audit disposition. |
| Practice | Two customers both have one earlier contact and email as their channel. What would let you keep their opportunities distinct? | Use the event identifier. Equal feature values give the same input vector but do not establish that the events are duplicates. |

**Interpretation.** Reconcile collected source rows with accepted events before discussing the size of the dataset.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-data-collection/solutions/5.2.md).

[Return to the lesson](02-data-collection/README.md#collect-data-for-a-declared-observation)

<a id="answer-5-2-1"></a>

## 5.2.1 · Identify source formats and acquisition limits

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How does an empty CSV count travel in JSON? | It becomes the literal null. Sending an empty string would break the numeric request contract. |
| Practice | A supplier changes from CSV rows to a JSON response containing a list of opportunities. Which invariant should you check after parsing? | Each source opportunity should still yield one row with the same event ID, field meanings, units and missing-value semantics. |

**Interpretation.** Different formats can encode the same fact differently. Map the source fields to a typed request explicitly.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-data-collection/solutions/5.2.1.md).

[Return to the lesson](02-data-collection/01-identify-source-formats-and-acquisition-limits.md#identify-source-formats-and-acquisition-limits)

<a id="answer-5-2-2"></a>

## 5.2.2 · Keep version, metadata and lineage

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which version should accompany a screenshot of a result? | Record the returned model version and the exact input. Add the source-data fingerprint when reproducing training. |
| Practice | Two CSV files have the same name but different bytes. What should the training record retain to identify the input? | Record the data version, source and a content fingerprint. A filename alone cannot identify the exact bytes used for fitting. |

**Interpretation.** Track provenance at both ends: the generator and raw data on one side, saved numerical parameters and version on the other.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-data-collection/solutions/5.2.2.md).

[Return to the lesson](02-data-collection/02-keep-version-metadata-and-lineage.md#keep-version-metadata-and-lineage)

<a id="answer-5-2-3"></a>

## 5.2.3 · Write annotation rules before collecting labels

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | May a pending subscription outcome be annotated as no? | Only a completed observation window with an available label can establish no. Missing evidence is a separate state. |
| Practice | Two annotators disagree whether a subscription after the window counts. What should happen before using that label? | Apply a written rule defining the window, resolve the disagreement, and record the rule version and reason. Otherwise identical cases can receive inconsistent labels. |

**Interpretation.** Before labeling, define yes, no and the conditions under which an answer is still unknown.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-data-collection/solutions/5.2.3.md).

[Return to the lesson](02-data-collection/03-write-annotation-rules-before-collecting-labels.md#write-annotation-rules-before-collecting-labels)

<a id="answer-5-2-4"></a>

## 5.2.4 · Audit quality beyond missing cells

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which defective record would a blank-cell check overlook? | A negative prior-contact count is nonblank yet invalid. The intake rules quarantine it. |
| Practice | A contact count is −1 and a second count is blank. Which problems would a simple null-count report miss? | It would count the blank but miss the invalid negative number. Check allowed types and ranges separately from missingness. |

**Interpretation.** Test ranges, identifiers, times and repeat events in addition to counting missing cells.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-data-collection/solutions/5.2.4.md).

[Return to the lesson](02-data-collection/04-audit-quality-beyond-missing-cells.md#audit-quality-beyond-missing-cells)

<a id="answer-5-2-5"></a>

## 5.2.5 · Minimize data and control its use

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why retain customer ID offline but omit it from the form? | It supports grouping and audit. The saved prediction uses only count and channel. |
| Practice | Does the browser need to send the customer’s identity to reproduce the current model prediction? | No. Its two inputs are the earlier count and planned channel. Omitting identity reduces the information sent while preserving this scoring contract. |

**Interpretation.** Collect only fields with an explicit use and keep audit identifiers out of the model payload.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-data-collection/solutions/5.2.5.md).

[Return to the lesson](02-data-collection/05-minimize-data-and-control-its-use.md#minimize-data-and-control-its-use)

<a id="answer-5-2-6"></a>

## 5.2.6 · Build a dataset as it existed at prediction time

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How many training labels were available by January 8? | Zero under the specified ten-day delay, although the completed CSV now contains historical answers. |
| Practice | A corrected count for a January 1 call arrives January 3. May a replay of the original January 1 decision use the correction? | Use the version available at the original decision time. Keep the later correction and its arrival time separately for investigation. |

**Interpretation.** Reconstruct the table as it was knowable at a historical cutoff before deriving features.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-data-collection/solutions/5.2.6.md).

[Return to the lesson](02-data-collection/06-build-a-dataset-as-it-existed-at-prediction-time.md#build-a-dataset-as-it-existed-at-prediction-time)

<a id="answer-5-2-7"></a>

## 5.2.7 · Audit label validity and acquisition coverage

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | If only first opportunities are labeled in the masking exercise, which population is unseen? | Second opportunities have no visible labels. Accuracy on the visible subset alone cannot establish performance on them. |
| Practice | A zero outcome was actually an unobserved follow-up. How would you record it for training? | Treat it as unavailable or unresolved and document the reason. A confirmed zero and a missing outcome convey different evidence. |

**Interpretation.** Track which examples received a usable label and why. Different coverage can distort comparisons.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-data-collection/solutions/5.2.7.md).

[Return to the lesson](02-data-collection/07-audit-label-validity-and-acquisition-coverage.md#audit-label-validity-and-acquisition-coverage)

<a id="answer-5-2-8"></a>

## 5.2.8 · Join tables while keeping one row per order

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What could go wrong if two calls were joined to two outcomes by customer alone? | Each call could match both outcomes, producing four rows from two events. Match on the unique call ID. |
| Practice | Joining one call to two matching customer-history rows produces two training rows. What rule would prevent that multiplication? | Select the single eligible history record as of decision time, or flag an ambiguous join. Check that the output retains one row per call ID. |

**Interpretation.** Check join cardinality using the event key and compare row counts before and after the join.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-data-collection/solutions/5.2.8.md).

[Return to the lesson](02-data-collection/08-join-tables-while-keeping-one-row-per-order.md#join-tables-while-keeping-one-row-per-order)
