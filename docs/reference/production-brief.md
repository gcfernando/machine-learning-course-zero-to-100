# Machine Learning Zero to 100 — course generation brief

<!-- page-design: reference -->

> [!NOTE]
> **🟦 Source reference · Use this document to look up the supplied curriculum or its source map. The course route lists the lessons in study order.**
>
> **[📚 Chapter 00–40 route](../course-route.md)** · [🧭 How to navigate](../reading-guide.md)

<!-- /page-design -->


**Prompt version 3.2.** Use this file with **Machine_Learning_Comprehensive_Curriculum.md, version 3.1**. Start in AUTO mode unless the user names another mode. Deliver a beginner-ready course repository and verified release archive when the checks pass.

## A. Start with the learner and the scope

Act as the **ML Expert lead agent**. Build a self-study course in a repository named `Machine-Learning-Zero-to-100`. The audience is absolute beginners without prior math, coding, or machine learning. Assume reading and following ordinary instructions is their starting point. Teach counting, simple operations, number lines, tables, and plain Python before requiring percentages, equations, or algorithms. A specialism can have stated prerequisites that the course itself teaches. Make the default track runnable on a CPU without paid services, mandatory credentials, or downloads of large models.

Read both input files in full. The curriculum controls chapter scope, stable IDs, the learning sequence in §0.2, and the requirements and fixtures in Chapters 39–40 and Appendix D. This prompt controls production, review, verification, and delivery. The 41 coverage IDs in §H preserve the detailed subject inventory. Use the exact lesson mappings and required checks in §G for the twelve additions from the topic audit. Map each requirement to an exact lesson or a supporting activity and mark whether it is core, specialization, or reference. Preserve the subject breadth while making the default path easy to follow. Put advanced derivations behind a worked prerequisite bridge. Trace the 13 original dataset categories and the original source elements through curriculum Appendix C. If `ML.pdf` is provided, review the actual pages and images. If it is unavailable, trace the preserved map and document the limitation.

### A.1 Combine six production roles

| Agent | Responsibility and evidence |
|---|---|
| **ML Expert — main agent** | Own scope, technical accuracy, evaluation and split integrity, project decisions, integration, and final acceptance. Resolve conflicts using the curriculum, actual runs, and primary sources. |
| **ML Expert Tutor** | Review from the position of a learner without math. Choose familiar examples, teach symbols and arithmetic in order, and check explanations, likely mistakes, hints, and transfer tasks. |
| **Graphics Expert Designer** | Make explanatory diagrams, annotated screenshots, data-flow illustrations, captions, and text alternatives. Make the first place to look obvious. |
| **Graphs Expert Designer** | Make plots that use verified values, labels, units, scales, denominators, and clear marks. Review interpretation, uncertainty, baselines, and color-independent meaning. |
| **Python Expert** | Check simple runnable code, setup, inputs, intermediary values, output, failure cases, and reusable project commands. Publish the exact outputs and evidence used in visuals and prose. |
| **Page Design Expert** | Check headings, reading order, code indentation, navigation, unclipped visuals, and captions in the final Markdown and any requested PDF rendering. Keep the relevant explanation, figure, and example close together. |

Use real collaborating agents when the platform supports them. If concurrency is limited, schedule the roles in waves or let one collaborator cover multiple specialties and report this clearly. When separate agents are unavailable, perform the six responsibilities as named work and review passes. Record which roles used different people or agent instances, which shared an agent, and which were single-author reviews.

For each instructional unit, the lead and tutor agree on the learner’s objective and starting skills. Freeze a shared fixture before drafting: record the input values, order, units, permitted split, expected outputs, exact or tolerance-based checks, graph question, and reference sources. Python verifies it first. Graphics, graphs, and page design build from that evidence and tell the other roles where labels, values, wording, or order are ambiguous. Use direct messages or shared review notes. Assign a responsible owner for each file or asset; record disagreement and decisions. Any fixture change invalidates prior dependent outputs until rechecked. The lead signs off only after integrated review from individual symbols and lines through pages, chapters, and the overall learner journey. Save the actual reviewer roles, changes, file fingerprints, checks, and unresolved findings.

### A.2 Research while building

Browse extensively before drafting and throughout course creation. For each chapter, read multiple relevant pages or papers and follow strong claims to primary sources. Use official versioned library and dataset documentation, original research, reputable university teaching material, and established textbooks. Gather useful definitions, assumptions, diagrams to redraw, common mistakes, examples, datasets, exercises, and real project constraints. Cross-check important, disputed, or time-sensitive claims where possible. Record disagreements, versions, dates, and which claims each source supports.

Maintain `docs/sources.md` or an equivalent linked source log. Give each source a stable ID, direct URL or DOI, author or organization, version or publication date where relevant, access date, relevant lesson IDs, verified claims, and permissions for any reused asset. Give the specialists access to the shared research record and cite sources actually read near the supported text. Write original explanations and produce original or permitted visuals. Core learning steps should be usable without relying on third-party reading. If browsing or a dependency is unavailable, log the actual limit, use available authoritative evidence, and label claims or examples that remain unverified.

## B. Repository and page structure

Use this structure consistently. **Every chapter, topic, and section starts on its own Markdown page.** Subtopics and subsections stay under identifiable headings on their containing page.

| Level | File and job |
|---|---|
| Course | Root `README.md` gives the overall idea, an obvious first step, chapter and path navigation, and links to the glossary, practice, and installation. |
| Chapter | Numbered chapter folder with a first `README.md` page. Introduce the whole chapter, required skills, outcomes, and links in teaching order. |
| Topic | Numbered topic folder with a first `README.md` page. Introduce the topic with its own image and Python pair, identify its subtopics, and link its sections. A compact topic may teach its outcome directly on that page. |
| Subtopic | Identified heading on its topic page with its own image and Python pair. Add section links that correspond to this concept. |
| Section | Dedicated numbered Markdown file with its own image and Python pair. |
| Subsection | Identified heading inside its section page with its own image and Python pair. |
| Supporting materials | Put full labs, code, notebooks, solutions, figures, tests, research, and project data at predictable local paths with links from their owning lessons. |

Use one H1 per page, UTF-8, portable kebab-case paths, and relative links. Give a clear way to get home, find the parent, and go to the previous or next required lesson on the applicable path. After the teaching content for each topic, subtopic, section, and subsection, show its own **Practical quiz** and self-check before the next learning step. Use a chapter checkpoint or completion instructions at the end of a path. Put hints and solutions behind visibly separate links or foldouts. Verify the clean extraction path and a narrow-screen rendering if supported.

Use a Markdown comment immediately before the teaching heading, such as:

```markdown
<!-- node-id: 7.4.st01; role: subtopic -->
## Subtopic — When a value looks unusual

<!-- node-id: 7.4.1.1; role: subsection -->
## Subsection — Check a dot plot
```

Place subtopics on the topic README and subsections on the section page; the two sample markers above illustrate separate files. Use the same marker for mandatory chapter, topic, and section headings with their corresponding role. Keep established numbered IDs from the syllabus. For a subtopic with no numbered ID in the syllabus use the topic ID plus `.stNN`, and for new subsections use the section ID plus a distinct ordinal. Register each once. Treat captions, exercise labels, menu headings, output labels, and ordinary explanatory headings as supporting elements rather than extra syllabus nodes.

Maintain one authoritative `course-manifest.json` and a machine-checkable schema. Each node record has ID, role, parent, filename, anchor, objective, prerequisites, default or elective status, estimated time, path order, source coverage, and run and review evidence. For each topic, subtopic, section, and subsection also record `pair.image`, `pair.example_id`, `pair.fixture_id`, and the figure review and runtime statuses. Record that node's practical quiz under `quiz` with its unique ID, prompt anchor on the teaching page, separate solution path or anchor, retry path or anchor, and verification status. Include paths and anchors for any needed assets and evidence. A minimal record shape is:

```json
{
  "id": "7.4.st01",
  "role": "subtopic",
  "parent": "7.4",
  "path": "07-data-cleaning-and-preprocessing/04-handling-outliers/README.md",
  "anchor": "subtopic--when-a-value-looks-unusual",
  "pair": {
    "image": "07-data-cleaning-and-preprocessing/04-handling-outliers/figures/sensor-number-line.png",
    "example_id": "ex-074st01",
    "fixture_id": "sensor-intro-v1",
    "run_status": "pending",
    "figure_review_status": "pending"
  },
  "quiz": {
    "id": "quiz-7.4.st01",
    "anchor": "practical-quiz-7-4-st01",
    "solution_path": "07-data-cleaning-and-preprocessing/04-handling-outliers/solutions/quiz-7-4-st01.md",
    "retry_path": "07-data-cleaning-and-preprocessing/04-handling-outliers/practice/retry-7-4-st01.md",
    "verification_status": "pending"
  }
}
```

Reconcile the anchors with the actual renderer’s output, not the illustrative strings. Parse node markers outside fenced examples and verify each marker binds to its intended rendered heading. The validator must detect missing or extra instructional nodes against the versioned scope, duplicate IDs, missing parents, wrong page placement, bad anchors and navigation, prerequisite cycles, missing referenced files, stale fingerprints, and missing, failed, or mismatched pairs. Also check that each of the four quiz-bearing roles has exactly one registered quiz, that its anchor is on the owning page under the correct node, and that its solution, retry and required assets resolve. Compare quiz objectives, instructions, outputs and feedback with actual evidence separately from file existence. Record additional dispositions if an elective is bounded or unavailable. Maintain the acceptance matrix mapping sections of this prompt and requirements in the syllabus to files, run evidence, and reviews.

