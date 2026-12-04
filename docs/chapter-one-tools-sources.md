# Chapter 1 library and tools evidence

<link rel="stylesheet" href="../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / References and provenance</strong></p>

<!-- reader-cue: sources -->

> [!NOTE]
> 🟦 📚 **Source record.** Use each reference with its stated claim, version and review limits. A linked source and a tested local example provide different kinds of evidence.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

This batch publishes eight beginner units in §§1.2–1.3.5. Each has a local image, a visible matching Python example, a linked executable script, fresh practical task, separate answer, remediation and a fresh retry. The project agent performed ML Tutor, Python, graphics and page composition work. The eight images were inspected together in evidence/chapter-one-tools-contact.png. This is an author review. Independent beginner participation and narrow-screen browser rendering remain pending.

The fixture uses original synthetic van counts and local disposable data only. Units are parcels, vans and trip rows. Input order is explicit in each page. The NumPy grid uses van rows and day columns. Git and SQL examples use temporary local repositories or in-memory databases. Git commit identity is supplied per command. The exchange mock has an explicit two-field schema and rejects negative counts and text counts. No fitting or data split occurs in this batch.

Python 3.12.10, NumPy 2.2.3, pandas 2.2.3 and Matplotlib 3.10.0 executed all eight worked examples. evidence/chapter-one-tools-runs.json records script hashes and outputs. Every fresh quiz and retry was run as a modified example and compared with its expected output. evidence/chapter-one-tools-quizzes.json records the outputs and fingerprints of those exact modified programs. The exchange task also ran negative-count and string-count rejection checks. Git's meaningful leading status space was preserved during comparison. The plot task generated separate worked, quiz and retry PNGs in outputs.

## Sources actually read

- TOOL-NUMPY-22. NumPy contributors, NumPy 2.2 manual, absolute basics for beginners. Accessed 2026-12-03. Supports array creation, shape, indexing, fixed numeric types and scalar broadcasting in 1.2.1. All lesson wording and images are original. [NumPy beginner guide](https://numpy.org/doc/2.2/user/absolute_beginners.html)
- TOOL-PANDAS. pandas development team, table-oriented tutorial. Accessed 2026-12-03. The served page identifies pandas 3.1.2. Supports DataFrame/Series representation and column access in 1.2.2. The actual example ran on pandas 2.2.3 and only uses tested interfaces. [pandas tables](https://pandas.pydata.org/docs/getting_started/intro_tutorials/01_table_oriented.html)
- TOOL-MPL. Matplotlib development team, quick start. Accessed 2026-12-03. The served page identifies 3.11.2. Supports Figure/Axes and labeled plotting in 1.2.3. Runtime uses 3.10.0. [Matplotlib guide](https://matplotlib.org/stable/users/explain/quick_start.html)
- TOOL-GIT. Git project, git-status command reference. Accessed 2026-12-03. Supports short working-tree and untracked status interpretation in 1.3.2. A Git book URL failed to open and was replaced by the command reference. [Git status](https://git-scm.com/docs/git-status)
- TOOL-SQLITE. Python Software Foundation, Python 3.12 sqlite3 reference. Accessed 2026-12-03. Supports in-memory connection, parameterized insert, query and explicit close in 1.3.3. [sqlite3 reference](https://docs.python.org/3.12/library/sqlite3.html)
- TOOL-CSV. Python Software Foundation, Python 3.12 csv reference. Accessed 2026-12-03. Supports DictReader/DictWriter, newline handling and text fields in 1.3.5. [CSV reference](https://docs.python.org/3.12/library/csv.html)
- TOOL-JSON. Python Software Foundation, Python 3.12 json reference. Accessed 2026-12-03. Supports dumps/loads and primitive value exchange in 1.3 and 1.3.5. [JSON reference](https://docs.python.org/3.12/library/json.html)

## Remaining curriculum scope

The published nodes are partial implementations of their complete numbered scopes. The authoritative manifest must retain that distinction.

| Node | Still required for full section acceptance |
|---|---|
| 1.2 | Wider library selection using the complete topic inventory |
| 1.2.1 | Slicing, non-scalar broadcasting, linear algebra, seeded random generation |
| 1.2.2 | Polars executable example, missing values, text/date operations, groupby, safe merge/join, pivot and reshaping |
| 1.2.3 | Seaborn and interactive Plotly practice and examples |
| 1.2.4 | Machine-learning library families and bounded demonstrations |
| 1.2.5 | Views/copies, dtype and memory tracing, sparse/dense memory, benchmark and concurrency reasoning |
| 1.3 | Remaining tools inventory and complete topic-level assessment |
| 1.3.1 | Development environments, notebook/IDE and shell tools |
| 1.3.2 | Branches, merges, pull requests, code review, exercised dependency/seed/configuration capture |
| 1.3.3 | Safe SQL joins, window functions, CTEs, Parquet/Avro, database and warehouse distinctions |
| 1.3.4 | Compute environments and hardware/cloud comparison |
| 1.3.5 | Expanded schema errors and interpreter/path diagnostics, full transfer review |

Chapter-level gate scoring belongs to the lead review. The verified worked examples and quiz variants establish this batch's computational evidence. Full course acceptance still requires the pending scope and integrated learner review.
