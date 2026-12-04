# Course review and release decision

<!-- reader-cue: review -->

> [!IMPORTANT]
> 🟪 🔍 **Review evidence.** Read completed checks together with their stated limits. Follow the linked evidence before treating a requirement as accepted.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

> [!IMPORTANT]
> The current editorial score is **82.25/100**. The production brief requires 95 and closure of every critical gate. The completed figure review earns the remaining 4.25 points for runnable practice and reproducibility.

## What changed

- All 538 teaching figures have individual visual judgments tied to the image, program and observed output. One incorrect proof illustration was replaced and checked independently. [Figure review](visual-code-review.md)
- The six-phase beginner route links 148 headings, including the complete Chapter 40 project. The route also links ten extra prerequisite headings as preparation. [Beginner route](beginner-route.md)
- New mathematical, classical and advanced workshops add solved changed-input tasks. Examples include matrix factorizations, optimizer traces, constrained model search, sequence inference, flow densities and adversarial-model gradients. [Foundations](foundation-depth-workshop.md), [classical methods](classical-method-depth-workshop.md), [advanced methods](advanced-depth-workshop.md)
- Additional CPU labs cover Gamma and quantile regression, structured sequence decoding, forecasting with seasonal regressors and Kalman updates, and actual local DVC/MLflow artifact restoration. [Supervised lab](../10-supervised-learning/labs/target-and-sequence.md), [forecasting lab](../19-time-series-analysis-and-forecasting/forecast-origin-lab.md), [local tracking lab](../26-mlops-and-machine-learning-engineering/local-tracking.md)
- On Ubuntu, Chromium exposed the named images and headings on the 573 pages checked in the accessibility-tree snapshot. Keyboard activation opened and closed 551 disclosures. [Accessibility review and limits](accessibility-release-review.md)

## Reviewers and production roles

Four collaborating agent instances covered the six roles in the production brief. The instance names below identify ownership and which reviews shared an agent.

| Production role | Agent instance | Evidence and cross-review |
|---|---|---|
| ML Expert Lead | root | Defined release gates, integrated the requirement ledgers and replayed the extracted course on Windows and Ubuntu. |
| ML Expert Tutor | scopereview | Inspected K1 through K20 objectives, authored prerequisite and transfer exercises, and independently checked the Gamma, quantile and sequence-decoding lab. |
| Graphics Expert Designer | visualaudit | Opened the actual raster figures, reviewed captions and replaced the mismatched proof diagram. Root independently inspected the replacement. |
| Graphs Expert Designer | visualaudit | Compared marks, values, units and labels to the program and observed output. This was the same reviewer as Graphics. |
| Python Expert | advancedreview | Ran worked and changed-input cases, tested forecasting identities independently, and documented platform and scope limits. Root separately checked HMM likelihoods, normalized densities and GAN gradients. |
| Page Design Expert | root | Built and checked the clickable six-phase route and ran browser accessibility-tree tests. Visualaudit independently checked route usability and corrected setup instructions. |

The per-objective findings are available in the [foundations review](k01-k20-depth-review.md) and [advanced review](advanced-depth-review.md). The [operations design workshop](operations-design-workshop.md) tests nine local decision cases. The [metric lab](../15-model-evaluation-selection-and-comparison/metric-contract-lab.md) checks tie handling and undefined denominators. A separate [HTTP and gRPC lab](../27-model-deployment-and-serving/transport-contract.md) exercises the same prediction, input checks and permissions through two real local servers.

## Participant availability

The course owner confirmed that independent participants were unavailable. There are no human beginner or screen-reader observations from this round. The participant and observer materials support an actual first attempt, a recorded barrier, and a different-input retry after a repair. [Participant tasks](independent-session.md) and [observer instructions](independent-session-observer.md)

## What the requirement review found

The team inspected material for every one of the 1,406 inventory requirements. For the original destinations, the K1 through K20 reviewers judged 482 substantive within the stated scope, 165 introductory and 16 mismatched. For K21 through K41 the corresponding counts were 173, 379 and 191. These are original-route observations. New work and corrected destinations are credited separately in the two review ledgers, with source checks and limits identified. A substantive case at an introductory scope does not certify advanced mastery or an independently verified source for every claim.

The [K34–K41 reconciliation](k34-k41-reconciliation.md) corrected all 50 mismatched destinations in that group. Thirty-five now have bounded worked applications. Fifteen lead to explicitly introductory material.

For the 141 original K21 through K33 mismatches, the [post-repair ledger](../evidence/advanced-depth/k21-k33-post-repair.json) records which now have a worked alternative and which still lack one.

After 24 K1 through K20 route corrections, the foundations ledger credits 495 bounded substantive treatments and 168 introductory treatments. All 16 original mismatches in those groups now have revised destinations. The tutor records 89 fresh primary-source or expanded-derivation checks and 574 open source-reconciliation items. For K21 through K33, 50 of the 141 original mismatches have a reviewed worked alternative, and 91 still lack one.

## Release criteria

Figure/code agreement now passes. Required instructional depth, technical correctness across the full declared scope, and research/review traceability are open. Some specialist requirements have a correct definition but no practical task that tests that specific method. Others have a practical example whose scope is narrower than its mapped objective. The requirement ledgers distinguish those findings from independently accepted teaching.

[Editorial rubric](release-decision.json) / [Verification commands](verify.md) / [All chapters](chapters.md)
