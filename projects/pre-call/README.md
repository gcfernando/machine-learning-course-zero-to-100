# Pre-call data contract

<link rel="stylesheet" href="../../assets/lesson-pages.css">

<p class="lesson-band"><strong>Appendix / Run and reproduce</strong></p>

For a beginner walkthrough, follow one record from the CSV to the browser. The guide includes the runnable app, its saved model, rendered figures and measured results. [Start the shared project](lesson.md)

<!-- reader-cue: guide -->

> [!NOTE]
> 🟦 📌 **Reading guide.** Use the headings to locate the task, follow the linked files, and check the stated prerequisites before running an example.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](../../docs/course-route.md)**
>
> - [🏠 Course home](../../README.md)

<!-- /reader-cue -->

[Course home](../../README.md)

This supporting artifact implements the raw input contract in curriculum Appendix D.2 and prepares the data for §§39.3.1–39.3.2. It verifies data boundaries. The [classical decision project](model.md) now implements model fitting, separate calibration, policy selection and final evaluation.

From the repository root, run the generator and validator using standard Python only.

```powershell
python projects/pre-call/contract.py
```

The generator version is `pre-call-v1`. All records are original synthetic educational data created locally. They describe call opportunities and carry no personal information. Reuse and modification are permitted for the course. The synthetic time origin is 2025-01-01 at UTC midnight. Row order is cohort, customer index, then call number. Cohorts begin at days 0, 35, 70 and 105. The first call occurs at the cohort start plus customer index modulo 10, and the second seven days later. The label becomes available exactly ten days after prediction, after its seven-day observation window has ended.

There are 48 customers and two calls per customer in each cohort. Positive means subscribed within seven days. The instructor's artificial rule is `(customer_index * 7 + call_index * 11 + cohort_index * 3) % 17 < 5`. It creates positive counts 28, 29, 28 and 29. This formula defines a reproducible toy population with no claim about real customer behavior.

The only permitted model inputs are `prior_contacts` and `channel`. Blank prior contacts are permitted. Every thirteenth customer index has that feature blank, in both calls. A model must learn a replacement from training rows alone. Channel is phone or email. IDs and calendar timestamps are audit and split fields. `call_duration_seconds` is a deliberate post-call leakage trap in the raw table. The cleaner removes it from clean rows. Label and label-availability timestamp also require explicit exclusion from model inputs when fitting begins.

The script reads raw CSV fields as text. It checks identifiers, UTC timestamps, exact label delay, categories, numeric contacts and numeric duration. It keeps legitimate repeated customers, detects exact replays by call ID and payload, and quarantines invalid rows. The two malformed rows contain an invalid timestamp and negative prior contacts. A conflicting duplicate is quarantined with its own reason. The checked fixture includes two exact copies of distinct valid rows.

The raw fixture is written once. A rerun verifies its bytes against the frozen generator output and stops if they differ. Typed clean rows, the per-row audit, rejects, source digest and raw digest are written locally.

| Output | Observed count or purpose |
|---|---|
| `data/raw.csv` | 388 original rows plus header |
| `data/clean.json` | 384 clean calls |
| `data/audit.json` | 388 row dispositions |
| `data/rejects.json` | Two quarantined rows |
| Exact replays in audit | Two |
| `data/contract-report.json` | Fingerprints and boundary assertions |

The assertions verify 96 rows and 48 customer IDs in each cohort, both classes in every cohort, disjoint IDs across cohorts, strictly ordered prediction times and mature labels from an earlier cohort before the next starts. The intended roles are training, calibration, policy selection and final test, in chronological order. Within each cohort repeated customer identities are legitimate and dependent, so later uncertainty calculations must respect customer grouping.

The final cohort represents future new customers under this generator. Inspecting its count for deterministic contract checks provides no license to select a classifier or policy using its outcomes. The [model activity](model.md) supplies a declared family and hyperparameters, training-only preprocessing, separate calibration, policy costs and ties, a baseline comparison and grouped uncertainty. The [local HTTP endpoint](serving.md) serves the exported model with parity checks and trusted reload. Complete integrated prediction logging and delayed outcomes, and full capstone teaching/review remain pending. The [small production gate](../production-gate/README.md) uses a separate seven-row fixture.


## Connection to the shared call project

Start the browser form with the shared lesson guide. Validate one recorded request and one deliberately invalid probe before exploring the full contract and audit programs.

From the course folder, run `python projects/pre-call/course_cases.py schema`. [Experiment code](course_cases.py) · [Setup, data and client walkthrough](lesson.md)
