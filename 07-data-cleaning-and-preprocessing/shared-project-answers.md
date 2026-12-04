# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-7"></a>

## 7 · Data cleaning and preprocessing

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which cleaning action depends on training statistics? | Filling a permitted blank count uses the training median. Rejecting a negative count uses a fixed domain rule. |
| Practice | An incoming file contains a replay, a blank count and a negative count. Which can still reach preprocessing? | Keep one copy of the replayed event. Accept a genuinely unknown count and apply the fitted missing-value rule. Quarantine the negative count with its reason. |

**Interpretation.** Handle each defect according to the field contract before learning any replacement from data.

[Return to the lesson](README.md#data-cleaning-and-preprocessing)

<a id="answer-7-1"></a>

## 7.1 · Was the shelf empty or unmeasured?

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What does a blank mean in the first phone record? | The earlier count is unknown. A stored zero would say someone observed no earlier contacts. |
| Practice | Compare the first call’s blank count with a constructed count of zero. What assertion would catch a mistaken conversion? | Before preprocessing, assert that the first is missing and the second is the integer 0. Equality at that stage would hide the difference between unknown and observed. |

**Interpretation.** Distinguish a missing measurement from a known zero before aggregating contact history.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-handling-missing-values/solutions/7-1.md).

[Return to the lesson](01-handling-missing-values/README.md#was-the-shelf-empty-or-unmeasured)

<a id="answer-7-1-1"></a>

## 7.1.1 · Which tokens carry missing information?

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Is the word “unknown” automatically a numeric missing marker? | Only the declared empty count maps to missing in this CSV. Undeclared text needs validation before conversion. |
| Practice | A supplier proposes sending the text “unknown” for a missing count. What must be agreed before parsing it? | The input contract must explicitly name accepted missing tokens. Otherwise flag the unexpected text. The JSON prediction contract represents a missing count with null. |

**Interpretation.** Declare exactly which source tokens mean missing in each column.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-handling-missing-values/solutions/7-1-1.md).

[Return to the lesson](01-handling-missing-values/01-identifying-missing-values.md#which-tokens-carry-missing-information)

<a id="answer-7-1-2"></a>

## 7.1.2 · Why might values be absent?

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why are counts absent for some synthetic customers? | The generator leaves every thirteenth customer index blank. The pattern is systematic across that customer’s calls. |
| Practice | All eight blank training counts were found after a change of logging system. Would that alone prove why each count was missing? | It suggests a mechanism worth investigating. Compare timing and channels with logging records. A pattern in observed rows alone cannot establish the cause of each blank. |

**Interpretation.** Examine the generator or collection process before attributing missingness to chance.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-handling-missing-values/solutions/7-1-2.md).

[Return to the lesson](01-handling-missing-values/02-understanding-missingness-mechanisms.md#why-might-values-be-absent)

<a id="answer-7-1-3"></a>

## 7.1.3 · Choose a rule you can reuse tomorrow

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which number should the backend substitute for a blank count? | The approved training median of 3. Computing a median from incoming requests would change the feature definition over time. |
| Practice | Tomorrow’s request has a missing count. Which value should the service use, and where should it get that value? | Use the median 3 stored in the approved training artifact. Recomputing a median from tomorrow’s traffic would change the fitted rule. |

**Interpretation.** Fit one replacement on the training partition and reuse it during evaluation and serving.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-handling-missing-values/solutions/7-1-3.md).

[Return to the lesson](01-handling-missing-values/03-handling-strategies.md#choose-a-rule-you-can-reuse-tomorrow)

<a id="answer-7-1-3-1"></a>

## 7.1.3.1 · Count what complete-case deletion removes

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How many training calls would a complete-count filter retain? | It retains 88 of 96. Check which customers the eight discarded calls represent before treating the remaining group as representative. |
| Practice | If you dropped every blank training count, how many of the 96 opportunities would remain? What else should you check? | Removing eight leaves 88. Compare the retained and removed opportunities by channel, customer and available outcomes before treating the retained set as representative. |

**Interpretation.** Count complete and incomplete records and compare who would disappear under deletion.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-handling-missing-values/solutions/7-1-3-1.md).