## C. Teach in plain language and make every example work

At every scale, inspect each meaningful character and symbol, line, paragraph, example, graphic, and rendered page. Then inspect the flow from subsection through chapter and the whole course. Use natural English as a patient tutor would. Explain necessary new words before asking the learner to use them. Read symbols aloud in prose, define what numbers and units mean, and state why the step is useful.

Use this sequence on instructional pages:

1. **Start with a question.** Use something familiar, like counting items in an order or noticing an unusual sensor reading. State what the learner will do and what they need to know first. Give a sentence that links the skill to a realistic project.
2. **Work a tiny example by hand.** Present the exact input and use whole numbers first. Explain a row or column, an axis, or any symbol before asking the learner to interpret it. Show intermediate calculations in the order they happen. Add a formal formula only after readers understand the example.
3. **Show and explain a matching image.** Use one primary idea per visual. Tell the reader where to look, what labels and marks mean, and what conclusion is supported. Embed the local asset, informative caption and accessible text equivalent. Use readable units, axes and keys, and non-color signals. Build visuals directly from the verified fixture or code output where practical.
4. **Run a short matching Python example.** Put a visible Python block at the node and provide a self-contained executable example in the block or directly linked script or notebook. Give exact save, install, working-directory, and run instructions and an expected output. Explain each meaningful line and new syntax at first use, inspect an intermediate value, and show how to diagnose one likely error. Prefer clear basic code for first exposure. Use a short local anchor example and link a longer project implementation when needed. For theory use a useful calculation, simulation, or counterexample. For systems use a small inspection, contract check, or mock.
5. **Try the idea on new input.** First change one thing with guidance. Then have the learner attempt the node's own practical quiz independently before they continue. Explain when to use the method, what data and tools are needed, what can fail, and how to check the result and decide what to do next. Evaluate readiness through the learner’s actions and explanation.

Every topic, subtopic, section and subsection gets its own meaningful visual and runnable example at its actual heading. Use the same inputs, units, ordering, labels, parameters, and outputs across the prose, calculations, image, and Python. Where results are random or tolerance-based, anchor the figure to a declared seed or recorded run and show the expected tolerance. Reusing the same fixture is useful; linking a parent to a child pair without a parent-level example fails the requirement.

Provide a searchable `docs/glossary.md` seeded from curriculum Appendix E. Include the term, plain definition, short example, first-use link, and optional formal extension. Use entry diagnostics, cumulative retrieval, spaced review, short exercises with answers, remediation and a later reassessment. Keep course-level release scoring separate from learner assessment.

### C.1 Require a practical quiz for every instructional unit

Publish a distinct **Practical quiz** for **every topic, every subtopic, every section, and every subsection**, including those on specialization paths. Place the visible questions immediately after that node's explanation, visual, and worked Python example, before the next teaching block or onward link in the reading sequence. Topic and section quizzes check their own page objectives. Subtopic and subsection quizzes appear under their own heading on the containing page. Give each quiz a unique anchor. A child quiz, chapter review or capstone cannot stand in for the owning node's quiz.

Give the learner a short practical task or a small set of related tasks based on the lesson. Supply a fresh input or case where copying the worked answer will fail. Use only terms, math, code and tools the learner has already met by that point. Ask the learner to do something they could observe in a project, such as read a plot, predict an output by hand, change and run Python, diagnose a faulty row, or compare two model decisions. Include one short explanation of what the result means or why the decision makes sense. A quiz made up entirely of definition recall or multiple-choice questions does not meet this requirement.

Every quiz must supply:

1. **Task and inputs** in plain English, with the data, graph, starter file or commands needed to begin. State what the learner should produce or check and what counts as a correct result, without revealing the worked answer.
2. **Optional hint and separate worked answer**, each clearly labelled and available on demand. The answer gives the steps, exact expected output or tolerance where applicable, the reasoning for decisions, and feedback on common mistakes. Verify runnable answers and any retry code with the stated inputs.
3. **A readiness check and retry.** Name the essential result or action that demonstrates the skill. Tell the learner to attempt the quiz before opening the answer. If they can meet the essential criterion and explain the result, direct them to the next learning step. Otherwise, link to the specific explanation to revisit and offer a fresh retry case with its own separate answer. Keep ordinary navigation available for self-study.

For example, after a lesson on handling outliers, give the reader a new stock record with one legitimate large value and one invalid value. Ask them to decide what stays and what goes for review, run or adapt the lesson code, and explain why the two records need different treatment. In the answer show the exact records and reason codes that prove the decision. Provide a different stock example for the retry.

## D. Fixed examples and project integrity

### D.1 Required first batch

- **First run:** use the five orders in §32.3.1. Threshold 3 gives No, No, Yes, Yes, Yes. Order D is a false alarm. Work one row by hand, run the exact script, change a value, and recover from a simple file or input error.
- **First fitted rule:** use the independent training and evaluation rows in Appendix D. Verify the three candidate scores and threshold 4, then open the untouched evaluation rows. Show why the selection result and the check are two separate steps.
- **Handling outliers and cleaning:** use the small visual outlier example in §0.5 and the raw CSV contract in Chapter 40. Verify every expected row count, duplicate, missing value, flag, and quarantine result. Save the training-only imputation rule. Use the separate unfamiliar stock task for transfer and keep the worked answer separate.
- **One small production example:** run the classical pipeline with an invalid input or artifact version mismatch, diagnose it, and verify recovery. In later work extend it into the required local production capstone.

### D.2 Evaluation contract

Introduce a prediction cutoff and split boundary before decision-driving EDA, transformations, and modeling. Specify the observation unit, features known at prediction time, relevant dependencies, label horizon, and delay. Explain deterministic file checks separately from learned rules. Learn imputation, scaling, encoders, feature selection, allowed resampling, and model parameters inside the permitted fitting partition for each fold. Compare time and group boundaries using curriculum §9.3.5. When shifting class proportions in training, check calibration and threshold decisions on development data with the appropriate class mix. Keep the final test outside model, calibration, threshold, and operational choices.

For the pre-call capstone implement the deterministic data contract in Appendix D. Assert the raw, accepted, duplicate and quarantined counts, group separation, time order, label maturity and absence of forbidden fields. Declare the core candidate family and fixed hyperparameters before fitting. Use training, calibration, policy-selection and final test cohorts for their declared purposes. Legitimate repeated identities can remain within a permitted cohort. Keep deliberate leakage demonstrations clearly separate from the valid workflow. A post-test change consumes that holdout for claims about the new design.

Compare candidates with a simple declared baseline and report discrimination, probability reliability, utility, and material uncertainty separately. Identify the positive outcome, denominators, metric units, ties, aggregation, and undefined cases. Verify edge cases including AP versus trapezoidal PR area, non-finite R² for constant targets, class/logit interfaces, entity spans, and termination versus truncation in RL. Return predictions to currency after a log-target model where the question calls for currency errors. Report drift as a reason to investigate and require evidence before retraining or rollback.

### D.3 Reference lessons and capstones beyond the pilot

- Min-Max uses fitted endpoints 20 and 100. Verify 50 gives 0.375; 120 gives 1.25 without clipping and 1.0 with clipping. Explain constant columns, inverse behavior and saved pipeline reuse.
- One-hot uses a fixed synthetic example with stated training categories and column order. Show unknown categories, the transformed shape, and prediction agreement on reload. Publish the actual fitted output.
- Stable least squares compares independent and redundant columns and uses a stable solver. Teach useful judgment before asking for the derivation.
- The two required capstones are the classical decision project and local production project in §39.3. Supply generation scripts, exact contracts, reproducible commands, reports, tested solutions, and a separate transfer scenario. Exercise delayed-label monitoring, malformed input, trusted reload, service timing, and rollback. Any optional GUI uses the same service logic and shows plain labels, result, model version, recoverable validation errors, and limitations.
- Use the extra audit fixtures in §G beyond the first-batch pilot. In the cleaning extension, assert safe join cardinality and the exact four import decisions. In the classical capstone extension, verify the population estimate, the review queue, and limits imposed by selectively observed outcomes. In the local production extension, test schema compatibility and rejection, safe batch retry, and label reconciliation across two evaluation dates. Use separate synthetic fixtures when integrating an exercise would change the fixed starter or pre-call contract.

Include the eight judgment cases listed in §39.4.1. Provide guided specialist projects aligned to the named paths and appropriate offline or mock demonstrations where external tools or hardware would be required.

## E. Beginner pilot and release scoring

### E.1 Pilot gate before expanding course production

Build and review the first run, learned rule, complete beginner outlier/cleaning lesson, and new stock transfer task as a coherent batch. Give a reviewer the candidate files as a new learner would receive them. Ask the reviewer to navigate and run without being coached. Use actual beginner participation where available and authorized. If unavailable, conduct a clean author walkthrough with prior knowledge constrained to the stated prerequisites and label it as such.

