# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-28"></a>

## 28 · Monitoring and maintenance

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which checks are possible immediately and which depend on label maturity? | A score is immediate and its answer arrives later. A monitoring report needs a clock for each. |
| Practice | What can you monitor immediately after serving and what must wait for labels? | Monitor request validity, input shifts, latency, decisions and version immediately. Outcome-based error requires a matched mature label. |

**Project check.** The output includes `outcome_available_after_days` = `10`.

[Return to the lesson](README.md#monitoring-and-maintenance)

<a id="answer-28-1"></a>

## 28.1 · Monitor data,decisions,outcomes and service together

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why give inputs, predictions, actions and outcomes distinct records? | Separate input, prediction, action and delayed outcome records before calculating a success rate. |
| Practice | Six predictions were served and only four outcomes have arrived. What should a dashboard show beside the current error? | Label coverage is 4/6, with two pending. Show the time window and which four cases supplied the error. |

**Project check.** The output includes `outcome_available_after_days` = `10`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-monitoring-signals/solutions/28.1.md).

[Return to the lesson](01-monitoring-signals/README.md#monitor-datadecisionsoutcomes-and-service-together)

<a id="answer-28-1-1"></a>

## 28.1.1 · Score outcomes only when they are available

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What is the denominator of known outcomes on January 8? | Zero. Before the first release on January 11 the number of known subscriptions divided by the number of known outcomes is 0/0, which is undefined. |
| Practice | A call receives probability 0.2 and later has outcome zero. When may it contribute its Brier error, and how much is it? | After the outcome is known and matched to its prediction, contribute (0.2 − 0)² = 0.04. |

**Interpretation.** As of January 8 none of the first training calls has a released outcome. Treat the denominator of known outcomes explicitly.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-monitoring-signals/solutions/28.1.1.md).

[Return to the lesson](01-monitoring-signals/01-score-outcomes-only-when-they-are-available.md#score-outcomes-only-when-they-are-available)

<a id="answer-28-1-2"></a>

## 28.1.2 · Distinguish observable shift from its cause

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does a change in channel mix identify why subscriptions might change? | A change in the proportion of emails is observable. A change in why customers subscribe requires additional evidence. |
| Practice | Mean prior contacts increases by one. Give two explanations that require different operational responses. | The customer mix may have changed, or a pipeline may now count contacts differently. Check source definitions and cohort composition before acting. |

**Project check.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-monitoring-signals/solutions/28.1.2.md).

[Return to the lesson](01-monitoring-signals/02-distinguish-observable-shift-from-its-cause.md#distinguish-observable-shift-from-its-cause)

<a id="answer-28-1-3"></a>

## 28.1.3 · Monitor request reliability and resource use

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How do invalid-request counts differ from prediction-error counts? | Count invalid requests and server failures separately from wrong predictions. They involve different populations and remedies. |
| Practice | A service receives ten requests in two seconds and returns nine valid predictions. Find throughput and observed success rate. | Throughput is five requests per second over that window. Success rate is 9/10 = 90%. Measure response-time distribution separately. |

**Project check.** The output includes `rejected` = `2`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-monitoring-signals/solutions/28.1.3.md).