[Return to the lesson](01-handling-missing-values/03-handling-strategies.md#count-what-complete-case-deletion-removes)

<a id="answer-7-1-3-2"></a>

## 7.1.3.2 · Fill a gap without looking into the future

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | May the first phone call borrow the second call’s history? | No. A later opportunity was unavailable at the first one and its count is also missing. The served model uses the fitted median. |
| Practice | The stored training median is 3. A later batch consists entirely of missing counts. What would each accepted count become? | Each becomes 3 during preprocessing. The later batch needs no observed counts because it reuses the saved training value. |

**Interpretation.** Forward filling needs an earlier, known value from the same entity and a justified persistence assumption.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-handling-missing-values/solutions/7-1-3-2.md).

[Return to the lesson](01-handling-missing-values/03-handling-strategies.md#fill-a-gap-without-looking-into-the-future)

<a id="answer-7-1-3-3"></a>

## 7.1.3.3 · Borrow information from a similar observation

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Would knowing only that both events used phone identify the correct missing count? | No. Multiple histories can share a channel. Any learned neighbor fill needs evaluation and must be saved with the model. |
| Practice | When imputing a missing count from similar calls, may you choose neighbors using their eventual subscription answers? | No. Choose neighbors using permitted inputs and training records only. The subscription answer would be unavailable on a new request. |

**Interpretation.** A neighbor-based fill requires observable comparable features and a training-only reference set.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-handling-missing-values/solutions/7-1-3-3.md).

[Return to the lesson](01-handling-missing-values/03-handling-strategies.md#borrow-information-from-a-similar-observation)

<a id="answer-7-1-3-4"></a>

## 7.1.3.4 · Distinguish observed and filled values

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can the saved predictor distinguish blank/phone from three/phone? | It gives the same response because it uses the replacement without an indicator. Adding one would change the fitted feature layout. |
| Practice | A blank count and a recorded 3 both become 3 before scaling. What information would distinguish them afterward? | Retain the original missing flag in the audit or define a fitted indicator feature. The scalar 3 alone cannot tell an imputed value from a measurement. |

**Interpretation.** A missingness flag can record the difference between observed and substituted counts if it is included during fitting.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-handling-missing-values/solutions/7-1-3-4.md).

[Return to the lesson](01-handling-missing-values/03-handling-strategies.md#distinguish-observed-and-filled-values)

<a id="answer-7-2"></a>

## 7.2 · Define one observation before deduplicating

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which pair should survive even though both rows say one previous contact and email? | The two call-0-01 events have different call IDs and different observed outcomes. |
| Practice | Two rows have the same customer and channel but occur a week apart under different call IDs. Should one disappear during deduplication? | Keep both opportunities. Use event identity and the source’s replay contract to identify a repeated delivery. |

**Interpretation.** Deduplicate by the event identifier and payload together. A customer is allowed to return.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-removing-duplicates/solutions/7-2.md).

[Return to the lesson](02-removing-duplicates/README.md#define-one-observation-before-deduplicating)

<a id="answer-7-2-1"></a>

## 7.2.1 · Prove replay safety

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What would happen if an exact replay entered training twice? | Its outcome would receive extra weight. The recorded duplicate disposition prevents that. |
| Practice | Ingest the same valid call twice. What should the accepted-event count and the audit show? | There should be one accepted event for its ID. Record the second delivery as a replay so repeating ingestion cannot double-count the opportunity. |

**Interpretation.** Require a repeated identical event to have the same net effect as processing it once.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-removing-duplicates/solutions/7-2-1.md).

