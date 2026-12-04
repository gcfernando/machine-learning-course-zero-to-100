# Accessibility and learner review of the Markdown release

<!-- reader-cue: review -->

> [!IMPORTANT]
> 🟪 🔍 **Review evidence.** Read completed checks together with their stated limits. Follow the linked evidence before treating a requirement as accepted.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

> [!NOTE]
> **Review status:** AI review and automated checks completed in the scopes below. Chromium on Ubuntu passed the navigation checks below. Independent human beginner and screen-reader trials remain open. This report does not establish WCAG conformance or mastery of the whole curriculum.

## What was reviewed

This review covers all 41 chapters, 00–40, and scans every Markdown file in the course, including docs, source records, solutions, practice pages and historical evidence. The final source inventory is linked below. The reference production brief is a source document containing structural samples and illustrative links; its examples are not learner navigation or claims about a live course website. Source quotations, historical evidence and chapter scope records retain their meaning.

The reviewer is an AI agent with programming and machine-learning knowledge. There were no human participants. For the first-topic exercises, changed-input predictions and attempt code were saved before opening the corresponding answer files during this review. Nine chapters (00, 04, 08, 12, 16, 20, 32, 33 and 40) were prior-author or prior-audit retests; the other 32 chapter samples had a different author. Prior technical expertise and inherited course context still apply to every sample. These are execution and task-following checks, not observations of a novice's learning experience.

## Markdown structure and visual consistency

The reusable [source checker](../tools/check_markdown_accessibility.py) checks one first-level heading per document, consecutive heading levels, closed fenced code blocks, nonempty image alternatives, table header cells, visible link labels and selected encoding/navigation errors. It found no remaining issues under those checks. All image alternatives were at least eight characters long. That length check is a useful prompt for review, not a judgment that every description explains its image adequately.

