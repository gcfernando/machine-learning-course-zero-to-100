# Independent Chapter 03 and core Chapter 07 exercise review

<!-- reader-cue: review -->

> [!IMPORTANT]
> 🟪 🔍 **Review evidence.** Read completed checks together with their stated limits. Follow the linked evidence before treating a requirement as accepted.
>
> **Primary next action · After reading this page**
> **[📚 Return to the Chapter 00–40 route](course-route.md)**
>
> - [🏠 Course home](../README.md)

<!-- /reader-cue -->

All 17 Chapter 03 units and all 25 core Chapter 07 units were reviewed, including each main exercise and its fresh retry. The seven Chapter 07 outlier units have a separate existing verification suite and are excluded here. Prompts were read before the keys; independent results were then compared with the published answers. No numerical key error was found. This is expert solution review, not an observed beginner transfer study.

Run the fast check from the course root:

```console
python tools/check_ch03_ch07_exercises.py
```

The command passed with 42 worked scripts executed, 41 units having at least one independently computed arithmetic or declared-contract fixture, and one unit (near-duplicate identity) reviewed only by qualitative reasoning. Many of the other 41 units also ask qualitative questions; those parts are covered by the manual rubric below rather than automatically graded. The tests use enumeration, exact fractions, standard-library statistics, explicit parsing contracts and timezone-aware arithmetic. Expected answers are not read from the answer keys. Tests do not establish that a learner can transfer the concepts.

The entry point verifies the exact 17/25 unit inventory against the curriculum manifest, the normalized reviewed main prompt, and fingerprints for each reviewed solution, retry prompt and worked script. Changed reviewed material fails explicitly and needs renewed review. [Per-unit reviewed text and rubrics](../evidence/exercise-cross-review/ch03-ch07.json) and [observed executable results](../evidence/exercise-cross-review/ch03-ch07-runs.json) are retained. The test scripts replay existing worked demonstrations; the independent fixtures separately check fresh values and relevant boundaries.

Two wording corrections were made:

- The Chapter 03 limit-theorem retry now asks for the variance **of the mean** of eight tosses. A toss variance is .25, a sum variance is 2, and the intended mean variance is .03125.
- The Chapter 07 missing-indicator key now explicitly maps 1 to originally missing and 0 to supplied. The stated encoded pairs were already numerically correct.

For the nearest-neighbor retry, 2.5 kg is equidistant from the two training points. The existing code's `min` takes the first tied row. Averaging the tied costs to obtain 6 is an alternative declared tie policy, as the key proposes; it is not the unchanged one-neighbor code's current output. The review preserves that distinction.

