# Delivery and review record

<!-- reader-cue: review -->

> [!IMPORTANT]
> 🟪 🔍 **Review evidence.** Read completed checks together with their stated limits. Follow the linked evidence before treating a requirement as accepted.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

## Current release candidate

The [live chapter directory](chapters.md) gives the current count for every chapter. The [continuation review](continuation-review.md) identifies what was verified and which acceptance gates remain.

## Historical checkpoint 01 and subsequent pilot updates

The following record describes the earlier pilot snapshot. Its backlog and numeric assessment applied at that point.

Start at the [first course file](../32-getting-started-from-zero/01-files-and-folders/01-open-and-save.md). This checkpoint contains a working beginner pilot and project activities. The [manifest](../course-manifest.json) distinguishes authored pages from syllabus entries awaiting production. Its `path: null` entries are the numbered backlog. A draft page still needs integrated instructional review before release.

## What has been exercised

| Requirement | Artifact and observed evidence |
|---|---|
| A, G, H. Source reconciliation | [Numbered scope and K1–K41 inventory](scope.json), [original 19-page PDF and 13 dataset map](original-notes.md), [12 exact audit additions](audit-additions.md). Individual K bullet to lesson mapping and chapter-by-chapter research remain incomplete. |
| B, C. Navigation, examples and quizzes | [Chapter directory](chapters.md), [scope validator](../tools/check_structure.py), [inline runtime results](../evidence/lesson-runs.json), [arithmetic quiz tests](../tools/check_arithmetic.py). Broad coverage of all four teaching roles and readiness checks remains pending. |
| D.1. Manual and fitted rules | [First-run verification](../evidence/first-run-clean-environment.json). Threshold 3 gives one false alarm and four correct predictions out of five. Training scores of 2, 3 and 2 choose threshold 4. Two of three held-out predictions agree. |
| D.1. Cleaning | [Cleaning checks and counts](../evidence/cleaning-output.json). Seven training records produce five accepted rows, one duplicate and one invalid record. Reusing the training replacement of four on later orders leaves the valid count of 100 intact. |
| D.1. Production gate | [Tested artifact and runtime report](../projects/production-gate/evidence/run.json). The fitted local model reproduced the training pipeline's predictions, rejected malformed input and recovered after a schema mismatch. |
| D.2 and project integrity | [Pre-call model](../projects/pre-call/model.md), [HTTP service and recovery](../projects/pre-call/serving.md), [batch replay and delayed labels](../projects/operations/README.md). The raw contract reconciles 388 rows to 384 accepted, two duplicate and two quarantined. Four group-disjoint cohorts contain 96 records each. |
| E.1. Beginner review | [Independent AI walkthrough](../evidence/pilot-review.md). The initial score was 8/10. A [fresh reviewer retested the revised pilot](../evidence/pilot-retest.md) and completed all five rubric items independently, for 10/10. This was an internal simulation without a human beginner participant. |
| F. Environment and exports | [Tested package versions](../requirements-review.txt), [first-run PDF review](../evidence/first-run-review.md), [outlier and cleaning PDF review](../evidence/cleaning-review.md). Windows/CPU was exercised. PDF structure tags, assistive-technology tests, full external-viewer checks and other platforms remain pending. |

## Whole-course assessment

The following provisional score uses the complete course as its denominator. It measures the delivery shortfall as well as the evidence available in this checkpoint.

| Criterion | Earned | Maximum | Basis |
|---|---:|---:|---|
| Technical accuracy and evaluation integrity | 5 | 20 | The implemented split, calibration and policy checks cover a small portion of the numbered curriculum. |
| Beginner entry and progression | 4.5 | 18 | Worked entry route and arithmetic bridge. Later phases and many prerequisite bridges await writing. |
| Runnable practice | 4.25 | 17 | First examples and bounded projects exercised. Most required examples and notebooks still outstanding. |
| Assessment and transfer | 3.75 | 15 | Fresh cases, keys and retries in the pilot. Independent demonstrations and quizzes across the whole course outstanding. |
| Projects and operational judgment | 6 | 12 | Working decision, serving and monitoring activities. Capstone teaching, integrated monitoring and deployment transfer incomplete. |
| Scope and source traceability | 5 | 10 | Versioned numbered scope, source fingerprints, original PDF map and 41 subject inventories. Detailed canonical mapping incomplete. |
| Navigation, accessibility and maintenance | 4 | 8 | Working local navigation, schema, integrity checks and selected PDFs. Complete scope and accessibility review outstanding. |
| **Total** | **32.5** | **100** | Release requires at least 95 plus every critical gate. |

## Resume

1. Run `python tools/check.py` in the extracted course directory. For a changed source, compare [input hashes](source-inputs.json) and review all affected lessons, quizzes and exports.
2. Keep both pilot reviews with the revision history. The first AI review earned 8/10. After fixes to the route, stock adapter, retry inputs and runnable example, the fresh [pilot retest](../evidence/pilot-retest.md) earned 10/10 under §E.1. The first four rubric items earned 2 each. Transfer earned 2 across the five related stock tasks, including the independent retry and before/after contract digest. The separate production gate passed.
3. The next batch covers graphs, reading notation, Python, arrays, plots and tools. Continue with the first missing section in [default teaching order](learning-paths.md). Review each instructional unit against its fixture before expanding through the six phases. Use the complete [curriculum](reference/curriculum.md) for specialization and reference requirements.
4. Rerun the affected examples and answers. Run `python tools/check_lessons.py` and save its JSON output to evidence/lesson-runs.json before `python tools/index_course.py`. Run the structural and release checks separately. The manifest snapshots the distributed files, so rerunning a timing benchmark may change its fingerprint.
5. Produce a release ZIP only after the remaining course-wide review, all required solutions and both clean capstone runs satisfy §E.2. The checkpoint archive has a separate extraction report and hash beside it.

## Review ownership

The lead integrated the scope, arithmetic bridge, route, manifest and checks. Separate collaborators authored the beginner examples, the cleaning pilot and the projects. Within each authoring assignment the same agent covered tutor, graphics, graph, Python and page design responsibilities where relevant. After a server restart, replacement agents continued from saved files. A separate AI reviewer used the learner route. The stock exercise was revised after review found that its worked example exposed quiz-specific values. The retest exercised a separate pair of equally sized stock records with distinct IDs because the distributed stock CSV does not itself contain that pair. The transcript includes the pair and its observed output. The recorded internal walkthrough and tool runs are the evidence for this revision.

**Next incomplete teaching.** Complete the missing depth recorded in the [Chapter 1 tools review](chapter-one-tools-sources.md), then start Phase 3 at §4.1. The twelve audit topics have bounded supporting checks in the [audit matrix](audit-additions.md). Their complete numbered lessons and quizzes still require work.