Preserving heading hierarchy helps readers navigate with assistive technology. Complex images also need an appropriate text explanation or underlying data; merely filling an alt attribute is insufficient. The course supplies nearby explanations, code and many explicit values, and the sampled figures were checked against that context. [W3C heading guidance](https://www.w3.org/WAI/tutorials/page-structure/headings/) and [complex-image guidance](https://www.w3.org/WAI/tutorials/images/complex/) explain these distinctions.

Actual learner-page styling was applied to **1,628 Markdown pages across all 41 chapters**. Existing quiz and fresh-retry prompts use labeled TIP blockquotes; existing worked-answer and chapter-introduction paragraphs use labeled NOTE blockquotes. Disclosure summaries have strong emphasis. The full [style inventory](../evidence/accessibility/learner-style-changes.json) lists each edited page and its cues. Color is supplied by the reader's Markdown theme; the visible labels and wording carry the meaning. The exact headings, anchors, fenced code and answer links were preserved. Other Markdown was scanned; reference records, metadata and historical evidence were not indiscriminately decorated.

The course's structural validator passed all **538 instructional figure/code pairs and quiz destinations** after the styling changes. Separately, 22 skipped supporting heading levels were repaired without changing their text or anchor names, and three navigation lines with a corrupted separator were corrected. Existing status caveats in the root README and chapter directory gained labeled NOTE blocks. [Recorded bounded corrections](../evidence/accessibility/style-changes.json) distinguish these fixes from the larger style pass.

Tables have header cells throughout this inventory. This test does not establish that every complex relationship has the right scope or associations in every renderer. Table headings and meaningful reading order are part of the [W3C table guidance](https://www.w3.org/WAI/tutorials/tables/). Theme-dependent contrast also requires testing in the actual reader; W3C describes minimum contrast of 4.5:1 for ordinary text and 3:1 for large text. [Contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

## Exercises attempted across all chapters

The sample is one first-topic exercise in each chapter. The reviewer read the visible explanation, changed the requested input, predicted a result, executed independent attempt code, then checked access to and agreement with the answer. Chapter 33's answer is an inline disclosure; other sampled answers are reached through separate Markdown links. Raw predictions, code, stdout, failures and recovery evidence are retained in the [attempts saved before answers](../evidence/accessibility/learner-attempts-before-answers.json) and [execution results](../evidence/accessibility/learner-results.json).

Forty sample exercises ran in the base interpreter. Chapter 18 first failed because torch was absent. Its chapter correctly specifies a separate CPU dependency environment; retrying with the existing staged torch 2.6.0+cpu environment produced 9.0. No fresh torch installation was performed by this reviewer. Chapters 17 and 25 deliberately exercise invalid inputs and were followed by successful valid-input recovery. Their expected exceptions are retained in the results.

The changed-query test in Chapter 10 computed the correct constant baseline, ten, but exposed a stale printed label of 3.5 when the query was 2.25. The tooling reviewer corrected the dynamic label in all 20 affected lessons/scripts and reran them. This review then reran the sampled lesson and observed `fresh input 2.25 [10.0]`. Chapter 35's prose described one still-operating machine, while flags `[1, 0, 1, 1, 0]` contain two censored records; the prose now matches the data.

| Chapter topic sampled | Execution outcome | Reviewer familiarity |
|---|---|---|
| [00.1](../00-start-here-and-choose-a-learning-path/01-how-the-course-is-organized/README.md) | Passed | Prior author/audit retest |
| [01.1](../01-prerequisites-programming-and-tooling/01-python-for-machine-learning/README.md) | Passed | Different author; technical knowledge |
| [02.1](../02-mathematical-foundations/01-linear-algebra/README.md) | Passed | Different author; technical knowledge |
| [03.1](../03-probability-and-statistics/01-probability-theory/README.md) | Passed | Different author; technical knowledge |
| [04.1](../04-machine-learning-fundamentals/01-what-is-machine-learning/README.md) | Passed | Prior author/audit retest |
| [05.1](../05-problem-framing-and-data-collection/01-problem-definition/README.md) | Passed | Different author; technical knowledge |
| [06.1](../06-exploratory-data-analysis-eda/01-goals-of-eda/README.md) | Passed | Different author; technical knowledge |
| [07.1](../07-data-cleaning-and-preprocessing/01-handling-missing-values/README.md) | Passed | Different author; technical knowledge |
| [08.1](../08-feature-engineering-and-feature-selection/01-categorical-encoding/README.md) | Passed | Prior author/audit retest |
| [09.1](../09-data-splitting-validation-strategy-and-data-leakage/01-purpose-of-splits/README.md) | Passed | Different author; technical knowledge |
| [10.1](../10-supervised-learning/01-baselines/README.md) | Passed after label correction | Different author; technical knowledge |
| [11.1](../11-ensemble-learning/01-ensemble-principles/README.md) | Passed | Different author; technical knowledge |
| [12.1](../12-unsupervised-learning/01-clustering/README.md) | Passed | Prior author/audit retest |
| [13.1](../13-semi-supervised-and-self-supervised-learning/01-semi-supervised/README.md) | Passed | Different author; technical knowledge |
| [14.1](../14-model-training-and-optimization/01-loss-functions/README.md) | Passed | Different author; technical knowledge |
| [15.1](../15-model-evaluation-selection-and-comparison/01-classification-metrics/README.md) | Passed | Different author; technical knowledge |
| [16.1](../16-interpretability-and-explainable-ai-xai/01-foundations/README.md) | Passed | Prior author/audit retest |
| [17.1](../17-responsible-ai-fairness-privacy-and-security/01-governance/README.md) | Passed | Different author; technical knowledge |
| [18.1](../18-deep-learning/01-neural-network-fundamentals/README.md) | Passed after documented torch recovery | Different author; technical knowledge |
| [19.1](../19-time-series-analysis-and-forecasting/01-time-series-fundamentals/README.md) | Passed | Different author; technical knowledge |
| [20.1](../20-natural-language-processing-nlp/01-text-preprocessing/README.md) | Passed | Prior author/audit retest |
| [21.1](../21-computer-vision-cv/01-image-fundamentals/README.md) | Passed | Different author; technical knowledge |
| [22.1](../22-recommender-systems/01-fundamentals/README.md) | Passed | Different author; technical knowledge |
| [23.1](../23-generative-ai-and-foundation-models/01-generative-modeling-foundations/README.md) | Passed | Different author; technical knowledge |
| [24.1](../24-reinforcement-learning/01-key-concepts/README.md) | Passed | Different author; technical knowledge |
| [25.1](../25-machine-learning-system-design/01-design-process/README.md) | Passed | Different author; technical knowledge |
| [26.1](../26-mlops-and-machine-learning-engineering/01-mlops-foundations/README.md) | Passed | Different author; technical knowledge |
| [27.1](../27-model-deployment-and-serving/01-deployment-patterns/README.md) | Passed | Different author; technical knowledge |
| [28.1](../28-monitoring-and-maintenance/01-monitoring-signals/README.md) | Passed | Different author; technical knowledge |
| [29.1](../29-distributed-and-scalable-machine-learning/01-data-processing/README.md) | Passed | Different author; technical knowledge |
| [30.1](../30-practice-datasets/01-how-to-use-these-datasets/README.md) | Passed | Different author; technical knowledge |
| [31.1](../31-practical-projects-and-real-world-applications/01-beginner-projects/README.md) | Passed | Different author; technical knowledge |
| [32.1](../32-getting-started-from-zero/01-files-and-folders/README.md) | Passed | Prior author/audit retest |
| [33.1](../33-math-bridge/01-arithmetic/README.md) | Passed | Prior author/audit retest |
| [34.1](../34-probabilistic-ml-and-uncertainty/01-uncertainty-and-decisions/README.md) | Passed | Different author; technical knowledge |
| [35.1](../35-survival-and-time-to-event-analysis/01-time-to-event-data-and-observation/README.md) | Passed | Different author; technical knowledge |
| [36.1](../36-search-and-information-retrieval/01-lexical-retrieval/README.md) | Passed | Different author; technical knowledge |
| [37.1](../37-audio-and-speech-ml/01-signals-representations/README.md) | Passed | Different author; technical knowledge |
| [38.1](../38-research-and-experimental-practice/01-read-and-plan/README.md) | Passed | Different author; technical knowledge |
| [39.1](../39-mastery-assessments-and-capstones/01-readiness-and-spaced-review/README.md) | Passed | Different author; technical knowledge |
| [40.1](../40-clean-your-first-dataset/01-read-the-raw-order-files/README.md) | Passed | Prior author/audit retest |

This sample does not cover every quiz, every specialized method or every learner's environment. The course's broader execution/link checks and separate setup and advanced-lab reviews provide additional evidence with their own scopes.

## Independent practical cross-review: Chapter 29

The reviewer executed `python 29-distributed-and-scalable-machine-learning/distributed_cpu.py` from the course root. Two real worker processes handled 40 records each; the test detected an actual worker exit, started new processes and reproduced uninterrupted training. Final weights were approximately `[2.9999409971, 1.9999779616]`; serial, parallel and resumed results agreed with maximum difference zero. The run rejected a corrupted checkpoint, passed unequal-shard aggregation for 40/39 rows and recorded the actual source/data hashes. Elapsed timings describe this small local run, not multi-host performance.

The weighted-gradient reasoning was checked independently: local means 1 and 3 on shards 20 and 60 give `(20 * 1 + 60 * 3) / 80 = 2.5`, then weight `1 - 0.1 * 2.5 = 0.75`. A personal temporary copy changed only the committed step counter from 20 to 19 while keeping the twenty completed fitting updates. It failed the final resumed-versus-uninterrupted assertion as predicted. This demonstrates that approved bytes can still describe inconsistent state.

The companion task now explains that the script's checkpoint is temporary and tells learners how to construct that counterexample in a personal script copy. Its old timing sentence is explicitly labeled an earlier author run. Answer and retry disclosures were accessible in the source during this cross-review; this lab was not a blinded trial. The actual command, returned process IDs, failure trace, calculations and limitations are in the [cross-review evidence](../evidence/accessibility/distributed-lab-cross-review.json).

## Rendering and image checks

The static rendering inventory records the actual source list, widths, page counts, text extraction and code comparisons. It includes all 41 chapter introductions, one instructional page per chapter, all Markdown table pages at the run snapshot, and main directories. Sources were rendered at **390 and 800 points**, using PyMuPDF Story with an explicit local stylesheet, expanded disclosures and local image files. These point widths are static document dimensions, not browser CSS viewports. No HTML or PDF is delivered; evidence consists of JSON and PNG snapshots. [Static layout evidence](../evidence/accessibility/static-render-layout.json)

AI visual inspection covered contact sheets of all 41 first-topic figures and selected individual figures/static pages. Labels, units or visible values supplement color in those sampled diagrams. Chapter 08's diagrams had literal question marks in separator positions even though their text alternatives were correct. Thirty PNGs were rebuilt from their unchanged published alternatives, and the representative corrected diagram was inspected at full size. The [refresh inventory](../evidence/accessibility/feature-figure-text-refresh.json) lists the exact captions and source pages. Dense labels seen at contact-sheet scale were not treated as proof of full-size or zoom accessibility.

An initial static stylesheet clipped four narrow long-code examples. The renderer's supported `overflow-wrap: break-word` rule was then applied to preformatted and inline code, followed by a full rerender and text comparison. The final rerun covered **133 source pages and 266 layout cases**, with zero missing-code flags and zero text-outside-page cases at both widths. The evidence records PyMuPDF 1.26.7 and the complete stylesheet. Course Python source and displayed snippets remained unchanged.

Native Windows Chrome and Edge both failed during headless GPU/renderer startup before a test page could be evaluated. On Ubuntu, Chromium 159.0.8154.6 rendered a chapter introduction and a first-topic lesson for every chapter. The 82 pages passed at viewport widths of 390 and 1,100 CSS pixels (164 cases). Images loaded with alternative text and pages fit the viewport. The first Tab key reached a visibly focused link on the initial page, and Space toggled a disclosure in each of 82 cases that contained one. These results apply to the temporary local Markdown wrapper and stylesheet in this test. Human screen-reader navigation, task comprehension and the behavior of other Markdown readers remain open. [Browser test script](../tools/check_linux_browser.py) and [interactive results by page and width](../evidence/accessibility/linux-browser-smoke.json)

## Reproduce the source checks

From the course root, with the pinned review requirements installed, run:

```text
python tools/check_markdown_accessibility.py
python tools/check_structure.py
```

To retain a fresh source snapshot, use:

```text
python tools/check_markdown_accessibility.py --output evidence/accessibility/markdown-inventory.json
```

The [Markdown inventory](../evidence/accessibility/markdown-inventory.json) is the authoritative file list and counts for this review snapshot. Its zero findings refer to the specific source checks described above. Human assistive-technology trials and independent beginner observations remain open.

Independent participants can use the [task sheet and observation form](independent-session.md). The course owner confirmed that independent participants were unavailable for this review. Human beginner and assistive-technology sessions remain unperformed.

## Browser accessibility tree

Chromium exposed headings, named links, image alternatives and a main landmark on the 573 distinct pages in this review snapshot (all numbered teaching pages and four navigation/task pages). The keyboard test opened and closed 551 disclosures. The tree contained 1,532 headings, 5,775 links, 548 images and 30 column headers. These are browser observations using a local Markdown rendering. No participant used a screen reader in this test. [Page fingerprints and results](../evidence/accessibility/browser-accessibility-tree.json) / [Test program](../tools/check_browser_accessibility_tree.py)

## Independent route review after checkpoint 04

A second agent inspected the six-phase clickable route and its first setup pages. The route now explains returning from prerequisite previews and using the selected virtual-environment interpreter whenever a later lesson shows `python`. The entry setup page records tested Windows/Ubuntu evidence and Python 3.12. The regenerated route passed all six phases, 148 ordered headings and ten additional prerequisites. Fresh chapter replay passed nine Chapter 32 and twelve Chapter 33 inline cases. [Review and source fingerprints](../evidence/visual-code/route-cross-review.json)