[Return to the lesson](02-removing-duplicates/01-exact-duplicates.md#prove-replay-safety)

<a id="answer-7-2-2"></a>

## 7.2.2 · Use a similarity match as a review candidate

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can shared channel and count justify merging two calls? | They cannot. Exact model inputs can coincide for distinct opportunities; check the event IDs and evidence. |
| Practice | Two call IDs differ by one character and have identical inputs. What should a fuzzy match trigger? | Flag the pair for source review. Similar text and identical features do not prove that the opportunities are the same event. |

**Interpretation.** Use near matches as candidates for human review when identities are uncertain.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-removing-duplicates/solutions/7-2-2.md).

[Return to the lesson](02-removing-duplicates/02-near-duplicates.md#use-a-similarity-match-as-a-review-candidate)

<a id="answer-7-3"></a>

## 7.3 · Normalize units before comparing values

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What is the unit of the gap between January 1 and January 11 in the lab? | Ten days. The separate duration field is in seconds and describes a different interval. |
| Practice | A supplier reports duration as two minutes while the shared file uses seconds. What value belongs in a duration comparison? | Convert two minutes to 120 seconds and record the source unit. Conversion permits like-for-like comparison. Duration still arrives too late for pre-call scoring. |

**Interpretation.** Bring time fields into one declared unit and timezone before subtracting them.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-fixing-inconsistent-data/solutions/7-3.md).

[Return to the lesson](03-fixing-inconsistent-data/README.md#normalize-units-before-comparing-values)

<a id="answer-7-3-1"></a>

## 7.3.1 · Decode a date from the supplier's contract

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why does the raw value “yesterday” fail this fixture’s rule? | Its meaning depends on when it is read and it is not the required timestamp. Keep the reject reason for review. |
| Practice | A source writes 03/04/2025 without specifying its date convention. Can you safely use it in a chronological split? | It could denote March 4 or April 3. Obtain the source convention or quarantine the ambiguous date before ordering records. |

**Interpretation.** Use the source’s documented date representation before deriving elapsed time.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-fixing-inconsistent-data/solutions/7-3-1.md).

[Return to the lesson](03-fixing-inconsistent-data/01-standardizing-formats.md#decode-a-date-from-the-suppliers-contract)

<a id="answer-7-3-1-1"></a>

## 7.3.1.1 · Protect identifiers and literal codes

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What would be lost by converting the customer or call ID into a number? | Its event identity, separators and embedded zero padding. Only the count is a numeric input. |
| Practice | In the ID call-0-00-0, may the parser discard zero padding as it would in an integer count? | Preserve the complete ID as text. It is a key used to join records, and changing its spelling can break a later lookup. |

**Interpretation.** Keep literal identifiers and category names as text while parsing numeric columns under their own rules.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-fixing-inconsistent-data/solutions/7-3-1-1.md).

[Return to the lesson](03-fixing-inconsistent-data/01-standardizing-formats.md#protect-identifiers-and-literal-codes)

<a id="answer-7-3-2"></a>

## 7.3.2 · Constrain a spelling repair

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Should a new channel named post be silently rewritten as phone? | No. The saved encoding marks it unfamiliar and the UI explains that limitation. |
| Practice | A channel arrives as “phne”. What evidence would justify mapping it to “phone”? | Use a documented, source-approved alias or verified correction. Otherwise retain the raw string and flag the unfamiliar category through the applicable input policy. |

**Interpretation.** Normalize spelling only under an explicit dictionary. Record unmapped categories.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-fixing-inconsistent-data/solutions/7-3-2.md).

[Return to the lesson](03-fixing-inconsistent-data/02-fixing-typos-and-spelling-variations.md#constrain-a-spelling-repair)

<a id="answer-7-3-3"></a>

## 7.3.3 · Check values together

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which two valid-looking timestamps could together violate the training contract? | A label-availability timestamp fewer than ten days after prediction conflicts with the generator contract even if both timestamps parse. |
| Practice | A record’s label release precedes its prediction time. Both dates parse successfully. What additional check catches the issue? | Compare the two timestamps and the outcome window. A label purporting to summarize subsequent events cannot already have been released before the opportunity. |

**Interpretation.** Check relationships between fields as well as each field’s type.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-fixing-inconsistent-data/solutions/7-3-3.md).

