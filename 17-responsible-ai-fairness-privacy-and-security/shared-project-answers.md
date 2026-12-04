# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-17"></a>

## 17 · Responsible AI: fairness, privacy and security

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What evidence would help someone challenge a contact decision? | A contact recommendation can affect people. Document which decision is made, whose outcomes are visible and who can review a disputed record. |
| Practice | The service returns contact = true. Before anyone can challenge that decision, which operational responsibilities must be assigned? | Assign an owner who can retrieve the original decision evidence, check the inputs and policy, handle a correction, and tell the affected person how the review ended. |

**Project check.** The output includes `marked_for_contact` = `96`.

[Return to the lesson](README.md#responsible-ai-fairness-privacy-and-security)

<a id="answer-17-1"></a>

## 17.1 · Record who is accountable and how decisions can be challenged

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How do time and model version enable accountability? | A reviewer needs the decision time and model version to reconstruct what the client saw. Preserve the evidence needed for a challenge. |
| Practice | A caller disputes the contact count. The prediction response includes a model version, but the case record has no owner. What can you replay, and who can resolve the dispute? | With the original inputs and matching saved version you can reproduce the estimate. The missing owner leaves the dispute unassigned. Assign a reviewer with authority to verify the count, record a correction and communicate the outcome. |

**Replay check.** The reload experiment reproduces the saved score. The separate case program prints `operations open`. That second result names the team responsible for a still-unresolved appeal.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-governance/solutions/17.1.md).

[Return to the lesson](01-governance/README.md#record-who-is-accountable-and-how-decisions-can-be-challenged)

<a id="answer-17-2"></a>

## 17.2 · Compare harms using an explicit decision policy

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why must group harm metrics specify an action threshold? | Compare who receives an action and who experiences a mistake under a stated threshold. Channel is an observed operational slice. |
| Practice | Two channels have different contact-selection rates under one threshold. What must you define before describing that difference as harm? | Define the affected people, what the contact decision does, the relevant group denominators and observed outcomes. Channel is an operational slice and may not identify a protected group. |

**Project check.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-fairness/solutions/17.2.md).

[Return to the lesson](02-fairness/README.md#compare-harms-using-an-explicit-decision-policy)

<a id="answer-17-2-1"></a>

## 17.2.1 · Locate bias through the full data lifecycle

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which sources of missing outcomes should a data-collection audit examine? | A missing outcome can arise after collection or from an unfinished observation window. Check both before declaring a group difference. |
| Practice | A source omits customers who never answered earlier calls. At what stage can bias enter, even before training? | During collection and inclusion. Compare the sampled population with the deployment population and document who could never appear. |

**Project check.** The output includes `outcome_available_after_days` = `10`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-fairness/solutions/17.2.1.md).

[Return to the lesson](02-fairness/01-locate-bias-through-the-full-data-lifecycle.md#locate-bias-through-the-full-data-lifecycle)

<a id="answer-17-2-2"></a>

## 17.2.2 · Name the denominator in each fairness definition

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What denominator is implied by 15 out of 48 email calls? | Fifteen positives among 48 email calls answers a rate question about email calls. Changing the denominator changes the fairness question. |
| Practice | For four actual subscribers and six nonsubscribers, three subscribers and two nonsubscribers are contacted. Find TPR and FPR. | True-positive rate is 3/4 = 75%. False-positive rate is 2/6, about 33.3%. Each uses its own actual-outcome group as denominator. |

**Project check.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-fairness/solutions/17.2.2.md).

[Return to the lesson](02-fairness/02-name-the-denominator-in-each-fairness-definition.md#name-the-denominator-in-each-fairness-definition)

<a id="answer-17-2-3"></a>

## 17.2.3 · Mitigate a stated harm and verify side effects

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What trade-off can lowering or raising the contact cutoff create? | A different threshold can reduce some unwanted contacts while missing subscribers. Recount benefits and costs for each affected group. |
| Practice | A policy change reduces a selection-rate gap but doubles the number of unwanted contacts. What would a mitigation review report? | Report the original and revised group metrics, unwanted-contact counts, coverage and uncertainty at both thresholds. Evaluate the intended benefit alongside the new cost. |

**Project check.** The output includes `marked_for_contact` = `96`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-fairness/solutions/17.2.3.md).

