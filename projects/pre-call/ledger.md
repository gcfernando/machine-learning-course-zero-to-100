# 🧪 Recover a fitted model's prediction ledger

<!-- reader-cue: workshop -->

> [!TIP]
> 🟩 🧪 **Work the example.** Read the assumptions, predict the output, then run the code. Attempt the changed case before opening its solution.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../../docs/course-route.md)**
>
> - [🏠 Course home](../../README.md)

<!-- /reader-cue -->

A service can return a prediction successfully and still lose the record needed to evaluate it later. The dispatcher needs to know which requests received decisions, which model produced them and when an outcome became available. This exercise runs the fitted pre-call model through its loopback HTTP endpoint and stores those decisions in SQLite.

From the course folder run the following command. The exercise creates and removes its own temporary database.

```console
python projects/pre-call/ledger.py
```

| Event | Expected observation |
|---|---|
| Commit the first three decisions | Three prediction rows have stable call IDs and the approved model digest. |
| Stop a child process during an uncommitted write | Reopening the database recovers the three committed rows. The unfinished fourth row is absent. |
| Finish the batch and replay three calls | The ledger has 96 unique predictions from 99 HTTP requests. All three retries match the stored payload and result. |
| Change a payload but reuse its call ID | The ledger raises a conflict and preserves the original decision. |
| Reconcile outcomes at the three reporting cutoffs | The counts of mature labels are 0, 35 and 96. |

> [!TIP]
> Check both the payload and the model digest on replay. A stable call ID alone cannot distinguish an exact retry from a new decision made with different inputs or different weights.

**Exercise.** Suppose a worker committed a prediction, then lost its network connection before acknowledging the job. Which count should change when the same job runs again? What if the channel field changed?

**Worked solution.** An identical replay increments the replay counter and leaves the unique prediction count unchanged. A changed channel fails the equality check and must be investigated. Neither case adds a new outcome label.

**Fresh retry.** Suppose the first mature label arrives tomorrow. What Brier score should you report today? The denominator is zero, so the score is undefined. Report how many predictions are awaiting outcomes. [Recorded run](evidence/ledger-report.json) · [Prediction and monitoring walkthrough](serving.md) · [Capstone scorecard](../../39-mastery-assessments-and-capstones/scorecard.md)
