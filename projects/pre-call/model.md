# Classical decision project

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

[Course home](../../README.md) · [Raw contract](README.md) · [Operational exercises](../operations/README.md)

This supporting project follows the four chronological cohorts defined in Appendix D.2. Complete the default path through probability, splitting, classification, calibration, decisions and uncertainty before using it. The raw fixture generator and full input contract are documented in the neighboring README.

From the course folder run the commands below. The model activity uses Python 3.12.10, NumPy 2.2.3 and scikit-learn 1.6.1, the versions actually tested.

```powershell
python projects/pre-call/contract.py
python projects/pre-call/evaluate.py
python projects/pre-call/audit.py
```

A positive outcome means subscription within seven days after the call opportunity. The outcome arrives ten days after prediction. The prediction is made before the call starts. Only prior contact count and channel are permitted inputs. Customer IDs, call IDs, dates and outcome fields support auditing. The forbidden call duration appears only in the raw contract fixture.

Before fitting, evaluate.py declares logistic regression with C=1, lbfgs and max_iter=1000. The first 96 calls fit a median imputer, standard scaler, one-hot encoder and classifier. The second 96 fit a separate logistic score calibrator with C=1. The third 96 select from thresholds 0.1 through 0.9. A true positive earns five synthetic points, a false positive loses two and a false negative loses one. Equal utility selects the first threshold in ascending order. The constant-probability baseline uses the training positive proportion and selects its threshold on the policy cohort using that same rule.

The policy threshold becomes 0.1. The learned replacement is 3 prior contacts. Unknown channels receive zero in each fitted channel indicator, with a warning-free unchanged feature width. Such a value still deserves data-quality investigation before deployment. Both classifiers and the threshold choices are frozen before the fourth cohort's outcomes enter metrics. The final cohort represents future new customers in this synthetic generator.

The recorded final evaluation contains 96 calls and 29 positive outcomes. The model's ROC AUC is approximately 0.40736 and average precision 0.26942. The baseline's ROC AUC is 0.5 and average precision 0.30208. Brier scores are approximately 0.21516 and 0.21094 respectively, where smaller values mean lower mean squared probability error. Average precision uses recall-increment weighting.

Both policies act on all 96 calls, yielding 29 true positives, 67 false positives and zero false negatives. Each earns 11 total points, or approximately 0.11458 points per call. The fitted model provides no utility advantage under this frozen policy. Its lower discrimination and worse probability error give no reason to replace the baseline based on these results.

Uncertainty resamples the 48 customer groups, each retaining its two dependent calls. Seed 3921 generates 2,000 bootstrap replications of the per-call utility difference. The interval is [0,0] because the policies make identical decisions for every final case. This interval describes the observed paired utility difference under the group-resampling design. It does not establish that either policy will remain useful outside this tiny artificial population. All discrimination and reliability estimates are uncertain. A changed design needs a new final evaluation cohort.

The machine-readable report records versions, plan, inputs, source fingerprint and assertions. final-predictions.json records the 96 frozen probabilities and actions.

## Audit extensions

The audit script uses independent synthetic fixtures.

- Five sampled cases from A have one error. Five from B have three. The sample error is 4/10, or 40%. A target mix of 90% A and 10% B gives 0.9 times 1/5 plus 0.1 times 3/5, or 24%. The weighted denominator is one unit of population mass. Each sampled group must represent its corresponding target group, and the target mix must be justified.
- A frozen confidence cutoff automates 8 of 12 cases and makes one error among the eight. Four cases enter a review queue. Three slots resolve three cases, with one further error. There are two errors among 11 resolved decisions, and C11 is pending. Equal risk is ordered by stable case ID. The script checks capacity zero and capacity above the queue size.
- An ordinary inspection log contains three known outcomes, two pending and fifteen unobserved. It cannot identify the overall miss rate. An independently selected simple random sample of five from the full synthetic population includes one error, giving a 20% sample estimate. Five inspections provide substantial uncertainty, and this result cannot validate the selective log as representative.
- One ranked four-case fixture gives AP 0.833333 and trapezoidal PR area 0.791667. The explicit R-squared check on a constant target with incorrect predictions yields negative infinity when force_finite=False.