Score each item 0 if blocked or incorrect, 1 if partial or completed with a hint, and 2 if independent and correct. Record the evidence and exact revision.

| Pilot check | Evidence for 2 points |
|---|---|
| Find and run | Opens Start Here, finds the correct folder, and runs the script from written instructions independently. |
| Read and explain | Points to readings 10–18 and 40, explains what the marks and units mean, and describes what 40 asks them to investigate in plain English. |
| Reproduce | Uses the same values to calculate one output by hand and checks it against Python and the figure without help. |
| Recover | Corrects a realistic wrong path or malformed row and explains how the check detected the issue. |
| Transfer | Finds and attempts the practical quiz before opening its answer. Uses the unfamiliar stock records, distinguishes a valid extreme from an invalid value, and proves later records did not change the stored training rule. |

Require at least 9/10, no 0, and 2 on **Find and run** and **Transfer**. Fix a failed item and rerun affected checks. Give the learner or reviewer an unseen retry case where the result depends on transfer. Review the pilot visually and verify page layout, code/figure matching, and source references. Run and record the small production example in D.1 as a separate technical gate. In AUTO mode expand beyond the pilot only when both gates pass. A blocked pilot may be delivered as a clearly labeled checkpoint. Record who performed the review and the conditions they worked under.

### E.2 Course-level acceptance

Keep the denominator 100. Score each row at 0%, 25%, 50%, 75%, or 100% of its weight with the relevant evidence. Use these anchors consistently: 0 = absent or contradicted; 25 = outline only; 50 = useful but material work or proof missing; 75 = runs or reads well with named gaps; 100 = complete required evidence across the declared scope. Examples below show what full credit means; one strong lesson cannot earn full course-wide credit by itself.

| Criterion | Points | Full-credit evidence |
|---|---:|---|
| Technical accuracy and evaluation integrity | 20 | Correct definitions, verified APIs, and fit/holdout boundary tests on required workflows. Repeatable valid and deliberately leaky comparisons are kept separate. |
| Beginner entry and progression | 18 | Pilot passes and the default path has usable starting instructions, small explanations, explicit math bridges, and exact section-level prerequisites. |
| Runnable practice and clean reproducibility | 17 | Required examples and both capstones run in clean verified environments. Code, figures, and expected outputs agree. |
| Assessment, transfer and remediation | 15 | A verified practical quiz at every topic, subtopic, section and subsection, with a separate worked solution, readiness criteria, helpful feedback and a fresh retry. Larger assessments include partial credit where appropriate. |
| Projects and operational judgment | 12 | Working capstones with evidence for appropriate baselines, cleaning, failure handling, monitoring, and rollback. |
| Scope and source traceability | 10 | Every required objective and all original dataset categories map to canonical pages and checked sources or explicit availability notes. |
| Navigation, accessibility and maintenance | 8 | Valid files and anchors, local visuals, accessible captions and reading order, and tested Markdown and selected exports. |
| Total | 100 | Score actual evidence and disclose limitations. |

For calibration across reviews, use these examples. An outlier page with plain wording and an attractive chart but skipped arithmetic merits at most 75% for that reviewed beginner unit. A tested script with documented inputs, exact commands, matching outputs and a successful fault recovery can earn full unit-level runnable credit. An exercise that merely repeats the demonstrated data is incomplete transfer evidence. An unfamiliar task with a defensible decision, grading anchors, likely mistakes, a complete solution and a verified different retry case can earn full unit-level transfer credit.

Final release requires **95/100 or higher and all critical gates**: passed pilot, complete required scope, runnable beginner entry, valid data splits and evaluation, no unresolved material technical error, all required solutions, verified core examples and capstones, correct four-level visual/code pairs, verified practical quizzes for all four instructional roles, honest research/review evidence, and successful clean archive extraction. A missing, mismatched, or unverified required example or practical quiz stays incomplete. A supported optional specialization run may be pending without reducing the verified scope, provided its mandatory beginner-facing teaching, runnable demonstration and practical quiz are verified. Report actual learner tests separately from internal expert or author reviews.

## F. Build data, run tests, and package

### F.1 Data and environment

Use synthetic or permitted small local fixtures for required labs. Document each dataset’s source, exact version/file, rights, acquisition, schema, split boundaries, label timing, known limitations, checksum when appropriate, and permitted fallback. Preserve the historical role of Boston Housing and use the stated alternatives for practice. For real Bank Marketing, document the pinned variant and excluded post-call features. Keep raw copies immutable. Record generated and borrowed assets in a source and license inventory.

Use one tested CPU environment for the default track. Choose and record the actual Python version and compatible pinned dependencies. Separate incompatible specializations. Include expected working directories and platform-specific setup where supported; record the environments actually tested. Teach examples for default skills using the smallest meaningful dependency set. Run required notebooks from a fresh kernel. Ensure the same example can be extracted or synchronized where prose and runnable scripts show the same code. Store fixtures, seed or run ID, assumptions and tolerances.

Record each run with node/example or quiz ID, file hash or revision, environment, commands, working directory, inputs, expected assertions, observed outputs, status and log/evidence path. Distinguish passed, failed, blocked, skipped, pending, and statically reviewed. Use quick offline smoke checks during development and after archive extraction. Before release, run every required core example in a clean environment, both capstones end to end using their documented commands, and each required specialization demonstration using its designated CPU or mock alternative where applicable. Execute code-based quiz solutions and retries and verify practical non-code answers against their supplied data and feedback. Verify that learners can find the prompt and choose when to view the hint, answer, and retry. Generate a validation command and machine-readable result. Publish a simple contributor and errata guide, versioned changelog, and offline capability note.

### F.2 PDF delivery modes

The Markdown repository is the canonical editable course. Choose `PDF_PILOT` by default and export two readable PDFs, one for the beginner first-run guide and one for the complete outlier and cleaning pilot. `PDF_FULL` additionally exports the required course or chapter PDFs as requested. `PDF_NONE` applies when the user explicitly requests Markdown-only output. For each exported instructional unit, keep its practical quiz in reading order and put worked answers in an identified answer key or separately linked companion. For PDF output, use selectable text and code, a title and language, working links and bookmarks, readable page breaks, and accessible captions and reading order. Verify the actual rendered pages. Export structure tags when supported. Record visual checks and programmatic accessibility checks separately. If tags are unavailable, record the limitation and link to the canonical Markdown. If the required export cannot be created or checked, record that requirement as pending and preserve the canonical Markdown in a checkpoint.

### F.3 Execution modes

| Mode | Work and exit evidence |
|---|---|
| AUTO | Default: PLAN → PILOT → BUILD → VERIFY → PACKAGE. Continue into verified packaging when the gates pass. |
| PLAN | Read files; reconcile source and knowledge coverage; establish team, scope, research plan, routes and manifest. |
| PILOT | Build the first batch and evaluate it against §E.1. Fix and rerun before expanding. |
| BUILD | Produce complete dependency-ordered batches. Research, integrate all six roles, review artifacts against their fixtures, and save actual evidence. After the pilot, expand through the required lessons and projects. |
| VERIFY | Run structural and execution checks; validate educational scope, evaluation integrity, figure/code agreement, source support, accessibility and the requested exports. Score the actual release evidence. |
| PACKAGE | Only after release gates pass, build `Machine-Learning-Zero-to-100.zip` with one top-level `Machine-Learning-Zero-to-100/` directory. Extract to a clean location, verify package paths, links, applicable hashes and the smoke run. |
| RESUME | Load the checkpoint and manifest. Reconcile source fingerprints, rerun affected checks, and continue at the first incomplete batch with the saved review notes. |

Use a real filesystem when available and persist progress after each batch. When tools or time prevent a verified release, give the completed coherent files and an honest resume record. Use a checkpoint filename such as `Machine-Learning-Zero-to-100-checkpoint-03.zip`, with exact pending scope, working commands, and statuses. The verified release filename is reserved for a passing release. At handoff include the actual repository or archive path, Start Here link, install/test commands, verification summary, pilot and course scores with scope, optional exports and limitations. Link only actual artifacts. Never fabricate results, participants, citations, files, downloads, or independent reviews.

## G. Apply the previous gap reviews

Use Appendix F in the curriculum as the reconciliation record. The previous findings now map to concrete artifacts: exact beginner phases, a raw-to-clean project, a first rule that learns, group/time boundary comparisons, target inversion, realistic prevalence for calibration, explicit homes for curriculum learning and MCP, the pilot gate, a searchable glossary, a manifest validator, and packaging rules. Treat a topic mention or an AI-generated lesson as pending until its artifacts and checks exist.

### G.1 Topic audit coverage and acceptance

Keep all twelve topics in the inventory using the existing K IDs below. Teach the first eight in the indicated beginner phases. Place the last four on the named specialization paths with the stated prerequisites. For each new teaching node, apply §B and §C to the Markdown page, its own matching image and Python example, and a tested transfer exercise. Map every required observation below to concrete evidence in the acceptance matrix.

