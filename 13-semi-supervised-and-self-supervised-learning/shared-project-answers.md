# Worked answers for the shared call project

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Solutions / Check your understanding and practice</strong></p>

> [!TIP]
> 🧪 Attempt the numbered lesson before opening its answer. Each answer distinguishes the call-table calculation from the chapter’s smaller worked example.

<a id="answer-13"></a>

## 13 · Learn with scarce labels and reusable representations

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What can a call with a hidden outcome still contribute? | Imagine knowing the outcome of just one call per customer. You can still inspect the second call's inputs while withholding its answer. |
| Practice | Cover one of the two training outcomes for every customer. How can you evaluate a label-scarce method without pretending those missing labels were observed? | Hide the designated outcomes during fitting, mark any assigned labels as estimates, and evaluate against independently held-out observed outcomes. |

**Project check.** The output includes `visible_labels` = `48`.

[Return to the lesson](README.md#learn-with-scarce-labels-and-reusable-representations)

<a id="answer-13-1"></a>

## 13.1 · Learn with a small labeled subset

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can you create a reproducible partially labeled sample? | Mask the second call from every training customer. The remaining labels form a reproducible small-label experiment. |
| Practice | A call receives a guessed label from a nearby labeled example. How should the training table distinguish the two labels? | Retain provenance indicating observed versus inferred and the method or confidence for the guess. Evaluate with observed outcomes kept out of fitting. |

**Project check.** The output includes `visible_labels` = `48`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-semi-supervised/solutions/13.1.md).

[Return to the lesson](01-semi-supervised/README.md#learn-with-a-small-labeled-subset)

<a id="answer-13-1-1"></a>

## 13.1.1 · Check smoothness and cluster assumptions

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which two recorded rows challenge the smoothness assumption? | Identical features can accompany opposite outcomes. Require evidence before propagating one customer's subscription to a similar event. |
| Practice | call-0-01-0 and call-0-01-1 have identical inputs but opposite outcomes. What assumption would exact label propagation violate here? | Nearby or identical inputs do not guarantee identical labels. The pair exposes irreducible ambiguity under the available features. |

**Project check.** The output includes `observed_outcomes` = `[0, 1]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-semi-supervised/solutions/13.1.1.md).

[Return to the lesson](01-semi-supervised/01-check-smoothness-and-cluster-assumptions.md#check-smoothness-and-cluster-assumptions)

<a id="answer-13-1-2"></a>

## 13.1.2 · Compare classical label-sharing methods

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How should you distinguish a propagated label from an observed one? | A neighbor's confidence may propose a provisional label. Retain its origin and keep held-out true labels separate for scoring. |
| Practice | Two labeled calls disagree and an unlabeled call lies equally near both. What does this tell you about propagating a hard label? | Its inferred class depends on the weighting and tie rule. Retain the uncertainty or abstain and test any propagation rule on independently labeled data. |

**Project check.** The output includes `visible_labels` = `48`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-semi-supervised/solutions/13.1.2.md).

[Return to the lesson](01-semi-supervised/02-compare-classical-label-sharing-methods.md#compare-classical-label-sharing-methods)

<a id="answer-13-1-3"></a>

## 13.1.3 · Use consistency without inventing target evidence

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Would swapping email and phone necessarily preserve the target? | A transformation that swaps email for phone may change meaning. Consistency training needs a transformation that preserves the target. |
| Practice | Should changing the raw plan from phone to email automatically be treated as a harmless perturbation for a consistency loss? | No. It changes a meaningful model input. A consistency constraint needs a defensible transformation expected to preserve the target distribution. |

**Project check.** The output includes `vectors` = `{"email": [1, 0], "phone": [0, 1], "post": [0, 0]}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-semi-supervised/solutions/13.1.3.md).