## Practical task

Explain which cohort may choose the threshold. Compare the observed model and baseline utility, discrimination and probability reliability. Recommend which result supports the simpler decision in this fixture and give one limitation. Attempt this before opening the answer.

<details><summary>Worked answer</summary>

Only the third cohort selects the threshold after the pipeline and calibrator are fixed. Both policies earn 11 points on the final 96 cases. The fitted model has lower ROC AUC and AP, and larger Brier error. The baseline supplies the same decisions with less fitted machinery. This small, original synthetic generator supports a teaching comparison. A new customer population or changed policy needs fresh evaluation. Choosing a replacement model using the current final results consumes that holdout.
</details>

For a transfer attempt, change the target mix in the separate audit fixture to 75% A and 25% B. Predict its population error before running. The weighted error is 30%, while the sampled error remains 40%. For a fresh retry, a 50/50 target mix gives 40%. These arithmetic answers were verified directly from the stated rates. Full learner attempts remain pending.

Sources read on 2026-12-03 include scikit-learn 1.6.1 probability calibration documentation, supporting separate calibration data, and the versioned average_precision_score reference, supporting the AP convention. Course fixtures and code are original. [Calibration documentation](https://scikit-learn.org/1.6/modules/calibration.html), [AP reference](https://scikit-learn.org/1.6/modules/generated/sklearn.metrics.average_precision_score.html)

The project agent performed ML implementation and Python verification. The commands passed in the documented environment. The [fitted-service monitor](serving.md) now replays HTTP predictions and joins earlier outcomes as of fixed reporting dates. The [durable ledger](ledger.md) verifies commit recovery and conflicting replays. Independent learner transfer testing and full operational acceptance remain open. The separate operational project checks the required schema and ledger fixture.

The [local HTTP endpoint](serving.md) now serves the frozen fitted model with a verified JSON export, trusted reload, actual socket client checks and recovery. No final-cohort result changed the model or policy.


## Refit portability and immutable approval

The shipped approved JSON and its recorded digest are immutable release inputs. `evaluate.py` checks the recorded digest against the release trust anchor in `portable_approval.py`, then validates the artifact bytes before comparing a fresh fit. It never writes either approved file. A missing or unknown approved artifact is an error requiring a separate approval process.

Small floating-point differences can occur across native numerical runtimes. Before examining final outcomes, the independent refit must retain exactly the same schema, version, category order and threshold. Every numeric parameter must differ from the approved value by at most 1e-12 absolute, with finite values and identical shapes. Thirty fixed requests cover missing/zero contacts, ordinary and large counts, and known/unknown channels. Probabilities must differ by at most 1e-12 absolute and policy decisions must match exactly on that grid. These are predeclared educational tolerances, not a proof over all possible requests.

`evidence/refit-portability.json` records every parameter difference, all grid probabilities/decisions, candidate and approved digests, byte identity, and the actual Python/library/platform versions. A matching candidate can be numerically reproducible while its serialized float bytes differ. The approved bytes and digest remain the reference served by the endpoint. Material differences stop evaluation; they are not automatically approved. Run `python projects/pre-call/check_portable_approval.py` to verify rejection of seven changed-parameter, schema, policy, nonfinite-value and trust failures, including unknown bytes with identical parsed predictions.


## Connection to the shared call project

The candidate comparison is a separate experiment restricted to the earliest training cohort. Its group-held-out scores answer a different question from the released calibrated model's later final score.

From the course folder, run `python projects/pre-call/course_cases.py candidates`. [Experiment code](course_cases.py) · [Setup, data and client walkthrough](lesson.md)