| Unit | Independently derived main answer and reasoning | Fresh retry reasoning |
|---|---|---|
| [3.1](../03-probability-and-statistics/01-probability-theory/solutions/3-1.md) | Count the three B tickets among five equally likely tickets: 3/5. | One blue among ten equally likely tickets: 1/10. |
| [3.1.1](../03-probability-and-statistics/01-probability-theory/solutions/3-1-1.md) | Alarm-conditioned denominator is 3+6=9: 1/3; one damaged batch is missed. | 2/(2+8)=.2; one of three damaged batches is missed. |
| [3.1.2](../03-probability-and-statistics/01-probability-theory/solutions/3-1-2.md) | Mean 1, mass at one .5, CDF through one .75, population variance .5. | Mean 2 and population variance 1; do not use sample n-1 variance. |
| [3.1.3](../03-probability-and-statistics/01-probability-theory/solutions/3-1-3.md) | Four independent fair binary items give 6/16=.375 for exactly two red; dependence breaks the binomial model. | At least one red among two fair independent items has probability 3/4. |
| [3.1.4](../03-probability-and-statistics/01-probability-theory/solutions/3-1-4.md) | Two-toss means are 0,.5,.5,1 and variance .125. | The mean of eight independent fair tosses has variance .25/8=.03125; sum variance would be 2. |
| [3.1.5](../03-probability-and-statistics/01-probability-theory/solutions/3-1-5.md) | Equal group weights give centers 3,9; mean 6; within variance 1, between 9, total 10. | Original centers 3 and 7 with .75/.25 weights give 4 minutes. |
| [3.2](../03-probability-and-statistics/02-descriptive-statistics/solutions/3-2.md) | Increasing the last value by 10 raises mean by 2 and range by 10; median 3, mode 2, MAD 1 stay fixed. | Data 2,2,3,4,4 have two modes, 2 and 4; first-mode behavior is a library choice. |
| [3.3](../03-probability-and-statistics/03-inferential-statistics/solutions/3-3.md) | Both miss fractions are .25; more independent shifts improve information but do not remove bias. | Reports within one shift are not independent shift assignments/outcomes. |
| [3.3.1](../03-probability-and-statistics/03-inferential-statistics/solutions/3-3-1.md) | Target-weighted fraction .6*.25+.4*.75=.45; raw observed fraction stays .5. | All-weekday target gives .25. |
| [3.3.2](../03-probability-and-statistics/03-inferential-statistics/solutions/3-3-2.md) | One-sided fair sign tail P(K>=4)=(5+1)/32=.1875; do not reject at .05. | All six improve gives 1/64=.015625 under the prespecified fair-sign null. |
| [3.3.3](../03-probability-and-statistics/03-inferential-statistics/solutions/3-3-3.md) | Completion increases 5 percentage points; complaints remain 2%, zero change. | B complaints 10/200 minus A 4/200 gives 3 percentage points. |
| [3.3.4](../03-probability-and-statistics/03-inferential-statistics/solutions/3-3-4.md) | Zero-radius intervals cover only the six exactly-two-success sequences among sixteen. | Radius .5 covers all sixteen, with inclusive endpoints. |
| [3.3.5](../03-probability-and-statistics/03-inferential-statistics/solutions/3-3-5.md) | Four assigned depots, despite 200 drivers; transfers/shared operations can contaminate arms. | 200 driver assignments if independent; depot outcome correlation can still persist. |
| [3.3.6](../03-probability-and-statistics/03-inferential-statistics/solutions/3-3-6.md) | Assignment is balanced; 15 missing B exposure records require investigation. | 520/480 assignments yield Pearson statistic 1.6; this modest random imbalance alone proves no fault. |
| [3.4](../03-probability-and-statistics/04-bayesian-statistics/solutions/3-4.md) | Beta(2,2) plus zero successes/four failures gives Beta(2,6), mean .25. | Adding two successes gives Beta(4,6), mean .4. |
| [3.5](../03-probability-and-statistics/05-causal-inference-optional-advanced/solutions/3-5.md) | Standardized trained and untrained rates .15 and .20; difference minus five points, conditional on identification assumptions. | The untrained night rate lacks support; target night jobs cannot be adjusted directly without added assumptions/data. |
| [3.5.1](../03-probability-and-statistics/05-causal-inference-optional-advanced/solutions/3-5-1.md) | Adding trained night makes a within-night comparison observable; day still has no untrained support. | An offer affecting supervisor attention directly violates exclusion as an attendance instrument. |
| [7.1](../07-data-cleaning-and-preprocessing/01-handling-missing-values/solutions/7-1.md) | Three recorded values sum to 8, mean 8/3; the missing row is excluded from that denominator. | Zero is observed; recorded mean of 0 and 6 is 3. |
| [7.1.1](../07-data-cleaning-and-preprocessing/01-handling-missing-values/solutions/7-1-1.md) | Dash and ? are missing under the explicit amended contract; zero and eight are numeric, two missing. | NA remains a valid category; blank alone is missing. |
| [7.1.2](../07-data-cleaning-and-preprocessing/01-handling-missing-values/solutions/7-1-2.md) | Bounds are (5+3*1)/4=2 and (5+3*9)/4=8; missingness labels do not identify values. | Mean bounds for observed 8 plus one value in [0,10] are [4,9]. |
| [7.1.3](../07-data-cleaning-and-preprocessing/01-handling-missing-values/solutions/7-1-3.md) | Training median is 5, transformed values [90,5]; later observed 90 cannot affect the saved number. | Median of training 2,6 is 4 and replaces the blank. |
| [7.1.3.1](../07-data-cleaning-and-preprocessing/01-handling-missing-values/solutions/7-1-3-1.md) | Two complete rows survive and two are removed; consider selection effects. | Three rows contain price when only price is required. |
| [7.1.3.2](../07-data-cleaning-and-preprocessing/01-handling-missing-values/solutions/7-1-3-2.md) | Online forward fill is 8; retrospective middle interpolation is 14 and uses future data. | Reject stale carry-forward or use the declared fallback, preserving age and decision. |
| [7.1.3.3](../07-data-cleaning-and-preprocessing/01-handling-missing-values/solutions/7-1-3-3.md) | Distances .8 and 2.2 select cost 3; training-only scaling matters with multiple features. | At 2.5 distances tie: declare tie policy; averaging tied costs would give 6, while the existing one-neighbor code chooses the first. |
| [7.1.3.4](../07-data-cleaning-and-preprocessing/01-handling-missing-values/solutions/7-1-3-4.md) | Encoded pairs (7,0),(7,1),(2,0), where one means originally missing. | Native missing handling may omit explicit filling if supported and validated; preserve raw missingness. |
| [7.2](../07-data-cleaning-and-preprocessing/02-removing-duplicates/solutions/7-2.md) | Accept X and Y; third row exactly replays X, while equal quantities across IDs are legitimate. | Same ID and changed quantity is a conflict/versioned correction, not an exact replay. |
| [7.2.1](../07-data-cleaning-and-preprocessing/02-removing-duplicates/solutions/7-2-1.md) | Two accepted IDs and one exact-replay notice. | Equal quantities without stable identities cannot prove a replay. |
| [7.2.2](../07-data-cleaning-and-preprocessing/02-removing-duplicates/solutions/7-2-2.md) | Similar normalized names require source identity/address/postal evidence before linking. | Confirmed duplicate images must share a group before splitting, regardless of filename. |
| [7.3](../07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/solutions/7-3.md) | 500 g=.5 kg; mean with 3 kg is 1.75 kg. | Missing unit must be reviewed unless an explicit source-level default applies. |
| [7.3.1](../07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/solutions/7-3-1.md) | Day-first 05/06/2025 is June 5; absent source convention leaves two interpretations. | 31/02/2025 is invalid under both day-first and month-first conventions. |
| [7.3.1.1](../07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/solutions/7-3-1-1.md) | Preserve five-character 00007 and region NA; blank amount alone is missing. | Unknown decimal/thousands convention requires quarantine of original 1,234 token. |
| [7.3.2](../07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/solutions/7-3-2.md) | Approved st maps ST to standard after case normalization; STA stays unresolved. | A versioned source dictionary or confirmed source-owner decision supports a new alias. |
| [7.3.3](../07-data-cleaning-and-preprocessing/03-fixing-inconsistent-data/solutions/7-3-3.md) | Zero duration (5,5) is permitted; (7,4) fails the stated same-day ordering contract. | Rollover requires date and time zone or another trustworthy duration representation. |
| [7.5](../07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/solutions/7-5.md) | Preserve ID 000, parse count 2 and active False. | Undocumented active code 2 must be rejected/reviewed. |
| [7.5.1](../07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/solutions/7-5-1.md) | Removing not collapses opposed reports; keep negation or represent sequence semantics. | Case-sensitive product codes need a distinct parsing contract. |
| [7.5.2](../07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/solutions/7-5-2.md) | yes/no/blank map True/False/missing; one known positive. | Undocumented textual numeric aliases require review rather than guessed truthiness. |
| [7.5.3](../07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/solutions/7-5-3.md) | 14:00+01 is 13:00UTC; arrival 14:45UTC is 105 minutes later. | A local clock-change time needs date/zone and possibly explicit offset/fold disambiguation. |
| [7.5.4](../07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/solutions/7-5-4.md) | Integer casting cannot reconstruct distinct IDs already collapsed by a float collision; return to source text. | 1e4 changes notation only; the mathematical quantity remains 10000. |
| [7.5.5](../07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/solutions/7-5-5.md) | 300 violates unsigned eight-bit range; preserve original and flag encoding mismatch rather than silently clip. | Shape/range validity does not establish label correctness. |
| [7.5.6](../07-data-cleaning-and-preprocessing/05-cleaning-specific-data-types/solutions/7-5-6.md) | Latitude 12/longitude 95 pass ranges but do not prove axis order or coordinate reference system. | Preserve unresolved edge identity/endpoints for repeatable later reconciliation. |
| [7.6](../07-data-cleaning-and-preprocessing/06-handling-imbalanced-data/solutions/7-6.md) | Eight additional positive copies give 9/9; copy only after split inside each fitting fold. | All-negative predictions have zero recall despite .9 accuracy. |
| [7.6.1](../07-data-cleaning-and-preprocessing/06-handling-imbalanced-data/solutions/7-6-1.md) | Alerting on all 100 gives precision .1 and recall 1; constant .5 is miscalibrated. | Zero alerts make precision undefined, while recall is 0/10=0. |