| Topic | Curriculum lesson and existing coverage IDs | Required evidence |
|---|---|---|
| Safe table joins | §5.2.8, Phase 3, K11 and K14 | Show three orders in a valid left join, including one unmatched. Show that the duplicate lookup key would produce five rows and that the cardinality check rejects it. Audit missing keys. |
| Safe import of messy files | §§7.3.1.1 and 40.3.3, Phase 3, K11 and K14 | Preserve leading zeros and literal `NA`, convert the documented number and date formats, keep the permitted blank amount, and reconcile four raw rows into two accepted and two reviewed with reasons. |
| Selectively observed outcomes | §15.8.1 and §39.3.1, Phase 4, K11, K22 and K39 | Separate three known, two pending and fifteen unobserved outcomes. Explain why the overall miss rate is unavailable, and show what an independently selected synthetic audit can estimate. |
| Evaluation for the target population | §9.3.6 and §39.3.1, Phase 4, K12 and K22 | Reproduce 40% raw sample error and 24% weighted error under the stated assumptions. Report the two denominators and when the weights are justified. |
| Human-review decision policy | §15.1.6 and §39.3.1, Phase 4, K22 and K35 | Reproduce 8 of 12 automated, 1 error on 8 automatic decisions, 2 errors on 11 resolved decisions, and 1 still pending. Test capacity and ties without using final cases to choose the policy. |
| A/B experiment diagnostics | §3.3.6, Phase 4, K8 and K10 | Run an A/A check and diagnose both the 620/380 assignment mismatch and a distinct exposure-logging failure with balanced assignment. Record when an effect estimate should be withheld. |
| Data contract migration | §26.4.1 and §39.3.2, Phase 6, K37–K39 | Show that 1 metre and 100 centimetres produce the same canonical input and prediction with the approved versioned adapter. Reject incompatible input and rehearse a recovery. |
| Batch retries and outcome reconciliation | §§27.1.1 and 28.1.4 and §39.3.2, Phase 6, K38 and K39 | Interrupt a run and replay it to get six unique predictions and two tracked rejects. Match four available labels to the six predictions and report which two are pending. |
| Partial pooling | §34.2.3, specialization after probabilistic regression, K23 | Compare pooled, separate and hierarchical estimates for groups of different sizes. Report held-out performance and uncertainty for observed and new groups. |
| Count data with many zeros | §10.2.7, specialization after §10.2.5, K16 | Verify the expected count of two in the worked example. Compare a simple count baseline and the two-part model on the same held-out counts. |
| Conformal prediction sets | §34.4.3, specialization after §34.4.1, K23 | Reproduce a finite-sample cutoff, including the unbounded-cutoff edge case, then report coverage and prediction-set sizes on untouched data. |
| Ordered-class errors | §15.3.1, specialization after §10.8, K22 | Compare exact accuracy, distance in ordered steps, and a declared cost table where step distances are unsuitable. Verify the one-step and four-step worked errors. |

## H. Subject coverage inventory

Cover the 41 preserved technical areas below using the canonical homes in the curriculum. Teach default material at beginner depth first, and put formal and specialist extensions on the appropriate path. Each item must be traced to a lesson or scoped supporting activity. Use the specified local/CPU projects and mock tools where they satisfy the learning objective.

### K1. Introduction to Artificial Intelligence and Machine Learning

Curriculum home: Chapters 32 and 4.

Cover:

- Artificial Intelligence.
- Machine Learning.
- Deep Learning.
- Data Science.
- Generative AI.
- Relationships and differences between these disciplines.
- Rule-based systems.
- Traditional programming versus Machine Learning.
- Predictive versus generative modeling.
- Machine Learning use cases.
- Limitations of Machine Learning.
- When to use Machine Learning.
- When not to use Machine Learning.
- Features, labels, datasets, models, and predictions.
- Types of learning problems.
- Learning paradigms.
- Machine Learning lifecycle.
- Roles within the Machine Learning ecosystem.

Provide an intuitive introduction before requiring substantial mathematics or programming.

### K2. Computer Science, Programming, and Development Foundations

Curriculum home: Chapters 32 and 1.

Cover:

- Computer and operating system fundamentals.
- Files and directories.
- Command-line and terminal fundamentals.
- Installing and configuring Python.
- Running Python programs.
- Visual Studio Code.
- Jupyter Notebook.
- Git and GitHub.
- Virtual environments.
- Package installation.
- Dependency management.
- Python syntax.
- Variables.
- Data types.
- Operators.
- Strings.
- Lists, tuples, dictionaries, and sets.
- Conditions.
- Loops.
- Functions.
- Scope.
- Modules and packages.
- Object-oriented programming.
- Functional programming concepts.
- Iterators and generators.
- Context managers.
- Exception handling.
- Logging.
- Debugging.
- Type hints.
- Testing.
- Profiling.
- Data structures and algorithms relevant to Machine Learning.
- Time and space complexity.
- Memory management.
- Vectorization.
- Broadcasting.
- Parallelism and concurrency.
- SQL.
- Relational and non-relational databases.
- APIs.
- Data access.
- File formats.
- Serialization.
- CPU, GPU, TPU, and accelerator fundamentals.
- Reproducible development environments.

Teach relevant libraries progressively:

- NumPy.
- pandas.
- Polars.
- SciPy.
- Matplotlib.
- Seaborn.
- Plotly.
- scikit-learn.
- statsmodels.
- PyTorch.
- TensorFlow and Keras.
- JAX.
- XGBoost.
- LightGBM.
- CatBoost.
- Hugging Face libraries.

Distinguish essential tools from optional alternatives.

Do not require learners to master every competing framework.

### K3. Basic Mathematical Foundations

Curriculum home: Chapter 33.

Cover:

- Arithmetic.
- Fractions.
- Percentages.
- Ratios and proportions.
- Algebra.
- Equations.
- Inequalities.
- Functions.
- Graphs.
- Coordinate systems.
- Exponents.
- Roots.
- Logarithms.
- Summation notation.
- Product notation.
- Sets.
- Mathematical logic.
- Sequences.
- Series.
- Mathematical notation used in Machine Learning.

Explain mathematics from first principles using simple numerical examples.

### K4. Linear Algebra

Curriculum home: §2.1.

Cover:

- Scalars.
- Vectors.
- Matrices.
- Tensors.
- Vector operations.
- Matrix operations.
- Dot products.
- Inner products.
- Norms.
- Distance metrics.
- Linear combinations.
- Vector spaces.
- Basis.
- Dimension.
- Rank.
- Null space.
- Linear independence.
- Orthogonality.
- Projections.
- Gram–Schmidt process.
- Systems of linear equations.
- Matrix inverses.
- Pseudoinverses.
- Determinants.
- Traces.
- Eigenvalues.
- Eigenvectors.
- Positive-definite and positive-semidefinite matrices.
- Matrix decompositions.
- Singular Value Decomposition.
- LU decomposition.
- QR decomposition.
- Cholesky decomposition.
- Low-rank approximations.
- Sparse matrices.
- Numerical stability.
- Applications to Machine Learning.

Provide manual calculations and Python or NumPy implementations throughout.

### K5. Calculus

Curriculum home: §2.2.

Cover:

- Limits.
- Continuity.
- Differentiation.
- Derivative rules.
- Partial derivatives.
- Integration.
- Chain rule.
- Gradients.
- Directional derivatives.
- Jacobians.
- Hessians.
- Multivariable calculus.
- Matrix calculus.
- Taylor approximations.
- Automatic differentiation.
- Mathematical foundations of backpropagation.

Use visualizations and worked examples to connect mathematical concepts to Machine Learning.

### K6. Optimization and Numerical Computing

Curriculum home: §§2.3–2.5 and 14.2.

Cover:

- Objective functions.
- Decision variables.
- Constraints.
- Convex optimization.
- Non-convex optimization.
- Local and global optima.
- Saddle points.
- Gradient-based optimization.
- First-order methods.
- Second-order methods.
- Newton's method.
- Quasi-Newton methods.
- Coordinate descent.
- Proximal methods.
- Constrained optimization.
- Lagrange multipliers.
- KKT conditions.
- Duality.
- Convergence.
- Conditioning.
- Floating-point arithmetic.
- Numerical precision.
- Overflow and underflow.
- Stable numerical operations.
- Log-sum-exp.
- Stable softmax.
- Ill-conditioned problems.
- Numerical approximation.

### K7. Information Theory

Curriculum home: §2.4.

Cover:

- Information content.
- Entropy.
- Joint and conditional entropy.
- Cross-entropy.
- KL divergence.
- Jensen–Shannon divergence.
- Mutual information.
- Information gain.
- Applications in classification.
- Applications in representation learning.
- Applications in generative modeling.

### K8. Probability and Statistics

Curriculum home: Chapters 3 and 34.

Use §G.1 for the experiment diagnostics in curriculum §3.3.6.

Cover:

- Probability fundamentals.
- Sample spaces and events.
- Conditional probability.
- Independence.
- Bayes' theorem.
- Random variables.
- Discrete and continuous distributions.
- PMF.
- PDF.
- CDF.
- Joint, marginal, and conditional distributions.
- Expectation.
- Variance.
- Standard deviation.
- Covariance.
- Correlation.
- Descriptive statistics.
- Measures of central tendency.
- Measures of dispersion.
- Percentiles and quantiles.
- Skewness and kurtosis.
- Sampling methods.
- Sampling bias.
- Sampling distributions.
- Law of large numbers.
- Central limit theorem.
- Statistical estimation.
- Maximum Likelihood Estimation.
- Maximum A Posteriori estimation.
- Confidence intervals.
- Credible intervals.
- Hypothesis testing.
- P-values.
- Statistical significance.
- Effect size.
- Statistical power.
- Multiple testing.
- Bootstrap methods.
- Permutation methods.
- Bayesian statistics.
- Monte Carlo methods.
- Markov Chain Monte Carlo.
- Variational inference.
- Probabilistic graphical models.
- Experimental design.
- A/B testing.
- Causal inference.
- Confounding.
- Selection bias.
- Treatment effects.
- Observational versus randomized studies.