[Return to the lesson](03-fixing-inconsistent-data/03-validating-data.md#check-values-together)

<a id="answer-7-4"></a>

## 7.4 · Handling outliers

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What separates a count of six from a count of minus three? | Six is plausible but outside the observed training range. A negative count is invalid. |
| Practice | A new customer has six prior contacts although fitting counts ended at five. Is that enough reason to reject the request? | Six is unusual relative to training and is a valid whole count under the demo contract. Check source validity and model support separately. |

**Interpretation.** Investigate extremes using units, input rules and the training distribution before applying a cap.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-handling-outliers/solutions/7.4.md).

[Return to the lesson](04-handling-outliers/README.md#handling-outliers)

<a id="answer-7-4-1"></a>

## 7.4.1 · Detection methods

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why compare a count with training values before looking at final outcomes? | The detection reference should reflect information available during fitting. Future cases are evidence for evaluation. |
| Practice | Describe one univariate and one multivariate outlier check for a call. | Compare its prior-contact count with the training count distribution. Separately check whether that count and planned channel form an unusual combination. |

**Interpretation.** Choose a detection rule that identifies a reason for investigation. A flag alone cannot establish corruption.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-handling-outliers/solutions/7.4.1.md).

[Return to the lesson](04-handling-outliers/01-detection-methods.md#detection-methods)

<a id="answer-7-4-1-1"></a>

## 7.4.1.1 · Visual methods

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Where would six sit on the contact-count axis? | One whole contact beyond the training maximum of five. Mark it as a constructed probe, not a collected observation. |
| Practice | Plot illustrative counts 0, 1, 2 and 12 on a number line. Which gap merits inspection and what would you ask the source? | The gap from 2 to 12 is ten contacts. Verify the count’s units and history before deciding whether the value is erroneous. |

**Interpretation.** Plot the observed training distribution with units and an explicit mark for an outside-range probe.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-handling-outliers/solutions/7.4.1.1.md).

[Return to the lesson](04-handling-outliers/01-detection-methods.md#visual-methods)

<a id="answer-7-4-1-2"></a>

## 7.4.1.2 · Statistical methods

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can a z-score alone prove a large contact count is an error? | No. Its distance from a training center says how unusual it is on that scale. The field contract determines validity. |
| Practice | Suppose training counts are 1, 1, 2, 2, 3, 3 and 10. Using inclusive quartiles, would the upper 1.5-IQR fence flag 10? | The quartiles are 1.5 and 3. The IQR is 1.5, so the upper fence is 5.25. Ten is flagged for review. The calculation does not establish a data-entry error. |

**Project check.** In the 88 measured training counts, the upper IQR fence is 8.5 contacts. The constructed probe of nine is flagged, and the scoring API accepts it as a valid count.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-handling-outliers/solutions/7.4.1.2.md).

[Return to the lesson](04-handling-outliers/01-detection-methods.md#statistical-methods)

<a id="answer-7-4-1-3"></a>

## 7.4.1.3 · Model-based methods

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why might one prior contact and phone be unusual despite both values appearing individually? | Their joint training count is zero. This invites review but cannot establish that the request is false. |
| Practice | A detector flags an unusual combination of count and channel even though the count is between zero and five. How could that happen? | A combination can be rare in the fitted joint distribution while each feature is individually familiar. Compare similar training records and investigate the source. |

**Interpretation.** An anomaly detector can also flag an unusual combination of individually familiar values.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-handling-outliers/solutions/7.4.1.3.md).

