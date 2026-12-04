# Operational exercises

<link rel="stylesheet" href="../../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Run and reproduce</strong></p>

<!-- reader-cue: guide -->

> [!NOTE]
> 🟦 📌 **Reading guide.** Use the headings to locate the task, follow the linked files, and check the stated prerequisites before running an example.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../../docs/course-route.md)**
>
> - [🏠 Course home](../../README.md)

<!-- /reader-cue -->

[Course home](../../README.md) · [Pre-call model](../pre-call/README.md)

From the repository folder run this standard-library exercise.

```powershell
python projects/operations/run.py
```

The script generates eight original synthetic requests. The six valid requests P0 through P5 have lengths 0, 1, 2, 3, 4 and 5 metres. R0 has a negative length and R1 an unknown schema. The deterministic demonstration rule sends lengths at or above 1.5 metres to review. This length rule is an independent fixture for operational reasoning.

Each request contains a schema version and a length. A metre-v1 request with length 1 and a centimetres-v2 request with length 100 become the same canonical metre value, so they receive the same decision. Missing fields, unknown versions and invalid lengths fail before scoring. The recovery uses the approved adapter and model version.

A local SQLite ledger uses one primary key per request identity. Each row commits its input payload, disposition and result together. The simulated first process stops after three committed rows. The next opens the database and replays all eight inputs twice. Matching replays reuse the recorded row. A changed payload under an existing identity raises an error. At the end there are six unique predictions and two tracked rejects. The temporary database is removed after inspection and its content is preserved in run.json.

P0 through P3 have outcomes available on 2026-01-11. P4 arrives on 2026-01-12 and P5 remains pending. The first report therefore has four labels out of six predictions and zero errors among those four. The second has five labels out of six, one error among those five, and P5 pending. A repeated P0 outcome is audited once as a duplicate. An outcome for an unknown request is audited as unmatched. These labelled-case error rates describe observed cases at the declared date. Missingness may change which conclusions are justified.

The script measures 1,000 in-process calls. The elapsed time depends on the local machine and excludes network and concurrent service traffic. A candidate with an incompatible request contract fails validation. Recovery reactivates approved-1 and verifies its original output.

The checks execute recovery, retry and monitoring logic. The [fitted service lab](../pre-call/serving.md) separately covers local HTTP and concurrent requests. [Delayed-label monitoring on the fitted HTTP service](../pre-call/serving.md) uses its 96-call final cohort. OS-level crash durability remains unverified.

## Practical task

Change the arrival date for P4 to 2026-01-13 in a copy of the label fixture. Predict the labelled counts for January 11 and 12 before running. Explain which inputs must remain pending and why counting the duplicate twice would distort the denominator. Then try a second replay that changes P2's length to 9.

<details><summary>Worked answer</summary>

Both reports have four labels and P4/P5 pending. The ledger continues to contain six predictions because label arrivals do not create predictions. A duplicate label provides no additional observed case. The changed P2 request raises a conflicting replay error and retains its earlier scored row.
</details>

For a fresh retry, delay P3 until January 12. On January 11 only P0–P2 have labels, so coverage is 3/6. Verify this by changing the fixture. The original automated checks cover the supplied two-date fixture. Exercise variants require learner execution.

Sources read on 2026-12-03 include Python Software Foundation, Python 3.12 sqlite3 documentation, supporting connection lifetime, transactions, primary key storage and parameterized SQL. The code and synthetic fixtures are original. [Python sqlite3 documentation](https://docs.python.org/3.12/library/sqlite3.html)

The project agent performed Python implementation and operational review. The lead can reproduce this supporting activity from the command above. Learner review and full capstone acceptance remain pending.


## Connection to the shared call project

Check that splitting four events into chunks preserves the ordered results. This is a parity test; deciding capacity for a real deployment also requires load and timing measurements.

From the course folder, run `python projects/pre-call/course_cases.py batch`. [Experiment code](../pre-call/course_cases.py) · [Setup, data and client walkthrough](../pre-call/lesson.md)