Separate foundational statistics from advanced probabilistic and causal modeling.

### K9. Core Machine Learning Principles and Statistical Learning Theory

Curriculum home: §4.4.

Cover:

- Features.
- Targets.
- Samples.
- Representations.
- Parameters.
- Hyperparameters.
- Hypothesis spaces.
- Objective functions.
- Loss functions.
- Empirical risk minimization.
- Expected risk.
- Generalization.
- Underfitting.
- Overfitting.
- Bias–variance trade-off.
- Model capacity.
- Model complexity.
- Inductive bias.
- Curse of dimensionality.
- No Free Lunch theorems.
- Parametric and non-parametric methods.
- Generative and discriminative models.
- Decision theory.
- Bayesian decision rules.
- Statistical consistency.
- Identifiability.
- Sample complexity.
- PAC learning.
- VC dimension.
- Generalization bounds.
- Double descent.
- Aleatoric uncertainty.
- Epistemic uncertainty.
- Data distribution assumptions.
- Distribution shift.
- Out-of-distribution generalization.

Clearly label advanced mathematical learning theory.

### K10. Problem Framing and Machine Learning Lifecycle

Curriculum home: §4.5 and Chapters 5 and 28.

Trace experiment integrity and the decision to withhold an estimate to curriculum §3.3.6 and prompt §G.1.

Cover:

- Business problem understanding.
- Domain knowledge.
- Problem definition.
- Machine Learning objectives.
- Prediction targets.
- Prediction-time information availability.
- Selecting appropriate Machine Learning tasks.
- Success metrics.
- Business KPIs.
- Baselines.
- Constraints.
- Assumptions.
- Feasibility analysis.
- Cost-sensitive decisions.
- Data requirements.
- CRISP-DM and relevant lifecycle frameworks.
- Experimentation.
- Deployment.
- Feedback loops.
- Continuous improvement.
- Model retirement.

Explain that the Machine Learning lifecycle is iterative rather than strictly linear.

### K11. Data Collection, Data Engineering, and Data Understanding

Curriculum home: §5.2 and Chapters 6, 25 and 26.

Trace safe joins, import formats, and selective outcome observation to §§5.2.8, 7.3.1.1 and 15.8.1 and the checks in §G.1.

Cover:

- Structured data.
- Semi-structured data.
- Unstructured data.
- Numerical data.
- Categorical data.
- Ordinal data.
- Boolean data.
- Text data.
- Temporal data.
- Geospatial data.
- Image data.
- Audio data.
- Video data.
- Graph data.
- Multimodal data.
- Databases.
- APIs.
- Files.
- Sensors.
- Logs.
- Streaming sources.
- Data ingestion.
- ETL and ELT.
- Batch processing.
- Streaming processing.
- Data warehouses.
- Data lakes.
- Lakehouses.
- Data schemas.
- Data contracts.
- Metadata.
- Data lineage.
- Data versioning.
- Data quality.
- Data validation.
- Data governance.
- Data labeling and annotation.
- Annotation quality.
- Label noise.
- Weak supervision.
- Synthetic data.
- Sampling strategies.
- Dataset representativeness.
- Data access and security.
- Point-in-time correctness.
- Training dataset construction.

Include comprehensive data-type comparison tables covering common problems, validation requirements, preprocessing techniques, and relevant algorithms.

### K12. Data Splitting, Validation, and Leakage Prevention

Curriculum home: Chapter 9.

Compare sampled and target populations in §9.3.6 using §G.1.

Cover:

- Training datasets.
- Validation datasets.
- Test datasets.
- Holdout validation.
- Random splitting.
- Stratified splitting.
- Group-based splitting.
- Temporal splitting.
- Spatial splitting.
- K-fold cross-validation.
- Repeated cross-validation.
- Nested cross-validation.
- Leave-one-out validation.
- Rolling windows.
- Expanding windows.
- Purged and embargoed validation where appropriate.
- Data leakage.
- Target leakage.
- Temporal leakage.
- Group and entity leakage.
- Preprocessing leakage.
- Duplicate leakage.
- Data contamination.
- Benchmark contamination.
- Leakage-safe feature engineering.
- Out-of-fold predictions.
- Reproducibility.
- Representative evaluation datasets.

Introduce leakage prevention before any practical workflow involving data-dependent transformations or model training.

Distinguish stateless data corrections from transformations that learn from data.

Explain that the appropriate splitting strategy depends on the prediction setting, sampling process, dependencies between observations, and production environment.

Teach the existing-customer and future new-customer split comparison in curriculum §9.3.5. Use Appendix D's cohort and label-availability contract for the main capstone.

### K13. Exploratory Data Analysis

Curriculum home: Chapter 6.

Cover:

- Data profiling.
- Descriptive statistics.
- Univariate analysis.
- Bivariate analysis.
- Multivariate analysis.
- Distribution analysis.
- Correlation analysis.
- Multicollinearity.
- Missing-value analysis.
- Outlier analysis.
- Target analysis.
- Class distributions.
- Data visualization.
- Temporal patterns.
- Geospatial patterns.
- High-dimensional data visualization.
- Automated EDA.
- Data quality investigation.
- Hypothesis generation.

Include guidance on avoiding leakage during exploratory analysis.

### K14. Data Cleaning and Preprocessing

Curriculum home: Chapter 7.

Use §§5.2.8, 7.3.1.1 and 40.3.3 for join validation and the declared import fixtures in §G.1.

Cover:

- Missing data mechanisms: MCAR, MAR, and MNAR.
- Missing-value detection.
- Deletion strategies.
- Simple imputation.
- Advanced imputation.
- Missingness indicators.
- Duplicate handling.
- Near-duplicate handling.
- Entity resolution.
- Inconsistent data.
- Invalid values.
- Formatting problems.
- Data type conversion.
- Unit conversion.
- Outlier detection.
- Outlier treatment.
- Statistical anomaly detection.
- Model-based anomaly detection.
- Noise reduction.
- Categorical data preprocessing.
- Boolean data preprocessing.
- Text data preprocessing.
- Date and time preprocessing.
- Numerical precision.
- Large numerical values.
- Image preprocessing.
- Audio preprocessing.
- Video preprocessing.
- Geospatial preprocessing.
- Graph preprocessing.
- Class imbalance.
- Under-sampling.
- Over-sampling.
- SMOTE and its variants.
- Class weighting.
- Cost-sensitive learning.
- Data augmentation.
- Leakage-safe preprocessing.

Preserve and improve the original preprocessing examples, formulas, and comparison tables.

Use Chapter 40 for the complete raw-to-clean exercise. Verify expected rows, row accounting, a reused training-only imputation rule, and a distinct transfer fixture.

### K15. Feature Engineering, Transformation, and Selection

Curriculum home: Chapter 8.

Cover:

- Feature construction.
- Feature extraction.
- Feature representation.
- Feature scaling.
- Min-max scaling.
- Standardization.
- Robust scaling.
- Unit-vector normalization.
- Logarithmic transformations.
- Power transformations.
- Box–Cox transformations.
- Yeo–Johnson transformations.
- Quantile transformations.
- Binning.
- Discretization.
- Polynomial features.
- Interaction features.
- Spline features.
- Categorical encoding.
- One-hot encoding.
- Ordinal encoding.
- Frequency encoding.
- Target encoding.
- Hashing.
- Learned embeddings.
- Temporal features.
- Lag features.
- Rolling-window features.
- Cyclical encoding.
- Geospatial features.
- Text features.
- Domain-specific features.
- Feature selection.
- Filter methods.
- Wrapper methods.
- Embedded methods.
- Mutual information.
- Statistical tests.
- Recursive feature elimination.
- Regularization-based selection.
- Feature importance.
- Dimensionality reduction.
- Feature stability.
- Automated feature engineering.
- Feature stores.
- Preprocessing pipelines.

Explain each major technique's purpose, assumptions, mathematical formulation, advantages, disadvantages, and suitable use cases.

### K16. Supervised Learning

Curriculum home: Chapters 10, 22, 34 and 35.

Use §10.2.7 for the count-data specialization in §G.1.

Cover regression, classification, ranking, ordinal prediction, multi-output prediction, and structured prediction.

#### Regression

Include:

- Simple linear regression.
- Multiple linear regression.
- Multivariate regression.
- Polynomial regression.
- Ordinary Least Squares.
- Ridge regression.
- Lasso regression.
- Elastic Net.
- Robust regression.
- Huber regression.
- Quantile regression.
- Generalized Linear Models.
- Poisson regression.
- Negative binomial regression.
- Gamma regression.
- Support Vector Regression.
- K-Nearest Neighbors regression.
- Decision Tree regression.
- Gaussian Process regression.
- Bayesian regression.
- Ensemble regression.
- Non-parametric regression.
- Regression assumptions.
- Regression diagnostics.