[Return to the lesson](04-handling-outliers/01-detection-methods.md#model-based-methods)

<a id="answer-7-4-2"></a>

## 7.4.2 · Handling strategies

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What would clipping a valid six to five change? | It would force two distinct counts to share a representation. Any such policy needs to be fitted or declared and evaluated consistently. |
| Practice | A high contact count is verified as real. Compare flagging it with capping it at the training maximum. | Flagging preserves the measurement and signals unfamiliarity. Capping changes the numerical input and gives multiple high values the same representation. Evaluate any capping policy during development. |

**Interpretation.** Distinguish retaining, flagging, clipping and quarantining. Each implies a different treatment of an incoming value.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-handling-outliers/solutions/7.4.2.md).

[Return to the lesson](04-handling-outliers/02-handling-strategies.md#handling-strategies)

<a id="answer-7-4-3"></a>

## 7.4.3 · Choose a robust response to an extreme value

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why can one very large observed count move a mean more than a median? | The mean includes its magnitude; the median depends on rank. Both still require valid data and a fixed training partition. |
| Practice | For illustrative counts 1, 2, 3 and 30, which center changes less if 30 is corrected to 4? | The median stays 2.5. The mean falls from 9 to 2.5. This illustrates resistance of the median to a large observation. |

**Interpretation.** Compare a robust replacement with a mean on training data before changing the approved artifact.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-handling-outliers/solutions/7.4.3.md).

[Return to the lesson](04-handling-outliers/03-choose-a-response.md#choose-a-robust-response-to-an-extreme-value)

<a id="answer-7-5"></a>

## 7.5 · Give each field a contract

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which fields may appear in a valid prediction request? | The schema tag, prior contact count and channel. An eventual outcome is an extra field and fails validation. |
| Practice | Write two field rules that an incoming pre-call request can be checked against before it reaches the saved model. | For example, the count must be null or a whole number in the permitted range. The channel must be nonempty text of the permitted length. Validate both before calculating features. |

**Interpretation.** Specify the name, type, unit and time of availability for each field that crosses the app boundary.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-cleaning-specific-data-types/solutions/7-5.md).

[Return to the lesson](05-cleaning-specific-data-types/README.md#give-each-field-a-contract)

<a id="answer-7-5-1"></a>

## 7.5.1 · Preserve meaning when cleaning text

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Would changing arbitrary input text to lowercase reproduce the current backend exactly? | No such rewrite is part of the frozen contract. Audit recognition of category names explicitly. |
| Practice | Would lowercasing an unfamiliar channel necessarily preserve its meaning? What should decide? | Use a documented normalization rule consistent with fitting and serving. Retain the original text for investigation if different spellings or case can distinguish source values. |

**Interpretation.** Decide which text differences matter before stripping or changing characters.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-cleaning-specific-data-types/solutions/7-5-1.md).

[Return to the lesson](05-cleaning-specific-data-types/01-text-data-cleaning.md#preserve-meaning-when-cleaning-text)

<a id="answer-7-5-2"></a>

## 7.5.2 · Do not turn every nonempty string into true

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Should the string “false” be accepted as a prior-contact count? | No. A count is an integer or null and the backend checks its type. |
| Practice | A text field contains “0”. Why is testing only whether the string is nonempty a poor way to parse a binary outcome? | The string “0” is nonempty and would be treated as true by that test. Parse the declared literals explicitly so “0” maps to zero and “1” to one. |

**Interpretation.** Parse booleans by meaning. A language’s treatment of a nonempty string can be misleading.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-cleaning-specific-data-types/solutions/7-5-2.md).

[Return to the lesson](05-cleaning-specific-data-types/02-boolean-data.md#do-not-turn-every-nonempty-string-into-true)

<a id="answer-7-5-3"></a>

## 7.5.3 · Put two clock readings on one timeline

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Could two differently formatted clock readings represent the same instant? | Yes if timezone offsets are handled correctly. This fixture requires UTC, so normalize under a declared import rule before comparison. |
| Practice | Do January 1 at 01:00 UTC+1 and January 1 at 00:00 UTC represent two different instants? | They refer to the same instant. Convert timezone-aware timestamps to a common timeline before checking split boundaries or event order. |

**Interpretation.** Represent prediction and outcome times on the same UTC timeline.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-cleaning-specific-data-types/solutions/7-5-3.md).