[Return to the lesson](01-semi-supervised/03-use-consistency-without-inventing-target-evidence.md#use-consistency-without-inventing-target-evidence)

<a id="answer-13-1-4"></a>

## 13.1.4 · Audit continuous pseudo-labels in regression

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does a confident pseudo-label become an observed subscription? | A continuous pseudo-label is a guessed probability. Its precision in software does not turn it into an observed subscription. |
| Practice | A teacher assigns two unlabeled duration examples the same value. What would reveal whether these pseudo-targets harm extrapolation? | Compare a student trained with them against a labeled-only baseline on independent observed durations, especially outside the labeled input range. |

**Project check.** The output includes `p` = `0.330067`.

For the original practical quiz, compare your result with the [worked answer for the miniature](01-semi-supervised/solutions/13.1.4.md).

[Return to the lesson](01-semi-supervised/04-audit-continuous-pseudo-labels-in-regression.md#audit-continuous-pseudo-labels-in-regression)

<a id="answer-13-2"></a>

## 13.2 · Create supervision from the input itself

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | How can an input field supply a practice label? | Hide a field and try reconstructing it from inputs. This creates a training target without asking for the later subscription. |
| Practice | Can you construct a learning signal from an observed contact count without using subscribed_within_7d? | Mask the observed count and predict it from the permitted remaining information. Its stored value supplies a self-supervised reconstruction target. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-self-supervised/solutions/13.2.md).

[Return to the lesson](02-self-supervised/README.md#create-supervision-from-the-input-itself)

<a id="answer-13-2-1"></a>

## 13.2.1 · Choose a pretext task with a valid target

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which blanks have known answers in a reconstruction exercise? | Hiding an observed count gives a known answer for a reconstruction check. An originally blank count supplies no such answer. |
| Practice | Which is a valid reconstruction check: hide a known count of 3 or hide an originally blank count? | Hide the known 3 and compare the reconstruction with it. An originally blank count supplies no reference value. |

**Project check.** The output includes `stored_replacement` = `3.0`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-self-supervised/solutions/13.2.1.md).

[Return to the lesson](02-self-supervised/01-choose-a-pretext-task-with-a-valid-target.md#choose-a-pretext-task-with-a-valid-target)

<a id="answer-13-2-2"></a>

## 13.2.2 · Compare representation similarities

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What does equality of channel vectors establish? | Compare channel vectors with a declared similarity. Equal vectors identify the same representation even when outcomes disagree. |
| Practice | What must you decide before treating two altered call records as a positive pair for contrastive training? | Specify why the alteration preserves the information the representation should keep. Pairing unrelated opportunities can teach a misleading similarity. |

**Project check.** The output includes `shape` = `[4, 2]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-self-supervised/solutions/13.2.2.md).

[Return to the lesson](02-self-supervised/02-compare-representation-similarities.md#compare-representation-similarities)

<a id="answer-13-2-3"></a>

## 13.2.3 · Freeze representations for a linear probe

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | When should a representation be frozen for a linear probe? | Freeze the representation before fitting a classifier on scarce labels. Keep validation customers outside both fitting steps. |
| Practice | What should be allowed to change when testing a frozen representation with a linear probe? | Fit only the probe on the training labels. Keep the feature extractor fixed and evaluate on separate customers. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](02-self-supervised/solutions/13.2.3.md).

[Return to the lesson](02-self-supervised/03-freeze-representations-for-a-linear-probe.md#freeze-representations-for-a-linear-probe)

<a id="answer-13-3"></a>

## 13.3 · Decide which scarce labels to acquire

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Why evaluate active label acquisition on an independent sample? | Choose which unknown labels would teach the model most, then evaluate on an independently labeled sample. |
| Practice | An annotation queue selects a call for follow-up. At selection time should its missing outcome become a positive label? | No. Selection expresses a request for evidence. Mark the case pending until an independently observed label arrives. |

**Project check.** The output includes `percentile_interval` = `[0.2289, 0.3646]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-related-settings/solutions/13.3.md).

[Return to the lesson](03-related-settings/README.md#decide-which-scarce-labels-to-acquire)

<a id="answer-13-3-1"></a>

## 13.3.1 · Evaluate before each incremental update

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Which comes first in an incremental evaluation, prediction or update? | Make a prediction before incorporating the newly available outcome. Updating first lets the answer influence its own evaluation. |
| Practice | To measure an online learner, should a newly arrived outcome update the model before or after evaluating its earlier prediction? | First compare the stored earlier prediction with the outcome. Then update. Reversing the order lets the row influence its own evaluation. |

**Project check.** The output includes `outcome_available_after_days` = `10`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-related-settings/solutions/13.3.1.md).

[Return to the lesson](03-related-settings/01-evaluate-before-each-incremental-update.md#evaluate-before-each-incremental-update)

<a id="answer-13-3-2"></a>

## 13.3.2 · Separate tasks, domains and federated clients

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | Does a domain defined by channel also identify a federated client? | Treating channels as domains changes the question to transfer across channels. A channel field supplies no evidence of separate federated clients. |
| Practice | One client has two labeled calls and another has six. What weights give equal influence to each call in an aggregate? | Weight the client means by 2/8 and 6/8. Equal client weighting instead describes a typical client. |

**Project check.** The output includes `email` = `{"calls": 48, "positives": 15, "fraction": 0.3125}`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-related-settings/solutions/13.3.2.md).

[Return to the lesson](03-related-settings/02-separate-tasks-domains-and-federated-clients.md#separate-tasks-domains-and-federated-clients)

<a id="answer-13-3-3"></a>

## 13.3.3 · Compare training orders with a fixed budget

| Attempt | Question or exercise | Worked answer |
|---|---|---|
| Check | What should remain fixed when comparing two training orders? | Compare two training orders using the same customers, starting values and update budget. Reserve later customer cohorts for the frozen evaluation. |
| Practice | How would you test whether easy-first ordering helps without giving it a larger training budget? | Use the same training examples, number of updates, initialization policy and validation groups. Change the order and compare repeated runs. |

**Project check.** The output includes `sizes` = `[96, 96, 96, 96]`.

For the original practical quiz, compare your result with the [worked answer for the miniature](03-related-settings/solutions/13.3.3.md).

[Return to the lesson](03-related-settings/03-compare-training-orders-with-a-fixed-budget.md#compare-training-orders-with-a-fixed-budget)