#### Classification

Include:

- Logistic regression.
- Softmax regression.
- K-Nearest Neighbors.
- Naive Bayes and its variants.
- Linear Discriminant Analysis.
- Quadratic Discriminant Analysis.
- Support Vector Machines.
- Kernel methods.
- Decision Trees.
- Random Forest.
- Extra Trees.
- Gradient boosting.
- Probabilistic classification.
- Binary classification.
- Multiclass classification.
- Multilabel classification.
- Hierarchical classification.
- Ordinal classification.
- Cost-sensitive classification.
- Imbalanced classification.
- Classification thresholds.
- Probability calibration.

#### Additional Supervised Learning Tasks

Include:

- Learning to rank.
- Survival analysis.
- Time-to-event prediction.
- Multi-task learning.
- Multi-output learning.
- Structured prediction.
- Metric learning.

Explain algorithm families and their relationships rather than presenting them as disconnected lists.

Use §10.2.6 to teach target transformation, inverse prediction, and evaluation in original units where required.

### K17. Ensemble Learning

Curriculum home: Chapter 11.

Cover:

- Ensemble principles.
- Model diversity.
- Bias and variance in ensembles.
- Bootstrap aggregation.
- Bagging.
- Random Forest.
- Extra Trees.
- Boosting.
- AdaBoost.
- Gradient Boosting.
- Histogram-based Gradient Boosting.
- XGBoost.
- LightGBM.
- CatBoost.
- Voting.
- Averaging.
- Stacking.
- Blending.
- Out-of-fold predictions.
- Model combination.
- Ensemble limitations.
- Deployment trade-offs.

### K18. Unsupervised Learning

Curriculum home: Chapter 12.

#### Clustering

Include:

- K-Means.
- K-Means++.
- Mini-Batch K-Means.
- K-Medoids.
- Hierarchical clustering.
- DBSCAN.
- HDBSCAN.
- OPTICS.
- Mean Shift.
- Gaussian Mixture Models.
- Spectral clustering.
- BIRCH.
- Fuzzy clustering.
- Affinity propagation.
- Cluster evaluation.
- Cluster stability.

#### Dimensionality Reduction

Include:

- Principal Component Analysis.
- Kernel PCA.
- Incremental PCA.
- Sparse PCA.
- Independent Component Analysis.
- Singular Value Decomposition.
- Non-negative Matrix Factorization.
- Factor analysis.
- Random projections.
- Multidimensional scaling.
- Isomap.
- Locally Linear Embedding.
- t-SNE.
- UMAP.
- Autoencoder-based representations.

Clearly distinguish unsupervised dimensionality reduction from supervised techniques such as Linear Discriminant Analysis.

#### Anomaly and Novelty Detection

Include:

- Statistical methods.
- Z-score.
- Modified Z-score.
- IQR-based methods.
- Isolation Forest.
- Local Outlier Factor.
- One-Class SVM.
- Robust covariance estimation.
- Reconstruction-based methods.
- Density-based methods.
- Time series anomaly detection.

#### Association Rule Mining

Include:

- Support.
- Confidence.
- Lift.
- Apriori.
- FP-Growth.
- Eclat.
- Frequent itemset mining.

#### Density Estimation and Latent Variable Models

Include:

- Parametric density estimation.
- Kernel Density Estimation.
- Mixture models.
- Expectation-Maximization.
- Latent variable modeling.

### K19. Additional Learning Paradigms and Strategies

Curriculum home: Chapter 13 and §§4.2, 18.8.

Cover:

- Semi-supervised learning.
- Self-supervised learning.
- Weakly supervised learning.
- Active learning.
- Transfer learning.
- Multi-task learning.
- Few-shot learning.
- One-shot learning.
- Zero-shot learning.
- Meta-learning.
- Online learning.
- Incremental learning.
- Continual learning.
- Lifelong learning.
- Federated learning.
- Distributed learning.
- Curriculum learning.
- Domain adaptation.
- Domain generalization.
- Positive-unlabeled learning.
- Multiple-instance learning.
- Contrastive learning.
- Representation learning.

Explain which concepts are learning paradigms, training strategies, data settings, or engineering arrangements.

Do not force overlapping concepts into a mutually exclusive taxonomy.

Use §13.3.3 as the canonical home for curriculum learning.

### K20. Model Training, Loss Functions, and Optimization

Curriculum home: Chapter 14.

Cover:

- Training objectives.
- Empirical risk.
- Batch training.
- Stochastic training.
- Mini-batch training.
- Gradient descent.
- Momentum.
- Nesterov momentum.
- AdaGrad.
- RMSProp.
- Adam.
- AdamW.
- Newton and quasi-Newton methods.
- Learning-rate schedules.
- Warmup.
- Gradient clipping.
- Gradient accumulation.
- Optimization diagnostics.
- Convergence criteria.

Include relevant loss functions:

- Mean Squared Error.
- Mean Absolute Error.
- Huber loss.
- Log loss.
- Binary cross-entropy.
- Categorical cross-entropy.
- Hinge loss.
- Focal loss.
- Quantile loss.
- Ranking losses.
- Contrastive loss.
- Triplet loss.
- Reconstruction loss.
- Divergence-based objectives.
- Domain-specific losses.

Explain the distinction between training losses, evaluation metrics, optimization objectives, and business objectives.

### K21. Regularization and Hyperparameter Optimization

Curriculum home: Chapter 14 and §27.5.

Cover:

- L1 regularization.
- L2 regularization.
- Elastic Net.
- Weight decay.
- Early stopping.
- Dropout.
- Data augmentation.
- Label smoothing.
- Noise injection.
- Model pruning.
- Capacity control.
- Hyperparameter search spaces.
- Grid search.
- Random search.
- Bayesian optimization.
- Successive halving.
- Hyperband.
- Population-based training.
- Multi-fidelity optimization.
- Automated Machine Learning.
- Neural Architecture Search.
- Resource-aware optimization.
- Reproducible experiment tracking.
- Validation overfitting.

Explain meaningful distinctions, including when L2 regularization and decoupled weight decay are not equivalent.

### K22. Model Evaluation, Selection, and Comparison

Curriculum home: Chapter 15 and §34.1.

Trace population-weighted evaluation, human review, ordinal errors and selectively observed outcomes to §§9.3.6, 15.1.6, 15.3.1 and 15.8.1 and the checks in §G.1.

Cover:

- Classification metrics.
- Regression metrics.
- Ranking metrics.
- Clustering metrics.
- Forecasting metrics.
- Anomaly detection metrics.
- Generative model metrics.
- Confusion matrices.
- ROC curves.
- Precision–Recall curves.
- Accuracy.
- Balanced accuracy.
- Precision.
- Recall.
- Specificity.
- F-scores.
- ROC-AUC.
- PR-AUC.
- MCC.
- Cohen's kappa.
- Log loss.
- Brier score.
- MAE.
- MSE.
- RMSE.
- R².
- Adjusted R².
- Percentage-error metrics.
- Probability calibration.
- Threshold optimization.
- Learning curves.
- Validation curves.
- Residual analysis.
- Error analysis.
- Slice-based evaluation.
- Subgroup evaluation.
- Confidence intervals.
- Statistical model comparison.
- Offline evaluation.
- Online evaluation.
- A/B testing.
- Shadow evaluation.
- Business impact.
- Robustness testing.
- Stress testing.
- Out-of-distribution evaluation.
- Fairness evaluation.
- Uncertainty estimation.

Explain metric assumptions, limitations, edge cases, and suitable applications.

Avoid presenting accuracy or any other metric as universally appropriate.

Connect calibration under training resampling to §§7.6.1 and 15.1.5. Use real or representative deployment class proportions in evaluation.

### K23. Uncertainty Quantification and Probabilistic Machine Learning

Curriculum home: Chapter 34 and §3.4.

Use §§34.2.3 and 34.4.3 for partial pooling and conformal classification sets in §G.1.

Cover:

- Aleatoric uncertainty.
- Epistemic uncertainty.
- Predictive distributions.
- Bayesian inference.
- Bayesian regression.
- Gaussian Processes.
- Probabilistic graphical models.
- Hidden Markov Models.
- Conditional Random Fields.
- Monte Carlo methods.
- Variational inference.
- Bayesian neural networks.
- Deep ensembles.
- Prediction intervals.
- Credible intervals.
- Conformal prediction.
- Uncertainty calibration.
- Selective prediction.
- Abstention and rejection options.
- Decision-making under uncertainty.

### K24. Explainable and Interpretable Machine Learning

Curriculum home: Chapter 16.

Cover:

- Intrinsic interpretability.
- Post-hoc explainability.
- Global explanations.
- Local explanations.
- Model-specific methods.
- Model-agnostic methods.
- Feature importance.
- Permutation importance.
- Partial dependence.
- Individual conditional expectation.
- Accumulated local effects.
- SHAP.
- LIME.
- Counterfactual explanations.
- Saliency maps.
- Integrated gradients.
- Grad-CAM.
- Concept-based explanations.
- Mechanistic interpretability.
- Explanation reliability.
- Explanation limitations.
- Correlation versus causation in explanations.

### K25. Responsible, Trustworthy, and Secure AI