[Return to the lesson](05-cleaning-specific-data-types/03-date-and-time-data.md#put-two-clock-readings-on-one-timeline)

<a id="answer-7-5-4"></a>

## 7.5.4 · Preserve an integer identifier exactly

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why carry call IDs as strings from CSV through an audit join? | Identity depends on exact characters. Arithmetic on the ID supplies no predictive measurement. |
| Practice | An incoming event key is the text 00017. Why store it as text rather than converting it to a floating-point number? | It identifies a record. Numeric conversion loses the leading zeros and can lose precision for longer keys, jeopardizing exact joins. |

**Interpretation.** Treat identifiers as exact keys even when they contain digits too large for convenient numeric conversion.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-cleaning-specific-data-types/solutions/7-5-4.md).

[Return to the lesson](05-cleaning-specific-data-types/04-large-numbers.md#preserve-an-integer-identifier-exactly)

<a id="answer-7-5-5"></a>

## 7.5.5 · Check a media asset against its label

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can an email channel value stand in for the contents of an email attachment? | No asset is present. A media model would require separately sourced and labeled inputs. |
| Practice | A row says phone but has no recording. What evidence would you need before using it as a labeled speech example? | A permitted, readable audio asset, its sampling information and a verified link between the recording and its label. A channel category supplies none of those measurements. |

**Interpretation.** For a media task, validate the asset, label and ownership of the example together.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-cleaning-specific-data-types/solutions/7-5-5.md).

[Return to the lesson](05-cleaning-specific-data-types/05-image-audio-and-video-data.md#check-a-media-asset-against-its-label)

<a id="answer-7-5-6"></a>

## 7.5.6 · Validate coordinates and links

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can a customer index be interpreted as a map coordinate? | No. It identifies an entity and carries no spatial unit or coordinate system. |
| Practice | A supplied recording link resolves to a file for a different call. Which validation has failed even though the link opens? | Referential integrity. Check that the asset corresponds to the expected event and permitted source before associating its measurements with the row. |

**Interpretation.** Require coordinate conventions and link endpoints before treating a record as spatial or relational data.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-cleaning-specific-data-types/solutions/7-5-6.md).

[Return to the lesson](05-cleaning-specific-data-types/06-prepare-spatial-and-graph-records.md#validate-coordinates-and-links)

<a id="answer-7-6"></a>

## 7.6 · Count the rare class before resampling

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Would oversampling positives change the natural seven-day prevalence seen during fitting? | It changes the sample mix. Evaluate and calibrate using cohorts that represent the intended population. |
| Practice | The fitting cohort contains 28 positives among 96 calls. Which rows may be resampled during model selection? | Resample only the training portion of each development fold. The validation and final cohorts should retain the class proportions used for evaluation. |

**Interpretation.** Count positives in the training cohort before altering class proportions.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-handling-imbalanced-data/solutions/7-6.md).

[Return to the lesson](06-handling-imbalanced-data/README.md#count-the-rare-class-before-resampling)

<a id="answer-7-6-1"></a>

## 7.6.1 · Check the probability behind a high alert count

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Of 96 positive action recommendations in the final cohort, how many were followed by a positive target? | Twenty-nine. The large alert volume alone says little about the chance that an alerted case is positive. |
| Practice | Of 96 final calls recommended for contact, 29 subscribed. What fraction of alerts were followed by a subscription? | Precision is 29/96, about 30.2%. Giving every call an alert can produce a large alert count without making most alerts positive. |

**Interpretation.** Read an alert in the context of prevalence, false alarms and the chosen threshold.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-handling-imbalanced-data/solutions/7-6-1.md).

[Return to the lesson](06-handling-imbalanced-data/01-check-probabilities-after-resampling.md#check-the-probability-behind-a-high-alert-count)
