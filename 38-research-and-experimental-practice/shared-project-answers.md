# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-38"></a>

## 38 · Research and Experimental Practice

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What observation would count against the claim that the fitted call model improves predictions? | Begin with a claim someone else could disprove. The model's final probability error can be checked against a constant baseline. |
| Practice | A candidate looks better than the baseline after several exploratory comparisons. How would you turn that observation into a confirmable claim? | Specify the candidate, metric, population and decision rule in advance, then test on fresh data not used to form the claim. |

**Project check.** The output includes `model_brier` = `0.215159`.

[Return to the lesson](README.md#research-and-experimental-practice)

<a id="answer-38-1"></a>

## 38.1 · Read and Plan

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What should be written down before looking at the final score? | Write the dataset version, split, metric and comparison plan before inspecting results. Record why later customers form the test. |
| Practice | Before reproducing a reported improvement, which details would let you distinguish a modeling difference from a data difference? | Record the dataset version, split identities, permitted features, preprocessing, baseline, metric and training budget. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-read-and-plan/solutions/38-1.md).

[Return to the lesson](01-read-and-plan/README.md#read-and-plan)

<a id="answer-38-1-1"></a>

## 38.1.1 · Turn a Claim Into a Replication Protocol

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What does a person need to reproduce the fitted result in a new environment? | Fix the artifact, inputs and expected tolerance so a second person can reproduce the result with another installation. |
| Practice | State a falsifiable replication claim for the contact predictor. | For example, the frozen candidate has lower mean Brier error than the training-rate baseline on a specified untouched cohort. Define the cohort and comparison rule before evaluation. |

**Project check.** The output includes `same_result` = `true`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-read-and-plan/solutions/38-1-1.md).

[Return to the lesson](01-read-and-plan/01-turn-a-claim-into-a-replication-protocol.md#turn-a-claim-into-a-replication-protocol)

<a id="answer-38-2"></a>

## 38.2 · Execute and Report

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which evidence should accompany a negative result? | Report the baseline, the new result and their difference even when the experiment disappoints. |
| Practice | A reproduction gives a smaller improvement than expected. What should the report include? | Give the observed scores, data and settings used, uncertainty and known differences from the original protocol. Report the discrepancy even if the candidate loses. |

**Project check.** The output includes `model_brier` = `0.215159`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-execute-and-report/solutions/38-2.md).

[Return to the lesson](02-execute-and-report/README.md#execute-and-report)

<a id="answer-38-2-1"></a>

## 38.2.1 · Run an Ablation and Write a Negative-Results Report

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What happened to the metric and decisions when the training fraction replaced the fitted probabilities? | The constant scored 0.210938 on the 96 final calls, lower than the fitted model’s 0.215159. The two policies produced the same 96 contact recommendations. |
| Practice | To test the contribution of channel, what should change between two ablation runs? | Remove or retain the channel feature while matching the split, remaining pipeline, tuning budget and metric. Report the paired effect, including a null or adverse result. |

**Interpretation.** Removing the features and predicting the training fraction provides a simple reference. Report its lower final error and equal contact actions.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-execute-and-report/solutions/38-2-1.md).

[Return to the lesson](02-execute-and-report/01-run-an-ablation-and-write-a-negative-results-report.md#run-an-ablation-and-write-a-negative-results-report)

<a id="answer-38-3"></a>

## 38.3 · Advanced Electives

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What is the first question to ask when moving into a specialized scientific domain? | Extending a method to another scientific setting requires identifying which assumptions the call data can actually check. |
| Practice | What makes a specialist method a defensible extension of the subscription project? | Identify the extra measurements and target it needs, establish a suitable validation design and compare against a simpler baseline. A chapter title alone supplies no new data. |

**Project check.** The output includes `request` = `{"schema": "pre-call-v1", "prior_contacts": 1, "channel": "email"}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-advanced-electives/solutions/38-3.md).

[Return to the lesson](03-advanced-electives/README.md#advanced-electives)

<a id="answer-38-3-1"></a>

## 38.3.1 · Geospatial ML

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which information would be required to construct a geographic holdout? | A spatial split needs locations and a definition of a held-out region. Our call rows provide customer and time boundaries only. |
| Practice | Nearby customer locations could share conditions. Why might random row splitting overstate geospatial generalization? | Nearby fitting and evaluation cases can be correlated. Use spatially separated evaluation when the claim concerns unseen regions and document the spatial scale. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-advanced-electives/solutions/38-3-1.md).

[Return to the lesson](03-advanced-electives/01-geospatial-ml.md#geospatial-ml)

<a id="answer-38-3-2"></a>

## 38.3.2 · Scientific ML

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why does subscription probability loss fail as a test of a physical conservation law? | A scientific constraint needs measured units and an explicit residual. The probability loss on calls measures prediction error, not a physical law. |
| Practice | A scientific model predicts a physical quantity. What should accompany its numerical output before comparing it with measurements? | State the unit, measurement conditions, uncertainty and relevant physical constraints. Test the model on the regime covered by the claim. |

**Project check.** The output includes `after` = `0.265625`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-advanced-electives/solutions/38-3-2.md).

[Return to the lesson](03-advanced-electives/02-scientific-ml.md#scientific-ml)

<a id="answer-38-3-3"></a>

## 38.3.3 · Neuro-Symbolic ML

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which part of input handling uses an explicit rule, and which part learns from examples? | Combine a fixed input-validity rule with a learned score. Keep the reason for a rejected input separate from the model's estimated probability. |
| Practice | A learned recommendation conflicts with a declared rule prohibiting negative counts. Which stage should enforce that rule? | Enforce the deterministic input contract before scoring. A learned model cannot make an invalid count valid by assigning it a plausible probability. |

**Project check.** The output includes `rejected` = `2`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-advanced-electives/solutions/38-3-3.md).

[Return to the lesson](03-advanced-electives/03-neuro-symbolic-ml.md#neuro-symbolic-ml)
