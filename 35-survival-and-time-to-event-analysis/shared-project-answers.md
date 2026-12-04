# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-35"></a>

## 35 · Survival and Time-to-Event Analysis

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What time information is actually given by the seven-day target? | Ask whether the table records the exact time someone subscribed. A yes within seven days only locates the event within a window. |
| Practice | A seven-day positive flag is available, but the exact subscription instant is absent. What event-time information can you actually claim? | The subscription occurred within the specified window. The release time identifies when the label became available and need not equal the event time. |

**Project check.** The output includes `outcome_available_after_days` = `10`.

[Return to the lesson](README.md#survival-and-time-to-event-analysis)

<a id="answer-35-1"></a>

## 35.1 · Time-to-Event Data and Observation

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How does an incomplete observation window differ from a recorded negative? | A call still inside its observation window may later subscribe. Distinguish incomplete follow-up from an observed negative. |
| Practice | If follow-up ends before a customer subscribes, what must a time-to-event record retain? | Record the observed follow-up duration and an event/censoring indicator. A censored observation conveys time at risk without an observed event. |

**Project check.** The output includes `outcome_available_after_days` = `10`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-time-to-event-data-and-observation/solutions/35-1.md).

[Return to the lesson](01-time-to-event-data-and-observation/README.md#time-to-event-data-and-observation)

<a id="answer-35-1-1"></a>

## 35.1.1 · Define the Risk Set and Observation Window

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Can the exact risk set at every event time be recovered from this binary flag? | The risk set contains people still under observation and event-free just before a chosen time. The binary window alone cannot reconstruct every event time. |
| Practice | A customer exits observation at day 2. Can that customer remain in the risk set just before a day-4 event? | No. Only those still under observation and event-free immediately before day 4 belong in that risk set. |

**Project check.** The output includes `known_outcomes_at_origin` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-time-to-event-data-and-observation/solutions/35-1-1.md).

[Return to the lesson](01-time-to-event-data-and-observation/01-define-the-risk-set-and-observation-window.md#define-the-risk-set-and-observation-window)

<a id="answer-35-2"></a>

## 35.2 · Estimation and Modeling

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why isn't the label release time a usable timestamp for the subscription event? | Estimating a survival curve requires event or censoring times. The label release time records availability rather than the moment of subscription. |
| Practice | What information would you need before fitting a survival curve to the call opportunities? | Define time origin and event, record observed times or suitable intervals, and distinguish observed events from censoring. A binary flag alone generally cannot recover the curve. |

**Project check.** The output includes `outcome_available_after_days` = `10`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-estimation-and-modeling/solutions/35-2.md).

[Return to the lesson](02-estimation-and-modeling/README.md#estimation-and-modeling)

<a id="answer-35-2-1"></a>

## 35.2.1 · Estimate Survival and Fit a Cox Model

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why would using call duration as the duration for a Cox subscription model be misleading? | Call duration measures seconds spent in contact. Survival analysis of subscription would require elapsed time from the defined origin to subscription or censoring and an event indicator. Reusing the call duration would train on a different event. |
| Practice | In a toy risk set of five people, one event occurs with no simultaneous censoring. What multiplier updates the Kaplan–Meier survival estimate? | Multiply the previous survival estimate by (5 − 1)/5 = 0.8 at that event time. |

**Interpretation.** A Cox model needs durations and event indicators tied to a defined origin. Call duration in seconds measures a different event altogether.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-estimation-and-modeling/solutions/35-2-1.md).

[Return to the lesson](02-estimation-and-modeling/01-estimate-survival-and-fit-a-cox-model.md#estimate-survival-and-fit-a-cox-model)

<a id="answer-35-3"></a>

## 35.3 · Evaluation Under Censoring

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What information besides held-out identity does evaluation under censoring need? | Evaluate at a fixed horizon on customers excluded from fitting. Recovering a full survival metric also requires valid follow-up information. |
| Practice | A person is lost to follow-up before day 7. Why is coding them as a confirmed seven-day nonsubscriber problematic? | Their day-seven status is unknown. Use an evaluation method appropriate to censoring and state the assumptions it requires. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-evaluation-under-censoring/solutions/35-3.md).

[Return to the lesson](03-evaluation-under-censoring/README.md#evaluation-under-censoring)

<a id="answer-35-3-1"></a>

## 35.3.1 · Compare Models at a Declared Horizon

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why compare predicted event risks at the same horizon? | The demo predicts one seven-day event. Comparing that result with a different horizon would change the target behind the probability. |
| Practice | Two survival models rank customers differently at days 7 and 30. What should you fix before comparing them? | Declare the decision horizon, event definition, eligible risk set, censoring treatment and evaluation metric. A day-seven claim needs day-seven evidence. |

**Project check.** The output includes `p` = `0.330067`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-evaluation-under-censoring/solutions/35-3-1.md).

[Return to the lesson](03-evaluation-under-censoring/01-compare-models-at-a-declared-horizon.md#compare-models-at-a-declared-horizon)