[Return to the lesson](01-monitoring-signals/03-monitor-request-reliability-and-resource-use.md#monitor-request-reliability-and-resource-use)

<a id="answer-28-1-4"></a>

## 28.1.4 · Match late outcomes to frozen prediction identities

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why can a customer-only join attach the wrong label? | Join an outcome by immutable event ID. Joining only on customer can attach the second call's answer to the first prediction. |
| Practice | A label arrives for the second opportunity of a customer with two predictions. Which identifier should match it? | Use the unique event or prediction identity and the correct prediction version. Customer ID alone could score the wrong opportunity. |

**Project check.** The output includes `events_for_customer` = `["call-0-01-0", "call-0-01-1"]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-monitoring-signals/solutions/28.1.4.md).

[Return to the lesson](01-monitoring-signals/04-match-late-outcomes-to-frozen-prediction-identities.md#match-late-outcomes-to-frozen-prediction-identities)

<a id="answer-28-2"></a>

## 28.2 · Choose a drift comparison with assumptions

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What makes a drift reference population comparable? | Compare a declared reference cohort with a comparable current cohort. A shift in channel mix alone cannot establish declining accuracy. |
| Practice | A drift statistic changes when one window is much larger than another. Which design choices should you document before interpreting it? | Specify windows, sampling, feature units, reference population and the statistic’s sensitivity to sample size. Check practical shift magnitude as well as any test result. |

**Project check.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-drift-methods/solutions/28.2.md).

[Return to the lesson](02-drift-methods/README.md#choose-a-drift-comparison-with-assumptions)

<a id="answer-28-3"></a>

## 28.3 · Tie alerts to an owner and a response

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Who should act on an alert and when is its evidence mature enough? | An alert needs an owner and a decision. Define how many mature outcomes are required before changing a contact policy. |
| Practice | An alert detects more unfamiliar channels today. What is a useful first action before changing the model? | Have the assigned owner inspect raw requests and source changes, quantify affected traffic, and schedule an outcome review once labels mature. |

**Project check.** The output includes `marked_for_contact` = `96`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-alert-response/solutions/28.3.md).

[Return to the lesson](03-alert-response/README.md#tie-alerts-to-an-owner-and-a-response)

<a id="answer-28-3-1"></a>

## 28.3.1 · Triage a changed cohort while labels mature

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What can the team investigate while it waits for labels? | When recent outcomes have yet to arrive, inspect feature distributions and the release schedule first. Recompute outcome metrics after maturity. |
| Practice | Of 96 recent calls, 35 labels are mature. How would you label an error report for those calls? | Report error on the 35 labeled calls and coverage of 35/96. Investigate whether the pending 61 differ before treating the estimate as representative. |

**Project check.** The output includes `known_outcomes_at_origin` = `0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-alert-response/solutions/28.3.1.md).

[Return to the lesson](03-alert-response/01-triage-a-changed-cohort-while-labels-mature.md#triage-a-changed-cohort-while-labels-mature)

<a id="answer-28-4"></a>

## 28.4 · Validate a replacement before promotion

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which outcome records should the current and proposed model share in a comparison? | Compare a proposed replacement against the approved model on the same mature records. Keep threshold effects separate from probability error. |
| Practice | A replacement improves Brier score but breaks validation for null counts. Does it meet the existing deployment contract? | No. Restore input compatibility or explicitly version the contract, then rerun the evaluation and serving checks before promotion. |

**Project check.** The output includes `model_brier` = `0.215159`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-maintenance/solutions/28.4.md).

[Return to the lesson](04-maintenance/README.md#validate-a-replacement-before-promotion)

<a id="answer-28-5"></a>

## 28.5 · Draw a dashboard with honest denominators

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which counts belong next to rates on a monitoring dashboard? | Show calls and known outcomes beside each rate. The channel name alone does not tell a reader how many observations underlie the number. |
| Practice | Label coverage changes from 4/6 to 5/6 overnight. How should the dashboard show why the error changed? | Keep the cohort and as-of times visible. Identify the newly matured case so readers can separate coverage changes from model changes. |

**Project check.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-visualization/solutions/28.5.md).

[Return to the lesson](05-visualization/README.md#draw-a-dashboard-with-honest-denominators)

<a id="answer-28-6"></a>

## 28.6 · Choose tools around evidence and ownership

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which identities must survive a change of monitoring tool? | Preserve event identity and serving version throughout the monitoring toolchain so a disputed result can be reproduced. |
| Practice | Would customer_id be a good label for a general request-count metric? What would you use instead? | Per-customer labels can produce excessive cardinality and expose identities. Use bounded operational labels such as model version and response status. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](06-tools/solutions/28.6.md).

[Return to the lesson](06-tools/README.md#choose-tools-around-evidence-and-ownership)