Curriculum home: Chapter 17.

Cover:

- Ethical Machine Learning.
- Fairness.
- Discrimination.
- Sources of bias.
- Dataset bias.
- Fairness metrics.
- Fairness mitigation.
- Transparency.
- Accountability.
- Human oversight.
- Data privacy.
- Anonymization.
- Pseudonymization.
- Differential privacy.
- Federated learning privacy considerations.
- Secure ML pipelines.
- Adversarial examples.
- Data poisoning.
- Model extraction.
- Model inversion.
- Membership inference.
- Model supply-chain security.
- Prompt injection.
- Data exfiltration.
- AI safety.
- Risk management.
- Model governance.
- Model cards.
- Dataset documentation.
- Auditing.
- Regulatory awareness.
- Environmental sustainability.
- Computational sustainability.

Verify regulatory information against authoritative sources and distinguish technical education from jurisdiction-specific legal advice.

### K26. Deep Learning

Curriculum home: Chapter 18.

#### Neural Network Foundations

Cover:

- Artificial neurons.
- Perceptrons.
- Multilayer perceptrons.
- Feedforward networks.
- Activation functions.
- Forward propagation.
- Backpropagation.
- Computational graphs.
- Automatic differentiation.
- Weight initialization.
- Vanishing gradients.
- Exploding gradients.
- Normalization layers.
- Residual connections.
- Dropout.
- Deep network optimization.

#### Deep Learning Engineering

Cover:

- Tensors.
- Dataset abstractions.
- Data loaders.
- Custom training loops.
- Loss computation.
- Optimizers.
- GPU acceleration.
- Mixed-precision training.
- Gradient accumulation.
- Checkpointing.
- Neural network debugging.
- Experiment reproducibility.
- Distributed training.

#### Neural Network Architectures

Cover:

- Convolutional Neural Networks.
- Recurrent Neural Networks.
- LSTM.
- GRU.
- Encoder–decoder networks.
- Sequence-to-sequence models.
- Attention mechanisms.
- Transformers.
- Autoencoders.
- Variational Autoencoders.
- Graph Neural Networks.
- Vision Transformers.
- State-space models.
- Mixture-of-Experts architectures.
- Neural architectures for tabular data.

#### Advanced Deep Learning

Cover:

- Transfer learning.
- Fine-tuning.
- Representation learning.
- Self-supervised pretraining.
- Knowledge distillation.
- Quantization-aware training.
- Neural network compression.
- Efficient architectures.
- Scaling laws.
- Multimodal learning.

Introduce attention and Transformer foundations before advanced Transformer-based applications.

### K27. Time Series Analysis and Forecasting

Curriculum home: Chapter 19.

Cover:

- Time series fundamentals.
- Trends.
- Seasonality.
- Stationarity.
- Autocorrelation.
- Partial autocorrelation.
- Decomposition.
- Smoothing.
- Exponential smoothing.
- Holt–Winters.
- AR.
- MA.
- ARMA.
- ARIMA.
- SARIMA.
- ARIMAX.
- SARIMAX.
- State-space models.
- Kalman filters.
- Vector autoregression.
- Forecasting with classical Machine Learning.
- Lag features.
- Rolling statistics.
- Deep forecasting models.
- Temporal Convolutional Networks.
- Recurrent forecasting.
- Transformer-based forecasting.
- Time series foundation models.
- Probabilistic forecasting.
- Prediction intervals.
- Hierarchical forecasting.
- Intermittent demand.
- Multivariate forecasting.
- Time series classification.
- Time series anomaly detection.
- Backtesting.
- Forecasting evaluation.
- Temporal data leakage.

### K28. Natural Language Processing

Curriculum home: Chapter 20.

Cover:

- Text representation.
- Unicode.
- Text normalization.
- Tokenization.
- Stemming.
- Lemmatization.
- Stop-word handling.
- Bag-of-words.
- N-grams.
- TF-IDF.
- Classical language models.
- Word2Vec.
- GloVe.
- FastText.
- Contextual embeddings.
- Sequence models.
- Attention.
- Transformer architectures.
- Encoder-only models.
- Decoder-only models.
- Encoder–decoder models.
- Language modeling.
- Text classification.
- Sentiment analysis.
- Named entity recognition.
- Information extraction.
- Question answering.
- Machine translation.
- Summarization.
- Semantic search.
- Information retrieval.
- Text generation.
- NLP evaluation.
- Multilingual NLP.

Distinguish preprocessing approaches for classical NLP from those required by pretrained language models.

### K29. Computer Vision

Curriculum home: Chapter 21.

Cover:

- Image representation.
- Pixel values.
- Color spaces.
- Image transformations.
- Image filtering.
- Classical image features.
- Image preprocessing.
- Image augmentation.
- Convolution.
- CNN architectures.
- Transfer learning.
- Image classification.
- Object detection.
- Object localization.
- Semantic segmentation.
- Instance segmentation.
- Panoptic segmentation.
- Pose estimation.
- Object tracking.
- Optical flow.
- OCR.
- Vision Transformers.
- Image embeddings.
- Visual similarity search.
- Video understanding.
- 3D vision.
- Point clouds.
- Vision-language models.
- Computer Vision evaluation.
- Edge deployment.
- Inference optimization.

### K30. Audio and Speech Machine Learning

Curriculum home: Chapter 37 and §33.4.

Cover:

- Audio representation.
- Sampling.
- Frequency.
- Fourier transforms.
- Spectrograms.
- Mel spectrograms.
- Audio preprocessing.
- Audio feature extraction.
- Audio augmentation.
- Audio classification.
- Speech recognition.
- Text-to-speech.
- Speaker recognition.
- Audio embeddings.
- Audio generation.
- Audio-language models.
- Audio evaluation.

### K31. Recommender Systems, Search, and Ranking

Curriculum home: Chapters 22 and 36.

Cover:

- Content-based filtering.
- Collaborative filtering.
- User-based methods.
- Item-based methods.
- Matrix factorization.
- Explicit feedback.
- Implicit feedback.
- Hybrid systems.
- Cold-start problems.
- Candidate generation.
- Retrieval.
- Ranking.
- Re-ranking.
- Learning to rank.
- Pointwise approaches.
- Pairwise approaches.
- Listwise approaches.
- Two-tower models.
- Embeddings.
- Approximate Nearest Neighbor search.
- Vector indexes.
- Vector databases.
- Session-based recommendations.
- Sequential recommendations.
- Context-aware recommendations.
- Recommendation diversity.
- Novelty.
- Serendipity.
- Feedback loops.
- Exposure bias.
- Offline evaluation.
- Online evaluation.
- Industrial recommendation architectures.

### K32. Reinforcement Learning

Curriculum home: Chapter 24.

Cover:

- Agents.
- Environments.
- States.
- Observations.
- Actions.
- Rewards.
- Returns.
- Policies.
- Value functions.
- Q-functions.
- Exploration and exploitation.
- Multi-armed bandits.
- Contextual bandits.
- Markov Decision Processes.
- Partially Observable Markov Decision Processes.
- Bellman equations.
- Dynamic programming.
- Policy iteration.
- Value iteration.
- Monte Carlo methods.
- Temporal-difference learning.
- SARSA.
- Q-Learning.
- Deep Q-Networks.
- Policy gradients.
- REINFORCE.
- Actor–Critic methods.
- PPO.
- SAC.
- TD3.
- Model-based reinforcement learning.
- Model-free reinforcement learning.
- Planning and search.
- Monte Carlo Tree Search.
- World models.
- Offline reinforcement learning.
- Off-policy evaluation.
- Imitation learning.
- Inverse reinforcement learning.
- Multi-agent reinforcement learning.
- Reward modeling.
- Safe reinforcement learning.
- Sim-to-real transfer.
- Evaluation.
- Reproducibility.

Distinguish planning algorithms from learning algorithms.

### K33. Generative AI and Foundation Models

Curriculum home: Chapter 23 and §§18.5, 36.3.

#### Generative Modeling Foundations

Cover:

- Generative versus discriminative modeling.
- Autoregressive models.
- Variational Autoencoders.
- Generative Adversarial Networks.
- Normalizing flows.
- Diffusion models.
- Score-based generative models.
- Energy-based models.
- Flow matching.
- Conditional generation.

#### Large Language Models

Cover:

- Tokenizers.
- Vocabularies.
- Token embeddings.
- Positional representations.
- Self-attention.
- Multi-head attention.
- Causal masking.
- Transformer blocks.
- Language model architectures.
- Pretraining objectives.
- Training data preparation.
- Scaling laws.
- Instruction tuning.
- Supervised fine-tuning.
- Preference optimization.
- Reinforcement Learning from Human Feedback.
- Reinforcement Learning from AI Feedback.
- Direct Preference Optimization.
- Reasoning-oriented training approaches.
- Decoding strategies.
- Temperature.
- Top-k sampling.
- Top-p sampling.
- Context windows.
- KV caching.
- Efficient attention.
- Inference-time computation.

#### Foundation Model Adaptation

Cover:

- Prompting.
- In-context learning.
- Full fine-tuning.
- Parameter-efficient fine-tuning.
- Adapters.
- LoRA.
- QLoRA.
- Distillation.
- Quantization.
- Model selection.
- Fine-tuning evaluation.