[Return to the lesson](02-fairness/03-mitigate-a-stated-harm-and-verify-side-effects.md#mitigate-a-stated-harm-and-verify-side-effects)

<a id="answer-17-2-4"></a>

## 17.2.4 · Audit intersections and uncertainty

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why do uncertainty and group counts matter in an intersectional audit? | Slicing 48 customers into several intersections can leave very few independent observations. Show counts and uncertainty alongside rates. |
| Practice | One subgroup shows one positive out of one call and another shows 50 out of 100. What should accompany a comparison of their rates? | Report 1/1 and 50/100, uncertainty and how the intersections were defined. One observation gives little evidence about a stable subgroup rate. |

**Project check.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-fairness/solutions/17.2.4.md).

[Return to the lesson](02-fairness/04-audit-intersections-and-uncertainty.md#audit-intersections-and-uncertainty)

<a id="answer-17-2-5"></a>

## 17.2.5 · Combine fairness evidence with recourse

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which historical input could a customer correct but not change retroactively? | A person cannot change a historical contact count after the fact. Separate a possible data correction from actionable recourse. |
| Practice | A review button exists, but only three of twenty disputed events can be linked to the original decision. What aspect of recourse can you measure? | Evidence coverage is 3/20 = 15%. Check whether a responsible reviewer can retrieve, correct and communicate the result for each case. |

**Project check.** The output includes `observed_outcomes` = `[0, 1]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-fairness/solutions/17.2.5.md).

[Return to the lesson](02-fairness/05-combine-fairness-evidence-with-recourse.md#combine-fairness-evidence-with-recourse)

<a id="answer-17-3"></a>

## 17.3 · State the privacy mechanism and threat model

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does omitting the customer ID from a request prove anonymity? | A customer ID is needed to keep training groups disjoint. Excluding it from the request limits disclosure but does not prove anonymity. |
| Practice | A report publishes aggregate call counts twice under a privacy mechanism. What should be tracked across the two releases? | State the unit of protection, neighboring datasets, mechanism and budget for each release. Account for composition before describing the overall guarantee. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-privacy/solutions/17.3.md).

[Return to the lesson](03-privacy/README.md#state-the-privacy-mechanism-and-threat-model)

<a id="answer-17-4"></a>

## 17.4 · Enforce security at the tool and artifact boundary

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What should the service do when model integrity verification fails? | Validate the trusted artifact before loading it and reject unexpected request fields. A failed integrity check must stop scoring. |
| Practice | The scoring service receives a model file with bytes differing from the approved fingerprint. What should the loading path do? | Fail the integrity check and withhold that model from scoring. Restore or explicitly approve a verified artifact through the trusted release process. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](04-security/solutions/17.4.md).

[Return to the lesson](04-security/README.md#enforce-security-at-the-tool-and-artifact-boundary)

<a id="answer-17-5"></a>

## 17.5 · Plan abstention, robustness and resource evidence

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What would be required to turn an unknown-channel warning into abstention? | An unseen channel is flagged while the demo still returns a probability. A real abstention policy also needs a review path and capacity. |
| Practice | A constructed abstention policy automates only two of four decisions. What should you report alongside the error on automated cases? | Automated coverage is 50%. Report the review workload, outcomes on deferred cases when available, and the resources needed to handle that workload. |

**Project check.** The output includes `vectors` = `{"email": [1, 0], "phone": [0, 1], "post": [0, 0]}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](05-safety/solutions/17.5.md).

[Return to the lesson](05-safety/README.md#plan-abstention-robustness-and-resource-evidence)
