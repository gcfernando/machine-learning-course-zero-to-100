# 📋 Course release review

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
> All **577 numbered curriculum headings** in **41 chapters** have worked pages. The automated test inventory contains **538 instructional headings**, including two additional pilot units. Technical verification and course-level acceptance are separate decisions. The available evidence supports a verified checkpoint; the production brief requires at least 95/100 and all critical gates for a final release.

## Current review

The full visual audit checked all 538 figures, corrected the triangular-sum diagram and closed the figure/code gate. The clickable beginner route now covers the complete six-phase sequence and the preparation needed before each lesson. Participants were unavailable for human beginner and assistive-technology trials. [Current review](checkpoint-05-review.md)

## Checkpoint 04 record

| Area | Work completed | Evidence |
|---|---|---|
| Beginner route and accessibility | A reviewer attempted one first-topic task in every chapter. The team reviewed Markdown structure course-wide, styled worked lessons and worksheets, and tested narrow and wide static layouts. Ubuntu Chromium passed 164 interactive layout cases. | [Reviewer roles, outcomes and limits](accessibility-release-review.md) |
| Platform setup | Windows and Linux are the two supported targets for this review. Their setup report distinguishes the operating system, CPU/runtime, interpreter, environment, commands and observed results. | [Setup evidence](setup-release-review.md) |
| Curriculum traceability | All 1,406 K1–K41 inventory items now have a worked-heading destination. Fifty-six worked explanations were added after a source search found gaps. An editor selected a destination for every item. The independent reviewer found substantial treatment at 22 of 41 sampled destinations and introductory treatment at 19. | [Subject index](subject-inventory.md) · [Independent sample](traceability-cross-review.md) |
| Advanced practice | Local processes exchange gradients and recover from an interrupted run. An exported vision classifier is reloaded with ONNX Runtime. An actual offline decoder transcribes a licensed speech fixture. A separate federated-learning exercise clips client updates and accounts for the privacy budget. | [Advanced applications review](advanced-release-review.md) · [Privacy exercise](../17-responsible-ai-fairness-privacy-and-security/federated-privacy.md) |
| Capstones and data | The fitted service writes a durable ledger. A child process stops with an open transaction, after which committed predictions survive and conflicting replays are rejected. An optional source audit verifies the actual UCI Bank Marketing CSV. | [Ledger exercise](../projects/pre-call/ledger.md) · [Source contracts](../30-practice-datasets/source-cards.md) |
| Examples and exercises | The runner now checks 14 previously unasserted expected outputs. An independent verifier replays 474 example, quiz and retry cases across 158 units. Other suites verify the older exercises and qualitative reasoning. | [Worked-case evidence](../evidence/worked-case-replay.json) · [Statistics and cleaning review](ch03-ch07-exercise-review.md) · [Independent check of 36 pilot exercise and retry pairs](pilot-exercise-cross-review.md) |
| Packaging | Learner documentation is Markdown. Code, notebooks, data, figures, model artifacts and JSON evidence accompany it. The two older PDF guides remain available in historical checkpoint 03. | [Verification commands](verify.md) · [Exact check inventory](../tools/verification-plan.json) |

## What a passing check establishes

The structure check binds headings to their stable IDs outside fenced examples, verifies the prerequisite graph, and compares each code block's hash with its recorded execution. All 538 PNG/code pairs also passed image, ownership and execution-fingerprint checks. An agent visually reviewed 29 of those figures. [Visual audit](visual-code-review.md)

The link checker resolves local filenames with exact case and tests Markdown fragments against the declared renderer. The lesson runner verifies 537 expected outputs plus an intentional error followed by a successful recovery. The 47 earlier chapter and project checks are preserved as a named group in the verification plan. Extra suites are reported separately.

The course was reviewed by a lead and three collaborating agents. Reviewers independently checked other authors' examples, including survival calculations, the fitted ledger and a distributed checkpoint counterexample. Where a reviewer previously authored a chapter, its evidence is labeled accordingly. The [historical pilot retest](../evidence/pilot-retest.md) scored 10/10 on its five tasks. The broader walkthrough supplies one attempt per chapter; it does not supply independent human learning outcomes for every lesson.

## Checkpoint 04 release limitations

1. **Independent learning and assistive-technology evidence.** The team can demonstrate code execution, source structure, readability defects and selected navigation behavior. A human participant using their own assistive technology or learning the full route has not supplied observations. The accessibility report identifies the tested renderers, sizes and interactions.
2. **Depth and source acceptance.** A link for each inventory item makes gaps inspectable. Of the 1,406 selected destinations, 1,365 await independent depth review. The 19 initially introductory results now have [worked transfer exercises and solutions](subject-transfer-workshop.md). Independent human learning outcomes remain unobserved. The independent cross-review records concrete cases and the limits of sampling.
3. **Generalization of advanced demonstrations.** The local labs establish behavior on their stated fixtures. They do not measure performance on physical edge hardware, across multiple physical hosts or across a representative speech population. These are explicit boundaries on claims. The CPU route is available without those resources.

Checkpoint 04 received **78/100** under the production brief. The local capstones earn full project credit. The other six categories earn three quarters of their respective weights for the specific limits recorded in the rubric. The final archive verification is distributed beside the ZIP so it can include the digest of the actual archive. [Start learning](../00-start-here-and-choose-a-learning-path/README.md) · [Browse chapters](chapters.md)
