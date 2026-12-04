# Twelve additions and their acceptance checks

<!-- reader-cue: guide -->

> [!NOTE]
> 🟦 📌 **Reading guide.** Use the headings to locate the task, follow the linked files, and check the stated prerequisites before running an example.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

## G.1 Topic audit coverage and acceptance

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


## Supporting activity evidence

| Checks | Current evidence |
|---|---|
| Join cardinality, missing keys and A/A diagnostics | [Worked audits](../projects/data-audit/README.md), [join run](../projects/data-audit/join-run.txt), [assignment and exposure run](../projects/data-audit/experiment-run.txt) |
| Messy file import | [Importer lesson](../40-clean-your-first-dataset/03-use-the-same-rules-on-later-orders/03-check-what-an-importer-changes.md) and [fixture checks](../check_cleaning.py) |
| Selective outcomes, population weighting and review policy | [Pre-call audit report](../projects/pre-call/evidence/audit-report.json) |
| Schema migration, interrupted batch and delayed labels | [Operations checks](../projects/operations/run.json) |
| Four specialization experiments | [Worked activities](../projects/data-audit/README.md) and [outputs](../projects/data-audit/specialization-report.json) |

These runs support the specified observations. The numbered teaching pages and their assessments remain tracked individually in the manifest.