#### Retrieval-Augmented Generation

Cover:

- Document ingestion.
- Document parsing.
- Chunking.
- Metadata.
- Embedding models.
- Vector search.
- Sparse retrieval.
- Dense retrieval.
- Hybrid retrieval.
- Re-ranking.
- Context construction.
- Query transformation.
- Retrieval evaluation.
- Grounded generation.
- Citation verification.
- Advanced retrieval architectures.
- RAG failure modes.

#### AI Agents and Tool-Using Systems

Cover:

- Tool calling.
- Structured outputs.
- Planning and execution.
- Workflow-based systems.
- Agentic architectures.
- Memory management.
- Context management.
- External tool integration.
- Model Context Protocol and related integration approaches.
- Human-in-the-loop workflows.
- Multi-agent systems.
- Agent evaluation.
- Reliability.
- Observability.
- Permission boundaries.
- Sandboxing.
- Prompt injection defense.

#### Multimodal AI

Cover:

- Vision-language models.
- Audio-language models.
- Image generation.
- Audio generation.
- Video generation.
- Multimodal embeddings.
- Cross-modal retrieval.
- Multimodal evaluation.

#### Generative AI Engineering and Operations

Cover:

- Model serving.
- Prompt versioning.
- Evaluation datasets.
- Automated evaluation.
- Human evaluation.
- LLM-as-a-judge limitations.
- Hallucination detection and mitigation.
- Groundedness.
- Safety evaluation.
- Red teaming.
- Monitoring.
- Cost optimization.
- Latency optimization.
- Caching.
- Batching.
- Model routing.
- LLMOps.

Keep durable principles central.

Treat rapidly changing frameworks and specific commercial models as examples rather than permanent foundations.

Use §23.3.6 as the canonical home for a bounded Model Context Protocol example with mock tools and explicit permission decisions.

### K34. Additional Specialized Machine Learning Domains

Curriculum home: Chapters 35 and 38 and §§18.7, 24.6, 27.7, 31.4.

Review and include relevant areas commonly overlooked in general Machine Learning curricula:

- Bayesian Machine Learning.
- Probabilistic Machine Learning.
- Graph Machine Learning.
- Geospatial Machine Learning.
- Spatial statistics.
- Survival analysis.
- Causal Machine Learning.
- Uplift modeling.
- Scientific Machine Learning.
- Physics-informed neural networks.
- Optimization and decision-making systems.
- Learning under uncertainty.
- Edge AI.
- Embedded Machine Learning.
- TinyML.
- Robotics.
- Autonomous systems.
- Industrial IoT.
- Predictive maintenance.
- Fraud detection.
- High-dimensional learning.
- Sparse learning.
- Rare-event modeling.
- Human-in-the-loop learning.
- Neuro-symbolic AI.
- Automated Machine Learning.
- Emerging research areas.

Classify these appropriately as core, specialized, optional, advanced, or research-oriented.

Integrate topics into their most appropriate canonical modules instead of duplicating full explanations.

### K35. Machine Learning System Design

Curriculum home: Chapter 25.

Link the human-review workflow to §15.1.6 and its queue checks in §G.1.

Cover:

- Requirements gathering.
- Problem decomposition.
- System boundaries.
- Functional requirements.
- Non-functional requirements.
- Scalability.
- Reliability.
- Availability.
- Latency.
- Throughput.
- Cost.
- Security.
- Maintainability.
- Data architecture.
- Training architecture.
- Inference architecture.
- Feature pipelines.
- Feature stores.
- Model registries.
- Batch inference.
- Online inference.
- Streaming inference.
- Edge inference.
- Distributed systems.
- Event-driven architectures.
- Feedback loops.
- Training-serving skew.
- Data consistency.
- Fault tolerance.
- Caching.
- Queues.
- Backpressure.
- Service-level objectives.
- Capacity planning.
- Disaster recovery.
- Multi-model systems.
- Build-versus-buy decisions.

Include realistic system design case studies and practical architecture exercises.

### K36. Machine Learning Engineering and Software Engineering

Curriculum home: §26.2 and Chapter 27.

Cover:

- Production-quality Python.
- Project organization.
- Modular architecture.
- Clean code.
- Configuration management.
- Dependency management.
- Appropriate design patterns.
- API design.
- Data validation.
- Error handling.
- Logging.
- Unit testing.
- Integration testing.
- End-to-end testing.
- Model-specific testing.
- Data pipeline testing.
- Reproducibility.
- Experiment management.
- Code reviews.
- Documentation.
- Performance profiling.
- Memory optimization.
- Hardware-aware optimization.
- Technical debt.
- Software supply-chain security.
- Maintainable training and inference code.

Explain the differences between experimental notebooks and production-grade systems.

### K37. MLOps and Production Machine Learning

Curriculum home: Chapter 26.

Use §26.4.1 and the versioned schema checks in §G.1.

Cover:

- MLOps principles.
- Machine Learning lifecycle management.
- Experiment tracking.
- Data versioning.
- Model versioning.
- Artifact management.
- Model registries.
- Reproducible training.
- Pipeline orchestration.
- Workflow scheduling.
- Automated validation.
- Continuous Integration.
- Continuous Delivery.
- Continuous Deployment.
- Continuous Training.
- Infrastructure as Code.
- Containers.
- Docker.
- Kubernetes fundamentals.
- Cloud infrastructure.
- Managed Machine Learning platforms.
- Secrets management.
- Environment management.
- Model promotion.
- Governance.
- Audit trails.
- Rollback strategies.
- Disaster recovery.
- Operational ownership.

Include representative tools such as:

- MLflow.
- DVC.
- Airflow.
- Dagster.
- Kubeflow.
- Prefect.
- Relevant cloud platforms.

Avoid implying that a learner must master every competing tool.

### K38. Model Deployment and Serving

Curriculum home: Chapter 27.

Use §§26.4.1 and 27.1.1 and the schema and batch retry checks in §G.1.

Cover:

- Model serialization.
- Safe model loading.
- Model packaging.
- REST APIs.
- gRPC APIs.
- FastAPI and appropriate serving tools.
- Batch serving.
- Real-time serving.
- Streaming serving.
- Serverless inference.
- Edge deployment.
- ONNX.
- Model runtime environments.
- Dynamic batching.
- GPU serving.
- Hardware acceleration.
- Model quantization.
- Knowledge distillation.
- Pruning.
- Model compilation.
- Autoscaling.
- Load balancing.
- Request validation.
- Authentication.
- Authorization.
- Rate limiting.
- Health checks.
- Timeouts.
- Retries.
- Canary deployments.
- Blue-green deployments.
- Shadow deployments.
- Champion–challenger approaches.
- Rollback.
- Graceful degradation.

### K39. Monitoring, Maintenance, and Model Reliability

Curriculum home: Chapter 28.

Use §§15.8.1, 26.4.1, 27.1.1 and 28.1.4 and the checks in §G.1 for outcome coverage, compatibility, batch retries, and late label reconciliation.

Cover:

- Data drift.
- Covariate shift.
- Concept drift.
- Label shift.
- Prediction drift.
- Performance degradation.
- Data quality monitoring.
- Feature monitoring.
- Model performance monitoring.
- Calibration monitoring.
- Infrastructure monitoring.
- Latency monitoring.
- Throughput monitoring.
- Cost monitoring.
- Fairness monitoring.
- Delayed ground truth.
- Data distribution comparisons.
- Drift detection methods.
- Alerting.
- Incident response.
- Root-cause analysis.
- Retraining strategies.
- Continual evaluation.
- Feedback loops.
- Model degradation.
- Model retirement.
- Operational dashboards.
- Observability.
- Reliability engineering.

Explain that detected drift does not automatically imply degraded model performance or justify immediate retraining.

### K40. Distributed and Scalable Machine Learning

Curriculum home: Chapter 29.

Cover:

- Large-scale data processing.
- Distributed storage.
- Data partitioning.
- Distributed feature engineering.
- Spark and relevant distributed computing frameworks.
- Out-of-core learning.
- Incremental training.
- Distributed training.
- Data parallelism.
- Model parallelism.
- Tensor parallelism.
- Pipeline parallelism.
- Expert parallelism.
- Collective communication.
- Gradient synchronization.
- Fully sharded data parallelism.
- ZeRO-style optimization.
- Distributed checkpointing.
- Mixed precision.
- Memory optimization.
- Efficient inference.
- Distributed serving.
- Workload scheduling.
- Fault tolerance.
- Compute cost optimization.
- Hardware utilization.
- Performance benchmarking.

Distinguish essential scaling concepts from advanced large-model infrastructure techniques.

### K41. Research Skills and Advanced Professional Development

Curriculum home: Chapter 38 and §31.5.

Cover:

- Reading academic research papers.
- Understanding mathematical notation.
- Literature reviews.
- Evaluating research claims.
- Reproducing experiments.
- Implementing published algorithms.
- Experimental design.
- Ablation studies.
- Baseline selection.
- Benchmark selection.
- Benchmark contamination.
- Statistical significance.
- Reproducibility.
- Research documentation.
- Technical report writing.
- Communicating findings.
- Identifying limitations.
- Research ethics.
- Understanding emerging Machine Learning methods.
- Continuous professional learning.
